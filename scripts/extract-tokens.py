#!/usr/bin/env python3
"""
Regenerate css/vp-tokens.css from a Vantagepoint production CSS file.

Usage:
    python3 scripts/extract-tokens.py <path-to-product-min.css> [output.css]

How it works:
    The built Vantagepoint stylesheet defines design tokens as CSS custom
    properties on `body` (shared/Legacy base), `body.harmony` (the current
    Harmony-reskinned look), `body[data-theme=dark]` and
    `body.harmony[data-theme=dark]`, plus a small `:root` block of status
    tokens. A Harmony <body> sees them through the CSS cascade, so Harmony
    does NOT repeat everything: ~70 tokens (icon glyph codepoints, checkbox
    colours...) live only in the base `body` block. This script resolves the
    cascade the same way the browser does:

        light = body + body.harmony
        dark  = light + body[data-theme=dark] + body.harmony[data-theme=dark]

    and rewrites the result scoped to `:root` / `:root[data-theme="dark"]` (and
    `:root[data-theme="system"]` under prefers-color-scheme: dark) so any plain
    HTML page can use it. Tokens that point at product-internal image files
    (`url(../../images/...)`) are skipped because they would 404 here.

    Re-run this whenever you grab a fresh styles*.min.css from the product
    (Chrome DevTools > Network > the big styles...min.css file > Save).
"""
import re
import sys
import datetime
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parent.parent
OUT = KIT_ROOT / "css" / "vp-tokens.css"

# Tokens that are icon-font glyph codepoints (kept, but grouped separately).
GLYPH_PREFIXES = ("--harmony-icon", "--vp-icon", "--nav-icon", "--icon-")


def split_declarations(body: str):
    """Split a declaration block on `;`, but not inside url(), strings, etc."""
    decls, buf, depth, quote = [], [], 0, None
    for ch in body:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
            continue
        if ch in "\"'":
            quote = ch
            buf.append(ch)
        elif ch == "(":
            depth += 1
            buf.append(ch)
        elif ch == ")":
            depth = max(0, depth - 1)
            buf.append(ch)
        elif ch == ";" and depth == 0:
            decls.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    if buf:
        decls.append("".join(buf))
    return decls


def parse_block(body: str) -> dict:
    out = {}
    for decl in split_declarations(body):
        name, sep, value = decl.partition(":")
        name, value = name.strip(), value.strip()
        if sep and name.startswith("--") and value:
            # skip tokens pointing at product-internal assets (would 404 here);
            # keep data: URIs, which are self-contained
            if "url(" in value and "data:" not in value:
                continue
            out[name] = value
    return out


SELECTORS = {
    "body": "base",
    "body.harmony": "harmony",
    "body[data-theme=dark]": "base_dark",
    "body.harmony[data-theme=dark]": "harmony_dark",
    ":root": "root",
}


def extract(css: str) -> dict:
    out = {}
    skipped = 0
    for m in re.finditer(r"([^{}]+)\{([^{}]*--[a-zA-Z][^{}]*)\}", css):
        sel = m.group(1).strip()
        if sel in SELECTORS:
            props = parse_block(m.group(2))
            out.setdefault(SELECTORS[sel], {}).update(props)
    return out


def resolve(blocks: dict):
    """Apply the product's cascade. Returns (light, dark_overrides, dark_full)."""
    light = {}
    light.update(blocks.get("base", {}))
    light.update(blocks.get("harmony", {}))
    dark_full = dict(light)
    dark_full.update(blocks.get("base_dark", {}))
    dark_full.update(blocks.get("harmony_dark", {}))
    overrides = {k: v for k, v in dark_full.items() if light.get(k) != v}
    return light, overrides, dark_full


def emit(props: dict, indent: str = "  ") -> str:
    return "\n".join(f"{indent}{k}: {v};" for k, v in sorted(props.items()))


def main() -> None:
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    out_path = Path(sys.argv[2]) if len(sys.argv) == 3 else OUT
    css = src.read_text(encoding="utf-8", errors="replace")
    blocks = extract(css)
    if "harmony" not in blocks:
        sys.exit("Could not find a `body.harmony` token block in that file.")

    light, dark, _ = resolve(blocks)
    root = blocks.get("root", {})

    core_light = {k: v for k, v in light.items() if not k.startswith(GLYPH_PREFIXES)}
    glyphs = {k: v for k, v in light.items() if k.startswith(GLYPH_PREFIXES)}
    core_dark = {k: v for k, v in dark.items() if not k.startswith(GLYPH_PREFIXES)}

    stamp = datetime.date.today().isoformat()
    out = f"""/* ==========================================================================
   Vantagepoint design tokens — extracted from the BUILT product
   Source: {src.name}
   Generated: {stamp} by scripts/extract-tokens.py — do not edit by hand;
   re-run the script against a fresh product CSS instead.

   Light theme  = `body` + `body.harmony` (resolved like the browser does).
   Dark theme   = those, then `body[data-theme=dark]` + `body.harmony[data-theme=dark]`
                  (only the tokens that change are listed below).
   Toggle dark mode by setting  <html data-theme="dark">  (the product sets it on
   <body>; the kit uses <html>). data-theme="system" follows the OS.
   ========================================================================== */

:root {{
  color-scheme: light;

  /* --- status tokens (product :root block) --- */
{emit(root)}

  /* --- core tokens (colors, layout, typography) --- */
{emit(core_light)}

  /* --- icon glyph map (Harmony icon font codepoints; needs fonts/Harmony.woff2) --- */
{emit(glyphs)}
}}

:root[data-theme="dark"] {{
  color-scheme: dark;
{emit(core_dark)}
}}

/* data-theme="system": light or dark depending on the OS setting */
@media (prefers-color-scheme: dark) {{
  :root[data-theme="system"] {{
    color-scheme: dark;
{emit(core_dark, "    ")}
  }}
}}
"""
    out_path.write_text(out, encoding="utf-8")
    print(
        f"Wrote {out_path} — {len(core_light)} core tokens, "
        f"{len(core_dark)} dark overrides, {len(glyphs)} icon glyphs."
    )


if __name__ == "__main__":
    main()
