# Foundations documentation: best-in-class practices

Research for a single static HTML foundations reference, audit-derived, for Deltek Vantagepoint.
Compiled 2026-12-14. Every claim has a URL. **[V]** = fetched and verified on that page. **[S]** = only from search-result snippets or a secondary source, so not confirmed on the primary page. **[U]** = unverified.

**Access notes**
- m3.material.io (Material 3) and lightningdesignsystem.com/2e1ef8501/... (SLDS 2, a zeroheight-hosted site) are JS-rendered. WebFetch got only page titles, so the Material and SLDS 2 claims below are [S].
- atlassian.design/foundations/color-new returned an empty page. Other Atlassian pages did load.
- polaris-react.shopify.com now redirects to shopify.dev. The Polaris claims come from the archived repo `Shopify/polaris/polaris.shopify.com/content`.
- The primer/design and carbon-website repos are archived but still readable.

---

## 1. Page anatomy per foundation

| System | Foundation | Sections / tabs observed | URL |
|---|---|---|---|
| Carbon | Color | Tabs: **Overview / Usage (Guidelines) / Tokens / Code**. Overview headings: Introduction, Color anatomy, Implementing color, Themes, Tokens, Interaction states, **Accessibility**, Resources [V] | https://carbondesignsystem.com/elements/color/overview/ |
| Carbon | Typography | Type sets shown as token cards grouped Utility / Body / Fixed heading / Fluid heading / Display, plus a breakpoint slider for fluid styles [V] | https://carbondesignsystem.com/elements/typography/type-sets/ |
| Carbon | Spacing | Principle statement ("multiples of two, four, and eight"), then the scale table [V] | https://carbondesignsystem.com/elements/spacing/overview/ |
| Carbon | Motion | Easing table (Productive vs Expressive), then duration table (Token / Usage / Value), plus a link to a motion generator tool [V] | https://carbondesignsystem.com/elements/motion/overview/ |
| Carbon | Layering | Layer sets (-01/-02/-03) vs contextual tokens, illustrated with nested dropdown and page layouts [V] | https://carbondesignsystem.com/elements/color/usage/ |
| Polaris (archived) | Each foundation | A consistent 4-page split per foundation: `index` (overview), concepts (`palettes-and-roles`, `font-and-typescale`), `using-*` (usage do/don't), `*-tokens` (reference). Example token page headings: Semantic tokens / Element / Role / Prominence / State / Interaction states / How to apply / **Figma** / **Polaris React** [V] | https://github.com/Shopify/polaris/tree/main/polaris.shopify.com/content/design/colors |
| Primer | Color | Overview, Neutral, Semantic, Base, **Color roles table**, Developers [V] | https://primer.style/foundations/color/overview |
| Primer | Primitives | Separate reference pages for color, size, typography, plus token-names and migrating pages [V] | https://github.com/primer/design/tree/main/content/foundations/primitives |
| Atlassian | Elevation | Applying elevations, Types (sunken/default/raised/overlay/overflow), Interaction states, Best practices ("Always pair matching surface and shadow tokens"), **Z-index** [V] | https://atlassian.design/foundations/elevation |
| Atlassian | Radius | About, Tokens + usage table, Examples by use case, **Radius token for focus state** [V] | https://atlassian.design/foundations/radius |
| Atlassian | Motion | Fundamentals (duration, easing, properties), Tokens, Best practices including accessibility, Expression. Page carries an **"Early Access"** banner [V] | https://atlassian.design/foundations/motion |
| GOV.UK | Colour | **Colour contrast first**, then Functional colours, Web palette, Organisation colours, then a footer with a "discussion on GitHub" link and a "propose a change on GitHub" link [V] | https://design-system.service.gov.uk/styles/colour/ |
| Fluent 2 | Color | Palettes, Neutral, Shared, Brand, Interaction states, **Accessibility best practices**, Color tokens [V] | https://fluent2.microsoft.design/color |
| Fluent 2 | Motion | Principles, Duration & easing, Transitions, Choreography, **Accessible motion design** [V] | https://fluent2.microsoft.design/motion |
| Spectrum | Color | Principles (Accessible / Scalable / Purposeful), What color does, Brand color, Backgrounds, Usage guidelines [V] | https://spectrum.adobe.com/page/color-palette/ |
| Material 3 | Motion | Separate **"tokens-specs"** sub-page for easing and duration (shown by the URL path) [S] | https://m3.material.io/styles/motion/easing-and-duration/tokens-specs |
| SLDS 2 | Color | Global Styling Hooks page plus a separate **Styling Hook Index** with semantic hooks, palettes and a **deprecated-hooks table with replacements** [S] | https://www.lightningdesignsystem.com/2e1ef8501/p/98b493 |

**Common pattern:** overview and principles, then concepts or model, then usage with do/don't, then a token reference, then accessibility, then code and design-tool links. Larger systems split these into tabs or sub-pages (Carbon, Polaris, M3). Smaller ones keep everything on one page (GOV.UK, Atlassian radius).

**Do/don't example (Polaris, using colour)** [V]: "✗ Don't: Mix fills with text colors other than 'on-fill'" and "Don't: Use opacity or other methods for disabled states". https://raw.githubusercontent.com/Shopify/polaris/main/polaris.shopify.com/content/design/colors/using-color.mdx

---

## 2. Token tables

| System | Columns / presentation | Themes | URL |
|---|---|---|---|
| Carbon color | **Token / Role / Value**. The Value cell has a swatch, hex and an overflow menu to copy hex or the token. Hover and active states are separate rows. A theme switcher (White / G10 / G90 / G100) sits above each table [V]. Data comes from `data/guidelines/color-tokens` [V] | One theme at a time, chosen with a switcher | https://carbondesignsystem.com/elements/color/tokens/ ; https://raw.githubusercontent.com/carbon-design-system/carbon-website/main/src/components/ColorTokenTable/ColorTokenTable.js |
| Atlassian all tokens | Token name + description, **separate Light and Dark value columns**, **"Introduced vX"** [V] | Light and Dark side by side | https://atlassian.design/components/tokens/all-tokens |
| Primer primitives color | Sample, CSS variable, output value, **copy to clipboard**. "This page only shows colors in the site's active theme" [V] | Active theme only; links to Storybook for the rest | https://primer.style/foundations/primitives/color |
| GOV.UK colour | Sass name, hex, usage note. The page warns "Do not copy the specific hexadecimal (hex) colour values" [V] | n/a | https://design-system.service.gov.uk/styles/colour/ |
| SLDS v1 tokens | Name, example swatch, value (RGB/hex), **release version introduced**, **themeable Y/N**, **support level (GA / Internal)** [V] | n/a | http://v1.lightningdesignsystem.com/design-tokens/ |
| SLDS 2 hook index | Hook, description, **light value, dark value**, deprecated-to-replacement table [S] | Light and Dark columns | https://www.lightningdesignsystem.com/2e1ef8501/p/98b493 |
| Fluent 2 elevation | Shadow ramp (2, 4, 8, 16, 28, 64) with blur, x/y offset and opacity given **separately for light and dark**, plus usage per level [V] | Light and Dark | https://fluent2.microsoft.design/elevation |
| Atlassian radius | Token, value (px), visual preview, usage (e.g. `radius.small` 4px for labels, lozenges, tags) [V] | n/a | https://atlassian.design/foundations/radius |
| Carbon motion | Token / Usage / Value (ms); easing as productive vs expressive `cubic-bezier` [V] | n/a | https://carbondesignsystem.com/elements/motion/overview/ |

**Type ramp presentation**
- **Atlassian:** columns are **Preview (specimen)** / Token / Font weight / Font size (rem + px) / Line height (rem + px). Body styles add paragraph spacing [V]. https://atlassian.design/foundations/typography
- **Carbon:** cards per style showing size, line height (px + rem), weight, letter spacing and family. Fluid styles have a breakpoint slider [V]. https://carbondesignsystem.com/elements/typography/type-sets/
- **Polaris:** a specimen of the heading and body scales with size, line height, weight and token. "all line heights are aligned with the 4px grid" [V]. https://raw.githubusercontent.com/Shopify/polaris/main/polaris.shopify.com/content/design/typography/font-and-typescale.mdx
- **GOV.UK:** plain tables of point / used by / size / line height, split into large and small screens. **No specimen** [V]. https://design-system.service.gov.uk/styles/type-scale/
- **Fluent 2:** Name / Weight / Size-line height per platform tab. No token names or specimen [V]. https://fluent2.microsoft.design/typography
- **Primer:** embeds Storybook stories rendered from the token package [V]. https://raw.githubusercontent.com/primer/design/main/content/foundations/primitives/typography.mdx

**Spacing scale presentation**
- **Carbon:** Token / rem / px / **Example (visual)** [V]. https://carbondesignsystem.com/elements/spacing/overview/
- **Atlassian:** Token / **base-unit multiplier** / rem + px / **visual bars** [V]. https://atlassian.design/foundations/spacing
- **Primer size:** **sample bar** / CSS variable / rem output / px source / copy button [V]. https://primer.style/foundations/primitives/size
- **GOV.UK:** tables only (unit / small screens / large screens), with no bars [V]. https://design-system.service.gov.uk/styles/spacing/

**Light/dark takeaway:** for a static page with no theme switcher, side-by-side Light | Dark columns (Atlassian, SLDS 2) are the only pattern that shows both values at once. Carbon and Primer show one theme at a time.

---

## 3. Status, maturity and provenance labelling

### 3a. Lifecycle / maturity vocabularies

| System | Labels and definitions (short quotes) | URL |
|---|---|---|
| Primer | **Experimental**: "Proof-of-concept, often built outside of Primer". **Alpha**: "ready for preliminary usage, with breaking changes expected". **Beta**: "meets most maturity criteria". **Stable**: "usage is strongly encouraged". **Deprecated**: "will be removed in the future and should be avoided". Beta also requires production use, for example "3+ for ViewComponents; 1+ for React" [V] | https://primer.github.io/contribute/component-lifecycle/ |
| Carbon | **Draft, then Preview candidate, then Preview, then Stable**. "Preview" replaced "experimental/unstable". Preview code uses a `preview_` prefix [S] | https://www.carbondesignsystem.com/getting-started/contributing/product-development-lifecycle ; https://github.com/carbon-design-system/carbon/blob/main/docs/preview-code.md |
| Atlassian (features) | **Early Access** ("New experimental feature… breaking changes in minor releases at versions 0.x"), **Beta**, **General Availability**, plus two deprecation phases: **Intent to Deprecate** and **Deprecated** [V] | https://atlassian.design/release-phases |
| Atlassian (tokens) | experimental, then active, then deprecated, then deleted (soft: still works but errors), then removed. Enforced by ESLint rules: warn on deprecated, error on deleted [S] | https://atlaskit.atlassian.com/packages/design-system/tokens/changelog ; https://atlassian.design/components/eslint-plugin-design-system/no-unsafe-design-token-usage/usage |
| SLDS v1 | Per-token **support level**: GA (public) vs I (Internal, "subject to change"), plus **release version** [V] | http://v1.lightningdesignsystem.com/design-tokens/ |
| GOV.UK | Formerly labelled items "**Experimental**". User research found it "vague", e.g. "experimental seems vague, right? It feels like- It's done or it's not done", and the tag was removed in favour of a **"Research" section that describes where a pattern was tested and its known limitations** [V] | https://github.com/alphagov/govuk-design-system/issues/3194 ; https://github.com/alphagov/govuk-design-system/discussions/6013 |
| MoJ Design System | Still uses "Experimental" [S] | https://design-patterns.service.justice.gov.uk/components/numeric-data/ |
| Spectrum | The homepage shows "beta" (React / Web Components areas) and "coming soon" [V]. The **"In progress" component label could not be verified** on current spectrum.adobe.com [U] | https://spectrum.adobe.com/ |
| DTCG format (2025.10, "considered stable") | `$deprecated` (true, false, or a string explanation, §5.2.4), `$description` (§5.2.1), `$extensions` (vendor metadata in reverse-DNS keys, which tools "must preserve", §5.2.3) [V] | https://www.designtokens.org/tr/2025.10/format/ |

### 3b. Evidence-type labelling: closest precedents for "observed / inferred / proposed"

No major design system publishes values labelled "observed / inferred / proposed". These are the closest verified analogues:

| Precedent | What it does | Relevance | URL |
|---|---|---|---|
| **Carbon accessibility status** | Per component and per test category (Default state, Advanced states, Keyboard nav, Screen reader), the status separates "Passes all automated tests with no reported accessibility violations" from "A human has manually tested this component". Other labels: **Tested / Partially tested / Not tested / Not available**. Each status is stated for a version ("Version: 1.121.0") and generated from a test-report JSON [V] | Shows an *evidence method* label (automated vs manual), an explicit "Not tested", and a version stamp | https://carbondesignsystem.com/components/button/accessibility/ ; https://raw.githubusercontent.com/carbon-design-system/carbon-website/main/src/components/A11yStatus/A11yStatus.js |
| **MDN browser-compat-data** | Status flags (`experimental`, `standard_track`, `deprecated`) plus **ranged versions**: "≤37" means support is "confirmed… in at least a certain version… but may have been added in an earlier release" [V] | A reference-data precedent for marking a value as a confirmed lower bound rather than exact | https://github.com/mdn/browser-compat-data/blob/main/schemas/compat-data-schema.md |
| **IPCC AR5 uncertainty guidance** | Confidence comes from **evidence (limited / medium / robust)** × **agreement (low / medium / high)**. Authors must give "a traceable account" of their evaluation for every key finding [S] | A well-established calibrated-confidence vocabulary that can be mapped onto audit findings | https://www.ipcc.ch/site/assets/uploads/2018/12/ar5_uncertainty-guidance-note.pdf ; https://link.springer.com/article/10.1007/s10584-011-0178-6 |
| **GOV.UK "Research" section** | Replaced a binary label with a prose description of where something was tested and its limits [V] | Pair any badge with a short evidence note | https://github.com/alphagov/govuk-design-system/issues/3194 |
| **Brad Frost, interface inventory** | Screenshot and categorise every distinct treatment, including **colors and animation**. "You don't need to be a designer to recognize that having 37 unique button styles probably isn't a good idea" [V] | The basis for presenting measured variance as evidence | https://atomicdesign.bradfrost.com/chapter-4/ ; https://bradfrost.com/blog/post/interface-inventory/ |
| **Nathan Curtis, "Tokens in Design Systems"** | Tip 4: "If it shows up that much, it's usually token-worthy… 'Used 3 times?' criteria". Tip 5: component variables are "a helpful inventory of candidates to graduate to the token library" [V] | A promotion threshold that moves an observed pattern to a proposed token | https://medium.com/eightshapes-llc/tokens-in-design-systems-25dd82d58421 |
| **NN/g, Design Systems 101** | Docs should mark the boundary explicitly, "for instance, identifying when certain components or patterns are new or untested". Also separates mandatory **standards** from **guidelines**, which are recommendations [V] | Direct support for status labelling and for separating "rule" from "observation" | https://www.nngroup.com/articles/design-systems-101/ |
| Audit-report write-ups (21st.dev, Swiss Post issue #9049) | Findings list "observed difference, proposed change, verification needed". They "mark source-based inferences separately from behavior reproduced in the rendered interface". Swiss Post: proposals "are not proven drop-in equivalents" [S, lower-authority sources] | A practitioner template close to the target scheme | https://21st.dev/blog/design-system-consistency-audit ; https://github.com/swisspost/design-system/issues/9049 |

---

## 4. Accessibility content on foundation pages

| Topic | Practice | URL |
|---|---|---|
| Contrast thresholds stated on the colour page | Carbon: "Small text requires a 4.5:1… Large text… 3:1. Graphical elements also require a 3:1" [V]. GOV.UK cites WCAG 2.2 SC 1.4.3 and puts contrast first on the page [V] | https://carbondesignsystem.com/elements/color/overview/ ; https://design-system.service.gov.uk/styles/colour/ |
| Ratios shown on the scale | Spectrum shows contrast ratios along each colour ramp ("1.06:1 to 19.5:1") and says which hues need black vs white text [V] | https://spectrum.adobe.com/page/color-palette/ |
| Rule of thumb in the scale | USWDS "magic number": a grade difference of 40+ gives AA Large, 50+ gives AA, 70+ gives AAA [V] | https://designsystem.digital.gov/design-tokens/color/overview/ |
| Step thresholds | Primer: "Step 8… minimum contrast value for interactive control borders", "Step 9… minimum… for text". High-contrast target 7:1 [V] | https://primer.style/foundations/color/overview |
| **Contrast pairs tested in CI** | Primer audited "over 100 color pairs", set a required ratio per pair (e.g. text 4.5:1 on backgrounds, 3:1 against link colour), and runs a script "as a GitHub action that now runs on every pull request" [V] | https://blog.github.com/engineering/user-experience/unlocking-inclusive-design-how-primers-color-system-is-making-github-com-more-inclusive/ |
| Pairing rules | Polaris: "on-fill" text only on matching fills; combining roles "may require additional testing" [V]. Atlassian: pair surface and shadow tokens [V] | Polaris using-color.mdx (above) ; https://atlassian.design/foundations/elevation |
| Focus | GOV.UK: yellow fill plus thick black border so that focus meets SC 1.4.11 on every GOV.UK background; `$govuk-focus-width` [V]. Atlassian: a radius token for focus rings, offset 2px [V]. WCAG 2.4.13 (AAA): indicator ≥ a 2 CSS px perimeter area and 3:1 between focused and unfocused states [V] | https://design-system.service.gov.uk/get-started/focus-states/ ; https://atlassian.design/foundations/radius ; https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html |
| Minimum sizes | WCAG 2.5.8 (AA): targets "at least 24 by 24 CSS pixels" [V]. Primer: rem units for zoom, about 80 characters per line [V]. Fluent: large text is "above 18.5 pixels bold, or 24 pixels regular" [V] | https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html ; https://primer.style/foundations/typography ; https://fluent2.microsoft.design/typography |
| Motion | Atlassian: "when reduced motion is active, motion is off and instant" [V]. Fluent: include a "no motion" setting [V]. WCAG 2.3.3 (AAA) with technique C39 `prefers-reduced-motion` [V] | https://atlassian.design/foundations/motion ; https://fluent2.microsoft.design/motion ; https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html |
| Not colour alone | Fluent: pair colour "with text, graphics, and other indicators" [V]. Primer: don't use colour as the main way to show emphasis [V] | https://fluent2.microsoft.design/color ; https://primer.style/foundations/typography |

---

## 5. General documentation quality and keeping docs accurate

| Source | Guidance | URL |
|---|---|---|
| Curtis, *Documenting Components* | Order: Intro, then **Examples** ("rendered by code instead of… static images"), then Design reference ("Use Whens, Do's and Don'ts"), then Code reference. Use persistent side navigation on long pages [V] | https://medium.com/eightshapes-llc/documenting-components-9fe59b80c015 |
| Curtis, *Component Examples* | "Documentation shouldn't be a treasure hunt. Show… many states by default." "Keep content real" [V] | https://medium.com/eightshapes-llc/component-examples-9c4b3bb3b308 |
| Curtis, *Authoring Component Documentation* | Build a documentation visual language that includes "signals for new items". Name a system editor who knows the line "that distinguishes rules from guidance". "Publish Incrementally—It's Never Complete" [V] | https://medium.com/eightshapes-llc/authoring-component-documentation-6f894b498b88 |
| Curtis, *Tokens in Design Systems* | Tip 1: "Show Options First, Then Decisions Next" (primitives, then semantic). Tip 9: "Automate Documentation with Token Data… into templates" [V] | https://medium.com/eightshapes-llc/tokens-in-design-systems-25dd82d58421 |
| Improta, *Design tokens documentation* (Nov 2026) | Document **intent, usage boundary, pairing, lifecycle, ownership**. "Lead with usage, not appearance". "Name the nearest wrong use". Use `$deprecated` with a replacement [V, newsletter] | https://designtokens.substack.com/p/design-tokens-documentation |
| NN/g | Token tiers make systems "easier to theme, audit, and extend". Separate standards (mandatory) from guidelines [V] | https://www.nngroup.com/articles/design-systems-101/ |
| zeroheight Design Systems Report 2025 | "if documentation is outdated or unclear, adoption suffers". Token adoption rose from 56% to 84%. Automation is mostly at token level, with "gaps at a higher level" [V]. The most widely adopted systems report high trust (96%) [S] | https://zeroheight.com/blog/design-systems-report-2025-an-overview/ ; https://zeroheight.com/how-we-document/ |
| Supernova report | **Not found.** No Supernova "state of design systems" survey could be located [U] | n/a |

**Generated-from-source practices (verified)**
- **Polaris** token pages map over `tokens['zIndex']` etc. from the token package. https://raw.githubusercontent.com/Shopify/polaris/main/polaris.shopify.com/content/tokens/z-index.mdx
- **Primer** primitives tables are Storybook embeds built from `@primer/primitives`. https://raw.githubusercontent.com/primer/design/main/content/foundations/primitives/color.mdx
- **Carbon** colour tables come from a data file. Its accessibility status comes from an automated test-report JSON pinned to the package version. ColorTokenTable.js and A11yStatus.js (links in §2 and §3b)
- **Spectrum** uses the design-data repo with Changesets versioning, a token visualizer, and a "Token Diff Generator" that "reports changes made between two schema/releases/branches". https://github.com/adobe/spectrum-design-data
- **DTCG** names "a 'single source of truth' for design tokens" kept in sync with tools as a goal (draft intro) [V]. https://www.designtokens.org/tr/drafts/format/

**Dating, versioning and change signals (verified)**
- **Carbon:** "Last updated Sep 30, 2026" at the top of the page, plus a Feedback link to GitHub discussions. https://carbondesignsystem.com/elements/spacing/overview/
- **Atlassian:** "Introduced vX" on each token. The token changelog records lifecycle moves. https://atlassian.design/components/tokens/all-tokens
- **SLDS v1:** release version on each token. **SLDS 2:** deprecated-to-replacement table [S].
- **GOV.UK:** links to "propose a change on GitHub" and a per-topic GitHub discussion. No date stamp. https://design-system.service.gov.uk/styles/colour/
- **IPCC:** a "traceable account" of the evidence behind each key finding [S].

---

## 6. Recommended anatomy for an audit-derived foundations reference

Synthesised from the sources above.

**A. Page-level frame (once, at the top)**
1. **Snapshot header:** audit date, product version/build audited, CSS source files or commit hashed, author. This follows Carbon's "Last updated", Carbon's version-pinned a11y status, and IPCC traceability.
2. **How to read this page:** a legend that defines every badge in one line each. GOV.UK research shows bare labels like "Experimental" read as "vague".
3. **Provenance scale.** Keep it small and mutually exclusive, and show it on every value:
   - `Token`: defined as a CSS custom property, with a file:line reference.
   - `Observed`: a literal value measured in the product and not tokenised. Show an occurrence count and example locations, following the interface inventory. Curtis's "Used 3 times?" can be the stated promotion threshold.
   - `Inferred`: derived from a pattern, not directly found. State the basis, for example "≤", "about", or a reasoning note, in the spirit of MDN's ranged versions.
   - `Proposed`: a recommendation with no current source. Say it is "not a proven drop-in" (Swiss Post).
4. **Status (lifecycle), kept separate from provenance:** for example `Recommended` / `Use with caution` / `Deprecated → replacement` (Atlassian, Primer, DTCG `$deprecated`). Never merge "how we know" with "should you use it".
5. **Optional confidence:** High / Medium / Low, computed from evidence × agreement (IPCC). Example: many consistent occurrences gives High; one screen gives Low.
6. **Standards vs guidance:** mark which statements are rules (WCAG, tokens) and which are observations (NN/g, Curtis).

**B. Per-foundation section (colour, type, spacing, sizing, radius, elevation, layering, motion)**
1. **Overview:** one paragraph on purpose and the key principle (e.g. "4px base grid").
2. **Model:** primitives, then semantic roles ("options first, then decisions", Curtis), and for layering the surface stack (Carbon layers, Atlassian elevation).
3. **Reference table.** Columns: Preview | Name (CSS var, plus Figma name if any) | Value | **Light | Dark** side by side | Role/usage | **Provenance badge + evidence** (file:line or count) | Status | Copy button.
   - Type: a live specimen at real size with size/line-height/weight/letter-spacing in px + rem (Atlassian, Carbon).
   - Spacing, sizing and radius: visual bars or shapes with token / px / rem / multiplier (Atlassian, Primer, Carbon).
   - Elevation: rendered shadow sample with the shadow string and the paired surface (Atlassian, Fluent).
   - Motion: duration, easing and a usage table, with a curve or demo (Carbon, M3).
4. **Usage:** when to use, plus do/don't with real Vantagepoint examples (Polaris, Curtis "keep content real").
5. **Accessibility:** contrast-pair matrix with computed ratios and pass/fail per WCAG level (Primer pairs, Spectrum ratios), focus indicator spec (GOV.UK, WCAG 2.4.13), minimum target 24×24 (WCAG 2.5.8), rem/zoom for type, and `prefers-reduced-motion` behaviour for motion.
6. **Variance / drift (audit-specific):** what the inventory found, for example "14 distinct greys used for borders; 3 tokenised", with counts. This is the interface-inventory evidence and the rationale for each `Proposed` value.
7. **Code & design references:** the CSS variable, source file, Figma style/variable name, or "none".
8. **Open questions / known gaps:** an honest list, following GOV.UK "Research/known limitations" and Curtis's "never complete".

**C. Accuracy mechanics**
- Generate tables from one data file (JSON with DTCG-style `$description`, `$deprecated` and `$extensions`, e.g. `com.deltek.audit: {provenance, evidence, count, confidence}`) instead of hand-editing HTML (Polaris, Primer, Curtis tip 9).
- Compute contrast ratios at build time, not by hand (Primer CI).
- Add a short changelog at the bottom with the date for each change, and say clearly that the page is a dated snapshot (Atlassian "Introduced vX", Spectrum diff tool).
