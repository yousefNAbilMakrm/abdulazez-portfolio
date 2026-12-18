# Abdulazez Al Amim — portfolio website (v3, "Bright")

Two pages, one per language:

- `index.html` — English
- `ar.html` — Arabic (right-to-left)

Open either file by double-clicking it. Nothing needs installing and it works offline: the fonts (Geist, Geist Mono, IBM Plex Sans Arabic) and every image are inside this folder. To publish it, upload the whole folder to any web host.

## Folders

- `data/` — all the content, in English and Arabic (one JSON file per topic)
- `build.py` — turns `data/` into `index.html` and `ar.html`
- `css/site.css` — colours, type, layout and animation
- `js/site.js` — phone menu, search (Ctrl K / ⌘ K), current-section highlight, night mode switch
- `assets/img/` — photos · `assets/docs/` — his two articles (PDF) · `assets/fonts/` — fonts and their licence

## Changing the content

1. Edit the right file in `data/` — for example `projects.json`, `awards.json`, `speaking.json`, `timeline.json` — changing both the `en` and `ar` values.
2. In this folder, run: `python build.py`
3. Refresh the page.

A few short lists that are not in `data/` (the year-by-year milestones, gallery captions, planned blog posts and the button and heading words) sit at the top of `build.py`, in English and Arabic side by side.

To add a photo, put it in `assets/img/` and give its file name in the JSON entry's `image` field.

## Night mode

The page opens in the bright theme. The moon button in the header switches to night mode (the sun button switches back); the visitor's choice is remembered on their device. Night-mode colours are the `[data-theme="dark"]` block at the top of `css/site.css`.

## Section order

Home · About · Leadership experience · Skills & education · Awards · Insights & publications · Workshops · Speaking & media · Projects · Key achievements · Gallery · Blog · Contact (sections are not numbered)

## Deliberately left out

No phone number, email address or CV download, and no photos on the projects, as requested. Contact shows LinkedIn, ResearchGate, his website and a message form. The form uses Web3Forms and sends nothing until `FORM_ACCESS_KEY` is set in `build.py`.

## Motion

- Opening: his name slides up line by line; the portrait opens upward with a soft outline and two slow glows behind it.
- Scrolling: sections fade and lift in, the career line fills, project drawers open, and a thin bar under the header shows reading progress. These use the browser's built-in scroll animations (Chrome, Edge, newer Safari and Firefox); other browsers simply show the finished page.
- Visitors who turn on "reduce motion" on their device get a still page.
- To turn off the extra behaviour (menu, search, highlight), delete the `js/site.js` line near the end of each page.

## Still to do before going live

- A native Arabic speaker should read `ar.html` once.
- The three newest projects (CRM, warehouse management, RFID tracking) have general descriptions; replace them with the real details when available.
- The blog cards are marked "Coming soon" until the first posts are written.
