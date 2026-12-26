# Ilúsanmí Farms website

ilusanmifarms.com and ilusanmi.com, hosted on Netlify. Every push to `main` goes live by itself.

| Folder | What it is |
|---|---|
| `site/` | The finished website: pages, `assets/` (style and script) and `images/`. Netlify publishes this folder. |
| `tools/build.py` | Writes the pages from one script, so the header, footer, bank details and portal links stay the same on every page. Run it from inside `site/`: `cd site && python3 ../tools/build.py` |

The site has no keys or passwords. Payment is by bank transfer; the account details shown are the public ones on the site.
