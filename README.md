# Arabic Landing Page Kit Lite

**English** · [العربية](docs/README.ar.md) · [Español](docs/README.es.md) · [简体中文](docs/README.zh-CN.md)

A free, editable Arabic RTL starter for service businesses. Turn a small JSON brief into a static page on your own computer, or use the included skill with Codex or Claude Code.

**[Project guide (English)](https://medenh.github.io/arabic-landing-page-kit-lite/) · [Arabic demo](https://medenh.github.io/arabic-landing-page-kit-lite/demo/) · [Download free Lite (ZIP)](https://github.com/medenh/arabic-landing-page-kit-lite/archive/refs/heads/main.zip)**

**For agencies and bilingual marketers:** [Choose a kit for Arabic client work](https://medenh.github.io/arabic-landing-page-kit-lite/agency.html), with free examples, language requirements and client-delivery licensing.

Lite includes one responsive design, a Python generator and a fictional example. The generated page is Arabic; the four documentation languages explain the kit, rather than adding four page languages.

![Arabic desktop example](docs/images/demo-desktop.jpg)

[See the mobile example](docs/images/demo-mobile.jpg) · [Open the included page locally](skills/arabic-landing-page-kit-lite/examples/ready-site/index.html)

## Try it locally

Download or clone this repository and open a terminal at its root. Python 3.9+ and a modern browser are sufficient; the generator uses the standard library, with no packages or API key.

```sh
python3 skills/arabic-landing-page-kit-lite/scripts/build_page.py --brief skills/arabic-landing-page-kit-lite/examples/brief.json --output work/my-page
```

Open `work/my-page/index.html` in your browser. The output directory must be new: existing output is not overwritten. Edit a copy of [the example brief](skills/arabic-landing-page-kit-lite/examples/brief.json), then generate another directory. Keep the generated HTML, CSS and JavaScript together.

The starter contains a hero, 1–6 services, 1–4 process steps and a contact-preview form. The form validates an inquiry and lets the visitor copy or download it locally. It sends nothing and has no backend, CRM or lead database. The example is fictional; retain its demo disclosure when showing it as sample work.

## Use the skill

Copy the **complete** [`skills/arabic-landing-page-kit-lite`](skills/arabic-landing-page-kit-lite) folder into one of these locations in your own project:

| Host | Destination | Invocation |
|---|---|---|
| Codex | `.agents/skills/arabic-landing-page-kit-lite/` | `$arabic-landing-page-kit-lite` |
| Claude Code | `.claude/skills/arabic-landing-page-kit-lite/` | `/arabic-landing-page-kit-lite` |

Example request: “Use this skill to build an Arabic page for my service business from the supplied brief. Keep missing claims out and explain the local contact preview.” Access to the AI host is separate; you can run the generator without an AI subscription.

## Lite and the full kit

| | Free Lite | Full kit 1.2 |
|---|---|---|
| Design | One new Arabic RTL starter | Stone, Ink and Studio themes |
| Workflow | Small brief and local generator | Expanded brief, generator and verification helper |
| Resources | Fictional example and these guides | More examples, reference guidance and bundled assets |
| Contact | Local preview only | Preview and configurable contact destinations |

[Buy the full Arabic Landing Page Kit on Gumroad](https://ahmediscape.gumroad.com/l/arabic-landing-page-kit?utm_source=github&utm_medium=repository&utm_campaign=lite&utm_content=readme_en): **US$49 Single** for one named user, or **US$149 Agency** for up to five internal users in one purchasing organization. Both paid editions have the same functional files and allow finished client websites under their included commercial license.

**Related free project:** [Google Ads Workflow Kit Lite](https://github.com/medenh/google-ads-workflow-kit-lite) is a manual search-term review skill with a fictional worked example.

## Full kit: choose your checkout

The full **Arabic Landing Page Kit** is available on [Payhip](https://payhip.com/b/ADKq8?utm_source=github&utm_medium=repository&utm_campaign=agency_handoffs_dec2026) or [Gumroad](https://ahmediscape.gumroad.com/l/arabic-landing-page-kit?utm_source=github&utm_medium=repository&utm_campaign=agency_handoffs_dec2026). Both offer **US$49 Single** (one named user) and **US$149 Agency / Team** (up to five internal users in one organization), before any applicable checkout taxes.

The same functional kit is included in both tiers; the license covers finished client deliverables, not redistribution of the reusable library. **The full kit's core instructions and references are mainly Arabic.** The English Lite example lets you inspect the approach before deciding whether the broader library fits your work. AI-host access is separate.

## License

This Lite repository is [MIT licensed](LICENSE), including commercial reuse with the required notice. The full paid kit has its own commercial license; buying it is optional. Neither edition includes hosting, a domain, an AI subscription or a promise of business results. Review your actual content and contact setup before publishing a customer site.
