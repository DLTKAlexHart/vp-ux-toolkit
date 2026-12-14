# Foundations

What Vantagepoint actually does today for **colour, type, spacing, sizing, shape, elevation, layering, motion and focus**, measured from the product's stylesheet and 57 saved screens, with every value labelled by where it came from.

**Start here:** open [`reference/index.html`](reference/index.html) in a browser (double-click works; no server or build needed).

It is input to design decisions, not an official Deltek specification. If the product disagrees with it, trust the product.

## What's in this folder

| Folder | What it is | Who it's for |
|---|---|---|
| [`reference/`](reference/) | The generated, visual reference page and the data behind it (`data.json`). Don't hand-edit. | Designers, and agents that need a value |
| [`analysis/`](analysis/) | The written analysis: [`vp-foundations.md`](analysis/vp-foundations.md) (narrative), [`vp-themes.md`](analysis/vp-themes.md) and [`vp-theme-tokens.md`](analysis/vp-theme-tokens.md) (theming and all tokens), the [benchmark](analysis/design-system-foundations-benchmark.md) of what mature design systems define, and [research](analysis/doc-practices-research.md) on documenting foundations. | Anyone who wants the reasoning |
| [`audit/`](audit/) | The scripts that regenerate it all from saved product pages. [`audit/README.md`](audit/README.md) is the runbook. | Whoever re-runs it after a Vantagepoint release |

## How to read a value

Every value carries a label: **Token** (a real CSS custom property: the standard), **Widespread** (no token, but the product does this nearly everywhere: an established pattern), **Consistent, limited evidence**, **Mixed** (no clear precedent), **Not defined**, and **Inferred** / **Proposed** (ours, not Vantagepoint's). The thresholds and the method are on the page under "Method".

## Re-running it

Needs Node 22+, Chrome and Python 3.9+ (standard library only), plus saved product pages. What you have to provide, and how many pages are enough, is in [`audit/README.md`](audit/README.md). In short:

```bash
python3 -I Foundations/audit/audit.py check    # validates your saved pages; changes nothing
python3 -I Foundations/audit/audit.py run      # renders them, measures, rebuilds reference/
```

Saved pages (`vp-examples/`) are inputs, hundreds of MB, and are git-ignored. Don't commit them.

## How it relates to the rest of the kit

- `css/vp-tokens.css` is the kit's copy of the product's colour and font tokens (`scripts/extract-tokens.py`). The audit reads the same stylesheet and checks the kit against it (see `analysis/vp-themes.md`, "How `vp-kit` relates").
- `docs/TUNING.md` holds spot measurements from one live screen. The reference covers the whole stylesheet and 57 pages, and says how consistent each value is.
