# BizLibrary Redesign V3 "Interactive Daylight Enterprise" — 22-Page Clickable Preview Site

Third direction of the BizLibrary redesign preview, built from the strongest patterns of five US LMS leaders (Docebo, Absorb, Cornerstone, Litmos, TalentLMS).

- V1 (Jobs/Ive Minimal): https://macshivadi.github.io/bizlibrary-redesign/
- V2 (Electric Enterprise): https://macshivadi.github.io/bizlibrary-redesign-v2/
- V3 (Interactive Daylight Enterprise): https://macshivadi.github.io/bizlibrary-redesign-v3/

## What's inside
- Homepage (`index.html`) is the bespoke V3 design: crisp white header with the BIZ > LIBRARY wordmark, pale-mint dotted-grid daylight hero, buyer-intent chips ("Start here and we'll grow with you"), dual-path CTAs (Book a Personalized Demo + See the platform), 4-tab hero product stage (BizLMS, Content Library, BizReady, APIs), 7 client logos + G2 badges, live outcome stats, switchable use-case showcase, deep-teal BizReady / Content API v1.1 / SCIM API v1.2 band, client quotes, and the mint closing band.
- The 21 subpages keep the exact live bizlibrary.com copy and share the V3 daylight skin via `assets/v3.css` (loaded after `assets/site.css`).
- Homepage chrome (dropdowns, mobile drawer, sticky demo bar, Ask Libby panel) lives in `assets/v3-home-chrome.css`.
- Relative URLs everywhere: works on local HTTP servers and GitHub Pages subpaths.

## Rebuild pages
```bash
python3 src-gen/build.py
```
`src-gen/build.py` regenerates the 21 subpages only and never overwrites the bespoke V3 `index.html`.
