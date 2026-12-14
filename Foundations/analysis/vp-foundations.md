# Vantagepoint foundations: type, spacing, sizing, layout, shape, elevation, layering, motion

> **What this is and how to use it.** A reference for what Vantagepoint actually does today (type, spacing, sizing, shape, elevation, layering, motion, focus). Use it when you make a design decision, to stay aligned with Vantagepoint's precedents. **It is not an official Deltek specification**: it was produced by auditing the product's stylesheet and saved screens. Every value is labelled by where it came from: a **token** is the standard, a **widespread** value is the precedent, **mixed** means Vantagepoint has no precedent, and **inferred** and **proposed** are ours and must not be cited as Vantagepoint's. Precedent is not the same as good: some things the product does fail accessibility checks. If the product disagrees with this page, trust the product. The labelled, visual version is [vp-foundations/index.html](../reference/index.html) (see "How to use this reference"); this document is the narrative companion.

Status: analysis of 14 Dec 2026, Harmony skin, light theme. Visual reference with every value labelled by provenance: [vp-foundations/index.html](../reference/index.html), generated from [vp-foundations/data.json](../reference/data.json). Companion to [vp-themes.md](vp-themes.md) (colour and theming) and [design-system-foundations-benchmark.md](design-system-foundations-benchmark.md) (what mature design systems define, with sources).

This document records how Vantagepoint handles each foundation today. Where there is no official token, it records the de-facto pattern, says where the pattern breaks, and says what a design system would normally define instead. Recommendations are in §12. They are proposals, labelled as such.

## 0. Sources, method and confidence

**Sources**

- **The product stylesheet**, `styles20261213203115.min.css`, in `vp-examples/` (saved pages are inputs and are not committed). It is byte-identical to the earlier `styles20261208194526.min.css`, the file behind `vp-themes.md`. It has 11,424 rules and serves both skins: 934 selectors mention `.harmony`, and the rest are shared or Legacy.
- **57 saved product pages** in `vp-examples/`:
  - Contract Management (×2)
  - Interactive Billing (×2)
  - Dashboard
  - 52 Component Library pages, one per component
  - All were saved with `<body class="… harmony" data-theme="classic">`, so they show the Harmony skin in the light theme.
- **The Figma library** `vp-kit — Component Library`: its Typography, Spacing, Radius and Size collections and its 54 text styles, read on 14 Dec.

The other stylesheets in the saved folders are third party: CKEditor (`editor.css`, `dialog.css`, `tableselection.css`, `contents.css`), the Gainsight PX widget (`style.css`) and a browser extension's settings panel (`settings.css`). They are not Vantagepoint and are excluded.

**Method**

1. **Static pass.** Every declaration in the stylesheet was parsed. For each property I counted the values, the units, how many use `var()`, and how many lengths fall on a 4px or 5px grid. rem was converted at 1rem = 10px.
2. **Rendered pass.** Each page was opened in headless Chrome with page scripts disabled and all network requests blocked, at a 1600×1000 viewport.
   - **Font.** The saved pages don't include the product's Lexend file, so the browser fell back to Tahoma. The renderer injects `Foundations/audit/assets/Lexend-Variable.woff2` before measuring. Heights that depend on `line-height: normal` (grid rows, for example) therefore use real Lexend metrics.
   - **What was recorded.** For 36,000+ visible elements: computed font, padding, margin, gap, radius, border, shadow, z-index and size.
3. **Targeted probes** covered buttons, tabs, form fields, dialogs and layout containers. They measured the gap from label to field, the step between fields, and the parts of a dialog.

**Counting rule.** Rendered spacing is counted once per *(tag, first class, value)*. Otherwise the 7,000 cells of one grid page would dominate. Counts are noted as "stylesheet" or "rendered".

**Confidence.** Numbers are measured unless marked *inferred*. The analysis covers what these 57 pages render. A screen that isn't among them may use other values.

## 1. Summary

| Foundation | What mature systems define (benchmark) | What Vantagepoint has | Token today? |
|---|---|---|---|
| Colour | Semantic tokens with theme modes | 1,118 theme tokens with light, dark and system modes ([vp-themes.md](vp-themes.md)) | **Yes** (76% of `color` declarations use `var()`) |
| Font family | Base, heading and mono roles | `--font-base`, `--font-page-header`, `--font-application-header`, plus icon fonts `--font-family` and `--menu-font-family` | **Yes** (88% of `font-family` declarations) |
| Type scale | About 6–10 named roles; 14/20 body, 12/16 label | 28 sizes in the stylesheet. 11 render on these pages, in 53 size/line-height/weight combinations | **No.** Only the app header has tokens (`--font-size-application-header`, `--line-height-application-header`) |
| Line height | Fixed, on a 4px (in practice 2px) grid | 16 values rendered, including `normal` on every grid cell | **No** |
| Spacing | 4px base: 2, 4, 8, 12, 16, 24, 32… | Two grids mixed: a legacy 5px grid (5/10/15/20) and a newer 4px grid (4/8/12/16). 44% of rendered padding fits neither | **No** (3 of 949 `padding` declarations use `var()`; 0 `margin`, 0 `gap`) |
| Control height | A 24/32/40/48 ladder, 32 default in dense UI | Buttons at 23, 25, 28, 32 and 42. Inputs at 24, 26, 28, 29, 32 and 33. Grid rows 31–36 | **No** |
| Density | A density mode or per-component sizes | None found | **No** |
| Layout grid | 12 columns, breakpoints near 1024 and 1440 | App-shell variables (`--banner-height`, `--nav-menu-width`). Percentage flex classes, Bootstrap 3 columns. 19 ad-hoc media rules | **Partly** (shell only) |
| Radius | 4 for controls, 8–12 for overlays, a "full" token | 4 and 8 dominate, plus 2, 12, 20, 22, 34 and 50% | **One token**, `--border-radius-button` (8 Harmony, 20 Legacy) |
| Border width | 1 / 2 / 4 | 1 dominates; 2, 3 and 6 as accents | **No** |
| Elevation | 4–6 levels, mapped to layers | 12 shadow tokens, named by component, not level. 50% of `box-shadow` declarations are tokenised | **Partly** |
| Z-index | Named layers spaced by hundreds | 40 distinct values, up to 999,999,999 | **No** |
| Motion | 50–500ms in steps; a standard/enter/exit easing triad | 35 different transitions; no reduced-motion support | **No** |
| Focus | 2px ring at 3:1 in each theme | `--shadow-focus` (Harmony only, 4 uses); 37 `outline: none/0` | **Partly** |
| Numerals | Tabular figures for data (GOV.UK, Fluent) | Lexend digits are proportional and the font has no tabular alternative | n/a |

**In one sentence:** Vantagepoint tokenised colour and font family thoroughly, shadows halfway, and nothing else. Spacing, type scale, sizing, radius, layering and motion are literal values written per component, on two competing grids.

## 2. What is tokenised, and how

Share of declarations that use `var()` in the stylesheet:

| Property | Uses `var()` | Total | Share |
|---|---|---|---|
| `font-family` | 329 | 373 | 88% |
| `color` | 857 | 1,135 | 76% |
| `background-color` | 547 | 731 | 75% |
| `border-color` | 98 | 160 | 61% |
| `box-shadow` | 80 | 159 | 50% |
| `border-radius` | 24 | 371 | 6% |
| `height` | 9 | 1,219 | 1% |
| `font-size` | 5 | 1,138 | 0.4% |
| `padding` | 3 | 949 | 0.3% |
| `line-height` | 3 | 430 | 0.7% |
| `margin`, `gap`, `z-index` | 0 | 365, 176, 280 | 0% |

**Non-colour custom properties that exist:**

- **Theme blocks** (`body.harmony` and the others; see `vp-themes.md`):
  - `--font-base`, `--font-family`, `--menu-font-family`, `--font-page-header` and `--font-application-header`.
  - `--font-size-application-header` (1.8rem Harmony, 2.8rem Legacy) and `--line-height-application-header` (2.0rem and 3.2rem).
  - `--line-height-action-menu-item`.
  - `--border-radius-button` (8px Harmony, 20px Legacy).
  - The 12 `--shadow-*` tokens.
  - **Shell sizes:** `--banner-height` (44px Harmony, 48px Legacy), `--nav-menu-width` (52px Harmony, 256px Legacy), `--header-padding` (76px) and `--maximized-padding` (65px). These sit in the same theme blocks but are not listed in `vp-theme-tokens.md`, whose generator keeps colour-like tokens only. They are the only layout tokens in the product.
- **Component-scoped properties** on the newer `vp-*` elements:
  - `.vp-popup`, `.vp-submenu` and `.vp-tooltip` define `--vp-*-frame-radius` (4px or 8px), `--vp-*-content-radius` (3px or 4px), `--vp-*-frame-width`, `--vp-*-height` (40px), offsets and arrow widths.
  - `.vp-status` defines `--vp-status-size` at 1.2, 1.4 and 2rem for small, regular and large.
  - **This is a component-token tier, and the only one in the product.** It has no global tier under it: the values are literals.
- **Layout calculations:**
  - `--main-content-width` and `--header-padding` are computed from `--nav-menu-width` and literal widths, for example `calc(100vw - 250px - var(--nav-menu-width) - (2 * 16px))`.
  - `--menu-indent: 1.6rem` and `--navigation-header: 6.4rem` are set on the navigation menu.

**Defects found while checking:**

- `.vp-submenu_frame` sets `--scrollbar-track-bg: $color-submenu-bg` and `--scrollbar-handle-bg-hover: $color-submenu-border`. These are uncompiled Sass variables, never valid colours.
- `filter: var(--shadow-submenu)` references a token defined nowhere in the stylesheet. It may be set at runtime; that was not checked. The literal `box-shadow` beside it renders either way.

## 3. Typography

### 3.1 Families

| Role | Harmony | Legacy | Notes |
|---|---|---|---|
| Base text | `--font-base`: Lexend, tahoma, calibri, trebuchet ms, sans-serif | Source Sans Pro, … | 98% of rendered text elements are Lexend |
| Page header | `--font-page-header`: Lexend | Roboto | |
| Application header | `--font-application-header`: Lexend | Roboto Slab, Roboto | |
| Icons | `--font-family` / `--menu-font-family`: "Harmony" | "DeltekStorm" / "Vantagepoint" | Some legacy `DeltekStorm` glyphs still render on Harmony pages (`.icons icon-*` on the Icons page) |
| Monospace / code | — | — | **No mono role.** 2 literal `monospace` declarations |
| Numeric | — | — | **No numeric role** (see §3.6) |

**Gaps in font coverage:**

- **The date picker** (`xdsoft` datetimepicker, Date Range pages) renders in Helvetica Neue: 143 elements. It does not inherit the base font.
- **Lexend file:** the product loads Lexend from `../../fonts/Lexend-VariableFont_wght.ttf`, a single variable TTF with no WOFF2.
- **`vp-kit` does not bundle Lexend** (see `vp-themes.md` §7).

### 3.2 Sizes

**Stylesheet:** 1,138 `font-size` declarations in 81 distinct strings, which resolve to 28 pixel sizes.

- **Units:** rem 665, px 366, em 50, % 16, pt 9.
- **Most frequent sizes:** 12 (199), 13 (183), 14 (174), 16 (95), 11 (69), 10 (61), 18 (48), 15 (43), 9 (31), 20 (26), 22 (21).

**Rendered:** 11 sizes in real use. The table counts text-bearing elements and the distinct classes that use each size.

| Size | Elements | Classes | Where |
|---|---|---|---|
| 10px | 4 | 3 | small button label (`btn small`), refresh date |
| 11px | 38 | 3 | secondary name in pickers, phone label |
| 12px | 2,605 | 28 | buttons, tabs, menus, grid action pills, sub-section titles, nav item names |
| 13px | 1,084 | 22 | field labels (`core-label`), grid header text, read-only field values |
| 14px | 3,010 | 76 | body, grid cells, inputs, tree items, checkbox and radio labels |
| 15px | 23 | 3 | secondary title field, some labels |
| 16px | 85 | 2 | grid card caption, timeline title |
| 17px | 7 | 1 | one unclassed div |
| 18px | 75 | 4 | application title, dialog title, operator glyph input |
| 21px | 2 | 1 | `h2` |
| 22px | 4 | 1 | record name ("ABC Plaza Study") |

The working scale is **12 / 13 / 14** for nearly everything, with 18 and 22 for titles. 15, 16, 17 and 21 appear in one or two places each.

### 3.3 De-facto type roles

No role names exist in code. These are the combinations that recur across pages. Each is written as size / line height / weight.

| Inferred role | Size / line / weight | Evidence (class, pages) |
|---|---|---|
| Record name | 22 / 26 / 500 | `.text-field` in the record header (product pages) |
| Application title | 18 / 20 / 600 | `.application-title`, all 56 pages that have one |
| Dialog title | 18 / 21 / 600 | `.ui-dialog-title`, 6 pages |
| Grid card caption | 16 / 16 / 600 | `.caption`, 7 pages |
| Body | 14 / 20 / 400 | `p`, company name, list items, 57 pages |
| Body, compact | 14 / 16 / 400 | tree items, checkbox and radio labels, number fields, 32 pages |
| Grid cell | 14 / `normal` / 400 | every `td` (about 17.5px with Lexend) |
| Grid total | 14 / 16 / 700 | totals row |
| Grid header | 13 / 14 / 600 | `.header-text`, 9 pages |
| Field label | 13 / 16 / **700** | `.core-label`, 56 pages |
| Field value (read-only) | 13 / 17 / 400 | `span.text-field`, `span.dropdown-field` |
| Sub-section title | 12 / 20 / 700 | `.subsection-title` |
| Button / action | 12 / 16 / 400 (`.btn`), 12 / 13 / 400 (record actions), 12 / 15 / 400 (grid pills) | three line heights for the same label role |
| Tab | 12 / 24 / 400 | tab anchors |
| Menu item | 12 / 20 / 400 | `.menu-item-name` |
| Caption / small | 12 / 15 / 400, 12 / 13 / 400, 11 / 16 / 400 | `.name`, `.caption`, `.secondary-name` |

**Patterns that break:**

- **Weight 600 and 700 stand for the same "strong" role.** Field labels are 700, grid headers 600, the app title 600 and sub-section titles 700.
- **The three button families** set the same 12px label on three different line heights.
- **Labels are 13px but values are 13 or 14px**, depending on whether the field is read-only or editable.

### 3.4 Line height

Rendered line heights, by number of text elements:

- `normal` 2,239
- 20px 2,099
- 16px 844
- 15px 763
- 14px 560
- 18.2px 114
- 22px 58
- 25px 51
- 18px 48
- 17px 44
- 13px 35
- 24px 25
- and 4 more

There is **no rule**. The values are fixed pixels, not unitless. They don't sit on a 4px grid: 13, 15, 17, 18.2, 21 and 25 all occur.

**`line-height: normal` on grid cells** makes row height depend on the font's own metrics. That is why rows are 31px in one grid and 33px in another (§5.2).

**The benchmark:** fixed line heights on a 4px grid, with 14/20 for body and 12/16 for labels. Vantagepoint matches this for body (14/20) and buttons (12/16) only.

### 3.5 Weights

| Weight | Stylesheet declarations | Rendered elements |
|---|---|---|
| 400 | 221 (plus 15 `normal`) | 5,244 |
| 500 | 22 | 20 |
| 600 | 135 | 706 |
| 700 | 140 (plus 26 `bold`) | 971 |
| 300, 800, 900 | 4, 2, 1 | — |

Lexend is variable, so every weight is available. In practice there are three weights in use, and 600 and 700 do the same job (§3.3).

### 3.6 Numerals

- **Lexend digits are proportional.** Rendered at 14px, ten 1s are 70.0px wide, ten 0s 85.0px and ten 8s 81.1px.
- **`font-variant-numeric: tabular-nums` changes nothing**, so the font has no `tnum` feature.
- **The stylesheet never sets** `font-variant-numeric` or `font-feature-settings`.
- **Consequence:** in money columns such as Interactive Billing or Contract Totals, digits don't line up. A column of 1,111.000 and 8,888.000 is right-aligned by total width, not digit by digit.
- **Benchmark:** GOV.UK (`$tabular`) and Fluent (a numeric font family) treat tabular figures as a foundation option.
- **Caveat:** I tested the Lexend WOFF2 bundled with the audit package, not the product's TTF. They are likely the same Google Fonts release, but that is unverified.

### 3.7 Units and resizing

- **Units:** rem is the majority (58% of `font-size` declarations), on the 62.5% root, so 1rem = 10px. There are still 366 px font sizes. px text doesn't scale with the browser's default font size, though it does zoom (WCAG 1.4.4 is about the zoom route; see the benchmark §9).
- **Media queries:** rem and em in media queries always use 16px, never the 10px root. None of the product's media queries use rem, so nothing is broken today. It matters for any future breakpoint tokens.

### 3.8 Figma text styles vs the product

The library's text styles were derived from `vp-kit`. Several differ from what renders:

| Figma style | Figma value | Product renders |
|---|---|---|
| `Label/Field` | SemiBold 13 / 140% (18.2px) | **Bold** 13 / **16px** (`.core-label`) |
| `Body/Base` | Regular 14 / 140% (19.6px) | 14 / **20px** |
| `Button/Default` | Regular 12 / 100% (12px) | 12 / **16px** (`.btn`), 13px (record actions) |
| `Heading/Dialog title` | SemiBold 18 / 140% (25.2px) | SemiBold 18 / **21px** |
| `Heading/Record name` | Medium 22 / 130% (28.6px) | Medium 22 / **26px** |
| `Heading/Page title` | SemiBold 18 / 20px | matches (`.application-title`) |
| `Grid/Header` | SemiBold 13 / 14px | matches |
| `Grid/Cell` | Regular 14 / 17px | `normal` (about 17.5px with Lexend). Close |
| `Tab/Default` | Regular 12 / 24px | matches |

**Two causes:**

- **Line heights:** Figma's percentage line heights (140%) are a convention. The product uses fixed pixels.
- **Field label:** the product's label is Bold, not SemiBold.

The Figma Typography collection lists sizes 10–16, 18, 22 and 24. That matches the rendered set, apart from 17 and 21, which are one-offs.

## 4. Spacing

### 4.1 No tokens

There are no spacing tokens: 3 of 949 `padding` declarations use `var()`, and no `margin` or `gap` declaration does. Every space is a literal written per component.

### 4.2 Two grids at once

In the counts below, a value counts as "on 4" if it is a multiple of 4 and "on 5" if it is a multiple of 5. Multiples of 20 count as both.

| Source | Non-zero lengths | Distinct values | On 4 | On 5 | Neither |
|---|---|---|---|---|---|
| Stylesheet `padding*` | 1,938 | 76 | 35% | 38% | 32% |
| Stylesheet `margin*` | 1,583 | 71 | 32% | 43% | 33% |
| Stylesheet `gap` | 193 | 18 | 54% | 43% | 13% |
| Stylesheet `padding` in `.harmony` rules only | 52 | 16 | 40% | 17% | 42% |
| Rendered padding | 757 | 34 | 29% | 28% | 44% |
| Rendered margin | 175 | 30 | 28% | 41% | 36% |

**How to read it:**

- **The 5px grid is the older one.** It is 5, 10, 15, 20, 25.
- **The Harmony overrides lean towards a 4px grid** (4, 8, 12, 16, 24) but only replaced some rules. The newer `gap` declarations are the most 4-based.
- **"Neither" is mostly 6px plus small nudges** (1, 2, 3, 7, 9). 6px is the single most common rendered padding: it is the grid-cell inset.

Most frequent rendered padding values, deduplicated:

| Value | Count |
|---|---|
| 6 | 165 |
| 8 | 95 |
| 5 | 68 |
| 10 | 66 |
| 4 | 49 |
| 15 | 48 |
| 3 | 43 |
| 2 | 37 |
| 1 | 28 |
| 12 | 27 |
| 16 | 24 |
| 18 | 18 |
| 20 | 15 |

Rendered `gap` values, by distinct container: 4px (22), 8px (18), 6px (16), 12px (11), 2px (4), 16px (3), then single uses of 5, 10, 14, 15, 20 and 25.

### 4.3 Where each value is used (de-facto roles)

| Space | Used for | Example (measured) |
|---|---|---|
| 2–3px | nudges, icon offsets | many one-offs |
| 4px | small gaps, menu gaps | `gap: 4px` (22 containers) |
| 6px | **grid cell inset**, input side padding, nav icon inset | `td { padding: 6px }` in every grid; `input.text-field` padding 0 6px |
| 8px | **button inset**, action-bar inset and gap, tab side padding | `.btn` padding 8px; `.action-bar-main` padding 8px, gap 8px; tab `a` padding 0 8px |
| 10px | record-action side padding, sidebar padding | `.action-popup` padding 0 10px |
| 12px | header and tab-bar insets, dialog title-bar sides, drawer title-bar gap | `.application-header` 12px 0; `.tab-header` 8px 12px; `.ui-dialog-titlebar` 0 12px |
| 14px | page add button | `.section-add` padding 10px 14px |
| 15px | **space between grid panels**, space between dialog fields, kitchen-sink cells | `.canvas-component` margin-bottom 15px; dialog field step 15px |
| 16px | **grid panel inset**, drawer insets, layout gutter in `calc()` | `.grid-sections` padding 0 16px; `--main-content-width … (2 * 16px)` |
| 18px | dialog footer sides | `.dialog-buttons` padding 0 18px |
| 20px | tab content inset, sidebar top margin | `.tab-content` padding 20px |
| 24px | drawer content top | `.drawer-content` padding 24px 68px 8px 16px |

**Patterns that break:**

- **Grid panels:** a panel's inside is 16px (`.grid-sections`), but the gap to the next panel is 15px (`margin-bottom`).
- **Dialogs:** the title bar uses 12px sides and the footer 18px. They are siblings in the same box.
- **The record header** (`.header-top`) is padded 12px 12px 9px 52px.

### 4.4 Forms

- **Label to field:** 0px. The label sits directly on the input, and the label's 16px line height carries the visual gap. A component with a label is 44px tall (16 + 28).
- **Field to field (vertical):**
  - 15px in the application dialog (13 measurements).
  - 30px on the Text page.
  - 11, 15, 26 or 32px on the Address page.
- **Conclusion:** there is no stack-spacing rule. Each screen sets its own.
- **Benchmark:** Carbon delegates spacing to the parent layout, and SLDS and Fluent split block and inline spacing tokens.

### 4.5 Figma Spacing collection

The library's Spacing collection has 17 values: 2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 16, 17, 18, 20, 24, 25 and 34.

- **It is a catalogue of values seen in the kit, not a scale.** It encodes both grids and the nudges.
- **Two code syntaxes point at variables that don't exist** in the product or in `vp-kit`: `var(--space-17)` and `var(--space-25)`.

## 5. Sizing and density

### 5.1 Control heights (measured)

| Control | Height | Text | Padding | Radius | Class |
|---|---|---|---|---|---|
| Grid toolbar pill ("Email", "Print") | **23** | 12/15 | 3 12 | 12 | `.action-text` in the grid action bar |
| Tab | **24** | 12/24 | 0 8 | 4 (selected fill) | tab `li` / `a` |
| jQuery UI button | **25** | 14/normal | 0 | 4 | `.ui-button` (dialog close) |
| Enable/disable input button | **28** | 14/20 | 0 6 | 4 | `input.enable-button` |
| Dashpart toolbar button | **28** | 13.3 | 1 6 | 0 | `.dashpart-title-toolbar-button-*` |
| **Standard button** (primary/secondary) | **32** | 12/16 | 8 | 8 | `.btn`, `.button-field` |
| Record action ("Other Actions", "Accept") | **32** | 12/13 | 0 10 | 8 | `.action-popup`, `.action-text` |
| Page add ("New Project") | **42** | 14/18/500 | 10 14 | 8 | `.section-add` |
| Multiselect input | **24** | 13/16 | 0 5 | 4 | `input.multiselect` |
| Dropdown input (inside a 28px bordered container) | **26** | 14/16 | 0 25 0 5 | 4 | `input.dropdown-field` |
| Text, number, date, phone or password input | **28** | 14/16 | 0 6 | 4 | `input.text-field` etc. |
| Find-project search (app header) | **32** (in a 34px container) | 14/16 | 0 5 | 4 | `.app-nav` dropdown |
| Grid operator input | **33** | 18 | 0 2 | 0 | `.dropdown-field.operator` |
| Checkbox | **16** | — | — | 2 | `.checkbox`, `.checkbox-icon` |
| Radio | **13** | — | — | 50% | `input.radio-group-field` |
| Nav rail item | **32** | icon 24 | 6 | 8 | `.menu-item-icon` |
| Dialog title bar | **40** | 18/21/600 | 0 12 | 4 4 0 0 | `.ui-dialog-titlebar` |
| Drawer title bar | **40** | — | 0 16 | 8 | `.title-bar` |
| Dialog footer | **60** | — | 0 18 | — | `.dialog-buttons` |
| Global banner | **44** | — | — | — | `--banner-height` |
| Application header | **66** | 18/20/600 title | 12 0 | — | `.application-header` |

**Buttons have five heights (23, 25, 28, 32, 42) and three radii (4, 8, 12).** Inputs have six heights (24, 26, 28, 29, 32, 33).

- **The 32px button is consistent wherever `.btn` is used.** Every Component Library button page measures 32px with 8px padding and an 8px radius.
- **Product screens mix in the other families.** Contract Management alone shows 42 (New Project), 32 (record actions) and a 23px pill ("Add Contract"), with 24px tabs, in one view.

**Benchmark:** a 24 / 32 / 40 / 48 ladder, with 32 as the dense desktop default. Vantagepoint's 32 button and 24 tab already fit it. The 23, 25, 26, 28, 29, 33 and 42 heights don't.

### 5.2 Grid rows

| Row | Height | Notes |
|---|---|---|
| Body row | **31** (Interactive Billing, Dashboard) or **33** (Contract Management, Component Library grids) | `td` padding 6px, `line-height: normal`, 1px top border. The row grows to the tallest content: plain text gives 31, and a cell holding a 20px control gives 33 |
| Primary (group) row | 36 | `.primaryRow` |
| Totals row | 34 | `.totals-row`, 14/16/700, padding 7 10 8 10 |
| Filter row | 35 | `.filterRow` |
| Header row | 36 (50 when titles wrap to two lines) | `th` 14/16/700 with 13/14/600 `.header-text` inside |
| Date-picker day cell | 25 | third-party |

**Row height is not designed; it is emergent.** It comes from padding plus the font's natural line height plus the cell content. The same grid component shows 31 or 33px depending on the cells. There is also no density setting: no class or variable switches row height. Carbon, Fluent, Spectrum and SAP all offer 3–5 row heights; see the benchmark §4.

The Figma Size collection fixes `size/grid-row-height` at 33. That is right for grids with controls in their cells and 2px too tall for plain-text grids.

### 5.3 Density

No density mechanism was found:

- no density class
- no variable that changes control or row sizes
- no media or container query that does

Compact and comfortable are not concepts in the stylesheet. The bundle contains the word "compact" 18 times; what that refers to was not checked.

### 5.4 Icons

The Harmony icon font renders at 16 sizes: 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24 and 25px. The most common are:

| Icon size | Elements | Where |
|---|---|---|
| 24px | 1,425 | nav rail, grid toolbars (29×32 or 32×32 boxes) |
| 23px | 709 | Icons page specimens, in 20×20 boxes |
| 14px | 615 | inline icons, tree expanders |
| 20px | 297 | |
| 16px | 183 | |
| 22px | 135 | |

There is no icon-size token. The Figma Size collection has `size/icon` 16 and `size/floating-icon` 24, which match the two most meaningful sizes.

**Benchmark:** 16 is the default in dense UI, with 20, 24 and 32 as steps.

## 6. Layout and grid

### 6.1 App shell (the one tokenised layout layer)

| Region | Size | Source |
|---|---|---|
| Global banner | 44px (Legacy 48) | `--banner-height`; `.core_workbench` has 45px top padding |
| Navigation rail (closed) | 52px (Legacy 256) | `--nav-menu-width`; the closed menu computes `calc(4.8rem + var(--menu-scroll-width))` |
| Navigation (pinned open) | 250px | literal in `--main-content-width` |
| Context toolbar / Dela drawer | 540px, title bar 40px | literal in `--main-content-width` and `--header-padding` |
| Gutter between shell regions | 16px | literal `(2 * 16px)` in `--main-content-width` |
| Application header | 66px, 12px vertical padding | `.application-header` |
| Workspace card | 22px top radius, 6px top border | `.application-content.core-section` |
| Record sidebar | 200px wide, 20px top margin | `.section-sidebar`; Figma `size/sidebar-width` 200 |

The shell is built from fixed widths subtracted from `100vw`. Only the banner height and rail width are variables. The 250px, 540px and 16px are repeated literals.

### 6.2 Columns

There is no column grid and no gutter token. Layouts inside a page use three mechanisms side by side:

1. **Percentage flex classes:** `flex-20`, `flex-30`, `flex-35`, `flex-40`, `flex-50`, `flex-60`, `flex-80` and `flex-100`. That is 331 rendered uses, mostly 20, 30 and 100. They are in the style of AngularJS Material layout, with widths as percentages of the container.
2. **Bootstrap 3 classes:** `container-fluid`, `row`, `col-sm-N`, `col-xs-N` (Address page, sidebars).
3. **Gridstack** (`grid-stack`, `grid-stack-item`) for dashboard parts.

Gaps between columns are whatever padding each field container carries. The dialog uses `margin-left: 15px` between field columns.

**Benchmark:** a 12-column fluid grid with 16–32px gutters, or, for apps, panes and regions (M3, SAP's flexible column layout). Vantagepoint has regions (rail, workspace, drawer) but no grid within them.

### 6.3 Breakpoints

19 rules sit in width or container queries. Apart from one IE hack (`@media screen\9`), they are:

| Query | Rules | Applies to |
|---|---|---|
| `max-width: 767px` | 4 | file-upload widget (third-party pattern) |
| `max-width: 1024px` | 3 | three settings pages' overview text |
| `max-width: 1279px` / `1280px`, `min-width: 1280px` | 8 | context toolbar pinning; Dela pane |
| `@container subHeader (min-width: 800px)` | 3 | scenario selector |

**The 1280px threshold is the only behavioural breakpoint:** the context toolbar can be pinned only at 1280px and above. There is no breakpoint token or responsive spacing. Nothing changes the type, spacing or density with width. The single container query is the only use of the container-based approach that SAP recommends for forms.

## 7. Shape

### 7.1 Radius

- **Stylesheet:** 17 distinct pixel radii in 371 declarations. 4px is used 191 times, 8px 61, 3px 33, 6px 24, 12px 18 and 16px 17.
- **Token:** only `--border-radius-button` (8px Harmony, 20px Legacy). Of the 24 `var()` radii, 16 are `--border-radius-button` and 8 are `vp-*` component variables.
- **Rendered,** by distinct element class: 8px (68), 4px (67), 12px (11), 2px (9), then 20, 22, 34, 50% and single values.

| Radius | Role in practice |
|---|---|
| 2px | checkbox |
| 3px | inner content of `vp-popup` and `vp-submenu` |
| 4px | inputs, dropdowns, dialogs (`.ui-dialog`), selected tab, `vp-popup` frame, jQuery UI buttons |
| 8px | buttons, record actions, grid panels (`.canvas-component`), action bar, nav rail items, drawer, menu items, tooltip frame |
| 12px | grid toolbar pills |
| 20px | hub image (record photo) |
| 22px | top corners of the workspace card |
| 34px, 9999px, 50% | toggles, radios, round elements |

**The pattern holds:** 4 for fields, 8 for buttons and containers, a pill for chips. That is close to the benchmark (4 for controls, 8–12 for overlays).

**Exceptions:**

- **Dialogs are 4px.** Other overlays (drawer, tooltip) are 8px, and most systems put dialogs at the top of the scale.
- **The workspace card's 22px** fits no scale.

**Figma:** the library's Radius collection (none, 2, 4, 8, 10 pill, 16, 20 image, 9999, plus tile 8, icon-bar 12 and dash-card 32) cites four variables that don't exist in the product or the kit: `--border-radius-input`, `--border-radius-tile`, `--border-radius-icon-bar` and `--border-radius-hub-image`. The first three carry fallbacks, so the Figma values are right; the variable names are aspirational. The pill is 10 in Figma but 12 in the product.

### 7.2 Border width

| Width | Rendered (distinct element classes) | Stylesheet |
|---|---|---|
| 1px | 748 | 542 |
| 2px | 23 | 74 |
| 3px | 9 | 5 |
| 6px | 8 | 20 (the workspace and dash-card top line) |

There are no tokens. 1px is universal, 2px marks selection or emphasis, and 6px is the brand top line. The stylesheet's 10px (20) and 4px (17) borders were not traced to their components.

## 8. Elevation

- **The partly tokenised foundation.** Elevation is the only one besides colour with tokens. Of 159 `box-shadow` declarations, 80 use `var()`.
- **The 12 tokens** (values in `vp-theme-tokens.md`):

| Token | Light value | Dark changes? | Used for |
|---|---|---|---|
| `--shadow-dialog` | 0 4px 8px rgba(0,0,0,.25) | yes (4px 4px 10px .3) | dialogs, drawer |
| `--shadow-popup`, `--shadow-tooltip` | three stacked `drop-shadow()` filters | no | popups, tooltips (as `filter`, not `box-shadow`) |
| `--shadow-nav-toolbar` | 0 12px 40px rgba(16,24,64,.24) | yes | floating toolbars |
| `--shadow-side-toolbar` | six-layer stack | yes | side toolbar |
| `--shadow-tile` | 0 5px 4px rgba(0,0,0,.1) | no | dashboard tiles |
| `--shadow-image` | 1px 1px 3px rgba(0,0,0,.3) | no | record images |
| `--shadow-thumb` | 0 0 3px rgba(0,0,0,.2) | no | slider thumb |
| `--shadow-nav` | inset 0 4px 4px rgba(0,0,0,.1) | no | nav menu |
| `--shadow-tab` | 1px 10px 11px #F7F6F6 | yes (none) | tabs |
| `--shadow-drop-target` | 0 0 7px #428bca | no | drag and drop |
| `--shadow-focus` | 0 0 0 1px #fff, 0 0 0 3px #4C92D933 | yes | focus ring (Harmony only) |

**Patterns that break:**

- **Tokens are named by component, not by level.** There is no ordering such as raised < popover < dialog. The tooltip and popup shadow (three stacked drop-shadows, offset 8px) is at least as heavy as the dialog shadow, so a tooltip reads as high as a dialog.
- **Two mechanisms are in use:** `box-shadow` and `filter: drop-shadow()`.
- **79 literal shadows** remain. Examples: `3px 3px 3px rgba(0,0,0,.07)` (6 times), the coloured inset shadows on status buttons, and `4px 4px 4px rgba(0,0,0,.25)` on `vp-submenu`.
- **Dark mode is uneven.** Five tokens change in dark mode and the rest stay the same, so popups and tiles cast the same light-theme shadow on a dark surface.

**Benchmark:** 4–6 levels mapped to layers. In dark mode, lighter surfaces at higher levels plus stronger shadows.

## 9. Layering (z-index)

| | Stylesheet | Rendered (positioned elements) |
|---|---|---|
| Declarations / element classes | 280 | 59 |
| Distinct values | 40 | 14 |
| Values | 1 (104), 2 (35), −1, 0, 3, 4, 5, 10, 11, 12, 50, 99, 100, 101, 200, 300, 999, 1000–1100, 2000, 3000, 3001, 4000, 9999, 10000–10006, 19999, 20000, 100000, 200000, 200001, **999999999** | −1, 1, 2, 5, 13, 90, 99, 100, 9999, 10000, 10003, 10004, 100000, 100001 |

There are no tokens and no named layers, and none of the declarations use `var()`. The values climb in leaps (9999 → 10000 → 10001 …, 100000 → 200001), which is how a stack grows when each new overlay must beat the last one. The third-party CKEditor dialog sits at 10010.

**Benchmark:** named layers such as sticky, overlay, modal, toast and tooltip, spaced by 100 or 1000.

## 10. Motion

- **Declarations:** 52 `transition` declarations with 35 distinct values; 10 `transition-duration`; 15 `transition-timing-function`; 1 animation (the spinner, `spin .8s linear infinite`).
- **Durations:** 50ms, 100ms, 200ms, 250ms, 300ms, 500ms, 800ms and 1s.
- **Easing:** `linear`, `ease`, `ease-in`, `ease-out`, `ease-in-out`, and `cubic-bezier(0, 0.5, 0.5, 2)`, an overshoot curve used 3 times.
- **Properties animated:** width, left/top/height (panel slides), opacity, fill, background-position, and `all .5s ease` once.
- **`prefers-reduced-motion`: 0 rules.**

There are no motion tokens. The durations sit in the benchmark's 50–500ms band, but with no standard, enter or exit pairing.

## 11. Focus and accessibility constraints

| Check | Finding | Benchmark / WCAG 2.2 |
|---|---|---|
| Focus indicator | `--shadow-focus` exists (a 1px gap ring plus a 3px ring at 20% alpha of #4C92D9), Harmony only, used in 4 rules, all checkboxes (field, grid cell, tree, one dialog header). Other controls' focus styles were not traced | 2px ring at 3:1 against adjacent colours (1.4.11; 2.4.13 AAA) |
| Focus contrast | The `--shadow-focus` outer ring is #4C92D9 at 20% alpha (`33`) on white. That is a very light tint and will not reach 3:1 against white *(inferred from the value; not measured on screen)* | 1.4.11 needs 3:1 for focus indicators that are the only cue |
| Suppressed outlines | 37 `outline: none` or `outline: 0`; 45 `:focus` rules, 3 `:focus-visible` | 2.4.7 Focus Visible (AA) |
| Targets under 24px | checkbox 16×16 (125 rendered), radio 13×13, grid toolbar pills 23 tall, info icon 13×13 (`.icon-Infobutton`), grid-layout remove link 10×20, slider handle 12×16 | 2.5.8 (AA) allows these only if a 24px circle around each touches no other target. Checkboxes usually pass through their label; the info icons and pills need checking |
| Small text | 10px (4 elements) and 11px (38) | Benchmark floor is 12px for productive UI; 10–11 only for captions |
| Truncation | 60 `text-overflow: ellipsis`, 4 `line-clamp`; grid cells clip | 1.4.12 requires a way to reveal clipped text. Whether grids reveal clipped cell text (hover or keyboard) was not checked |
| High contrast | 0 `forced-colors`, 0 `prefers-contrast` rules | — |
| Text sizing | rem majority, but 366 px font sizes | 1.4.4 |

## 12. Token architecture, and what should exist

### 12.1 Today

| Tier | Benchmark (M3 ref → sys → comp; SLDS global → shared → component) | Vantagepoint |
|---|---|---|
| Primitive (raw scale) | palette, spacing scale, type scale, radius scale | **None.** Hex values and lengths are written into the theme blocks and rules directly |
| Semantic (role, mode-aware) | `color.text.primary`, `space.inset.md`, `radius.control` | **Colour only** (1,118 tokens, light, dark and system). Plus font families, 12 shadows, one radius, two shell sizes, the app-header size and line height |
| Component | `button.height`, `tooltip.radius` | **The `vp-*` elements only** (`--vp-popup-*`, `--vp-tooltip-*`, `--vp-submenu-*`, `--vp-status-*`), with literal values. Everything else hard-codes inside the component rule |

The colour layer shows Vantagepoint can run a token system: its modes and cascade work (see `vp-themes.md`). What's missing is the non-colour half: a spacing scale, type roles, size and density, radius roles, elevation levels, layers and motion. The `vp-*` web components show the pattern the newer code already follows.

### 12.2 Proposed foundation tokens (proposal)

These are anchored to values already in heavy use, so adopting them changes as little as possible on screen. Names follow the existing `--kebab-case` convention. The 62.5% root means rem values are written as 1rem = 10px.

**Spacing.** A 4px scale, with 2px and 6px half-steps because 6px is the grid-cell inset:

| Token | Value | Replaces (observed) |
|---|---|---|
| `--space-0-5` | 2px | 1–3px nudges |
| `--space-1` | 4px | 4, 5 |
| `--space-1-5` | 6px | 6 (grid cell, input side) |
| `--space-2` | 8px | 8, 9, 10 (button inset, action bar) |
| `--space-3` | 12px | 12, 14 (header and tab-bar insets) |
| `--space-4` | 16px | 15, 16, 18 (panel inset, panel gap, gutters, dialog footer) |
| `--space-5` | 20px | 20 (tab content) |
| `--space-6` | 24px | 24, 25 (drawer) |
| `--space-8` | 32px | 30, 32 (field step on the Text page) |

The 5-grid values fold into their nearest 4-grid step. 15 → 16 has the biggest effect: grid panel gaps and dialog field steps grow by 1px.

**Type roles.** These name the combinations in §3.3 and resolve the 600/700 split. The proposal is 600 for strong, which matches the Figma library and the benchmark:

| Token set | Size / line height / weight |
|---|---|
| `--type-record-name-*` | 22 / 28 / 500 |
| `--type-title-*` (app, dialog) | 18 / 24 / 600 |
| `--type-card-title-*` | 16 / 20 / 600 |
| `--type-body-*` | 14 / 20 / 400 |
| `--type-body-compact-*` | 14 / 16 / 400 |
| `--type-cell-*` | 14 / 18 / 400 (replaces `normal`, so a 32px row is 6 + 18 + 6 + 1px border + 1px slack, set by `--size-row`, not by content) |
| `--type-label-*` (field label, grid header) | 13 / 16 / 600 |
| `--type-control-*` (buttons, tabs, menus, pills) | 12 / 16 / 400 |
| `--type-caption-*` | 12 / 16 / 400 and 11 / 16 / 400 |
| `--font-numeric` | a tabular face, or a tabular-figure fallback for grids (Lexend has none) |

**Sizes and density.** One control ladder, with density as a mode that rewrites it:

| Token | Default | Compact (proposal) | Replaces |
|---|---|---|---|
| `--size-control-sm` | 24px | 20px | 23 pill, 24 tab, 24 multiselect, 25 jQuery button |
| `--size-control-md` | 32px | 28px | 26, 28, 29 inputs; 28 small buttons; 32 buttons |
| `--size-control-lg` | 40px | 36px | 42 page add button, 40 title bars |
| `--size-row` | 32px | 28px | 31 / 33 emergent body rows |
| `--size-row-header` | 36px | 32px | 36 header, 35 filter, 34 totals |
| `--size-icon-sm` / `--size-icon-md` | 16 / 24px | 16 / 20px | 16 icon sizes |

Inputs at 28px against buttons at 32px is a real decision, not drift. Fields and the buttons beside them don't line up today: a 28px field next to a 32px button. The proposal brings both to 32px. If dense forms must stay 28px, the compact mode keeps them there.

**Radius:** `--radius-sm` 2px (checkbox), `--radius-control` 4px (fields, tabs), `--radius-md` 8px (buttons, panels, menus; the existing `--border-radius-button`), `--radius-lg` 12px (overlays, dialogs), `--radius-full` (pills, toggles, radios). This raises dialogs from 4px to 12px and pills from 12px to full. The 22px workspace card would become `--radius-xl` or move to 16px.

**Elevation:** levels instead of component names: `--elevation-1` (tile, image), `--elevation-2` (menu, popup, tooltip), `--elevation-3` (drawer, toolbar), `--elevation-4` (dialog). Each would be one mechanism (`box-shadow`), with a dark value for every level. Map the 12 existing tokens onto these.

**Layers:** `--z-base` 1, `--z-sticky` 100, `--z-nav` 200, `--z-drawer` 300, `--z-backdrop` 900, `--z-dialog` 1000, `--z-dropdown` 1100 (above the dialog, as Carbon does, so menus inside dialogs work), `--z-toast` 2000, `--z-tooltip` 3000. The existing 10000+ values would collapse into these.

**Motion:** `--duration-fast` 100ms, `--duration-base` 200ms and `--duration-slow` 300ms, with `--ease-standard`, `--ease-enter` and `--ease-exit`. Add a `prefers-reduced-motion` block that sets the durations to 0.

**Focus:** `--focus-ring-width` 2px and `--color-focus` per theme, at 3:1 against both the control and the page. Replace `outline: none` with `:focus-visible` rings.

**Layout:** turn the shell literals into tokens: `--nav-pinned-width` 250px, `--drawer-width` 540px, `--shell-gutter` 16px and `--breakpoint-pin` 1280px (px, because rem in media queries ignores the root). Inside pages, define one column system, or forms that respond to their own width (container queries, as SAP does). Keeping `flex-N`, Bootstrap and Gridstack side by side is not that.

### 12.3 Figma library follow-ups

- **Text styles** (§3.8): switch the percentage line heights to the product's fixed pixels, and decide whether `Label/Field` is 600 or 700.
- **Spacing collection** (§4.5): replace the 17-value catalogue with the scale above, once it is agreed. Drop the `--space-17` and `--space-25` syntaxes.
- **Radius collection** (§7.1): the pill is 10 in Figma but 12 in the product. Four code syntaxes name variables that don't exist.
- **Size collection:** `size/grid-row-height` 33 is right only for grids with controls in their cells (§5.2).

## 13. Not checked

- **Dark theme and the Legacy skin.** All 57 pages are Harmony light. Sizes don't change by theme, except the tokens listed in §2.
- **Screens outside these 57 pages**, and states that need scripts: open menus, open dropdowns, hover, focus, validation errors. Pages were rendered from the saved DOM with scripts off.
- **The product's own Lexend file.** I measured with the audit package's Lexend WOFF2, and the figure test (§3.6) used it too.
- **Contrast of the focus ring on screen** (§11 is inferred from the token value), and keyboard reveal of clipped cells.
- **Narrow windows.** Every page was measured at 1600px wide.
- **How the bundle uses "compact" and `rowHeight`** (56 occurrences). Some sizes may be set from JavaScript.
- **Custom properties referenced but not defined in CSS** (340, mostly `--icon-*`, `--vp-tooltip-offsetX`, `--company-color`). These are probably set at runtime; only `--shadow-submenu` and the Sass leak are reported (§2).

## 14. Reproducing

The analysis scripts ran from `/tmp/vpaudit/` and are not in the repo:

- a CSS parser and statistics
- a CDP driver that renders each page with scripts off and the network blocked
- a collector of computed styles
- probes for buttons, forms and dialogs

To re-run after a new product build, follow [../audit/README.md](../audit/README.md): save fresh pages into `vp-examples/` and run `python3 -I Foundations/audit/audit.py run`.
