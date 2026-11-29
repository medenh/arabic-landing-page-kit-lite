# Browser check: pinned Arabic Landing Page Kit Lite

Date: November 29, 2026. Performed by Codex on behalf of medenh; no separate human review is claimed. This documents the narrow check requested in [Discussion #2609](https://github.com/sickn33/agentic-awesome-skills/discussions/2609#discussioncomment-20003127). It is not an upstream acceptance or certification.

## Source and environment

- Tested revision: [`d0dd891a7436abb24ff1da81c4de15ffbfd7f079`](https://github.com/medenh/arabic-landing-page-kit-lite/tree/d0dd891a7436abb24ff1da81c4de15ffbfd7f079), not the later default branch.
- The generator, assets and complete skill tree were extracted from that revision. Fourteen source/license files were checked against the pinned Git tree; [hashes](source-verification.json).
- The same fictional **ركن مرتب / Neat Nook** [brief](brief.json) from the earlier smoke test was reused byte-for-byte (SHA-256 `c4ec32ec2b236684c579310e42069b809378a37658747b33b3f01e402c1f434d`). No application or CSP changes were made.
- **Google Chrome 158.0.8127.37 on macOS**, version read from the installed app bundle. Existing productivity extensions were present. Native Chrome DevTools Network UI was used; its labels are Arabic.
- Python 3.9.6 standard-library generator; static output served only on loopback at `http://127.0.0.1:8767/`.

## What was exercised

1. Build a new output directory from the pinned source and unchanged fictional brief.
2. Inspect Arabic `lang=ar`, `dir=rtl` and the Latin brand in a `bdi` element with computed `unicode-bidi: isolate`. At a 1512 CSS-pixel viewport after closing DevTools, document width and scroll width both measured 1512. This is one desktop observation, not a responsive/accessibility certification.
3. Open Chrome DevTools Network. Select **All** request types, leave the text filter empty and recording enabled, then clear the load log before entering form data.
4. Enter the fictional name `اختبار Neat Nook`, choose `فرز الملفات & الأدوات`, and enter: `أريد ترتيب ملفات Neat Nook ووضع ملصق <أرشيف> للأوراق. هذا طلب افتراضي للاختبار فقط.`
5. Open the preview: the Arabic labels, Latin text, ampersand and literal angle-bracket text appear in the summary. The modal explicitly says the request has not been sent.
6. Click **نسخ الملخص**. The success message appears.
7. Click **تنزيل ملف نصي**. Chrome reports a completed `request-preview (1).txt` download of **309 bytes**. The [actual downloaded file](downloaded-request-preview.txt), copied here without byte changes, is UTF-8 with a BOM and matches the [clipboard round-trip text](copied-summary.txt) after BOM decoding. File SHA-256: `1f3d0fbfc1c263d23ce39f50c23d89acb7f9e3d40c98fb57e0cdbad3fe346281`.

8. After exporting the interaction HAR, verify the actual system clipboard by pasting into the same local form: all 181 characters match the expected summary exactly; then restore the original details field. The browser clipboard-read helper did not return text, so it is not used as proof of clipboard contents.

## Network observation

**Zero request rows appeared during form entry → preview → copy → local download.** The unmodified [native HAR export](interaction.har) contains `pages: []` and `entries: []`. It was exported after the interaction, not constructed from a source-code claim.

Load traffic was excluded deliberately: an observed reload showed three local document/CSS/JS entries and eight `chrome-extension://` resource entries. The first navigation also requested a missing local favicon (404). DevTools itself logged an automatic workspace-discovery probe to `/.well-known/appspecific/com.chrome.devtools.json` blocked by the page's `connect-src 'none'` CSP; [note](console-observation.txt). The CSP was retained. Thus this is evidence about the observed contact interaction, not a claim that the whole browser or its extensions never make requests, or that Console is universally clean.

## Screenshot

The mixed-brand DOM observations are in [rtl-dom-check.json](rtl-dom-check.json). Preview, copy-success message and empty, recording Network panel with All types selected:

![Mixed-script preview and local copy with empty Network panel](02-copy-network.jpg)

## Reproduce

```sh
git clone https://github.com/medenh/arabic-landing-page-kit-lite.git
cd arabic-landing-page-kit-lite
git checkout d0dd891a7436abb24ff1da81c4de15ffbfd7f079
# Obtain brief.json from this evidence folder in a separate directory.
python3 skills/arabic-landing-page-kit-lite/scripts/build_page.py --brief /path/to/brief.json --output /path/to/new-site
python3 -m http.server 8767 --bind 127.0.0.1 --directory /path/to/new-site
```

Open the loopback origin in Chrome, keep Network recording on with All types and no filter, clear load traffic, and repeat the fictional inputs above. The output directory must be new. The evidence files and source code are MIT-licensed under the repository's root license. This check covers one browser/profile and one fictional case, with no real customer data or messages, no receiving backend, and no automatic-discovery, Claude runtime, security-audit or business-results claim. Structured observations are in [report.json](report.json).
