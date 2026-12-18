# Figma component library vs Vantagepoint foundations: gap report

Written for: the design-system maintainers who edit the Figma library (`QLYlJbr59j7i5becv6k2pq`) and need it to match the product.

Compares the Figma library, as it exists today, with what the Foundations audit found the product defining and rendering (stylesheet `styles20261213203115.min.css`, md5 `4d17b25f…`, 57 saved pages, Harmony light skin). "Product" values are the audit's labelled values (Widespread, Consistent, Mixed...). Where the audit says Mixed or Not defined, this report does not call Figma wrong. Companion to `vp-kit-gap-report.md`, which did the same for the HTML kit.

Audited 2026-12-18. Read-only: nothing in the Figma file was changed.

## 0. Status (updated 2026-12-18)

The gaps below were fixed in the Figma file on 2026-12-18 unless marked **Open**. Sections 1 to 12 keep the original audit findings as the baseline.

**Fixed** (checked by re-reading the file and by screenshots of the Hub record light and dark, List view and Button set)

- Variables: added `space/15`, `radius/workspace` (22), `radius/grid-pill` (12), six fixed-pixel `font/line-height/*`, and the 4 product colours the kit uses. Removed `radius/dash-card`, `radius/tile` and `color/badge/dot-alert`; renamed `radius/icon-bar` to `radius/floating-rail` (KIT-ONLY). `color/section/title` is now an alias of `color/title/header-text`. The 20 dead code-syntax names now hold literals and are labelled KIT-ONLY. Totals: 287 variables, 0 with ALL_SCOPES, 0 without WEB syntax.
- Text styles: `Label/Field` is 13/16/700 and absorbed `Label/Input`. Line heights are now product pixels on Record name (26), Dialog title (21), H2/H3/H4, Button/Default (16), Body/Base (20). New: `Label/Sub-section`, `Nav/Item label`, `Button/Action bar`, `Button/Add` is 14/18/500. KIT-ONLY styles are labelled.
- Field: gap 0, input inset 6, labelled text field 44px (was 49). Display field gap 0. Field `State=Focus` has the focus ring and selected border.
- Buttons: standard padding 8; `Add` 42px; Action bar and Record header buttons override to 10 with 12/13 text; the page add buttons in the toolbars are 42px.
- Radio 13px. Checkbox gained `Focus`. Dialog footer 60px, `0 18`.
- Nav item 42×32, radius 8 (all six variants). Record card and Dash card 22px radius with a 6px line. App header 66px.
- Shadows: Nav flyout and Nav rail use `Shadow/nav-toolbar`; Utility rail `Shadow/side-toolbar`; Menu and Info bubble `Shadow/popup`. `Shadow/floating` was deleted (0 users).
- Grid: legacy `Grid cell` padding 6 and heights 36 / 33 / 34, so the 118 template and example instances follow the product; template header rows 36, footer 34.
- New `Drawer` component (540px). Typography, Colors, Spacing & Radius pages updated.
- Binding: 297 component nodes audited. Fills, strokes and text styles unbound: 0. Unbound padding, gap and radius dropped from about 170 to 29 (25 radii, 4 paddings; no unbound gaps). The rest are 12px and 20px radii with no single variable, 1 to 3px values and Dela pane shapes.

**Open**

- Casing of grid headers and tabs (section 12.1).
- 227 product colour tokens still have no variable. Only the 4 the kit uses were added; the rest belong to components that are not in the kit or the library.
- Focus-visible states on Button, Tab and the other controls (the product has the ring on checkboxes only; the kit's wider ring is KIT-ONLY).
- `Button/Small` (26px) and `Button/Mini` are kept and labelled KIT-ONLY.
- The legacy `Grid cell` and `Grid section` are kept because 118 instances use them; moving the templates to the `Data grid/*` components is a rebuild.
- Status rows in the List view template measure 35px (the 22px status pill sets the height), the same as in the kit.
- Icon glyph shapes, hover and disabled colours beyond tokens, and the dashboard and Dela components were not re-checked against the product.
- **Publishing:** the library is not published from here. Consumer files do not see any of this until it is published and updated. Merged or retyped sets get new keys, so refresh `vp-figma-pages/references/keys.md` after publishing.

Corrections to the text below: the 20 unresolved code-syntax names were 13 colour names (12 from the dashboard prototype plus `--company-color`, which the kit does define, so it was left as is) and 7 radius, spacing and size names, not 16 colours; and the legacy-grid duplicate could not be deleted for the reason above.

## 1. Summary

The Figma library was built from the HTML kit's CSS as it stood on 2026-11-02. It never read the product. So it inherits every kit gap that the 2026-12-17 kit update fixed, and it is now behind **both** the product and the kit.

| Foundation | Verdict | One-line finding |
|---|---|---|
| Colour values | **Matches** | 161 Figma colour variables checked against the product's resolved Harmony light and dark tokens: **0 value drift** |
| Colour coverage | Partial | 231 product colour tokens have no variable; 4 of them are used by the current kit. 20 variables carry code syntax naming CSS variables that exist nowhere in the product |
| Theming | Matches | Light and Dark modes on `Color` and `Effect geometry`; shadow geometry follows dark. Dialog and section titles are dark-safe (the kit's old `#555` bug is not in Figma) |
| Typography | **Gaps** | Field label, record name, dialog title, button and nav label line heights differ; every line height is a percentage, the product uses fixed pixels; no 12/20/700 sub-section style |
| Spacing | Gaps | Field label-to-input gap 4px (product 0); input inset 8px (product 6); dialog footer 57px (product 60); one button padding for all contexts |
| Sizing | Mostly matches | Grid, tab, input, checkbox, pill, button heights match. Page-add button 36px (product 42); nav item 40×40 (product 32 high); radio 16px (product 13); labelled field 49px (product 44) |
| Shape | **Gaps** | Nav item radius 12px (product 8); record card 8px radius / 2px line (product 22px / 6px); dash card 32px (product 22px); 4 radius variables name tokens the product does not have |
| Elevation | Matches, 3 misapplied | All 12 product shadows exist as effect styles with matching values. Flyout, floating nav and utility rail use the wrong style; menu and bubble have none |
| Focus and states | Partial | Field Focus state has no focus ring; no focus-visible state on buttons, checkbox or tabs |
| Icons | Partial | 50 line icons (kit sprite) and 38 Harmony glyphs; product uses Harmony at 24px. Glyph shapes not compared |
| Token hygiene | Strong | 277 variables, 0 with ALL_SCOPES, 0 missing WEB syntax; all 54 text styles described; fills, strokes and text styles bound in 30 of 30 component pages |
| Library docs | Stale | Skill says 34 pages, 196 variables, 38 text styles, 12 effects. File has 42, 277, 54, 13 |

## 2. Priority actions

Target values are the product values the kit now uses. Apply them to the Figma style or component named.

**P0: visible on every mockup**

1. **Field label.** Text style `Label/Input` (12 / 400 / lh 140%) is used by the editable Field. Product `.core-label` is **13 / 16 / 700** on 94% of 482 labels across 56 pages. Create a style at 13/16px Bold and apply it to Field and Display field. `Label/Field` (13 / SemiBold / 140%) is also wrong: weight 700, line height 16px.
2. **Label-to-input gap.** Field `itemSpacing` 4 → **0**. Labelled text field becomes 16 + 28 = **44px** (now 49px). Product measured 0 on 409 of 417 fields.
3. **Nav item.** `Nav item` is 40×40 with radius **12** in both Flat and Floating. Product: radius **8**, height **32** (969 elements, 57 pages). Radius variable `radius/icon-bar` (12) exists only to serve this and names a CSS token the product does not define.
4. **Workspace card.** `Record card` (in Hub record template) is 8px top radius and a 2px top line; `Dash card` is 32px with a 6px line. Product `.application-content.core-section` is **22px radius, 6px line** on all 57 pages. Add `radius/workspace` = 22 and fix both.
5. **Line heights.** The `font/line-height/*` variables (100/130/140/150 percent) and the styles built from them do not exist in the product, which uses fixed pixels. See section 5 for the style-by-style table.

**P1: fidelity**

6. **Dialog footer.** 57px with 12px vertical padding. Product: fixed **60px**, padding `0 18`, items vertically centred.
7. **Page-add button.** `Button / Add` is 36px (padding 10/14, 14/14). Product: **42px**, 14/18/500, padding `0 14`.
8. **Standard button.** Padding `0 10`, 12/12. Product standard button: padding **8**, 12/**16**. Action-bar buttons keep `0 10` and 12/13. Figma has only the action-bar spec, so every other use is 2px wider per side.
9. **Radio.** 16px circle. Product: **13px** (consistent on 22 radios, limited evidence).
10. **Input inset.** `Field` control padding `0 8`. Product: `0 6` (mixed, 64%).
11. **Shadows on the wrong components.** `Nav flyout` has none (product: `Shadow/nav-toolbar`); floating `Nav rail` uses `Shadow/floating` (product: `Shadow/nav-toolbar`); floating `Utility rail` uses `Shadow/floating` (product: `Shadow/side-toolbar`). `Menu` and `Info bubble` have none (product: `Shadow/popup`, a drop-shadow filter).
12. **Focus.** Field `State=Focus` has no effect applied. Product `--shadow-focus` (`Shadow/focus` already exists) is on checkboxes; the kit now also uses it on inputs. Decide scope (section 10).

**P2: missing pieces and cleanup**

13. Add text style **Label/Sub-section 12 / 20 / 700** (product 414 elements, one page, so limited evidence).
14. Add the 4 colour variables the current kit uses and Figma lacks (section 3).
15. Fix or remove the 20 code-syntax names that resolve nowhere (section 3).
16. Remove the second `Grid cell` / `Grid section` pair on the `Data grid` page (section 9).
17. Update the skill's "Current state" and the checks in `references/` (section 11).

**P3: decisions (section 12)**

## 3. Colour and variable layer

| Check | Result |
|---|---|
| Figma colour variables mapped to a product token | 161 (Light and Dark) |
| Value differences vs product Harmony light and dark | **0.** Four rows look different but are equivalent: three dark values are `#000000@0` where the product says `transparent`, and `color/dela/gradient-start` stores only the first stop of `linear-gradient(119deg, #8a33c2 17.59%, #423fe2 77.78%)` (the end stop is `gradient-end`) |
| Product colour tokens with no Figma variable | **231** of 379 colour-valued tokens (155 in families the kit also covers: nav 25, dela 18, checkbox 9, context toolbar 9, status 9, action 7, grid 7, page 7, dashboard 6...) |
| Missing tokens the current kit uses | **4**: `--color-context-toolbar-action-icon-badge`, `--color-title-subheader-text`, `--color-title-secondary-subheader-text`, `--scrollbar-handle-bg` |
| Figma variables whose code syntax names a CSS variable the product does not define | **20** |
| Variables whose value is a hard-coded literal in the kit, not a token | `color/section/title` (#555 / #ddd) duplicates `color/title/header-text` (`--color-title-header-text`); same values |
| Collections and counts | `Color` 188, `Typography` 25, `Radius` 11, `Spacing` 17, `Size` 27, `Effect geometry` 6, `Grid / Row edge` 2, `Grid / Row fill` 1 = 277 |
| Scopes and code syntax | 0 variables with ALL_SCOPES; 0 without WEB syntax |

The full missing-token list is regenerable from `Foundations/reference/data.json`: colour-valued tokens in `tokens.harmonyLight` minus the 161 mapped names. No product token is absent because of a value problem.

**The 20 unresolved code-syntax names** (not in the product; the kit also no longer defines them):

| Group | Names |
|---|---|
| Radius | `--border-radius-input`, `--border-radius-hub-image`, `--border-radius-tile`, `--border-radius-icon-bar` (the kit removed the same four on 2026-12-17) |
| Spacing | `--space-17`, `--space-25` |
| Size | `--dela-rail-gutter` |
| Grid rows | `--grid-row-border`, `--grid-row-bg`, `--color-grid-row-selected` |
| Badge | `--color-badge-dot-alert` |
| Dela pane | `--dela-icon`, `--dela-icon-hover-bg`, `--dela-send-bg`, `--dela-send-hover-bg`, `--dela-input-border`, `--dela-user-bubble`, `--dela-text`, `--color-dela-composer-bg` |

The 12 colour names above come from the dashboard prototype, not the product. `--company-color` (the 20th name) is defined by the kit, so it resolves. The Foundations audit has no evidence for them. Treat them as KIT-ONLY: keep the variable, replace the code syntax with a literal or remove the `var()`, and label the description.

The one non-obvious product mapping: `color/dela/gradient-start/end` code syntax is `var(--color-dela-pane-tab-bg-selected)`, which in the product is a gradient. A solid-colour variable cannot carry it; the two-variable split is fine but the description should say so.

## 4. Theming

| Check | Product | Figma | Result |
|---|---|---|---|
| Light / Dark | `body.harmony` and `body.harmony[data-theme=dark]` | `Color` and `Effect geometry` have Light and Dark | Matches |
| Dark shadow geometry | `--shadow-dialog` dark `4px 4px 10px .3`; `--shadow-tab` dark `0 0 0` | `Effect geometry` dark 4/4/10 and 0/0/0 | Matches |
| `system` mode | Kit adds `data-theme="system"` | Not applicable in Figma | None needed |
| Dialog and section title colour | `--color-title-header-text`, #555 / #ddd | `color/section/title`, #555 / #ddd | Matches. Contrast is fine in dark |
| Frames that set modes | n/a | Skill requires setting both `Color` and `Effect geometry` explicitly | Keep: shadows do not follow Dark otherwise |

No theming gaps.

## 5. Typography

All 54 text styles use Lexend, all are described, none is unbound. Product line heights are fixed pixels; every Figma style except the grid, tab and page-title styles is a percentage of the font size, so the rendered height differs.

Product values are from `data.json` `type` (status in brackets). Figma line height in px is the percentage times the size.

| Role | Product | Figma style | Figma | Verdict |
|---|---|---|---|---|
| Record name | 22 / 26 / 500 (W) | `Heading/Record name` | 22 / 28.6 / 500 | **Line height +2.6** |
| Application title | 18 / 20 / 600 (W) | `Heading/Page title` | 18 / 20 / 600 | Matches |
| Dialog title | 18 / 21 / 600 (W) | `Heading/Dialog title` | 18 / 25.2 / 600 | **Line height +4.2** |
| Card title | 16 / 16 / 600 (W) | `Grid/Card title` | 16 / 16 / 600 | Matches |
| Field label | 13 / 16 / 700 (W, 94%) | `Label/Input` | 12 / 16.8 / 400 | **Size, weight, height** |
| Read-only label | same `.core-label` | `Label/Field` | 13 / 18.2 / 600 | **Weight, height** |
| Read-only value | 14 / 16 / 400 (Mixed, 62%) | `Body/Base` | 14 / 19.6 / 400 | Mixed in the product; not called wrong |
| Grid header | 13 / 14 / 600 (W) | `Grid/Header` | 13 / 14 / 600, **TITLE case** | Matches; casing differs from kit (section 12) |
| Grid cell | 14 / normal / 400 (W) | `Grid/Cell` | 14 / 17 / 400 | Close (Lexend normal at 14px is about 17.5) |
| Sub-section title | 12 / 20 / 700 (C, 1 page) | none | none | **Missing style** |
| Button | 12 / 16 / 400 (W) | `Button/Default` | 12 / 12 / 400 | **Line height −4** (action-bar buttons are 12/13) |
| Tab | 12 / 24 / 400 (W) | `Tab/Default` | 12 / 24 / 400 | Matches size; casing differs from kit |
| Nav item label | 12 / 20 / 400 (W) | `Body/Caption` in `Flyout item` | 12 / 16.8 / 400 | **Line height −3.2** |
| Body | 14 / 20 / 400 | `Body/Base` | 14 / 19.6 / 400 | −0.4, same cause |

Variables: `font/line-height/none|tight|base|relaxed` (100/130/140/150) have no product counterpart and drive the mismatches above. Add fixed-pixel line-height variables (14, 16, 20, 21, 26, normal-as-17.5) and set styles to pixels. The skill's rule "do not bind lineHeight" still applies; set the exact pixel value on the style.

Not found in the product and kept: `Label/Key (uppercase)`, `Label/Overline`, `Body/Status`, `Heading/Section title` 15/400, `Heading/Panel title`, `Heading/Confirm title`, `Dela/*`, `Heading/KPI value`, `Specimen/*`. The audit has no evidence for them (not the same as wrong). Mark each as KIT-ONLY or Foundations-backed in its description.

## 6. Spacing and sizing

Measured Figma values are the default variant of each component (padding top/right/bottom/left, gap, size). Product values from `data.json` `space`, `size`, `forms`, `dialog`.

| Item | Product | Figma | Verdict |
|---|---|---|---|
| Labelled text field | 44px (label 16 + 28 control, gap 0) | 49px (17 + 4 + 28) | **Fix** |
| Input control | 28px tall, `0 6` (Mixed) | 28px tall, `0 8` | Height matches; inset differs |
| Checkbox | 16px, radius 2 (W, 187) | 16px, radius 2, check glyph 12px | Matches |
| Radio | 13px (C, 22) | 16px circle | **Fix** |
| Standard button | 32px, padding 8, 12/16 | 32px, padding `0 10`, 12/12 | **Fix padding, line height** |
| Action-bar button | 32px, `0 10`, 12/13 | same | Matches |
| Page-add button | 42px (C, 2) | 36px (padding 10/14) | **Fix** |
| Grid pill action | 23px, radius 12, 12/15, `3 12` | `Data grid/Action` 23px, radius 12, `3/12`, 12/15 | Matches |
| Tab | 24px, radius 4, header `8 12` | 24px, radius 4, padding `0 8` | Matches height and radius |
| Grid row / header / filter / totals | 33 / 36 / 35 / 34 | 33 / 36 / 35 / 34 | Matches |
| Grid cell padding | 6 | 6; totals cell 7/10/8/10 | Matches |
| Action bar | padding 8, gap 8 | 8/16/8/16, gap 8 | Matches |
| Dialog header | 40px, `0 12`, radius 4 | 40px, `0 12`, radius 4 | Matches |
| Dialog footer | 60px, `0 18` (W, 5 dialogs) | 57px, 12/18/12/18 | **Fix** |
| Dialog body inset | not audited | 18 | n/a |
| Nav item | 32px, radius 8 | 40×40, radius 12 | **Fix** |
| Banner | 44px | 44px | Matches |
| Nav rail | 52px | 52px | Matches |
| Nav flyout | 250px | 250px | Matches |
| App header | 66px in the kit after the audit alignment | 64px (`size/app-header-height`) | Check (the audit's own `app-header` is padding `12 0` with an 18/20 title; the kit's 66px is derived) |
| Panel | radius 8 (W) | radius 8, padding 16, gap 12 | Radius matches; padding and gap not audited |
| Form field gap (panel-gap) | 15 (W, 12) | no `space/15` variable | Add variable if the form grid is modelled |

Missing `Spacing` variables for product values in use: `space/15`. Also `space/17` and `space/25` exist with no evidence (section 3).

## 7. Shape and elevation

**Radius** (product from `data.json` `radius`)

| Role | Product | Figma | Verdict |
|---|---|---|---|
| Input | 4 (W) | 4 | Matches |
| Button, action | 8 (W) | 8 | Matches |
| Grid pill | 12 (W) | 12 | Matches |
| Tab | 4 (W) | 4 | Matches |
| Panel | 8 (W) | 8 | Matches |
| Dialog | 4 (W) | 4 | Matches |
| Checkbox | 2 (W) | 2 | Matches |
| Nav item (`menu` in the audit, 2,109 elements) | **8** | **12** (`Nav item`, all 6 variants) | **Fix**. `Flyout item` and `Utility item` are already 8 |
| Workspace card | **22** (W, 57 pages) | Record card 8 top; Dash card **32** top | **Fix both** |
| Status pill / chip | not in the audit | 10 | Kit-only; label it |

`Radius` variables: `none` 0, `xs` 2, `sm` 4, `md` 8, `pill` 10, `lg` 16, `image` 20, `full` 9999, `tile` 8, `icon-bar` 12, `dash-card` 32. Product-backed: 0, 2, 4, 8 and the 12 used by the grid pill. Missing as a product-named variable: 22 (workspace). Not in the audit: `pill` 10, `lg` 16 (the product has no 16px dialog token either), `image` 20, `dash-card` 32. `radius/tile` duplicates `radius/md`. Action: add `radius/workspace` 22 and `radius/grid-pill` 12; rebind the grid pill to a variable named for it, retire `icon-bar` and `dash-card` once nothing uses them; label `pill`, `lg`, `image` KIT-ONLY.

**Elevation**

| Product token | Figma effect style | Values | Result |
|---|---|---|---|
| `--shadow-dialog` | `Shadow/dialog` | 0 4 8, 0.25 | Matches |
| `--shadow-popup` / `--shadow-tooltip` | `Shadow/popup`, `Shadow/tooltip` | 3 layers, 8/4/2 | Matches (drop-shadow as three DROP_SHADOW effects) |
| `--shadow-nav-toolbar` | `Shadow/nav-toolbar` | 0 12 40, rgba(16,24,64,.24) | Matches |
| `--shadow-side-toolbar` | `Shadow/side-toolbar` | 6 layers | Matches |
| `--shadow-tile`, `-tab`, `-thumb`, `-image`, `-drop-target`, `-focus`, `-nav` | same names | | Match |
| none | `Shadow/floating` (0 2 8, .18) | | **Not in the product.** Remove after repointing |

Component use:

| Component | Product | Figma | Verdict |
|---|---|---|---|
| Dialog, Filter popup | `--shadow-dialog` | `Shadow/dialog` | Matches |
| Nav flyout | `--shadow-nav-toolbar` | none | **Fix** |
| Nav rail (floating) | `--shadow-nav-toolbar` | `Shadow/floating` | **Fix** |
| Utility rail (floating) | `--shadow-side-toolbar` | `Shadow/floating` | **Fix** |
| Menu, Info bubble | `--shadow-popup` | none | **Fix** |
| Record card, Dash card | no shadow | none | Matches |

## 8. Focus, states and accessibility

| Check | Figma | Result |
|---|---|---|
| Button states | Default, Hover, Disabled | No focus-visible. The kit added a focus ring on 2026-12-17 (KIT-ONLY) |
| Field states | Default, Hover, Focus, Edited, Invalid, Disabled | `Focus` has no effect applied. `Shadow/focus` exists and is unused here |
| Checkbox | Off, On, Locked off, Locked on | Matches the product's checked and locked states. No focus state; product applies `--shadow-focus` to checkboxes |
| Tab | Default, Hover, Selected, Invalid | No focus state |
| Text below 11px | `Label/Micro` 10, `Label/Sort` 10, `Button/Mini` 10, `Dela/Citation number` 10 | Same finding as the kit report: 10 to 11px on prominent components |
| Contrast | Text and background variables are the product's | Not recalculated per component |

## 9. Components and structure

Components built that the product evidence supports (sizes match, section 6): Button, Checkbox, Radio, Toggle, Field, Status, Chip, Message, Info bubble, Tab, Search, Menu, Dialog, Data grid cells, rows, header and filter rows, grid pill, Action bar, KV pair, Panel, Section title, Banner, Nav, Hub toolbar, Record header, Record sidebar, Filter popup, Page header.

In the kit and the audit, missing from Figma:

| Item | Source | Note |
|---|---|---|
| Sub-section title | Audit 12/20/700, kit `.vp-subsection-title` | New style and component |
| Drawer (540px, 40px title bar, radius 8, `--shadow-dialog`) | Kit `.vp-drawer`; structure from the audit, placement not audited | Add or defer (section 12) |
| Page-add button | Audit 42px | Update `Button / Add` |
| Focus-visible states | Kit | See section 8 |

Built in Figma, with no product evidence (dashboard prototype and Dela work): Dash card, Dash toolbar, Dashboard widget family, KPI tile, App header, the whole `Dela assist` page (20 components), Stage text, Badge dot, Row tool. Not wrong, but outside the Foundations audit. Check them against the product when a source exists.

**Duplicate to remove.** The `Data grid` page still holds an older `Grid cell` (160×31, 12 kinds, 3 states) and `Grid section` beside the newer `Data grid/Cell`, `Header cell`, `Filter cell`, `Utility cell`, `Totals cell` (33px rows). The skill says one component per concept. Check for instances in templates before deleting.

**Binding hygiene** (30 component pages, 0 unbound fills, strokes or text styles). Remaining unbound geometry, mostly corner radii on mixed or small shapes: 38 radii, 25 paddings and 19 gaps on `Dela assist`; 14 radii on `Navigation`; 10 paddings on `Filter popup`; 13 gaps on `Action bar`; 6 radii on `Checkbox, Radio, Toggle`; 6 radii on `Dashboard widget`; the rest 7 or fewer. Counts include values with no matching variable (for example 1px or 3px). Bind or add variables during the P1 pass.

## 10. Icons

| Set | Count | Size | Note |
|---|---|---|---|
| `Icon/*` | 50 | 20×20 | Kit stroke sprite. Product default is the Harmony font at 24px |
| `Harmony/*` | 38 | 24×24 | Nav icons plus utility glyphs; product-accurate size. The kit has 684 glyph codepoints, Figma 38 |
| `Dela pane/*` | 10 | 18 | Prototype icons |

Not checked: that each Harmony component's path matches the font glyph (needs a pixel comparison). Action: use Harmony for any icon in the product's own UI; keep `Icon/*` only where the kit does and label it KIT-ONLY.

## 11. Library documentation

`Figma-toolkit/.claude/skills/vp-figma-library/SKILL.md` "Current state" says 34 pages, 196 variables, 38 text styles, 12 effect styles. The file has 42 pages, 277 variables (8 collections), 54 text styles, 13 effect styles. Several rules also changed:

- "Dialogs are 4px radius", "inputs 28px", "action buttons 32px with 8px radius" are right. "Primary or destructive button on the left" is not audited.
- The recipe extracts values from the kit CSS. After the kit update it should extract from the audit (`data.json`) first and the kit second.
- `FIGMA-GAP-AUDIT.md` (2026-11-02) compares the dashboard's vendored kit with the library, not the product. Its own README entry marks it as partly stale.
- Code Connect is not started. Publishing state was not checked (the API cannot show it).

## 12. Decisions needed

1. **Casing.** Figma `Grid/Header` is title case. The kit uppercases grid headers and tabs with 0.03em tracking (from kit TUNING.md live measurements). The audit does not record casing. Figma `Tab/Default` has no casing. Pick one and record the source.
2. **Button padding.** Standard 8px and action-bar `0 10` are both product-backed. Add a variant property (for example `Placement=Standard/Action bar`) or two components.
3. **Focus scope.** The product applies `--shadow-focus` only to checkboxes. The kit extends it to inputs and buttons as a KIT-ONLY choice. Mirror the kit or stay with the product.
4. **KIT-ONLY items.** `Button/Small` (26px, none in the product), `Button/Mini` (10px), `Shadow/floating`, `radius/pill`, `radius/lg`, `radius/image`. Keep and label, or remove.
5. **Dashboard and Dela work.** Keep in this library as extensions, or move to a separate file so the main library tracks the product only.
6. **Dark-mode dela gradient.** Both gradient stops are `#ff881a` in Dark. That value comes from the product (`--color-dela-pane-tab-bg-selected` dark). Keep.

## 13. Method and limits

- **Source of Figma values:** Plugin API reads of file `QLYlJbr59j7i5becv6k2pq` via the Figma MCP (variables, text styles, effect styles, component sets, node trees). No screenshots were compared; layout was read structurally.
- **Colours:** parsed to 8-bit hex with alpha and diffed against `tokens.harmonyLight` and `harmonyDark` in `Foundations/reference/data.json`. 161 of 161 mapped names matched.
- **Sizes and spacing:** read from the first variant of each component set, plus further variants when the size differed. Figma strokes sit inside the frame, so a 1px border does not add to the box the way CSS borders do; heights above are the frame heights.
- **Product values:** `data.json` (`type`, `size`, `radius`, `space`, `forms`, `dialog`, `tokens`). Values labelled Mixed are not treated as errors.
- **Not compared:** hover, disabled and invalid state colours beyond the token level; instance-level overrides in the templates; icon glyph shapes; Cover, Getting Started and Brand pages; contrast of every component; Code Connect; published or consumer-file state.
- **Changed in the Figma file:** nothing. The audit session only called read-only scripts. Page switches during reading were session-only.
