# Vantagepoint Vibe Coding Kit — agent guide

You are building **mockups and prototypes that look like the current, built Deltek
Vantagepoint product** (the Harmony-reskinned look), using this kit's CSS and
markup patterns. This is NOT the "north star" Harmony design system — it matches
what customers actually see today.

## Rules

1. **Always use the kit's CSS.** Link these five files (in this order) in every page:
   `css/vp-tokens.css`, `css/vp-base.css`, `css/vp-shell.css`, `css/vp-components.css`,
   `css/vp-hicons.css` (Harmony/Vantagepoint icon fonts — required on **all** page types,
   not just dashboards), plus `js/vp-icons.js` and `js/vp-kit.js` (both `defer`).
   Use relative paths. Optionally add `js/vp-nav.js` to render the nav and utility rail
   from JS arrays instead of hand-coding the markup.
2. **Never hardcode colors, fonts or shadows.** Use the CSS custom properties from
   `css/vp-tokens.css` (e.g. `var(--color-button-bg-primary)`, `var(--shadow-dialog)`).
   They were extracted from the real product stylesheet — treat them as ground truth.
   Radii, spacing, type sizes and heights are **not** product tokens (only
   `--border-radius-button` is): use the literal values in the key facts below and in
   the Foundations reference, and don't invent `--border-radius-*` variables.
3. **Copy markup patterns** from `templates/*.html` and `components.html` rather than
   inventing new structures. Class reference: `docs/COMPONENTS.md`.
4. **Start new pages from a template.** For a record/detail screen copy
   `templates/hub-record.html`; for a list screen copy `templates/list-view.html`;
   for a tile/card browse screen copy `templates/tile-view.html`;
   for settings/forms copy `templates/settings-form.html`; for a dashboard copy
   `templates/dashboard-shell.html`. Keep the shell intact so mockups feel like
   real product screens.
5. **Icons:** The **nav rail and utility rail** use Harmony font glyphs on **all page types**
   (verified against live product 2026-11-03): `<i class="vp-hicon vp-hicon--NAME"></i>`.
   Always include `css/vp-hicons.css` — not just on dashboard pages.
   Nav glyph names are listed in `docs/COMPONENTS.md`.
   The **SVG sprite** (`<svg class="vp-icon"><use href="#i-NAME"/></svg>`) is for
   content-area icons only (buttons, fields, grids). Available ids in `icons/_sprite.html`;
   add new ones there and run `python3 scripts/build-icons.py`.
6. **Page-specific styles** go in a `<style>` block in that page, built on tokens —
   don't edit the shared `css/` files for a one-off mockup.
7. **Dark mode** works automatically: set `data-theme="dark"` on `<html>`
   (there's a toggle wired to `data-vp-theme-toggle`). Don't write custom dark styles;
   the tokens handle it.
8. **Typography:** `html` is `font-size: 62.5%`, so 1rem = 10px. Body text is 14px/20px
   Lexend (bundled in `fonts/`, loaded by `vp-base.css`; no Google Fonts link needed).
   Line heights are fixed pixels, not ratios: 14/20 body, 12/16 buttons, 13/16 labels,
   18/20 titles. Don't change the root font size.
9. **No frameworks, no build step.** Plain HTML/CSS/vanilla JS only. Pages must work
   when opened directly from disk.

## VP conventions you must follow (from the UI pattern reference v2.0)

- **Button pairs: primary/destructive LEFT, Cancel RIGHT** — everywhere,
  including dialog footers. This is the reverse of most apps.
- **Click-to-edit:** fields at rest are plain text (`.vp-dfield` — bold label,
  value below; empty = gray "None"). Only actively-edited fields render as
  bordered inputs (`.vp-field`). Don't build forms as walls of inputs.
- **Hub pages** always have, top to bottom: Hub Toolbar (`.vp-hub-toolbar` —
  module label, Find field, then a `.vp-toolbar-group` pill containing Filter button +
  pager `‹ N of NNN ›` + single view-toggle button, then spacer, Export, `+ New [record type]`),
  Record Header (`.vp-record-header` — name, ID/hierarchy, "Last modified …
  by …" line, actions right: Dela Actions ✦ / Add Touchpoint / Other Actions ∨),
  Tab Bar, then Record Sidebar (`.vp-record-sidebar`) + tab content.
  While editing, `+ New` is replaced by Save (left) + Cancel (right).
- **Dashboard widgets** (`.vp-widget`) sit inside `.vp-dash-card__body`. Each has a gray 36px header (title + optional `.vp-widget__meta` text + `.vp-widget__tool` icon buttons), an optional `.vp-widget__toolbar` row of circled icon buttons below the header, and a `.vp-widget__body` for content. Grids inside widgets use `.vp-grid-wrap` placed directly inside `.vp-widget` (not inside `__body`) with modifiers `vp-grid--fixed` (wrapping headers, even padding) and/or `vp-grid--zebra` (striped, 30px rows). Totals rows: `tr.is-totals`. Tree-row expand icons: `<span class="twisty">`. Full markup reference: `docs/COMPONENTS.md`.
- **Shell:** global banner + floating left nav rail (`.vp-nav vp-nav--floating`) +
  floating Right Utility Rail (`.vp-utility-rail vp-utility-rail--floating`: Dela hicon ·
  Insights · Notifications · Help) are on every screen — hub pages, list views, tile views,
  settings, everything. The `--floating` classes are **universal**, not dashboard-only.
  (`vp-app--workbench` is dashboard-only — it adds the blue-gray workbench background.)
  These are boilerplate — include them, don't make them the focus.
- **Grids:** related-record lists use Named Grid Sections (`.vp-grid-section`)
  with `+ Add [item]` LEFT next to the title and icon toolbar right; empty
  grids say "There are no records to show in this grid." (omit the filter icon
  when empty).
- **Dialogs:** form dialogs have title bar + ×; confirmation dialogs
  (`.vp-dialog--confirm`) have no title bar — bold title in the body.
- **Popovers:** linked record names and ⓘ icons open Info Bubbles
  (`.vp-bubble`), not tooltips.
- **Pinned menu:** the hamburger pins open a 250px nav panel (`.vp-nav-flyout`,
  "Unpin Menu" header, current module expanded with indented sub-items,
  selected item = blue pill). Content section headers put the rule AFTER the
  label (`.vp-section-title`). Sidebars show status as a colored square + text
  (`.vp-status-square`), stages as colored text (`.vp-stage-text--won`) — not
  pills. Record headers can carry a `✦ Insights Available` chip
  (`.vp-chip--insights`).
- There is no breadcrumb pattern in VP — don't add one to hub pages.
- Full pattern-to-class mapping: table at the top of `docs/COMPONENTS.md`.

## Key visual facts (measured from the live product — see docs/TUNING.md)

- Primary blue `#4C92D9` (`--color-button-bg-primary`), secondary buttons are white
  with `#3A70A6` text/border. Standard buttons (`.vp-btn`): 32px tall, 12px/16px,
  8px padding, 8px radius. Record-header and action-bar actions: 32px, 12px/13px,
  0 10px padding. The hub-toolbar `+ New` button is 42px tall (14px/18px/500, 0 14px).
  Grid toolbar actions are `.vp-pill` (23px, radius 12).
- Primary blue `#2A78C6` (`--color-button-bg-primary`), secondary buttons are white
  with `#3A70A6` text/border. Action buttons: 32px tall, 12px font, 0 10px padding,
  8px radius. The hub-toolbar `+ New` button is larger (14px font, 10px/14px padding).
- Dela Actions button: gradient `119deg #8A33C2 → #423FE2`, white text (`.vp-btn--dela`).
- Tabs: 24px tall, 12px font, 0 8px padding, 4px radius; selected = solid blue pill.
- Record name: 22px/26px/500 `#555`; last-modified line 13px/500. **Field labels are
  13px/16px/700**; grid headers 13px/14px/600 (`#4d4d4d`).
- Inputs are 28px tall, 4px radius, 0 6px padding, `#b4b4b4` border. The label sits
  directly on the input (no gap; a labelled field is 44px tall). Edited fields get a
  blue tint (`.is-edited`), invalid a yellow tint (`.is-invalid`).
- Top banner is 44px (`--banner-height`); left nav is a 52px white icon rail
  (`--nav-menu-width`); nav items are 42×32px with 8px radius; selected = primary blue bg, white icon.
- Hub content sits in a white record card (`.vp-record-card`) with a 6px blue top line
  (`--color-application-top-line`) and 22px top corners (the product's workspace card;
  the dashboard card is the same), inset ~8px from the edges. No shadow.
- Record sidebar: 200px wide; 150×150 image with 20px radius.
- Grid: `#f3f3f3` header, `#D1D1D1` cell borders, hover `#f0ffff`, selected `#D9EBF2`;
  empty grids: 14px normal (not italic) `#a7a7a7`.
- Dialogs: 4px radius (no dialog radius token exists), gray 40px title bar (#e5e5e5) with
  18px/21px/600 title (`--color-title-header-text`), `--shadow-dialog`, 60px footer
  (padding 0 18) with the pair anchored bottom-right, primary button left of Cancel. Required-empty fields show the yellow tint.
- Page background `#F9FAFC`; non-hub content sits in white panels (`.vp-panel`).
- Status colors: positive `#5cae30`, negative `#c41f1f`, info `#4287ed`,
  attention `#fcaa32`, neutral `#c4c4c4` (`--vp-status-color-*`).

- Shadows: dialog and filter popup `--shadow-dialog`; pinned/floating nav
  `--shadow-nav-toolbar`; right-hand utility rail `--shadow-side-toolbar`; menus and
  info bubbles `filter: var(--shadow-popup)`. Don't write literal `box-shadow` values.
- Layers: nav 10, flyout 15, banner 20, overlay 40, dialog 50, menus/popups 60, bubble 65
  (menus must sit above dialogs).
- **Kit-only conventions (not product values):** `.vp-btn--sm` (26px), `.vp-form-grid`
  (responsive 15px grid; the product has no form grid), SVG sprite icons, the keyboard
  focus ring. The product defines `--shadow-focus` for checkboxes only.
- Numerals: Lexend has no tabular figures, so money columns don't align digit by digit
  — same as the product. Don't add `tabular-nums`.

## Interactivity available (js/vp-kit.js)

- Tabs: `data-vp-tab="panelId"` on `.vp-tab` toggles panels by id.
- Dialogs: `data-vp-open="dialogId"` / `data-vp-close`; Escape and overlay click close.
- Nav flyout: `data-vp-flyout="flyoutId"` toggles `.is-open`.
- Theme: `data-vp-theme-toggle`. The kit sets `data-theme` on `<html>` (the product
  uses `<body>`); `data-theme="system"` follows the OS.
For anything beyond this, write minimal vanilla JS in the page.

## Values with no token (spacing, type sizes, control heights)

Only colour, font families and a few shell sizes are real tokens. For anything else, check the foundations
reference before choosing a value: `Foundations/reference/index.html` (machine-readable: `Foundations/reference/data.json`).
Use a Token if one exists, otherwise the **Widespread** value. If the entry is **Mixed** or **Not defined**, say so
instead of presenting a guess as Vantagepoint's standard. The reference describes what the product does, as input to
design decisions; it is not an official Deltek specification. Don't hand-edit the generated files in
`Foundations/reference/` or the two generated theme docs in `Foundations/analysis/`; to refresh them, follow
`Foundations/audit/README.md`.

## Regenerating tokens from a fresh product build

`python3 scripts/extract-tokens.py path/to/styles<date>.min.css`
(the big CSS file saved from Chrome DevTools while running Vantagepoint).
