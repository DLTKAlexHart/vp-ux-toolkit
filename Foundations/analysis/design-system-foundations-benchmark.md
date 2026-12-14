# Design-system foundations benchmark (for Deltek Vantagepoint)

Researched 2026-12-14. Context: Vantagepoint has a dense data grid, light and dark themes, `html { font-size: 62.5% }` (so 1rem = 10px), and Lexend body text at 14px (1.4rem).

**How values were verified.** Where a docs site renders with JavaScript or blocks fetches (SLDS 2 zeroheight, SAP Fiori on sap.com, m3.material.io, Atlassian "all tokens"), I read the values from the vendor's own published npm token package. These packages are the primary source for the shipped values:
- SLDS: `@salesforce-ux/sds-metadata` 2.264.1 and `@salesforce-ux/design-system` 2.264.3. In the metadata, `cosmos` is the SLDS 2 (Cosmos) value and `slds` is the SLDS 1 value.
- SAP: `@sap-theming/theming-base-content` 11.36.5 (Horizon).
- Atlassian: `@atlaskit/tokens` 20.15.1, `@atlaskit/theme` 28.2.6, `@atlaskit/primitives` 23.0.0, `@atlaskit/button` 25.8.6.
- Polaris: `@shopify/polaris-tokens` 9.4.2.
- Spectrum: `@adobe/spectrum-tokens` 15.9.1 and `@spectrum-css/vars` 9.0.8.
- Material 3: `@material/web` 2.5.0 (token set v0_192).
- Carbon: `@carbon/layout` 11.64.0, `@carbon/styles` 1.121.0, `@carbon/themes` 11.87.0.
- Fluent 2: `microsoft/fluentui` master on GitHub (`packages/tokens`, react-components).

**Label conventions.** "(search excerpt)" means the claim comes from a search-engine excerpt of an official page that I could not fetch directly. "Unverified" means I found no primary source.

**62.5% warning.** Every rem value below assumes the browser default of 1rem = 16px. Vantagepoint uses 1rem = 10px, so multiply rem values by 1.6 to convert. For example, Carbon `0.875rem` is 14px at 16px root, but you would write it as 1.4rem in Vantagepoint.

---

## 1. Spacing

### What the systems define

| System | Base | Scale (px) | Token naming | Source |
|---|---|---|---|---|
| Carbon | "multiples of two, four, and eight" | 2, 4, 8, 12, 16, 24, 32, 40, 48, 64, 80, 96, 160 | `$spacing-01`…`$spacing-13` (ordinal) | [Carbon spacing](https://carbondesignsystem.com/elements/spacing/overview/) |
| Carbon (layout) | viewport | 0, 2vw, 5vw, 10vw | `$fluid-spacing-01…04` | `@carbon/layout` `scss/generated/_fluid-spacing.scss` |
| Fluent 2 (design site) | "The base unit is four pixels" | 0, 2, 4, 6, 8, 10, 12, 16, 20, 24, 28, 32, 36, 40, 48, 52, 56 | `sizeNone`, `size20`…`size560` (value × 10) | [Fluent layout](https://fluent2.microsoft.design/layout) |
| Fluent 2 (code) | 4 | 0, 2, 4, 6, 8, 10, 12, 16, 20, 24, 32 | `spacingHorizontal*` / `spacingVertical*` with suffixes `None, XXS, XS, SNudge, S, MNudge, M, L, XL, XXL, XXXL` | [spacings.ts](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/spacings.ts) |
| SLDS 2 (Cosmos) | 4 (0.25rem) | 4, 8, 12, 16, 24, 32, 40, 48, 56, 64, 72, 80 | `--slds-g-spacing-1…12` | `sds-metadata` `globalStylingHooks.metadata.json` |
| SLDS 2 density-aware | — | same values in Comfy; smaller in Compact | `--slds-g-spacing-var-N`, `-var-block-N`, `-var-inline-N` | same; [Display Density](https://www.lightningdesignsystem.com/2e1ef8501/p/805bbe-display-density) (search excerpt) |
| Atlassian | "8-pixel base unit (`space.100`)" | 0, 2, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80 | `space.0`, `space.025`…`space.1000` (100 = 8px) | [Atlassian spacing](https://atlassian.design/foundations/spacing) |
| Polaris | 4 (`space-100` = 0.25rem) | 0, 1, 2, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 112, 128 | `--p-space-0…3200` (100 = 4px) | `polaris-tokens` `dist/css/styles.css` |
| Spectrum | (100 = 8px) | 1, 2, 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96 | `spacing-25`…`spacing-1000` | `spectrum-tokens` `src/layout.json` |
| SAP Horizon | rem | Tiny 8, Small 16, Medium 32, Large 48 | `--sapContent_Space_Tiny/Small/Medium/Large` (also S/M/L/XL) | `theming-base-content` `sap_horizon/css_variables.css` |
| GOV.UK | 5px | static: 0, 5, 10, 15, 20, 25, 30, 40, 50, 60; responsive: units 4–9 shrink on small screens (for example unit 9 is 60 → 40) | `govuk-spacing(0…9)` | [GOV.UK spacing](https://design-system.service.gov.uk/styles/spacing/) |

### Inset, stack and inline spacing

None of these systems ships tokens named inset, stack or inline. The closest equivalents split spacing by axis:
- **Fluent** has separate horizontal and vertical token sets with the same values (`spacingHorizontalM`, `spacingVerticalM`).
- **SLDS 2** has `-var-block-` (vertical) and `-var-inline-` (horizontal) hooks, and recommends "For horizontal spacing: `--slds-g-spacing-var-inline-[size]`" ([Display Density](https://www.lightningdesignsystem.com/2e1ef8501/p/805bbe-display-density), search excerpt).
- **Carbon** recommends that components "not use margin and instead delegate the responsibility of positioning and layout to parent components" through its Stack component ([Carbon spacing](https://carbondesignsystem.com/elements/spacing/overview/)).

### Component spacing vs layout spacing

- **Carbon** uses one scale for both: "Spacing tokens can be used inside of components for building and between components for layout spacing." The only separate layout scale is the vw-based `$fluid-spacing`.
- **Atlassian** groups usage into three ranges ([Atlassian spacing](https://atlassian.design/foundations/spacing)):
  - Small (0–8px): component and input padding.
  - Medium (12–24px): larger component padding and card-level spacing.
  - Large (32–80px): page layout.
- **SAP** has page-level responsive spacing that changes at the S/M/L/XL breakpoints ([SAP responsive spacing](https://www.sap.com/design-system/fiori-design-web/v1-145/page-types/page-layouts/spacing), search excerpt).

### Semantic vs primitive spacing tokens

Most systems expose only a primitive scale. Exceptions:
- **Polaris** ships semantic tokens: `--p-space-card-padding: var(--p-space-400)` (16px), `--p-space-table-cell-padding: var(--p-space-150)` (6px) and `--p-space-button-group-gap: var(--p-space-200)` (`polaris-tokens` CSS).
- **SLDS** density hooks are semantic in effect: their value depends on the user's density setting.
- **SAP** `sapContent_Space_*` tokens are semantic.

### Consensus

- The base unit is **4px**. Every scale includes 2, 4, 8, 12, 16, 24, 32, 40, 48 and 64.
- Steps are linear (+4) up to about 16–24px, then widen (+8 or +16).
- Even Atlassian, which calls its base 8px, includes 2, 4, 6 and 12.
- **Name tokens by value or index, not by t-shirt size.** Systems that started with t-shirt names have moved away from them: SLDS 1 used `x-small` and SLDS 2 uses `spacing-1…12`. Atlassian, Polaris, Spectrum and Fluent's design site all use "100 = base" numeric names.

### Where they disagree

- **4 vs 8 as the stated base.** Atlassian says 8 and Polaris says 4, yet their actual scales are nearly the same.
- **Half steps** (6 and 10px): Fluent (`SNudge`, `MNudge`), Atlassian (6) and Polaris (6) include them. Carbon does not.
- **Fluid layout spacing**: Carbon uses vw and GOV.UK has a responsive scale. The others use fixed values.

---

## 2. Typography

### Body and UI text sizes

| System | Body size / line height | Small / label | Minimum size in scale | Source |
|---|---|---|---|---|
| Carbon productive | `body-compact-01` 14/18; `body-01` 14/20 | `label-01`, `helper-text-01`, `code-01` 12/16, letter-spacing .32px | 12px | [Carbon type sets](https://carbondesignsystem.com/elements/typography/type-sets/) |
| Fluent 2 | Body 1 14/20 | Caption 1 12/16 | Caption 2 10/14 | [Fluent typography](https://fluent2.microsoft.design/typography) |
| SLDS 2 | `font-scale-1` 0.875rem (14px); base line height 1.5 | `font-scale-neg-1` 12px | `neg-2` 10px | `sds-metadata` |
| Atlassian | `font.body` 0.875rem/1.25rem (14/20) | `font.body.small` 12/16 | 12px | `@atlaskit/tokens` `atlassian-typography.js` |
| Polaris | `body-md` 13/20 (`font-size-325`); the "light-mobile" theme uses 16/24 | `body-sm` 12/16 | `body-xs` 11/12 | `polaris-tokens` CSS |
| Spectrum (desktop) | `font-size-100` 14 / line height 18 | `font-size-75` 12/16 | `font-size-25` 10/12 | `spectrum-tokens` `typography.json` |
| Material 3 | `body-medium` 0.875rem/1.25rem (14/20) | `label-medium` 12/16 | `label-small` 11/16 | `@material/web` `_md-sys-typescale.scss` |
| SAP Horizon | `--sapFontSize: .875rem` (14) | `--sapFontSmallSize: .75rem` (12) | 12 (no smaller parameter found) | `theming-base-content` |
| GOV.UK | `govuk-body` 19/25 (large screens) | `govuk-body-s` 16/20 | 16px | [GOV.UK type scale](https://design-system.service.gov.uk/styles/type-scale/) |

### Heading scales and the rule behind them

- **Carbon** uses a formula, `Xn = Xn-1 + {INT[(n-2)/4] + 1} * 2` starting from 12px. It produces 12, 14, 16, 18, 20, 24, 28, 32, 36, 42, 48, 54, 60, 68, 76, 84, 92 ([Carbon typography](https://carbondesignsystem.com/elements/typography/overview/)).
- **Fluent** is hand-tuned: 10, 12, 14, 16, 20, 24, 28, 32, 40, 68 (`fontSizeBase100…Hero1000`). The token line heights are 14, 16, 20, 22, 28, 32, 36, 40, 52, 92 ([fonts.ts](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/fonts.ts)).
  - The design site says Subtitle 1 is 20/26, while the token `lineHeightBase500` is 28px. The site and the code disagree.
- **SLDS 2 (Cosmos)** uses 10, 12, 14, 16, 20, 24, 28, 32, 40, 48 (`font-scale-neg-2…8`).
  - The metadata contains two contradictory rules: the CSV note says "Font scale = modified minor second 1.067 rounded to the nearest pixel. 13px is our fixed base size", but a token says `--slds-g-font-scale-ratio: 1.15`. In practice the scale is hand-tuned.
- **Spectrum desktop** uses 10, 11, 12, 14, 16, 18, 20, 22, 25, 28, 32, 36, 40, 45, 51…. Above 16px the steps are about ×1.125 apart (my calculation). The mobile platform scale is about ×1.2 larger (14 → 17).
- **M3** headline/title steps are 14, 16, 22, 24, 28, 32, 36, 45, 57. These are hand-tuned.
- **Atlassian** headings are 12, 14, 16, 20, 24, 28, 32, each with a line height 4px larger than the size (for example 2rem/2.25rem).

### Line-height rules

- **Fixed px or rem line heights on a 4px grid** are used by Carbon, Fluent, Atlassian, M3 and Polaris. Body text is almost always 20px at 14px size (ratio 1.43). Carbon's "compact" 18px breaks the 4px grid, and so do Fluent's 22 and 26 and Spectrum's 18 and 22. In practice the grid is 2px.
- **Unitless multipliers** are also offered by SLDS (`--slds-g-font-line-height-1…6` = 1, 1.25, 1.375, 1.5, 1.75, 2; base 1.5) and Spectrum (`line-height-100` 1.3, `line-height-200` 1.5).
- **Carbon pairs body and heading styles** so line heights match: "pair `body-compact-01` with the `heading-compact-01`" ([style strategies](https://carbondesignsystem.com/elements/typography/style-strategies/)).

### Weights

| System | Weights |
|---|---|
| Carbon | 300, 400, 600 ("IBM Plex Light, Regular, and SemiBold") |
| Fluent | 400, 500, 600, 700 |
| SLDS | 100–700 (`font-weight-1…7`) |
| Atlassian | 400, 500, 600, and 653 for bold (variable font) |
| Polaris | 450, 550, 650, 700 (variable Inter) |
| SAP | separate font-family stacks for Light, Regular, Semibold, SemiboldDuplex, Bold and Black |

Sources: Carbon overview, the token packages above.

### Font roles

- **Body, heading and code** are universal (Carbon Plex Sans, Serif and Mono; Fluent base and mono; SLDS base and monospace; Atlassian body, heading and code; SAP `72` and `72Mono`).
- **Label and helper** text are separate roles in Carbon (`label-01`, `helper-text-01`) and M3 (`label-*`).
- **Numeric / data:**
  - Fluent has a separate `fontFamilyNumeric` that starts with Bahnschrift (`fonts.ts`).
  - Atlassian has `font.metric.large/medium/small` for KPI numbers. These are bold sizes, not a tabular-figures setting.
  - GOV.UK has a `govuk-font` mixin with `$tabular: true` ([type scale](https://design-system.service.gov.uk/styles/type-scale/)).
  - Adobe Clean includes tabular figures ([Spectrum typography](https://spectrum.adobe.com/page/typography/)).
  - SAP ships a "SemiboldDuplex" family. My reading is that it is width-matched to Regular so text does not shift when the weight changes on selection (unverified rationale).
  - A Polaris `Text numeric` prop that applies `tabular-nums` is **unverified**: the docs moved to shopify.dev and I did not confirm it.

### rem vs px

- **rem in shipped tokens**: Carbon, SLDS, Atlassian, Polaris, SAP, M3 web and GOV.UK ("GOV.UK Frontend outputs CSS in relative units like `em` or `rem`").
- **px in shipped tokens**: Fluent v9 and Spectrum.
- Atlassian: "1rem is equal to 16px" ([Atlassian typography](https://atlassian.design/foundations/typography)).

### Consensus

- 14px body with a 20px line height, and 12px as the smallest label or helper size in productive UI.
- 10–11px exists only as caption or badge text.
- A hand-tuned scale, not a strict modular ratio.
- Regular plus Semibold (600) as the working pair.
- A separate monospace family.
- rem units.

### Where they disagree

- **Body size**: Polaris uses 13px and SLDS 1 used 13px. GOV.UK uses 19px for a citizen-facing service.
- **Line-height units**: unitless (SLDS, Spectrum) vs fixed (others).
- **Bold weight**: 600, 650, 653 or 700.
- **Tabular figures**: only GOV.UK and Fluent (numeric family) treat them as a foundation-level option.

**Vantagepoint note.** Lexend has wide letterforms, so 14px Lexend sets larger than 14px Plex or Segoe. Check the 20px line height and the grid row heights against the actual Lexend metrics. Whether Lexend offers `tnum` is unverified; check `font-feature-settings` before relying on tabular numerals.

---
## 3. Layout grid and breakpoints

| System | Breakpoints (min-width, px) | Columns | Gutter / margin | Source |
|---|---|---|---|---|
| Carbon 2x Grid | sm 320, md 672, lg 1056, xlg 1312, max 1584 | 4 / 8 / 16 / 16 / 16 | Gutter modes: wide 32 (default), narrow 16, condensed 1. Margin 0 / 16 / 16 / 16 / 24. Mini unit 8px | [overview](https://carbondesignsystem.com/elements/2x-grid/overview/), [usage](https://carbondesignsystem.com/elements/2x-grid/usage/) |
| Fluent 2 | small 320, medium 480, large 640, x-large 1024, xx-large 1366, xxx-large 1920 | "12 column framework is common" | Gutters "a multiple of the base unit". Margins "fixed or percentage-based" | [Fluent layout](https://fluent2.microsoft.design/layout) |
| SAP Fiori | S <600, M 600–1023, L 1024–1439, XL ≥1440, XXL ≥1920 | 12 (Fundamentals) | Margin / gutter: S 8/8, M 16/16, L 32/16, XL 32/20 (secondary source) | [SAP spacing](https://www.sap.com/design-system/fiori-design-web/v1-145/page-types/page-layouts/spacing) (search excerpt); [Fundamentals grid](https://fundamenta-temp.netlify.app/foundation/grid.html) (secondary) |
| Atlassian | xxs 0, xs 480 (30rem), sm 768 (48rem), md 1024 (64rem), lg 1440 (90rem), xl 1768 (110.5rem) | 12 (unverified) | Gutter 16 / 16 / 16 / 24 / 32 / 32. Margin 16 / 16 / 24 / 32 / 32 / 40 | `@atlaskit/primitives` `responsive/constants.js` |
| Polaris | xs 0, sm 490, md 768, lg 1040, xl 1440 | — | — | `polaris-tokens` `--p-breakpoints-*` |
| SLDS | x-small 320, small 480, medium 768, large 1024, x-large 1280 | 12-column utility grid (unverified) | — | `@salesforce-ux/design-system` SCSS `$mq-*` |
| Material 3 | compact <600, medium 600–839, expanded 840–1199, large 1200–1599, extra-large ≥1600 (dp) | Panes, not columns: "Compact and medium: a single pane… Expanded and large: Two panes… Extra-large: Consider using three panes" | — | [M3 breakpoints](https://m3.material.io/foundations/layout/applying-layout) (search excerpt) |
| GOV.UK | tablet 640 (spacing switch) | — | — | [GOV.UK spacing](https://design-system.service.gov.uk/styles/spacing/) |

### Data-dense guidance

- **Carbon** says "divide by two as their content becomes more dense". It provides the condensed 1px gutter for dense tiles, and notes that "Form components with labels must use wide gutter mode" ([usage](https://carbondesignsystem.com/elements/2x-grid/usage/)).
- **SAP form breakpoints** "react to the width of the form", not the screen ([SAP form](https://www.sap.com/design-system/fiori-design-web/v1-136/ui-elements/form-web-component), search excerpt). This is effectively container-query behavior.
- **SAP UI5 `ResponsiveColumnLayout`** adds ranges at 600, 1024, 1280, 1440, 1680 and 1920 (secondary: [openmfp issue](https://github.com/openmfp/webcomponents/issues/350)).

### Consensus

- Fluid columns with fixed gutters and margins.
- 12 columns, with Carbon (16) as the outlier.
- A desktop threshold at **1024** (Fluent, SAP, Atlassian, SLDS; Carbon's lg is 1056) and a large threshold around **1366–1440**.
- Gutters and margins are 16–32px, from the spacing scale.
- For apps: panes and regions (nav, list, detail) rather than a marketing-style column grid. M3 and SAP's flexible column layout both work this way.

### Where they disagree

- **Breakpoint values.** No two systems match.
- **Column count**: 12 vs 16.
- **What responds**: viewport-based breakpoints in most systems vs container width in SAP forms.

**Vantagepoint note.** At 62.5% root, a breakpoint written as `64rem` resolves to 1024px only if media queries use the browser default. Media-query rem and em units ignore the `html` font-size and always use the user-agent default (16px), not 10px. So keep breakpoints in px or em-based-on-16.

---

## 4. Sizing and density

### Control-height ladders

| System | Sizes (px) | Source |
|---|---|---|
| Carbon `$size-*` | xs 24, sm 32, md 40, lg 48, xl 64, 2xl 80 | `@carbon/layout` `_size.scss`; [button style](https://carbondesignsystem.com/components/button/style/) |
| Carbon text input | sm 32, md 40 (default), lg 48. Focus border 2px | [text input style](https://carbondesignsystem.com/components/text-input/style/) |
| Carbon data table rows | xs 24, sm 32, md 40, lg 48, xl 64. "The column header row should always match the row size of the table." xl is only for two-line rows | [data table style](https://carbondesignsystem.com/components/data-table/style/) |
| Fluent 2 input | small 24, medium 32, large 40 | [useInputStyles](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/react-components/react-input/library/src/components/Input/useInputStyles.styles.ts) |
| Fluent 2 button | small 24, medium 32, large 40 (icon-only min/max width) | [useButtonStyles](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/react-components/react-button/library/src/components/Button/useButtonStyles.styles.ts) |
| Fluent 2 table rows | extra-small 24, small 34, medium 44 | [useTableCellStyles](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/react-components/react-table/library/src/components/TableCell/useTableCellStyles.styles.ts) |
| Spectrum `component-height-*` | desktop: 50→20, 75→24, 100→32, 200→40, 300→48, 400→56, 500→64. Mobile is about ×1.25 (32 → 40) | `spectrum-tokens` `layout.json` |
| Spectrum table rows | compact / regular / spacious. Medium row: compact 32, spacious 48 (desktop) | `spectrum-tokens` `table.json` |
| Atlassian button | default 2rem (32), compact 1.5rem (24). "Default spacing is used for most use cases, `compact` for tables." | `@atlaskit/button` compiled CSS; [button examples](https://atlassian.design/components/button/examples) |
| SAP Horizon (visible control height) | Cozy `--sapElement_Height: 2.25rem` (36), Compact `--sapElement_Compact_Height: 1.625rem` (26), Condensed `--sapElement_Condensed_Height: 1.375rem` (22) | `theming-base-content` `sap_horizon/css_variables.css` |
| SAP Horizon (row / touch line height) | Cozy 2.75rem (44), Compact 2rem (32), Condensed 1.5rem (24) | same |
| SLDS | `$height-tappable` 2.75rem (44), `$height-tappable-small` 2rem (32). SLDS 2 sizing scale `--slds-g-sizing-1…16` = 2, 4, 8, 12, 16, 20, 24, 28, 32, 48, 64, 80, 160, 240, 320, 480 | `design-system` design-tokens; `sds-metadata` |
| Material 3 | Filled button `container-height` 40. Icon-button state layer 40×40 | `@material/web` `_md-comp-filled-button.scss`, `_md-comp-icon-button.scss` |

### How density is implemented

| Model | Systems | Mechanism |
|---|---|---|
| Per-component size prop | Carbon (`size="sm"`), Fluent (`size="small"`), Atlassian (`spacing="compact"`), Spectrum (t-shirt sizes) | Each instance chooses its own size. There is no global switch. |
| Global density class | SAP | `sapUiSizeCozy` / `sapUiSizeCompact` on a container. "sub-parts of the UI part that is set to *Compact* density **cannot** use the *Cozy* density". Use Cozy for touch and Compact for mouse and keyboard. "Never combine 'cozy' and 'compact' modes within the same hierarchy or page" ([SAPUI5 docs](https://raw.githubusercontent.com/SAP-docs/sapui5/main/docs/04_Essentials/how-to-use-densities-for-controls-13e6f3b.md); [Fiori cozy/compact](https://www.sap.com/design-system/fiori-design-web/v1-136/foundations/visual/cozy-compact), search excerpt) |
| User setting + density-aware tokens | SLDS | Comfy or Compact is a per-user org setting. Components read `--slds-g-spacing-var-*` hooks, which resolve to smaller values in Compact. Legacy example: `varSpacingMedium` is 1rem in Comfy and 0.5rem in Compact ([Salesforce dev blog](https://developer.salesforce.com/blogs/2018/08/new-density-settings-for-the-lightning-experience-ui-in-winter-19), search excerpt; the page returned 403). Two SLDS 2 docs pages give **different** Compact values: 2/4/8/12px vs 0.125/0.125/0.25/0.5rem (search excerpt; unverified which is correct). |
| Numeric density scale | Material 3 | Default is 0, then −1, −2, −3. "Higher density is typically applied by decreasing the top and bottom padding or overall height by 4dp." "Don't scale layouts below 48x48dp by default", and density should be opt-in ([M3 density](https://m3.material.io/foundations/layout/grids-spacing/density), search excerpt) |
| Platform scale | Spectrum | Separate desktop and mobile token sets (about ×1.25 apart), chosen per platform rather than by the user |

### Icon sizes

| System | Sizes (px) | Source |
|---|---|---|
| Carbon | 16 default; 20, 24, 32 also used. "touch targets for interactive icons need to be 44px or larger" | [Carbon icons](https://carbondesignsystem.com/elements/icons/usage/); `$icon-size-01/02` = 1rem / 1.25rem |
| Spectrum workflow (desktop) | 14, 16, 20, 22, 26 | `layout.json` |
| SLDS utility | 16, 20, 24 | design tokens `$square-icon-utility-*` |
| SAP | `--sapContent_IconHeight: 1rem` (16) | Horizon |
| M3 | 24 | `@material/web` |

### Consensus

- A **24 / 32 / 40 / 48** control-height ladder. In enterprise UIs, **32px is the default control height in dense desktop contexts** (Fluent medium, Atlassian default, Spectrum M, SAP Compact row). Carbon's default is 40.
- Grid rows offer 3 to 5 heights, from 24 to 48+, with the header row matching the body rows.
- Icons are 16px in dense UI.

### Where they disagree

- **Who controls density**: per-component (Carbon, Fluent, Atlassian) vs whole-app (SAP, SLDS, M3).
- **The 24px floor**: Carbon xs, Fluent small and SAP Condensed go to 22–24px. M3 warns against going below 48dp by default.

---
## 5. Shape

### Border radius

| System | Radius scale (px) | Typical controls | Source |
|---|---|---|---|
| Carbon | 0, 2, 4, 8, 16, 24, max (`$border-radius-00…24`, `-max`) | Most components stay square (unverified as a written rule; `@styles` uses `$border-radius-00` / `0` in 27 places) | `@carbon/layout` `_border-radius.scss` |
| Fluent 2 | None 0, Small 2 ("Small badges"), Medium 4 ("Buttons, dropdown"), Large 8, X-Large 12 ("popovers"), Circle 50%. Code adds 6, 16, 24, 32, 40 | Buttons use `borderRadiusMedium` (4) | [Fluent shapes](https://fluent2.microsoft.design/shapes); [borderRadius.ts](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/borderRadius.ts) |
| SLDS 2 Cosmos | `radius-border-1` 4 ("Badge, checkboxes, pills"), `-2` 8 ("Text inputs, comboboxes, text areas, popovers, tooltips"), `-3` 12 ("listboxes, menus"), `-4` 20 ("Cards, Modals"), `-circle` 100% ("Buttons, Button icons, Avatars, Radios"), `-pill` 15rem | SLDS 1 values were 2, 4, 8, 16 | `sds-metadata` |
| Atlassian | xsmall 2, small 4, medium 6 ("buttons, inputs"), large 8 ("cards… floating UI"), xlarge 12 ("modals, tables"), xxlarge 16, full. Focus radius = element radius + 2 | Inputs and buttons 6 | [Atlassian radius](https://atlassian.design/foundations/radius) |
| SAP Horizon | Field 4, Button 8, Popover 8, Element / Group 12, Tile 16 | — | `theming-base-content` |
| Polaris | 0, 2, 4, 6, 8, 12, 16, 20, 30, full | — | `polaris-tokens` |
| Spectrum | 0, 3, 4, 5, 6, 7, 8, 9, 10, 16, full. Radius varies with component size (`corner-radius-medium-size-small` → `-extra-large`) | — | `layout.json` |
| Material 3 | none 0, extra-small 4, small 8, medium 12, large 16, extra-large 28, full | — | `@material/web` `_md-sys-shape.scss` |

### Border widths

| System | Widths (px) | Source |
|---|---|---|
| Fluent | `strokeWidthThin` 1, `Thick` 2, `Thicker` 3, `Thickest` 4 | [strokeWidths.ts](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/strokeWidths.ts) |
| SLDS | `--slds-g-sizing-border-1…4` = 1–4 | `sds-metadata` |
| Atlassian | `border.width` 1, `.selected` 2, `.focused` 2 | [Atlassian border](https://atlassian.design/foundations/border) |
| Spectrum | 1, 2, 4 | `layout.json` |
| Polaris | 0.66 (0165), 1, 2, 4 | `polaris-tokens` |
| SAP | field and button borders 1 (.0625rem) | `theming-base-content` |

### Consensus

- Small radius for inputs (4px in most systems; 6px in Atlassian).
- Larger radius for containers and overlays (8–12px).
- A "full" token for pills and avatars.
- Borders of 1 and 2px, plus 3–4 for emphasis.

### Where they disagree

- **Flat vs rounded.** Carbon is still square-first. SLDS 2, SAP Horizon and Atlassian's refresh moved rounder (SLDS 2 makes buttons fully round).
- **Size-dependent radius.** Spectrum and Atlassian's focus-radius pairs scale radius with component size. The others use a single radius per role.

---

## 6. Elevation

### Shadow scales

| System | Levels | Values | Mapping to layers | Source |
|---|---|---|---|---|
| Fluent 2 | shadow2, 4, 8, 16, 28, 64 | Two parts: ambient + key. Example `shadow8 = 0 0 2px ambient, 0 4px 8px key`; `shadow64 = 0 0 8px ambient, 0 32px 64px key`. Light: ambient `rgba(0,0,0,0.12)`, key `0.14`. Dark: `0.24` and `0.28` | 2: cards. 8: command bars, dropdowns, tooltips (dark guidance). 16: callouts, hover cards. 28: side nav, bottom sheet. 64: dialogs | [Fluent elevation](https://fluent2.microsoft.design/elevation); [shadows.ts](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/utils/shadows.ts); [lightColor.ts](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/alias/lightColor.ts); [darkColor.ts](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/alias/darkColor.ts) |
| Atlassian | sunken, default, raised, overlay (+ overflow) | Light: `shadow.raised: 0 1px 1px #1E1F2140, 0 0 1px #1E1F214F`; `shadow.overlay: 0 8px 12px #1E1F2126, 0 0 1px #1E1F214F`. Dark overlay adds a light ring: `0 0 0 1px #BDBDBD1F, …` | Raised: movable cards. Overlay: "modals, dialogs, dropdown menus". "Always pair `elevation.surface.overlay` with `elevation.shadow.overlay`" | [Atlassian elevation](https://atlassian.design/foundations/elevation); `@atlaskit/tokens` themes |
| SLDS 2 Cosmos | `--slds-g-shadow-1…4` (5 and 6 alias to 4), plus directional `-block-start/-inline-end-N` | Three-part shadows built with CSS `light-dark()`. Example `shadow-1: 0 0 2px light-dark(#0000002e, #0000005c), 0 2px 2px light-dark(#0000002e, #0000005c), 0 -1px 2px light-dark(#0000001a, #00000033)`. Dark alpha is about 2× light | — | `sds-metadata` |
| SAP Horizon | `--sapContent_Shadow0…3` | Light `Shadow1: 0 0 0 .0625rem rgba(34,53,72,.48), 0 .125rem .5rem 0 rgba(34,53,72,.3)`. Dark replaces the 1px ring with `rgba(255,255,255,.35)` and the blur with `rgba(0,0,0,.6)` | Unverified (docs blocked) | `theming-base-content` (horizon and horizon_dark) |
| Polaris | `--p-shadow-0…600` + bevel / inset | Example `shadow-300: 0 .25rem .375rem -.125rem rgba(26,26,26,.20)` | — | `polaris-tokens` |
| Carbon | One `$shadow` colour, used as `box-shadow: 0 2px 6px $shadow` on menus | Shadow colour `rgba(0,0,0,0.3)` in white/g10, `0.8` in g90/g100 | Depth comes mainly from **layer colour tokens** (`$layer-01/02/03`). "There are four layers within a theme: base layer, layer 01, layer 02, and layer 03." White theme alternates f4f4f4 / ffffff / f4f4f4. g100 gets lighter with each layer: 262626 / 393939 / 525252 | [Carbon color usage](https://carbondesignsystem.com/elements/color/usage/); `@carbon/themes` `_themes.scss`; `@carbon/styles` |
| Material 3 | level0–5 = 0, 1, 3, 6, 8, 12 dp | Surface tint is deprecated in favour of tonal `surface-container-*` roles | "Tonal elevation in M3 replaces the concept of elevation overlays in M2 dark themes" | `@material/web` `_md-sys-elevation.scss`; [M3 elevation tokens](https://m3.material.io/styles/elevation/tokens) (search excerpt); [Compose migration](https://developer.android.com/develop/ui/compose/designsystems/material2-material3) (search excerpt) |

### Dark-mode strategies

Systems combine three approaches:
1. **Stronger shadows**: Fluent (about 2× alpha), SLDS `light-dark()`, Carbon (0.3 → 0.8).
2. **Lighter surfaces at higher elevation**: Atlassian ("the higher the elevation, the lighter the surface looks"), Carbon layers, M3 surface containers.
3. **A faint light outline** so overlays stay distinct: SAP Horizon dark, Atlassian dark overlay.

### Consensus

- 4–6 shadow levels, each with two parts: a tight edge or ambient shadow plus a soft offset blur.
- Overlays (menu, popover, dialog) use the highest one or two levels. Raised cards use the lowest.
- In dark mode, surface lightness matters more than shadow.

### Where they disagree

- **How depth is shown**: shadow-first (Fluent, Polaris) vs colour-layer-first (Carbon, M3).
- **Mapping detail**: whether popovers and dialogs get distinct levels (Fluent 16 vs 64) or share one ("overlay" in Atlassian).

---

## 7. Z-index and layering tokens

| System | Tokens (value) | Source |
|---|---|---|
| Carbon | `dropdown` 9100, `modal` 9000, `header` 8000, `overlay` 6000, `floating` 6000, `footer` 5000, `hidden` −1 (accessed with `z($layer)`) | `@carbon/styles` `scss/utilities/_z-index.scss` |
| SLDS | deepdive −99999, default 1, docked 4, sticky 100, popup 5000, dialog 6000, dropdown 7000, overlay 8000, reminder 8500, modal 9000, spinner 9050, toast 10000 | `@salesforce-ux/design-system` design-tokens SCSS |
| Atlassian | card 100, navigation 200, dialog 300, layer 400, blanket 500, modal 510, flag 600, spotlight 700, tooltip 9999 | `@atlaskit/theme` `constants.js` (`layers`) |
| Polaris | `--p-z-index-0` auto, then 1 → 100, 2 → 400, 3 → 510, 4–12 → 512…520 (ordinal names) | `polaris-tokens` |
| Fluent 2 (v9), Material 3 | No z-index tokens found. Overlays are rendered into portals (unverified as a stated policy) | — |

### Consensus

- Named, **semantic** layers, not raw numbers: modal, dropdown, toast, tooltip.
- Large gaps between values (×100 or ×1000) so new layers can be inserted.
- Order, lowest to highest: sticky/header < overlay/blanket < modal < toast/tooltip.

### Where they disagree

- **Relative order of dropdown vs modal.** Carbon puts dropdown (9100) above modal (9000) because dropdowns open inside modals. SLDS puts dropdown (7000) below modal (9000).
- **Ordinal vs semantic names**: Polaris uses `z-index-1…12`.
- My own observation (unverified as any system's guidance): native `<dialog>` and the Popover API top layer reduce the need for z-index tokens.

---

## 8. Motion

| System | Durations (ms) | Easing | Source |
|---|---|---|---|
| Carbon | fast-01 70, fast-02 110, moderate-01 150, moderate-02 240, slow-01 400, slow-02 700 | Two styles: productive and expressive. Productive: standard `(0.2,0,0.38,0.9)`, entrance `(0,0,0.38,0.9)`, exit `(0.2,0,1,0.9)`. Expressive: standard `(0.4,0.14,0.3,1)`, entrance `(0,0,0.3,1)`, exit `(0.4,0.14,1,1)` | [Carbon motion](https://carbondesignsystem.com/elements/motion/overview/) |
| Fluent 2 | UltraFast 50, Faster 100, Fast 150, Normal 200, Gentle 250, Slow 300, Slower 400, UltraSlow 500 | Accelerate / Decelerate in Max, Mid and Min variants; EasyEase `(0.33,0,0.67,1)`; EasyEaseMax `(0.8,0,0.2,1)`; Linear | [durations.ts](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/durations.ts); [curves.ts](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/curves.ts) |
| Atlassian | xxshort 50, xshort 100, short 150, medium 200, long 250, xlong 400, xxlong 600 | out-practical `(0.4,1,0.6,1)`, in-practical `(0.6,0,0.8,0.6)`, inout-bold `(0.4,0,0,1)`, out-expo, out-quart, spring (`linear()`) | `@atlaskit/tokens` `atlassian-motion.js` |
| Material 3 | short1–4: 50, 100, 150, 200. medium1–4: 250–400. long1–4: 450–600. extra-long1–4: 700–1000 | standard `(0.2,0,0,1)`, standard-decelerate `(0,0,0,1)`, standard-accelerate `(0.3,0,1,1)`, emphasized-decelerate `(0.05,0.7,0.1,1)`, emphasized-accelerate `(0.3,0,0.8,0.15)` | `@material/web` `_md-sys-motion.scss` |
| Polaris | 0, 50, 100, 150, 200, 250, 300, 350, 400, 450, 500, 5000 | ease-in `(0.42,0,1,1)`, ease-out `(0.19,0.91,0.38,1)`, ease-in-out `(0.42,0,0.58,1)` | `polaris-tokens` |
| SLDS | instantly 0, immediately 50, quickly 100, promptly 200, slowly 400, paused 3200, toast-short 4800, toast-medium 9600 | No easing hooks found | `sds-metadata` |
| Spectrum | 0, 130, 160, 190, 220, 250, 300, 350, 400, 450, 500, 1000, 2000 | ease-in `(.5,0,1,1)`, ease-out `(0,0,.4,1)`, ease-in-out `(.45,0,.4,1)` | `@spectrum-css/vars` |

Reduced motion: Fluent says "Design for and include a 'no motion' setting… as recommended by the WCAG" ([Fluent motion](https://fluent2.microsoft.design/motion)).

### Consensus

- 50–500ms in roughly 50ms steps. Micro-interactions (hover, toggle) take 100–150ms, while panels and overlays take 200–300ms.
- An easing **triad**: standard, enter (decelerate), exit (accelerate). Exits are faster than entrances.
- Honour `prefers-reduced-motion`.

### Where they disagree

- **Productive vs expressive** easing pairs: only Carbon and M3 split them.
- **Spring / `linear()` curves**: Atlassian only.
- **Naming**: semantic adverbs (SLDS), ordinal (Carbon, M3) or t-shirt (Fluent, Atlassian).

---
## 9. Accessibility constraints that bind foundations

| WCAG 2.2 SC | Level | Normative core (quoted) | Binds which foundation | Source |
|---|---|---|---|---|
| 2.5.8 Target Size (Minimum) | AA | "The size of the target for pointer inputs is at least 24 by 24 CSS pixels, except when:" Spacing (a 24px circle centred on each undersized target must not intersect another target or circle), Equivalent, Inline, User Agent Control, Essential | Control heights and icon buttons. A 24px row or button passes, smaller fails unless the spacing exception applies. A 16px icon button needs ≥24px of hit area or clear spacing | [Understanding 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) |
| 1.4.12 Text Spacing | AA | No loss of content when line height is set to ≥1.5×, paragraph spacing ≥2×, letter spacing ≥0.12× and word spacing ≥0.16× the font size. Truncation is allowed only if "a mechanism is provided to reveal the truncated text" | Line heights and fixed row heights. Grid cells with fixed height and `overflow:hidden` must reveal clipped text (tooltip or expand) | [Understanding 1.4.12](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) |
| 1.4.4 Resize Text | AA | "text can be resized without assistive technology up to 200 percent without loss of content or functionality". Passing with "at least one text scaling mechanism" is sufficient. Techniques: percent, em and named font sizes | rem / em typography. 62.5% on `html` is percent-based, so it still respects the user's default font size (my inference). px font sizes break text-only zoom | [Understanding 1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) |
| 1.4.11 Non-text Contrast | AA | "a contrast ratio of at least 3:1 against adjacent color(s)" for UI components and states, and for graphical objects. "Where a text-input has an indicator such as a complete border, that indicator must meet 3:1" | Border colour tokens, focus-ring colour, and icon colours, in **both** themes. 2.999:1 fails | [Understanding 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) |
| 2.4.11 Focus Not Obscured (Minimum) | AA | "When a user interface component receives keyboard focus, the component is not entirely hidden due to author-created content." Suggested fix: `scroll-padding` | Sticky grid headers and footers, toolbars and z-index layers | [Understanding 2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) |
| 2.4.13 Focus Appearance | **AAA** | The indicator area "is at least as large as the area of a 2 CSS pixel thick perimeter of the unfocused component" and "has a contrast ratio of at least 3:1 between the same pixels in the focused and unfocused states" | Focus-ring width and colour tokens | [Understanding 2.4.13](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html) |

**Correction to the brief.** Focus Appearance is SC **2.4.13 (AAA)**. SC 2.4.11 is *Focus Not Obscured (Minimum)* (AA). The AA requirement for a visible focus indicator is 2.4.7 Focus Visible, plus 1.4.11 for its contrast.

### Focus indicators across systems

| System | Focus indicator | Source |
|---|---|---|
| Carbon | `outline: 2px solid $focus` (#0f62fe light, #ffffff dark) | `@carbon/styles` `_focus-outline.scss`; `@carbon/themes` |
| Fluent | 2px stroke (`colorStrokeFocus2` black in light) | `lightColor.ts`, `useInputStyles` |
| Atlassian | `border.width.focused` 2px | — |
| SAP | `--sapContent_FocusWidth: .125rem` (2px), `#0032a5` | `theming-base-content` |
| Spectrum | `focus-indicator-thickness` 2px, gap 2px | `layout.json` |
| M3 | focus ring `width` 3px, `outward-offset` 2px | `@material/web` `_md-comp-focus-ring.scss` |
| GOV.UK | Yellow plus black with a thick bottom border, so it contrasts on both light and dark backgrounds | [GOV.UK focus states](https://design-system.service.gov.uk/get-started/focus-states/) |

### Consensus

- A **2px** focus ring, often offset, in a single high-contrast focus colour per theme. This meets the 2.4.13 AAA perimeter rule when the ring is drawn outside the element.
- Minimum targets of 24px, which matches the bottom of the control ladder. Carbon goes further and asks for 44px on touch icons.
- rem typography.

---

## 10. Token architecture

### Tiers in each system

| System | Tiers | Naming | Source |
|---|---|---|---|
| Material 3 | **ref → sys → comp** | `md.ref.palette.*`, `md.sys.color/shape/motion/typescale.*`, `md.comp.filled-button.container-height` | `@material/web` `tokens/versions/v0_192` (`_md-ref-palette.scss`, `_md-sys-*.scss`, `_md-comp-*.scss`) |
| SLDS 2 | **global → shared → component** styling hooks | `--slds-g-*` (global, read-only: "Don't reassign a new value to a global styling hook"), `--slds-s-*` (shared, e.g. `--slds-s-navigation-sizing-height`), `--slds-c-*` (component, e.g. `--slds-c-path-item-sizing-height`) | `sds-metadata`; [Global Styling Hooks](https://www.lightningdesignsystem.com/2e1ef8501/p/777f5a-global-styling-hooks) (search excerpt) |
| Carbon | core values → theme tokens (`$layer-01`, `$focus`) → component tokens (button, tag, notification…) → "contextual tokens" that map layer automatically | `$token-name`, with `-01/-02` suffixes for layer sets | `@carbon/themes` (`_component-tokens.scss`, `generated/_button-tokens.scss`); [Carbon color usage](https://carbondesignsystem.com/elements/color/usage/) |
| Fluent 2 | global (palette, `fontSizeBase300`) → alias (`colorNeutralForeground1: grey[14]`) | camelCase `{category}{Role}{Variant}{State}` | [lightColor.ts](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/alias/lightColor.ts) |
| Spectrum | global → alias → component JSON, each value carrying `sets` for desktop/mobile and light/dark | kebab-case `component-height-100`, `table-row-height-medium-compact` | `spectrum-tokens` `src/*.json` |
| Atlassian | base palette → semantic design tokens | dot path `color.background.neutral`, `elevation.surface.raised`, `space.100`; CSS `--ds-*` | `@atlaskit/tokens` |
| Polaris | primitive numeric scales → semantic (`space-card-padding`, `text-body-md-*`) | `--p-{category}-{scale}` | `polaris-tokens` |
| SAP | base parameters (`sapContent_*`, `sapElement_*`) → control parameters (`sapButton_BorderCornerRadius`, `sapField_*`) | `sap{Area}_{Property}` | `theming-base-content` |

### Naming patterns

- **Category, then property, then scale or variant, then state** is near-universal. Examples: `--slds-g-spacing-var-block-4`, `color.background.neutral.hovered`.
- **Scale suffixes**:
  - "100 = base" multiplicative: Atlassian, Polaris, Spectrum, Fluent design site. This leaves room for insertion (025, 050, 075, 150).
  - Ordinal 01…13: Carbon.
  - 1…N: SLDS.
  - t-shirt: Fluent code, M3 shape.
- **Modes** such as density, theme and platform switch values while keeping the same token names: Spectrum `sets`, SLDS `-var-` hooks, SAP `_Compact_` parameter variants, Carbon layer suffixes.

### W3C Design Tokens Community Group format: verified stable

The **Design Tokens Specification 2025.10** was announced as the first stable version on 2025-10-28 ([W3C DTCG announcement](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/)).

- **Status**: "Final Community Group Report". It is **not** a W3C Recommendation.
- **Modules**: Format, Color, Resolver.
- **Files**: media type `application/design-tokens+json` (or `application/json`); extensions `.tokens` or `.tokens.json`.
- **Properties**: `$value` and `$type` (the summary I read lists `$type` as required, but it can also be inherited from a group), plus `$description`, `$extensions` and `$deprecated`.
- **Types**:
  - Primitive: color, dimension, fontFamily, fontWeight, duration, cubicBezier, number.
  - Composite: strokeStyle, border, transition, shadow, gradient, typography.
- **Value formats**:
  - Dimension is an object, and the only allowed units are `px` and `rem`: `{"$type":"dimension","$value":{"value":16,"unit":"px"}}`.
  - Duration is `{value, unit: "ms"|"s"}`.
  - cubicBezier is `[P1x,P1y,P2x,P2y]` with x values in [0,1].
  - fontWeight is 100–950 or a named alias.
  - Shadow has `color`, `offsetX`, `offsetY`, `blur`, `spread` and optional `inset`.
- **References**: `{group.token}` aliases or JSON Pointer `"$ref": "#/group/token/$value"`. Circular references are prohibited. Groups support `$extends` and a `$root` token.
- **Name rules**: names must not start with `$` or contain `{`, `}` or `.`.
- **Resolver module**: "sets", "modifiers" and "contexts" (for example `theme: { light, dark }`) with a `resolutionOrder`, version `"2025.10"`. This is how light/dark and density would be expressed.

Sources: [Format 2025.10](https://www.designtokens.org/tr/2025.10/format/), [Resolver 2025.10](https://www.designtokens.org/tr/2025.10/resolver/).

Tooling status (secondary, unverified): Style Dictionary 4 targets the pre-2025.10 draft; full support is in progress for v5 ([search summary](https://uiarchives.com/blog/design-tokens-w3c-spec-guide)).

**Vantagepoint note.** Because DTCG `dimension` allows `rem`, a 62.5% root changes what every rem token means. Either author tokens in px and convert at build time, or document that `1rem = 10px`. Third-party rem tokens assume 16px.

---

## Summary of consensus per foundation

| Foundation | Consensus | Main split |
|---|---|---|
| Spacing | 4px base; 2, 4, 8, 12, 16, 24, 32, 40, 48, 64; numeric "100 = base" names | stated 4 vs 8 base; whether 6 and 10px half-steps exist |
| Typography | 14/20 body, 12/16 label; hand-tuned scale; 400 + 600; rem; separate mono | unitless vs fixed line height; 13 vs 14 body; tabular figures rarely tokenised |
| Grid | fluid 12-column (Carbon 16); 1024 desktop; gutters 16–32 | breakpoint values; viewport vs container |
| Sizing / density | 24 / 32 / 40 / 48 ladder; 32px default in dense desktop; 16px icons; 3–5 grid row heights | per-component size vs global density mode |
| Shape | 4px controls, 8–12px overlays, full pill; borders 1 / 2 / 4 | square (Carbon) vs rounder (SLDS 2, Horizon, Atlassian) |
| Elevation | 4–6 two-part shadows; overlays highest; dark mode uses lighter surfaces plus stronger shadows | shadow-first vs colour-layer-first |
| Z-index | named semantic layers spaced by 100s or 1000s | whether dropdown sits above modal |
| Motion | 50–500ms in 50ms steps; standard / enter / exit easing | productive vs expressive; springs |
| Accessibility | 24px targets; 2px focus ring at 3:1; rem; no clipping without a reveal | — |
| Tokens | primitive → semantic → component; DTCG 2025.10 stable (Community Group Report) | tier names and naming syntax |

## Sources

**Official docs**
- Carbon: [spacing](https://carbondesignsystem.com/elements/spacing/overview/), [type sets](https://carbondesignsystem.com/elements/typography/type-sets/), [typography overview](https://carbondesignsystem.com/elements/typography/overview/), [style strategies](https://carbondesignsystem.com/elements/typography/style-strategies/), [2x grid overview](https://carbondesignsystem.com/elements/2x-grid/overview/), [2x grid usage](https://carbondesignsystem.com/elements/2x-grid/usage/), [motion](https://carbondesignsystem.com/elements/motion/overview/), [color usage](https://carbondesignsystem.com/elements/color/usage/), [themes](https://carbondesignsystem.com/elements/themes/overview/), [icons](https://carbondesignsystem.com/elements/icons/usage/), [button style](https://carbondesignsystem.com/components/button/style/), [text input style](https://carbondesignsystem.com/components/text-input/style/), [data table style](https://carbondesignsystem.com/components/data-table/style/)
- Fluent 2: [layout](https://fluent2.microsoft.design/layout), [typography](https://fluent2.microsoft.design/typography), [elevation](https://fluent2.microsoft.design/elevation), [shapes](https://fluent2.microsoft.design/shapes), [motion](https://fluent2.microsoft.design/motion)
- Fluent source: [durations](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/durations.ts), [curves](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/curves.ts), [spacings](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/spacings.ts), [borderRadius](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/borderRadius.ts), [strokeWidths](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/strokeWidths.ts), [fonts](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/global/fonts.ts), [shadows](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/utils/shadows.ts), [lightColor](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/alias/lightColor.ts), [darkColor](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/tokens/src/alias/darkColor.ts), [Input styles](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/react-components/react-input/library/src/components/Input/useInputStyles.styles.ts), [Button styles](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/react-components/react-button/library/src/components/Button/useButtonStyles.styles.ts), [TableCell styles](https://raw.githubusercontent.com/microsoft/fluentui/master/packages/react-components/react-table/library/src/components/TableCell/useTableCellStyles.styles.ts)
- Atlassian: [spacing](https://atlassian.design/foundations/spacing), [typography](https://atlassian.design/foundations/typography), [elevation](https://atlassian.design/foundations/elevation), [border](https://atlassian.design/foundations/border), [radius](https://atlassian.design/foundations/radius), [button examples](https://atlassian.design/components/button/examples)
- SLDS 2 (JavaScript-rendered; content via search excerpts): [Global Styling Hooks](https://www.lightningdesignsystem.com/2e1ef8501/p/777f5a-global-styling-hooks), [Styling Hook Index](https://www.lightningdesignsystem.com/2e1ef8501/p/98b493), [Display Density](https://www.lightningdesignsystem.com/2e1ef8501/p/805bbe-display-density), [Salesforce density blog](https://developer.salesforce.com/blogs/2018/08/new-density-settings-for-the-lightning-experience-ui-in-winter-19)
- SAP (403 to fetch; content via search excerpts): [cozy/compact](https://www.sap.com/design-system/fiori-design-web/v1-136/foundations/visual/cozy-compact), [responsive spacing](https://www.sap.com/design-system/fiori-design-web/v1-145/page-types/page-layouts/spacing), [form](https://www.sap.com/design-system/fiori-design-web/v1-136/ui-elements/form-web-component), [SAPUI5 densities (GitHub)](https://raw.githubusercontent.com/SAP-docs/sapui5/main/docs/04_Essentials/how-to-use-densities-for-controls-13e6f3b.md)
- Material 3 (JavaScript-rendered; content via search excerpts): [breakpoints](https://m3.material.io/foundations/layout/applying-layout), [density](https://m3.material.io/foundations/layout/grids-spacing/density), [elevation tokens](https://m3.material.io/styles/elevation/tokens), [Compose M2→M3](https://developer.android.com/develop/ui/compose/designsystems/material2-material3)
- Spectrum: [typography](https://spectrum.adobe.com/page/typography/)
- GOV.UK: [spacing](https://design-system.service.gov.uk/styles/spacing/), [type scale](https://design-system.service.gov.uk/styles/type-scale/), [focus states](https://design-system.service.gov.uk/get-started/focus-states/)
- WCAG 2.2 Understanding: [2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html), [1.4.12](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html), [1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html), [1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html), [2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html), [2.4.13](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html)
- DTCG: [announcement](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/), [Format 2025.10](https://www.designtokens.org/tr/2025.10/format/), [Resolver 2025.10](https://www.designtokens.org/tr/2025.10/resolver/)

**Vendor token packages (npm registry, read directly)**
- `@salesforce-ux/sds-metadata@2.264.1`
- `@salesforce-ux/design-system@2.264.3`
- `@sap-theming/theming-base-content@11.36.5`
- `@atlaskit/tokens@20.15.1`, `@atlaskit/theme@28.2.6`, `@atlaskit/primitives@23.0.0`, `@atlaskit/button@25.8.6`
- `@shopify/polaris-tokens@9.4.2`
- `@adobe/spectrum-tokens@15.9.1`, `@spectrum-css/vars@9.0.8`
- `@material/web@2.5.0`
- `@carbon/layout@11.64.0`, `@carbon/styles@1.121.0`, `@carbon/themes@11.87.0`

**Secondary (flagged in text)**
- [SAP Fundamentals grid](https://fundamenta-temp.netlify.app/foundation/grid.html)
- [openmfp issue #350](https://github.com/openmfp/webcomponents/issues/350)
- [uiarchives DTCG guide](https://uiarchives.com/blog/design-tokens-w3c-spec-guide)
