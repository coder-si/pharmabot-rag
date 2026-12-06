# The hosted build

This folder is the whole chatbot as a static web page. No Python, no server, no
API key: the retrieval engine runs in the visitor's browser.

```
index.html           the page
app.css              styling
engine.js            the RAG engine, ported from pharmabot/ to JavaScript
ui.js                the front end
drugs.json           the dataset (110 medicines)
conditions.json      the condition -> medicines index
engine_config.json   every map, cue list and regex, exported from the Python source
```

## Why it exists

A hosted page cannot call a Python server running on someone's laptop, so to put
PharmaBot on a URL the engine had to move into the browser. It does the same
things in the same order: normalise, route, safety gates, BM25 + character
n-gram retrieval, reciprocal rank fusion, relevance and coverage gates, then the
extractive composer with citations.

## How it stays honest

`engine_config.json` is **generated**, not written by hand:

```bash
python scripts/export_for_web.py
```

That exports the Hinglish and lay-term maps, the section cues, the safety
regexes and the tuning constants straight out of `pharmabot/text.py`,
`pharmabot/router.py` and `pharmabot/config.py`. Retyping 300 lines of maps is
the easiest way to make a port drift away from the thing it is porting, so the
JavaScript reads the Python's own data rather than a copy of it.

And the port is checked rather than assumed:

```bash
node tests/verify_js_parity.js
```

This runs all 146 evaluation questions through the browser engine under Node and
compares every decision with the Python results in `eval/results/results.csv`.
**It currently reports 146/146 parity** - same status, same intent, same refusal
reason on every question. Which means the accuracy figures in `docs/MODEL_SHEET.md`
describe the hosted page too, not just the Python build.

## Run it locally

Opening `index.html` directly with `file://` will not work, because the browser
blocks `fetch` of local files. Serve the folder:

```bash
cd hosted
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## Put it on the public internet

Every file here is static, so any static host will do, free of charge:

**GitHub Pages**
1. Create a repository and upload the contents of this folder to it.
2. Settings -> Pages -> Source: `main` branch, `/ (root)` -> Save.
3. It appears at `https://<your-username>.github.io/<repo>/` within a minute or two.

**Netlify or Cloudflare Pages**
Drag this folder onto the deploy page. It is live in seconds, and you can point
your own domain at it.

Either route gives a URL that Google can index, which a Claude artifact link
cannot be.

## Size

About 1.1 MB in total, of which 950 KB is the dataset. It loads once and builds
the index in roughly a second.
