# kit-measure

Headless-Chrome (CDP) scripts that measure vp-kit pages against the Foundations audit values. Bundled Lexend is injected and the network is not used.

- `targets.json`: pages, selectors and properties to read.
- `measure.mjs`: writes computed styles and rects to `out.json`.
- `shot.mjs`, `shot2.mjs`: write PNG screenshots of kit sections, light and dark, next to the script.

Run from anywhere: `node Foundations/audit/kit-measure/measure.mjs`. Requires Google Chrome at `/Applications/Google Chrome.app`. Each script starts its own Chrome on a fixed debug port and kills it on exit. Outputs (`out.json`, `*.png`) are regenerated and not tracked.
