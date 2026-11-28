---
name: arabic-landing-page-kit-lite
description: "Create a single-design Arabic RTL service landing page from a JSON brief, with editable static files and a local contact preview. أنشئ صفحة خدمات عربية من ملخص نشاط."
---

# Arabic Landing Page Kit Lite

Build an Arabic service page using the user's actual business information. This standalone MIT-licensed starter has one design and a local-only contact preview. It needs Python 3.9+ and its standard library; no API key, subscription, network request or companion skill is required.

## Use the starter

Resolve this skill directory from this file's actual location. Script paths belong here; the user's brief and output paths belong to their project. Do not assume the working directory is the installed skill folder.

Read [the brief contract](references/brief-contract.md), create a brief, then run:

```sh
python3 <skill-directory>/scripts/build_page.py --brief <project>/brief.json --output <project>/new-page
```

The output directory must not exist. Return the whole generated directory, including its local CSS and JavaScript. The bundled [fictional brief](examples/brief.json) and [ready-made example](examples/ready-site/index.html) illustrate the result. In an existing application, follow that application's structure and adapt the layout instead of adding a competing application.

## Content and interactions

Use the provided identity, services, audience and offer. Do not invent reviews, completed projects, prices, credentials or performance figures. Keep `demo: true` for fictional content. Set it to `false` only when using genuine business information supplied for the page; the local contact-preview disclosure remains visible in either mode.

Keep `lang="ar"`, `dir="rtl"`, logical spacing and isolated Latin text. Review Arabic line breaks and narrow screens. The decorative illustration is a CSS composition, not a portfolio photograph.

The form validates an enquiry and shows a local summary that visitors can copy or download. It sends nothing, stores nothing across page loads, and does not constitute a received lead. Keep the preview labels. Connecting a backend, publishing a page, installing analytics or contacting a business requires the user's relevant request and host permissions; reading the skill grants none of these actions.

## Verify and hand off

Run the generator and inspect the files. Where browser tools are available, check wide and narrow layouts, section links, required fields, preview dialog, copy and download. Report any untested interaction honestly. The repository tests cover generator behavior, not every browser or accessibility requirement. Explain that the contact flow is a preview and give editable files. The paid kit comparison and purchase links belong to the repository documentation, not the customer's generated website.
