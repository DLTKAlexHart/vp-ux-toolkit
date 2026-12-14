# VP Audit: Vantagepoint foundations documentation pipeline

This folder contains everything needed to re-analyse a Vantagepoint product build and produce the
[Vantagepoint foundations reference](../reference/index.html).
One command drives the whole pipeline:

```
python3 -I Foundations/audit/audit.py run
```

---

## What you must provide

The pipeline needs two things from you that are not in this repo:

### 1. Saved product pages (the big input)

Save one or more Vantagepoint screens and component-library pages from a live product instance,
using the browser's **"Save as → Webpage, Complete"** (Safari: "Web Archive" does not work;
use Chrome or Firefox). Every `.html` file must have its `_files` folder next to it.

Place them anywhere; the default location the script looks for is `vp-examples/` at the repo root.

**What "Webpage, Complete" saves:**
- The rendered HTML of the page as it was at save time.
- A `<pagename>_files/` folder containing the stylesheet, JavaScript, images, and fonts.
- The measurement script opens the saved `.html` files locally: no network requests are made.

**Minimum viable set:** any single Vantagepoint page will work, but the more components and pages
you include, the more roles will reach "widespread" status (which needs ≥75 % of elements on ≥3
pages). With fewer than 3 pages, every status shows as "consistent" or "mixed".

**Recommended set (from the original analysis):** the five main product screens and all available
component-library pages (~52). The `coverage.py` utility (see below) can tell you which pages
each role depends on and suggest a minimum set.

**Component-library pages:** the VP Component Library is a live web page inside Vantagepoint.
Saving individual component pages (one per component type) gives much better coverage than saving
only the product screens. For the original run, Chris saved 52 component-library pages by
navigating to each one and doing "Save as → Webpage, Complete". You do not need to re-save them
every time — only when Vantagepoint has had a release that changes the components you care about.

### 2. A Vantagepoint product stylesheet

The stylesheet is saved automatically with each page. The pipeline picks it up from the `_files`
folder beside each page. All 57 pages in the original run contained the same stylesheet
(`styles20261213203115.min.css`; md5 `4d17b25f…`), which is what you want.

**If your pages come from different builds** (different stylesheet md5 hashes), the `check`
sub-command will warn you. Pass `--stylesheet path/to/the-authoritative.min.css` to override and
`--allow-mixed-builds` to suppress the error. The stylesheet determines all token values,
stylesheet statistics, and contrast calculations; the per-page renders determine only the measured
roles. Using a single definitive stylesheet is strongly recommended.

---

## Prerequisites

| Requirement | Version | Check |
|---|---|---|
| Python 3 | 3.9+ | `python3 --version` |
| Node.js | 22+ (global `WebSocket`) | `node --version` |
| Google Chrome | any recent | `/Applications/Google Chrome.app/…/Google Chrome --version` |

No `npm install` or `pip install` is needed. All scripts use the standard library.

**Chrome:** the renderer connects to Chrome over the Chrome DevTools Protocol (CDP). It reuses a
Chrome instance already listening on port 9222 (e.g. `--remote-debugging-port=9222`), or launches
its own headless instance. Set `CHROME=/path/to/chrome` if Chrome is not at the default macOS
path, or `CDP_PORT=N` to change the port.

---

## Running the pipeline

### Full run (from saved pages to published site)

```bash
# Default: reads vp-examples/, writes Foundations/reference/
python3 -I Foundations/audit/audit.py run

# Custom paths
python3 -I Foundations/audit/audit.py run \
    --out docs/my-output \
    --work /tmp/vp-scratch \
    path/to/saved-pages/

# Check inputs only (renders nothing, writes nothing)
python3 -I Foundations/audit/audit.py check
```

The `run` command does four things in order:
1. **Check inputs** — validates the pages, finds the stylesheet, checks Chrome and Node.
2. **Render** — opens each page in headless Chrome (1600 × 1000, scripts off, network blocked),
   injects Lexend from `assets/Lexend-Variable.woff2`, measures every visible element, writes one
   `.json` per page to `<work>/render/`.
3. **Summarise** — parses the stylesheet, resolves all theme tokens, classifies every measured role
   against the thresholds, writes `<out>/data.json`.
4. **Build the site** — generates `<out>/index.html`, copies `site.css`, `nav.js` and the Lexend font into
   `<out>/`, exits 2 if any hand-written statement no longer matches the data (see
   `site/claims.py`).

**Exit codes:** `0` = success, `1` = inputs or a step failed, `2` = site built but hand-written
statements are stale.

### Skipping the render (reuse existing measurements)

If you already have a `<work>/render/` directory from a previous run on the same pages and stylesheet:

```bash
python3 -I Foundations/audit/audit.py run --skip-render
```

### Rebuilding the site only (data.json already exists)

```bash
python3 -I Foundations/audit/site/build.py --data Foundations/reference/data.json --out Foundations/reference
```

### Regenerating the theme docs (vp-themes.md, vp-theme-tokens.md)

The theme docs are separate from the foundations site. They are generated by `vp-theme-doc.py`
directly from the stylesheet. It also compares the product's tokens with this kit's own `css/vp-tokens.css`:

```bash
python3 -I Foundations/audit/vp-theme-doc.py "vp-examples/Vantagepoint (Dashboard)_files/styles20261213203115.min.css"
# writes Foundations/analysis/vp-theme-tokens.md and vp-themes.md
```

---

## Viewing the output

Open `Foundations/reference/index.html` in any browser. The page needs no server — `file://` works
because all assets (font, CSS) are copied into the same folder. The "Dark examples" button in the
nav switches the visual examples to real Harmony dark tokens.

To serve it like the rest of the kit, run `python3 -m http.server` from the kit root and visit
`http://localhost:8000/Foundations/reference/index.html`.

---

## After a Vantagepoint release

1. Save the new pages (see "What you must provide" above). You can re-use old pages for components
   that did not change; use `diff.py` to see what moved.
2. Run the full pipeline: `python3 -I Foundations/audit/audit.py run`.
3. If `audit.py` exits 2, the stale claims are printed. Find the sentence in `site/s_*.py` or
   `site/claims.py`, update it to match the new data, and re-run step 4 alone (`build.py`).
4. Keep a copy of the previous `data.json` before you run so you can diff the two:
   ```bash
   cp Foundations/reference/data.json /tmp/vp-data-prev.json
   python3 -I Foundations/audit/audit.py run
   python3 -I Foundations/audit/diff.py /tmp/vp-data-prev.json Foundations/reference/data.json
   ```

---

## How many pages do I need?

Run the coverage utility to find out:

```bash
python3 -I Foundations/audit/coverage.py <work>/render
```

It prints which pages each role depends on, and finds the smallest set of pages that reproduces
all measured statuses and values. The result for the original 57-page run was 15 pages for 45 of
46 roles. The one role that needed more was `type/ro-value` (read-only field values), which is
"mixed" and varies across the most pages.

**Practical guidance:**
- **5 product screens only** — tokens, contrast, and stylesheet statistics are complete (they come
  from the stylesheet, not the pages); but 25 of 46 roles will be missing or show the wrong status.
  Good enough for a quick "did anything break?" check but not a full audit.
- **5 screens + 15 component-library pages** — all roles except `type/ro-value` match the full run.
  Reasonable for a re-run when only a few components changed.
- **All 52 component-library pages** — full coverage. Re-save these whenever VP has a release that
  touches UI components.

---

## File map

```
Foundations/audit/
  README.md              this file
  audit.py               entry point: check | run; drives the steps below
  render.mjs             CDP renderer — opens saved pages, records computed styles
  collect.js             in-page collector: evaluated in each page by render.mjs
  summarize.py           computes role statuses and thresholds; writes data.json
  sheet_stats.py         stylesheet statistics (tokenisation share, grids, z-index, etc.)
  css.py                 CSS parser used by sheet_stats.py
  vp-theme-doc.py        reads the theme tokens (used by summarize.py) and writes ../analysis/vp-themes.md and vp-theme-tokens.md
  roles.py               TYPE, SIZE, RADIUS, SPACE role predicates (Vantagepoint class names)
  diff.py                compare two data.json files after a re-run
  coverage.py            which pages each role needs; minimum page set
  assets/
    Lexend-Variable.woff2   the font injected into pages during rendering (Lexend; this kit loads it from Google Fonts, so a copy is bundled here)
  site/
    build.py             generates index.html, copies site.css and the font into --out
    claims.py            hand-written statements the build re-tests; UNCHECKED list
    common.py            shared helpers: badges, tables, contrast, colour parsing
    s_color.py           Colour section
    s_type.py            Typography section
    s_space.py           Spacing section
    s_size.py            Sizing and density section
    s_shape.py           Shape and elevation section
    s_misc.py            Layout, Layering, Motion, Accessibility, Method, Not-checked sections
    site.css             page chrome (not Vantagepoint styles; those come from data.json)
    nav.js               highlights the current section in the left menu while scrolling

Foundations/reference/        generated output (overwritten by audit.py run; committed so designers can open it)
  index.html  site.css  nav.js  Lexend-Variable.woff2  data.json

Foundations/analysis/         written analysis (not regenerated by audit.py, except the two theme docs)
  vp-foundations.md                      narrative analysis, hand-written from the data
  vp-themes.md, vp-theme-tokens.md       generated by vp-theme-doc.py
  design-system-foundations-benchmark.md what mature design systems define, with sources
  doc-practices-research.md              how foundations documentation is done well
```

---

## Provenance vocabulary

Every value on the generated site carries one label:

| Badge | Meaning |
|---|---|
| **Token** | CSS custom property in the product stylesheet. Value read from the file. |
| **Widespread** | No token. One value covers ≥75 % of the role's elements on ≥3 pages. |
| **Consistent, limited evidence** | ≥75 % on fewer than 3 pages. |
| **Mixed** | No token, and no value reaches 75 % of the role. |
| **Inferred** | Our name or grouping for an observed pattern. VP has no such name. |
| **Proposed** | Not in VP. A recommendation. |
| **Not defined** | VP defines nothing for this. |

---

## Hand-written statements and trust

Most prose on the generated page is derived from `data.json` at build time. A small number of
sentences were written by hand after reading the data (interpretive judgements, structural
descriptions, Figma comparisons). These are:

- **Checked:** listed in `site/claims.py` → `CHECKS`. The build re-tests each one against the new
  data and prints a stale-claim warning (exit 2) if any fails. Fix the sentence or the check.
- **Unchecked:** listed in `site/claims.py` → `UNCHECKED`. They appear on the page under "Not
  checked". A re-running agent must re-read each one against the new data.

Figma comparisons (text styles, Spacing collection) are constants in `s_type.py` and `s_space.py`,
dated with when they were read. They are not regenerated; update them manually from Figma after a
release.

---

## Limitations

- **Only the Harmony skin, light theme was rendered.** Dark-theme rendering and the Legacy skin
  were not measured. Token values for all four combinations are shown from the stylesheet.
- **States that need JavaScript** (open menus, hover, focus, error validation) were not captured
  — the renderer runs with scripts disabled.
- **All pages were measured at 1600 × 1000 px.** No narrower breakpoints were tested.
- **Sizes set from JavaScript** (e.g. `rowHeight` in the bundle) were not traced.
- **The product's own Lexend file** shows an error status in the saved pages; the renderer injects
  `assets/Lexend-Variable.woff2` from this repo instead.
