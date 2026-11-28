#!/usr/bin/env python3
"""Build a new local Arabic RTL starter. Python 3.9+, standard library only."""
import argparse
from html import escape
import json
from pathlib import Path
import re
import shutil
import sys

VERSION = "1.0.0"
SKILL = Path(__file__).resolve().parents[1]


def keys(value, allowed, label):
    if not isinstance(value, dict):
        raise ValueError(label + " must be an object")
    extra = set(value) - set(allowed)
    if extra:
        raise ValueError(label + " has unsupported fields: " + ", ".join(sorted(extra)))
    return value


def string(value, label, limit, optional=False):
    if optional and value is None:
        return ""
    if not isinstance(value, str):
        raise ValueError(label + " must be text")
    value = value.replace("\r\n", "\n").strip()
    if (not value and not optional) or len(value) > limit:
        raise ValueError(label + " must contain {}–{} characters".format(0 if optional else 1, limit))
    if any(ord(c) < 32 and c not in "\n\t" for c in value):
        raise ValueError(label + " contains unsupported control characters")
    return value


def items(value, label, maximum):
    if not isinstance(value, list) or not 1 <= len(value) <= maximum:
        raise ValueError(label + " must contain 1–{} items".format(maximum))
    result = []
    for index, item in enumerate(value):
        prefix = "{}[{}]".format(label, index)
        keys(item, ("title", "description"), prefix)
        result.append({"title": string(item.get("title"), prefix + ".title", 100),
                       "description": string(item.get("description"), prefix + ".description", 400)})
    return result


def validate(data):
    keys(data, ("schema_version", "demo", "brand", "hero", "services", "process", "contact", "colors"), "brief")
    if type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        raise ValueError("schema_version must be integer 1")
    if type(data.get("demo")) is not bool:
        raise ValueError("demo must be true or false")
    brand = keys(data.get("brand"), ("name", "latin"), "brand")
    hero = keys(data.get("hero"), ("eyebrow", "title", "description"), "hero")
    contact = keys(data.get("contact"), ("heading", "description"), "contact")
    colors = keys(data.get("colors", {}), ("ink", "paper", "accent"), "colors")
    palette = {"ink": "#173f36", "paper": "#f7f4ed", "accent": "#ae603e"}
    for name, value in colors.items():
        if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
            raise ValueError("colors." + name + " must be #RRGGBB")
        palette[name] = value
    return {"demo": data["demo"],
            "brand": {"name": string(brand.get("name"), "brand.name", 80),
                      "latin": string(brand.get("latin"), "brand.latin", 50, optional=True)},
            "hero": {key: string(hero.get(key), "hero." + key, limit)
                     for key, limit in (("eyebrow", 100), ("title", 180), ("description", 700))},
            "services": items(data.get("services"), "services", 6),
            "process": items(data.get("process"), "process", 4),
            "contact": {key: string(contact.get(key), "contact." + key, limit)
                        for key, limit in (("heading", 160), ("description", 500))},
            "colors": palette}


def render(data):
    e = escape
    template = (SKILL / "assets/index.html").read_text(encoding="utf-8")
    services = "\n".join('<article class="service"><span aria-hidden="true">{:02d}</span><h3>{}</h3><p>{}</p></article>'.format(
        index + 1, e(item["title"]), e(item["description"])) for index, item in enumerate(data["services"]))
    process = "\n".join('<li><span aria-hidden="true">{:02d}</span><div><h3>{}</h3><p>{}</p></div></li>'.format(
        index + 1, e(item["title"]), e(item["description"])) for index, item in enumerate(data["process"]))
    options = "\n".join('<option value="{}">{}</option>'.format(e(item["title"], quote=True), e(item["title"])) for item in data["services"])
    demo = '<p class="demo-note">نموذج تجريبي لنشاط افتراضي — ليس عرضًا تجاريًا حقيقيًا.</p>' if data["demo"] else ""
    values = {"BRAND": e(data["brand"]["name"]), "LATIN": e(data["brand"]["latin"]),
              "EYEBROW": e(data["hero"]["eyebrow"]), "TITLE": e(data["hero"]["title"]),
              "DESCRIPTION": e(data["hero"]["description"]), "SERVICES": services, "PROCESS": process,
              "OPTIONS": options, "CONTACT_HEADING": e(data["contact"]["heading"]),
              "CONTACT_DESCRIPTION": e(data["contact"]["description"]), "DEMO": demo,
              "COLORS": ";".join("--{}:{}".format(key, value) for key, value in data["colors"].items())}
    # Single-pass substitution prevents user text resembling a token from being reinterpreted.
    return re.sub(r"\{\{([A-Z_]+)\}\}", lambda match: values[match.group(1)], template)


def build(brief, output):
    if brief.stat().st_size > 100000:
        raise ValueError("brief is too large (maximum 100 KB)")
    data = validate(json.loads(brief.read_text(encoding="utf-8")))
    html = render(data)
    output = output.expanduser()
    if output.exists() or output.is_symlink():
        raise ValueError("output must be a new directory; existing paths are preserved")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.mkdir()  # Atomic existence check; never clears an existing destination.
    try:
        (output / "index.html").write_text(html, encoding="utf-8")
        for name in ("styles.css", "app.js"):
            shutil.copyfile(SKILL / "assets" / name, output / name)
        manifest = {"generator": "arabic-landing-page-kit-lite", "version": VERSION,
                    "demo": data["demo"], "contact_mode": "local-preview", "contact_network_requests": False,
                    "files": ["index.html", "styles.css", "app.js"]}
        (output / "BUILD.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except Exception:
        shutil.rmtree(output)
        raise
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brief", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        output = build(args.brief, args.output)
    except (OSError, ValueError, TypeError, KeyError) as error:
        print("Error: " + str(error), file=sys.stderr)
        return 2
    print("Created {} (local-preview contact; no messages sent).".format(output))
    return 0


if __name__ == "__main__":
    sys.exit(main())
