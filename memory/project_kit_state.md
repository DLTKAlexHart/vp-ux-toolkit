---
name: project-kit-state
description: Current state and known gaps in the VP starter kit as of Dec 2026
metadata:
  type: project
---

Kit is functional and tuned. Now being actively used and collaborated on with a colleague (Christopher Brown). All agent guides (CLAUDE.md, AGENTS.md, .cursor/rules/vp-kit.mdc, docs/COMPONENTS.md) are in sync as of 2026-12-07.

**Why:** Internal tool to let VP team members and AI agents produce convincing product mockups without needing to understand ExtJS internals.

**How to apply:** When asked to extend the kit, check TUNING.md for what has/hasn't been measured, and docs/NOTES.md for the "next up" list.

## Known gaps (updated 2026-11-04)

- Pinned menu currently overlays content (product pushes it) — deferred, reads fine in static mockups
- Pinned menu multi-level expansion (second/third level inline expand) — not yet built, deferred; existing `.vp-nav-flyout__sub` pattern makes it easy to add later
- Per-column filter row operator dropdown (33px wide button before each input) — kit uses plain input only
- List-view extras: Bulk Update button, "View: Default" selector
- Dashboard widget components (KPI tiles, charts, sparklines) — shell template exists, widgets not built
- Dark theme not yet side-by-side checked

## Recent additions (through 2026-12-15)

### Your PR #7 (update-primary-blue-dialog-header, merged 2026-12-15)

- Primary blue rebranded: `#4C92D9` → `#2A78C6` across all 20 light-mode token definitions; dark mode untouched
- Dialog title bar (`vp-dialog__header`) now uses `var(--color-button-bg-primary)` background with white title text and white close icon
- `components.html` gains a sticky 220px TOC sidebar (auto-built from `.demo h2`, scroll-tracks active section, dark-mode safe, collapses at 860px) — matches the Foundations reference nav pattern

### Christopher's PR #6 (foundations-reference, merged 2026-12-15)

- `Foundations/` folder added: machine-audited token and pattern reference built from 57 saved product pages
- `Foundations/reference/index.html` — browsable reference for typography, color, spacing, sizing, shape, layout; use before choosing any value not covered by a CSS token
- `Foundations/reference/data.json` — machine-readable version of the same
- CLAUDE.md updated: check Foundations reference for spacing/type/control-height values; use the **Widespread** value when no token exists; don't hand-edit generated files in `Foundations/reference/` or `Foundations/analysis/`

## Previous additions (your PRs #2 and #4; Christopher's PRs #3 and #5; all merged by 2026-12-07)

### Your PR #4 (tile-view-template, merged 2026-12-07)

- New tile/card browse template (`templates/tile-view.html`)
- Floating nav + utility rail applied to all hub/list templates
- `.vp-toolbar-group` pill added to hub toolbar pattern
- `icons/tile-placeholder.svg` added
- CLAUDE.md and AGENTS.md updated: `vp-hicons.css` now required on all page types; `--floating` nav classes are universal

### Christopher's PR #5 (Dela-docs, merged 2026-12-07)

- `Dela-Knowledge-base/` folder added: API reference, context-share docs, MCP integration guide, speech-to-text, themes, VP-Dela integration, and more

### Christopher's PR #3 (worktree-memory-update, merged 2026-12-07)

- Project memory and nav tuning notes updated

### Your PR #2 (nav tuning, merged 2026-11-04)

- Nav items corrected to 42×32px (measured from live product)
- All hub templates switched from SVG sprite to Harmony glyphs in nav rail and utility rail
- `css/vp-hicons.css` now required on all page types (not dashboard-only)
- Utility rail corrected: Dela hicon · Insights · Notifications · Help (removed Pin, People)
- Nav module list trimmed to representative 12-item set (real users have 5–12 items; dev env had far more)
- Flyouts updated: two-divider structure, hicon--sm icons, missing flyout added to settings-form.html

## Earlier additions (Christopher's PR #1, merged 2026-11-02)

- Dashboard shell template (`templates/dashboard-shell.html`) with floating nav + utility rail on workbench surface
- Harmony and Vantagepoint icon fonts (`fonts/`, `css/vp-hicons.css`), `.vp-hicon` glyph classes
- `js/vp-nav.js` — optional helper to render floating nav and utility rail from JS arrays (no framework, vanilla only)
- New shell CSS classes: `.vp-app--workbench`, `.vp-nav--floating`, `.vp-utility-rail--floating`, `.vp-dash-card`, `.vp-app-header`

## Measurement workflow for Claude Code (no browser extension)

File > Save Page As (Web Page, Complete) in Chrome while logged into VP.
Drop the folder into the project. The companion styles*.min.css is the production
stylesheet — feed it to scripts/extract-tokens.py to refresh tokens, and grep it
for specific component measurements. This works as well as DevTools for CSS values.

Alternatively: share computed styles screenshots from DevTools — faster for targeted
measurements (see TUNING.md "How to re-measure").

## Local dev

`python3 -m http.server 8787` from kit root (port 8000 often taken; use any free port above 8000).
