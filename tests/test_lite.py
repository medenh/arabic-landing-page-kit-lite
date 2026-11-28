"""Synthetic generator regressions; browser interactions are checked separately."""
import copy
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/arabic-landing-page-kit-lite"
GENERATOR = SKILL / "scripts/build_page.py"
EXAMPLE = json.loads((SKILL / "examples/brief.json").read_text(encoding="utf-8"))


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.resources = []
        self.ids = []
        self.html = {}
        self.scripts = []
        self.forms = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.html = attrs
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "a":
            self.links.append(attrs.get("href"))
        if tag in ("link", "script"):
            self.resources.append(attrs.get("src", attrs.get("href")))
        if tag == "script":
            self.scripts.append(attrs)
        if tag == "form":
            self.forms.append(attrs)


class GeneratorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.brief = self.base / "brief.json"
        self.output = self.base / "page"

    def run_generator(self, data=None, output=None, raw=None):
        self.brief.write_text(raw if raw is not None else json.dumps(data or EXAMPLE, ensure_ascii=False), encoding="utf-8")
        return subprocess.run([sys.executable, str(GENERATOR), "--brief", str(self.brief), "--output", str(output or self.output)],
                              cwd=self.base, capture_output=True, text=True, encoding="utf-8")

    def test_unicode_page_and_complete_local_files_from_different_cwd(self):
        result = self.run_generator()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({p.name for p in self.output.iterdir()}, {"index.html", "styles.css", "app.js", "BUILD.json"})
        html = (self.output / "index.html").read_text(encoding="utf-8")
        parser = PageParser()
        parser.feed(html)
        self.assertEqual((parser.html["lang"], parser.html["dir"]), ("ar", "rtl"))
        self.assertIn("مساحة", html)
        self.assertIn("نموذج تجريبي لنشاط افتراضي", html)
        self.assertEqual(len(parser.ids), len(set(parser.ids)))
        for link in parser.links:
            self.assertTrue(link.startswith("#"), link)
            self.assertIn(link[1:], parser.ids)
        for resource in parser.resources:
            self.assertTrue((self.output / resource).is_file(), resource)
        self.assertTrue(all(not form.get("action") for form in parser.forms))
        build = json.loads((self.output / "BUILD.json").read_text())
        self.assertEqual(build["contact_mode"], "local-preview")
        self.assertFalse(build["contact_network_requests"])

    def test_untrusted_html_and_attribute_text_are_escaped(self):
        data = copy.deepcopy(EXAMPLE)
        attack = '\"><script>alert("x")</script><img src=x onerror=alert(1)>'
        data["brand"]["name"] = attack
        data["hero"]["description"] = attack
        data["services"][0]["title"] = attack
        result = self.run_generator(data)
        self.assertEqual(result.returncode, 0, result.stderr)
        html = (self.output / "index.html").read_text()
        self.assertNotIn(attack, html)
        self.assertIn("&lt;script&gt;", html)
        parser = PageParser()
        parser.feed(html)
        self.assertEqual(len(parser.scripts), 1)
        self.assertEqual(parser.scripts[0]["src"], "app.js")

    def test_business_token_text_is_not_reinterpreted(self):
        data = copy.deepcopy(EXAMPLE)
        data["hero"]["title"] = "نص حرفي {{SERVICES}}"
        result = self.run_generator(data)
        self.assertEqual(result.returncode, 0)
        self.assertIn("نص حرفي {{SERVICES}}", (self.output / "index.html").read_text())

    def test_preview_cannot_fall_back_to_network_submission_without_javascript(self):
        result = self.run_generator()
        self.assertEqual(result.returncode, 0)
        html = (self.output / "index.html").read_text()
        self.assertIn("form-action 'none'", html)
        self.assertIn("connect-src 'none'", html)
        self.assertIn('id="preview-button" class="button" type="submit" disabled', html)

    def test_existing_directory_and_files_are_preserved(self):
        self.output.mkdir()
        sentinel = self.output / "index.html"
        sentinel.write_text("customer file")
        result = self.run_generator()
        self.assertEqual(result.returncode, 2)
        self.assertEqual(sentinel.read_text(), "customer file")
        self.assertEqual(len(list(self.output.iterdir())), 1)

    def test_existing_symlink_is_preserved(self):
        target = self.base / "customer"
        target.mkdir()
        self.output.symlink_to(target, target_is_directory=True)
        result = self.run_generator()
        self.assertEqual(result.returncode, 2)
        self.assertTrue(self.output.is_symlink())
        self.assertEqual(list(target.iterdir()), [])

    def test_colors_validate_before_writing(self):
        data = copy.deepcopy(EXAMPLE)
        data["colors"] = {"accent": "red; background:url(https://example.invalid)"}
        result = self.run_generator(data)
        self.assertEqual(result.returncode, 2)
        self.assertIn("#RRGGBB", result.stderr)
        self.assertFalse(self.output.exists())

    def test_unsupported_contact_destination_is_rejected(self):
        data = copy.deepcopy(EXAMPLE)
        data["contact"]["url"] = "javascript:alert(1)"
        result = self.run_generator(data)
        self.assertEqual(result.returncode, 2)
        self.assertIn("unsupported fields: url", result.stderr)
        self.assertFalse(self.output.exists())

    def test_invalid_json_and_nonobject_fail_cleanly(self):
        for raw in ("{broken", "[]", "null"):
            result = self.run_generator(raw=raw)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn("Traceback", result.stderr)
            self.assertFalse(self.output.exists())

    def test_versions_and_demo_are_typed(self):
        for key, value in (("schema_version", True), ("schema_version", 2), ("demo", "false")):
            data = copy.deepcopy(EXAMPLE)
            data[key] = value
            result = self.run_generator(data)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(self.output.exists())

    def test_service_count_and_empty_strings_are_rejected(self):
        for value in ([], EXAMPLE["services"] * 3, [{"title": " ", "description": "description"}]):
            data = copy.deepcopy(EXAMPLE)
            data["services"] = value
            result = self.run_generator(data)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(self.output.exists())

    def test_real_business_retains_local_preview_disclosure(self):
        data = copy.deepcopy(EXAMPLE)
        data["demo"] = False
        result = self.run_generator(data)
        self.assertEqual(result.returncode, 0)
        html = (self.output / "index.html").read_text()
        self.assertNotIn("نموذج تجريبي لنشاط افتراضي", html)
        self.assertIn("هذه معاينة محلية فقط", html)
        self.assertIn("لن تُرسل البيانات", html)

    def test_custom_colors_and_space_in_output_path(self):
        data = copy.deepcopy(EXAMPLE)
        data["colors"] = {"ink": "#123456", "paper": "#fffFFF", "accent": "#8a4321"}
        output = self.base / "new output"
        result = self.run_generator(data, output)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--ink:#123456", (output / "index.html").read_text())


if __name__ == "__main__":
    unittest.main()
