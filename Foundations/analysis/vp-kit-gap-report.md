# vp-kit vs Vantagepoint foundations: gap report

Written for: the vp-kit maintainers (design and engineering) who need to make the kit match the product.

Compares what the Foundations audit found the product defining and rendering (stylesheet `styles20261213203115.min.css`, 57 saved pages, Harmony light) with what vp-kit defines and renders. Kit values come from two sources: the kit's CSS (static read) and its own pages (`components.html`, four templates) rendered in headless Chrome at 1600×1000 with the audit's bundled Lexend. "Product" values are the audit's labelled values (Token, Widespread, Mixed...). Where the audit says Mixed or Not defined, this report does not call the kit wrong.

## 0. Status (updated 2026-12-17)

The gaps below have been fixed in the kit unless marked **Open**. Two statements in the original analysis were wrong and are corrected in place:

- **Missing tokens:** not 85 but **69 real**, plus 16 `--image-*` tokens the extractor skips on purpose (product image files that would 404). Of the 69, 12 were colours and 57 were icon glyph codepoints. The 6 `--color-checkbox-*` tokens I listed (inset, default, focus, locked, tick, tick-locked) are used only by the **Legacy** skin (`body:not(.harmony)`); Harmony does not use them.
- **Scrollbar:** the product has no global scrollbar rule that uses `--scroll-width`, so only the undefined colour token was fixed; the 10px width was left alone.

Verification: tokens regenerated from the audited stylesheet (md5 `4d17b25f…`) match the audit's resolved Harmony light and dark values with 0 differences. Every kit page was re-rendered in headless Chrome and the values in sections 5 to 11 re-measured. Not fixed on purpose: kit-only conveniences (`.vp-btn--sm`, `.vp-form-grid`, SVG sprite icons, focus ring) are kept and labelled KIT-ONLY. Not built: tooltip/popup frame (too little audited), grid filter operator, density modes (the product has none).

## 1. Summary

The kit gets colour, shell sizes, button, tab and dialog chrome right. It is furthest from the product in form labels, the workspace card shape, nav item radius, shadows, and dark-mode safety of a few hard-coded colours.

| Foundation | Verdict | One-line finding |
|---|---|---|
| Colour tokens | Mostly matches | 0 value drift across 1,032 tokens; 69 product tokens missing (+16 image URLs skipped by design); 9 kit variable references that do not exist in the product. **Fixed** |
| Theming | Partial | Light and dark work; no `system`; switch is on `<html>`, not `<body>`; 2 hard-coded `#555555` titles fail contrast in dark |
| Typography | Gaps | Field labels wrong (size, weight); line heights are percentage-derived, not the product's fixed pixels; Lexend not bundled |
| Spacing | Partial | Kit leans 4px grid; product is mixed. Specific roles differ (dialog footer, field step, input inset, panel gap) |
| Sizing | Mostly matches | Core controls match. Kit has sizes the product does not (26px button), and misses 42px page-add and 23px grid pill |
| Shape | Gaps | Nav item 12px (product 8); workspace card 8/32px (product 22px with 6px line); 5 radii not in the product |
| Elevation | Gaps | Kit uses 0 shadow tokens; 4 of 6 literal shadows exist nowhere in the product |
| Layering | One bug | Dropdown menus (z 30) sit under dialogs (z 50) |
| Motion | Minor | 2 transitions at 150ms; neither side supports `prefers-reduced-motion` |
| Focus and accessibility | Weak in both | Kit removes input outlines and does not use `--shadow-focus`; 10 to 11px text on prominent components |
| Layout | Partial | Shell widths match; kit has no breakpoints and a form grid the product does not use |
| Density | Matches | Neither defines one |
| Icons | Partial | Kit default is a stroke SVG sprite at 20px; product uses the Harmony font at 24px |
| Docs and agent guides | Stale | Several statements contradict the kit's own CSS or the audit |

## 2. Priority actions

**P0: visible on every mockup or breaks a theme**

1. **Field label** (`vp-components.css:144`, `:223`): set to 13px / 16px / 700. Product `.core-label` is 13/16/700 on 94% of 482 labels across 56 pages. The kit's editable label is 12/16.8/400 and its read-only label is 13/18.2/600.
2. **Label to field gap** (`:140`): change from 4px to 0, with the label's 16px line height supplying the space. Product field component is 44px tall; kit's is 48.8px.
3. **Nav item radius** (`vp-shell.css:192`): 12px to 8px. The product renders 8px on 2,109 elements. The kit's own CLAUDE.md says 8px; the CSS falls back to 12px because `--border-radius-icon-bar` does not exist.
4. **Dark-mode titles** (`vp-components.css:243`, `:831`): replace `#555555` with `var(--color-title-header-text)`. In dark it is `#ddd`. Today the dialog title is 2.55:1 on the dark header (`#101010`) and `.vp-section-title` has the same colour, so it is about 2.1 to 2.6:1 on any dark surface (`#222222` and `#101010` measured).
5. **Dropdown above dialog** (`:884` z 30 vs `:815` z 50): raise menu and popup layers above the dialog.

**P1: fidelity**

6. Workspace card: kit `.vp-record-card` is 2px line and 8px radius; `.vp-dash-card` is 6px and 32px. Product `.application-content.core-section` is 6px and 22px on all 57 pages.
7. Replace invented shadows with product tokens (section 8).
8. Re-extract tokens from the current build and fix the extractor to follow the `body` to `body.harmony` cascade (section 3).
9. Fix button and text line heights to fixed pixels (section 5).
10. Bundle Lexend (`Foundations/audit/assets/Lexend-Variable.woff2`) and add an `@font-face` to `vp-base.css`.
11. Dialog footer: 56 to 57px tall in the kit, 60px in the product (`0 18px` padding, fixed height).
12. Page-add button measures 38px; product is 42px.

**P2: missing pieces and cleanup**

13. Add the grid toolbar pill (23px, radius 12, 12/15). It is on 11 pages with 203 elements and has no kit equivalent.
14. Remove `tabular-nums` (`:417`); Lexend has no tabular figures, so it does nothing.
15. Define or remove the 9 undefined variable references (section 3).
16. Correct stale docs (section 12).

**P3: decisions needed (section 13)**

## 3. Colour and token layer

| Check | Result |
|---|---|
| Kit tokens vs product Harmony light | 1,032 in kit, 1,117 in product. **0 value differences.** (My first diff flagged 2 `--vp-status-important-*` entries; that was my regex stopping at the `;` inside the data URI, not drift.) |
| Kit dark block | 322 overrides, matches product dark. `color-scheme: dark` is set |
| Source build | Kit header says `styles20260909205338`; audit used `styles20261213203115` |
| Missing from kit | **85 tokens** in the original kit: 53 `--icon-*` and 4 `--nav-icon-*` glyph codepoints, 12 colours (6 checkbox tokens that only the Legacy skin uses, 4 `--color-dela-*`, `--color-action-menu-item-border-hover`, `--color-context-toolbar-action-icon-badge`) and 16 `--image-*` URLs (skipped by design). **Fixed:** all but the 16 image URLs are now in `vp-tokens.css` |
| Why missing | 15 are in `body.harmony` and the kit predates them. 70 exist only in the base `body` block, which Harmony inherits and `scripts/extract-tokens.py` never reads |

**Kit references to variables that exist nowhere in the product** (they work only because of inline fallbacks):

| Variable | Kit fallback | Product reality |
|---|---|---|
| `--border-radius-icon-bar` (`vp-shell.css:192`) | 12px | Nav item renders 8px. **Wrong value.** |
| `--border-radius-icon` (`vp-shell.css:132`, `:269`, `:315`) | 8px | Matches |
| `--border-radius-input` | 4px | Matches |
| `--border-radius-tab` | 4px | Matches |
| `--border-radius-popup` | 4px | Popup frame is 4px or 8px |
| `--border-radius-thumb` | 2px | Not audited |
| `--border-radius-tile` (5 uses) | 8px | Matches panel (8px) |
| `--border-radius-hub-image` | 20px | Matches |
| `--color-scrollbar` (`vp-base.css:61`) | `#c1c1c1` | Product token is `--scrollbar-handle-bg` (`#c1c1c159`). **Fixed:** kit now uses it |

These names come from the Figma library, not the product (Foundations §7.1). The comment at `vp-components.css:788` and `docs/TUNING.md:73` also cite `--border-radius-dialog: 16px`; it is in neither the product build nor `vp-tokens.css`.

**Unused product tokens the kit already has:** `--scroll-width` (16px; kit scrollbar is 10px), `--header-padding`, `--maximized-padding`, `--line-height-action-menu-item`, `--scrollbar-handle-bg`, and all 12 `--shadow-*` tokens.

**Hard-coded colours:** 37 literals in kit CSS (excluding tokens and comments). Most are `#fff` text on a coloured fill, which is fine. The ones to replace with tokens:

| Literal | Location | Replace with |
|---|---|---|
| `#555555` | `vp-components.css:243`, `:831` | `--color-title-header-text` |
| `#5a6170` fallback | `vp-shell.css:713` | Token already used on the same line, fallback is redundant |
| `#d9261c` | `vp-shell.css:687` | `--color-banner-notification` (`#eb7114`) if the intent is the banner badge; otherwise leave as a kit choice and label it |
| `#D0DFFF` / `#454BD4` | `vp-components.css:761-762` | Measured from the product but no token; no dark variant |
| `rgba(0,0,0,.35)` status dots, `#4d4d4d` on attention/neutral | `:727-730` | Fixed in dark; check contrast |

Token usage share, kit vs product: kit `color` 87% via `var()` (product 76%), `background` 78% (product 75%). The kit is as tokenised as the product for colour.

## 4. Theming

| Aspect | Product | Kit | Action |
|---|---|---|---|
| Switch element | `<body data-theme>` | `<html data-theme="dark">` (`vp-kit.js`) | Intentional (documented in `vp-themes.md` §6). Keep, note it in CLAUDE.md |
| Values | `dark`, `system`, `classic` (= light) | `dark` or empty | Add `system` (follows `prefers-color-scheme`) if mockups need it |
| Skins | Harmony and Legacy | Harmony only | By design. State it in the README |
| Dark tested against product | Not measured by the audit either | "Not yet side-by-side checked" (NOTES.md) | Still open for both |
| Shadows in dark | 5 of 12 shadow tokens change | Literal shadows never change | Fixed by using tokens (section 8) |
| Hard-coded colours | n/a | 2 titles unreadable in dark | P0 item 4 |

## 5. Typography

### 5.1 Role by role (kit rendered vs product audit)

Format: size / line height / weight.

| Role | Product (label, pages) | Kit (rendered) | Gap |
|---|---|---|---|
| Field label (editable) | 13/16/**700** (Widespread, 94%, 56 pages) | `.vp-field__label` 12/16.8/400 | **Size, weight, line height** |
| Field label (read-only) | 13/16/700 | `.vp-dfield__label` 13/18.2/600 | Weight, line height |
| Read-only value | 14/16/400 (62%) or 13/17/400. **Mixed** | `.vp-dfield__value` 14/19.6/400 | Within the Mixed range; line height off |
| Record name | 22/26/500 | 22/28.6/500 | Line height (kit uses 1.3) |
| Application title | 18/20/600 | `.vp-page-header__title` 18/20/600 (token). `.vp-hub-toolbar__module` and `.vp-app-header__title` use the size token but not the line-height token: 18/25.2 | Apply `--line-height-application-header` |
| Dialog title | 18/21/600 | 18/25.2/600 | Line height |
| Grid card title | 16/16/600 | `.vp-grid-section__title` 14/19.6/**700** | **Size and weight** |
| Body | 14/20/400 | 14/19.6/400 (`line-height: 1.4`) | 0.4px; use 20px |
| Grid cell | 14/normal/400 | `.vp-grid` 13/18.2/400 | **Size** (13 vs 14) |
| Grid header | 13/14/600 | 13/18.2/600, uppercase | Line height. Product casing not recorded by the audit |
| Grid total | 14/16/700 | 12/16.8/600 | Size and weight |
| Sub-section title | 12/20/700 (one page only) | none | Missing; `.vp-filter-popup__group` is 13/600 |
| Button | 12/16/400 | 12/**12**/400 (`line-height: 1`) | Line height. Height is forced to 32px so it is invisible |
| Tab | 12/24/400 | 12/24/400, uppercase, 0.03em tracking | Matches size. Uppercase and tracking were measured live (TUNING.md) but the audit does not capture them |
| Menu item (nav) | 12/20/400 | `.vp-nav-flyout__item` 12/normal | Set 20px |
| Dropdown menu item | not audited | `.vp-menu__item` 14/19.6 | Unknown |
| Caption / small | 12/15, 12/13, 11/16 | 12 to 13 / 1.4 | Fixed pixels |

**Sizes:** every font size the kit uses (10, 11, 12, 13, 14, 15, 16, 18, 22) is in the product's rendered set. The kit introduces none. 10px appears on `.vp-btn--mini`, the insights chip, widget meta and sort arrows.

**Weights:** kit uses 400, 500, 600, 700 like the product. The product's "strong" is split 600/700 (field label 700, grid header 600); the kit applies 600 to labels, which is the Figma and benchmark convention, not what the product renders. The audit labels 700 as Widespread, so the kit should use 700 until the product changes.

### 5.2 Line height

- Kit sets body `line-height: 1.4`, so everything inherits percentage-derived heights (13px gives 18.2, 18px gives 25.2, 22px gives 28.6). The product uses fixed pixels: 14/20, 12/16, 18/20, 18/21, 22/26. This is exactly the cause the audit found for the Figma text-style mismatches (§3.8), now repeated in CSS.
- Kit defines `--line-height-application-header` use in one place out of three.
- **Fix:** add explicit pixel line heights per role (a small role class set or CSS variables) rather than one inherited ratio. Roles and values are in section 5.1 and Foundations §3.3.

### 5.3 Families, numerals, fonts

| Item | Product | Kit | Action |
|---|---|---|---|
| Base family | `--font-base`: Lexend... | Same token, same stack | Matches |
| Lexend delivery | Product loads a variable TTF | Google Fonts `<link>` in each template. Offline it falls back to Tahoma, which changes every `normal` line height by up to 1px | Add the bundled WOFF2 to `fonts/` and an `@font-face` |
| Numerals | Proportional digits; no tabular alternative | `td.num { font-variant-numeric: tabular-nums }` (`:417`) | No effect in Lexend. Remove, or note that money columns will not align digit by digit as in the product |
| Monospace, numeric role | None | None | Matches |
| Icon font | `--font-family: "Harmony"` | `vp-hicons.css` defines Harmony and Vantagepoint faces | Matches |
| Root size | 62.5% | 62.5% | Matches |
| Units | 58% rem | rem | Matches |

## 6. Spacing

Counts are over non-zero `padding`, `margin` and `gap` lengths.

| Source | Lengths | Distinct | On 4px | On 5px | Neither |
|---|---|---|---|---|---|
| Product rendered padding | 757 | 34 | 29% | 28% | 44% |
| Product stylesheet padding | 1,938 | 76 | 35% | 38% | 32% |
| **Kit** | 177 | 17 | **51%** | 18% | 32% |

Neither side tokenises spacing (kit 0 of 132 declarations use `var()`; product 3 of 949 for padding). The kit is more regular than the product, which is fine for mockups, but it also means the kit shows a tidier rhythm than the real screens.

Role comparison against the audit's de-facto roles:

| Role | Product | Kit | Status |
|---|---|---|---|
| Grid cell inset | 6 (Widespread) | `td` 6 | Matches |
| Button inset | 8 (`.btn`, 95%) | 0 10 | Differs from `.btn`; matches record action (0 10, 32px, 12/13) |
| Action bar inset and gap | 8 and 8 | 8 16 and 8 | Gap matches; side inset 16 vs 8 |
| Text input side padding | 0 6 (Mixed, 64%) | 0 8 | Differs from the most common value |
| Grid panel side inset | 0 16 | `.vp-panel` 16 all round | Close |
| Space between grid panels | 15 | none defined; `.vp-page-content` pad 16, no gap rule | Add 15 |
| Dialog title bar | 0 12, 40px | 0 12, 40px | Matches |
| Dialog footer | 0 18, **60px** | 12 18, **56 to 57px** | Differs |
| Dialog field step | 15 (application dialog; the audit's most common step) | form grid 14 row gap | Differs by 1 |
| Field column gap | 15 (`margin-left`) | form grid 20 | Differs |
| Label to field | **0** | 4 | Differs (P0) |
| Application header | 12 0, 66px tall | `.vp-page-header` 10 16 0; `.vp-app-header` min 64px, no vertical padding | 2px short |
| Record header | 12 12 9 (+52 left for image) | 12 12 9 | Matches |
| Tab bar inset | 8 12 | none on `.vp-tabs` | Not set |
| Tab content inset | 20 (Mixed, 67%) | none | Mixed in product |
| Sidebar section | not in audit | 10 8 0 (TUNING.md) | OK |
| Record sidebar width | 200 | 200 | Matches |

**Forms:** the audit found no stack rule in the product (field step ranges 0 to 75px across pages). The kit's single 14/20 grid is therefore a kit choice. Do not present it as a product value; use 15 for dialogs where the evidence is strongest.

## 7. Sizing and density

| Control | Product (measured) | Kit (rendered) | Status |
|---|---|---|---|
| Standard button | 32, r8 (Widespread) | 32, r8 | Matches |
| Record action | 32 | 32 | Matches |
| Button `--sm` | none (23, 25, 28 exist for other families) | **26**, 13px | Not a product size |
| Button `--mini` | 24 appears twice | 24, 10px | Matches the Select All case |
| Button `--add` (page add) | **42** (14/18/500, 10 14) | **38** (14/14/400, 10 14) | Differs by 4px; add 18px line height and weight 500 |
| Icon button | 32 | 32 | Matches |
| Grid toolbar pill | 23, r12, 12/15 (203 elements, 11 pages) | **missing** | Add component |
| Tab | 24 | 24 | Matches |
| Text input | 28 (Mixed: 28 or 29) | 28 | Matches |
| Dropdown input | 26 inside a 28px container | 28 select | Minor |
| Filter row input | not audited | 29 (TUNING.md) | Fine |
| Checkbox | 16, r2, custom drawn | 16, native with `accent-color` | Size matches; look does not (6 missing checkbox tokens) |
| Radio | **13** (limited evidence) | 16 | Differs |
| Toggle | not in audit | 34×18, r9 | Unaudited |
| Grid body row | 31 or 33 (emergent) | 33 plain; 35 when a cell holds the row menu | Within range; 35 is not |
| Grid header row | 36 (50 when titles wrap) | 36 | Matches |
| Filter row | 35 | 34 | 1px |
| Totals row | 34 | 36 | 2px |
| Nav rail item | 32 | 42×32 | Matches (width not audited) |
| Nav rail | 52 | 52 (token) | Matches |
| Global banner | 44 | 44 (token) | Matches |
| Dialog title bar | 40 | 40 | Matches |
| Dialog footer | 60 | 56 to 57 | Differs |
| Drawer title bar | 40, pad 0 16, r8 | no drawer component | Missing |

**Icons:** product renders the Harmony font at 24 (1,425 elements), 23, 14, 20, 16, 22. Kit `.vp-icon` (stroke SVG sprite, stroke width 1.75) defaults to 20, with 16 and 24; Harmony glyph classes default to 24 and `--sm` 16. There is no 14px inline size, and the SVG sprite icons are a kit look, not the product's. For fidelity, prefer `vp-hicon` everywhere the glyph exists.

**Density:** neither side has one. Matches.

## 8. Shape and elevation

### 8.1 Radius

| Element | Product | Kit | Status |
|---|---|---|---|
| Inputs | 4 | 4 | Matches |
| Buttons, action bar | 8 (token) | 8 (token) | Matches |
| Tab (selected) | 4 | 4 | Matches |
| Dialog | 4 | 4 | Matches (kit comment at `:788` says 16; fix the comment) |
| Grid panel | 8 | 8 | Matches |
| Grid toolbar pill | 12 | missing | Add |
| Nav menu / rail item | **8** | **12** | **Wrong** |
| Checkbox | 2 | native | Differs in look |
| Hub image | 20 | 20 | Matches |
| Workspace card (top corners) | **22** | record card **8**, dash card **32** | **Wrong** |
| Hub toolbar group | not audited | 6 (5 on segments) | Not in the product's rendered set |
| Banner search | not audited | 15 | **Not in the stylesheet at all** |
| Status pill, chip | not audited | 10, 16 | 10 and 16 exist in the stylesheet; not verified for these components |
| Toggle | 34, 9999 or 50% | 9 | 9 exists in the stylesheet (10 declarations) |

The stylesheet's distinct radii are 2, 3, 4, 5, 6, 6.5, 8, 9, 10, 12, 16, 18, 20, 22, 30, 34, 9999. Kit uses two values outside that list: **15** (`vp-shell.css:82`) and **32** (`:697`).

### 8.2 Border width

Product: 1px universal, 2px for selection and emphasis, 6px for the workspace top line (20 declarations). Kit `.vp-record-card` uses a **2px** top line; `.vp-dash-card` uses 6px. Make the record card 6px (see section 8.1).

### 8.3 Elevation

The kit declares 7 `box-shadow` values, **none through a token**. The product has 12 tokens, 50% of its shadows tokenised, and 5 tokens that change in dark.

| Kit shadow | Where | In product? | Use instead |
|---|---|---|---|
| `0 4px 8px .25` (`:513`, `:814`) | Filter popup, dialog | Yes, identical to `--shadow-dialog` | `var(--shadow-dialog)` (also gets the dark value) |
| `4px 0 12px .1` (`vp-shell.css:230`) | Pinned nav flyout | No | Nearest product tokens: `--shadow-nav`, `--shadow-nav-toolbar`. Verify against live |
| `0 0 4px .08` (`:453`) | Record card | No | Product has no card shadow in the audit; consider none |
| `0 2px 8px .18` (`:676`) | Floating nav and utility rail | No | `--shadow-nav-toolbar` (`0 12px 40px .24`) or `--shadow-side-toolbar` |
| `0 6px 24px .14` (`:626`) | Info bubble | No | `--shadow-popup` / `--shadow-tooltip` (drop-shadow filter; apply as `filter`) |
| `0 6px 20px .12` (`:883`) | Dropdown menu | No | `--shadow-popup` |

Not present in the kit: `--shadow-tile` (dashboard tiles; `.vp-widget` has none), `--shadow-image` (hub image), `--shadow-tab`, `--shadow-thumb`.

## 9. Layering (z-index)

| | Product | Kit |
|---|---|---|
| Distinct values | 40, up to 999,999,999; 0 via `var()` | 8: 1, 10, 15, 20, 30, 35, 40, 50 |
| Ordering | grown ad hoc; dialogs at 1000+ | tidy: nav 10, flyout 15, banner 20, menu and popup 30, bubble 35, overlay 40, dialog 50 |

The kit's small stack is fine for mockups and need not copy the product's values. The one thing to fix is order: **dropdown menus (30) render under dialogs (50)**, so any select, action menu or filter popup opened inside a dialog is hidden. Foundations §12.2 puts dropdowns above dialogs (1100 vs 1000) for this reason. Suggested kit scale: nav 10, flyout 15, banner 20, overlay 40, dialog 50, menu and popup 60, bubble 65, tooltip 70.

## 10. Motion, focus and accessibility

| Item | Product | Kit | Action |
|---|---|---|---|
| Transitions | 52 declarations, 35 distinct, 50 to 500ms | 2, both 150ms (toggle) | Fine. Hover and selection have no transition in the kit |
| `prefers-reduced-motion` | 0 rules | 0 rules | Optional; both equal |
| Focus ring | `--shadow-focus` (1px white gap plus 3px `#4C92D9` at 20%), used on checkboxes only | Inputs: `outline: 0` and a border colour change; 3 `:focus` rules; 0 `:focus-visible`. Buttons keep the browser default. Does not use `--shadow-focus` | Use `--shadow-focus` on inputs, tabs and buttons via `:focus-visible`. Note the 20% alpha ring is inferred to fail 3:1 (Foundations §11), so pair it with a border change |
| `outline: none` | 37 | 4 | Reduce |
| Targets under 24px | checkbox 16, radio 13, pills 23 | checkbox and radio 16, toggle 18 tall, `.vp-btn--mini` 24, widget tools 22 to 24 | Same class of issue as the product |
| Text under 12px | 10px on 4 elements, 11px on 38 | 10px: mini button, chip, widget meta, sort arrow. 11px: kv label, field note, avatar | Matches product practice; keep to captions |
| Truncation | 60 ellipsis | `.vp-truncate`, filter popup items | Fine |
| High contrast | 0 rules | 0 rules | Equal |

## 11. Layout

| Item | Product | Kit | Status |
|---|---|---|---|
| Banner, rail, pinned nav, gutter | 44, 52, 250, 16 | 44, 52, 250, 16 | Matches |
| Dela drawer | 540, title 40 | none | Missing |
| Breakpoints | 1280px pins the context toolbar; 19 width rules in all | 0 media queries | Acceptable for static mockups; note it |
| Column system | percentage `flex-N`, Bootstrap 3, Gridstack (no grid) | `auto-fill, minmax(220px, 1fr)` form grid; no flex-N classes | Kit invents a responsive grid. Fine as a convenience; do not claim it is the product's |
| Shell tokens | `--header-padding` 76, `--maximized-padding` 65 | defined, unused | Unused |
| Scrollbar | `--scroll-width` token exists but no global rule uses it | 10px | Colour token fixed; width unchanged |
| Inline styles in pages | n/a | 68 `style=""` attributes (38 in `components.html`) with literal spacing, e.g. `margin-top:12px`, `border-radius:8px` | Move repeated ones into classes so they can be corrected in one place |

## 12. Documentation and agent-guide inconsistencies

| Where | Says | Reality | Fix |
|---|---|---|---|
| `CLAUDE.md` / `AGENTS.md` line 90 and TUNING.md | Field labels 13px/600 | Product field label is 13/16/**700**. Grid header 13/600 is right | Split the line: labels 700, headers 600 |
| `CLAUDE.md` line 95 | Nav items 8px radius | CSS renders 12px | Fix the CSS (P0 item 3) |
| `CLAUDE.md` line 97 | Record card has "rounded top corners, inset ~8px" | Product card is 6px line and 22px radius | Update after CSS fix |
| `vp-components.css:788`, `components.html:443`, `TUNING.md:73` | `--border-radius-dialog` token exists | Not in product build or kit tokens | Reword: "no dialog radius token exists" |
| `vp-tokens.css` header | Source `styles20260909205338` | Audit used `styles20261213203115` | Regenerate |
| `Foundations/analysis/vp-themes.md` §7 | Refers to the kit's TUNING.md radius token | Same stale claim | Resolved when TUNING is fixed |
| `vp-components.css:5` | "All colors/radii/sizes come from vp-tokens.css" | 9 undefined variables, 6 non-product shadows, literal radii | Soften or fix |
| `TUNING.md` "Not yet verified" | Lists only filter operator, list extras, nav icons, dark | Missing everything in this report | Add a pointer to this report |

## 13. Decisions needed

1. **Literals or proposed tokens?** The product has no spacing, type or size tokens. You said the kit should match, so the safest route is to match the product's literal values and label them, as the Foundations reference does. The alternative is to add the Foundations §12.2 proposal (`--space-*`, `--type-*`, `--size-*`, ...) to the kit. That would make the kit tidier than the product and would show values VP does not have. Recommended: matching values now, with any proposed tokens in a separate, clearly labelled file.
2. **Label weight:** 700 (what the product renders) or 600 (what Figma and the proposal use)? Recommended: 700 in the kit until the product changes, and update the Figma `Label/Field` style to match.
3. **Keep kit-only conveniences?** `--sm` 26px button, responsive form grid, SVG stroke icons, 4px label gap are the kit's own. Either remove them or document them as "kit, not product".
4. **Component additions:** grid toolbar pill, drawer, popup and tooltip frame, radio group, sub-section title. Worth building, or out of scope for mockups?

## 14. Method and limits

- **Kit measurements** are from `components.html` and the four hub, list and settings templates in headless Chrome, scripts enabled, network blocked, bundled Lexend injected. Dialogs were un-hidden to measure them. Measurements are of kit markup, not the product.
- **Product values** are copied from the Foundations audit (`data.json` and `vp-foundations.md`). I did not re-run the audit; the saved product pages are not in this repo.
- **Not compared:** colours other than tokens and literals, hover and disabled states, icon glyph codepoints, templates' content, the Dela knowledge base, and the Figma library. Product casing (uppercase tabs and grid headers) is from the kit's TUNING.md live measurements, not the audit.
- **Dark theme and Legacy skin:** unmeasured on both sides.
- **Measurement scripts** live in `/tmp/vpkit-measure/` and are not part of the repo. They are about 40 lines of CDP code; say so if you want them added under `Foundations/audit/`.
