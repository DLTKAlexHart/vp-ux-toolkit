---
name: project-foundations
description: Foundations/ folder: audit of what the built VP product defines and renders, plus the pipeline that regenerates it
metadata:
  type: project
---

`Foundations/` (added 2026-12-14 by Christopher Brown) holds a reference page of what Vantagepoint actually does for colour, type, spacing, sizing, shape, elevation, layering, motion and focus, with provenance labels (Token, Widespread, Mixed, ...). It is input to design decisions, not an official spec.

**Why:** the product has real tokens only for colour and font families; everything else had to be measured from the stylesheet and saved pages.

**How to apply:** for a value with no token, look in `Foundations/reference/index.html` (data in `data.json`) before choosing; don't hand-edit generated files. To refresh after a product release, follow `Foundations/audit/README.md` (needs Node 22, Chrome and saved pages in git-ignored `vp-examples/`).
