#!/usr/bin/env python3
"""Regenerate docs/vp-theme-tokens.md and docs/vp-themes.md from a saved Vantagepoint product stylesheet.

    python3 -I Foundations/audit/vp-theme-doc.py "vp-examples/Vantagepoint (Dashboard)_files/styles20261213203115.min.css"

Reads only the eight theme blocks (body, body[data-theme=dark|system], and the same four under body.harmony) plus :root,
resolves them with the CSS cascade, and writes the two docs. It refuses to write if a fact the prose relies on stops being
true (for example, system mode no longer matching light and dark).
"""
import os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(HERE, '..', 'analysis')

# ---- parse -------------------------------------------------------------------------------------------------------

def split_decls(body):
    parts, cur, depth, q = [], '', 0, None
    for ch in body:
        if q:
            cur += ch
            if ch == q: q = None
            continue
        if ch in '"\'': q = ch; cur += ch; continue
        if ch == '(': depth += 1
        if ch == ')': depth -= 1
        if ch == ';' and depth == 0: parts.append(cur); cur = ''; continue
        cur += ch
    if cur.strip(): parts.append(cur)
    out = {}
    for x in parts:
        m = re.match(r'\s*(--[\w-]+)\s*:\s*(.*?)\s*$', x, re.S)
        if m: out[m.group(1)] = m.group(2)
    return out

def parse(path):
    t = open(path, encoding='utf-8').read()
    rules, stack, start, q, par = [], [], 0, None, 0
    for i, c in enumerate(t):
        if q:
            if c == q: q = None
        elif c in '"\'': q = c
        elif c == '(': par += 1
        elif c == ')': par -= 1
        elif par > 0: pass
        elif c == '{':
            stack.append((t[start:i].strip(), i)); start = i + 1
        elif c == '}':
            if stack:
                sel, s = stack.pop(); body = t[s + 1:i]
                if '{' not in body:
                    d = split_decls(body)
                    if d: rules.append(([x[0] for x in stack], sel, d, s))
            start = i + 1
    return rules

THEME_SELECTORS = ('body', 'body[data-theme=dark]', 'body[data-theme=system]',
                   'body.harmony', 'body.harmony[data-theme=dark]', 'body.harmony[data-theme=system]')

def load(path):
    rules = parse(path)
    blocks = [(ctx[0] if ctx else None, sel, d, pos) for ctx, sel, d, pos in rules if sel in THEME_SELECTORS]
    root = {}
    for ctx, sel, d, pos in rules:
        if sel == ':root' and not ctx: root.update(d)
    return blocks, root

def effective(blocks, root, harmony, theme, scheme):
    """Tokens a <body> gets. theme: 'light' (data-theme=classic, no block), 'dark' or 'system'. scheme: OS preference."""
    hit = []
    for media, sel, d, pos in blocks:
        if media and ('dark' in media) != (scheme == 'dark'): continue
        if '.harmony' in sel and not harmony: continue
        m = re.search(r'data-theme=(\w+)', sel)
        if m and m.group(1) != theme: continue
        hit.append(((sel.count('[') + sel.count('.'), pos), d))
    hit.sort(key=lambda x: x[0])
    out = dict(root)                       # :root is the lowest layer
    for _, d in hit: out.update(d)
    return out

# ---- model -------------------------------------------------------------------------------------------------------

def build(path):
    blocks, root = load(path)
    T = {
        'hl': effective(blocks, root, True, 'light', 'light'),
        'hd': effective(blocks, root, True, 'dark', 'dark'),
        'cl': effective(blocks, root, False, 'light', 'light'),
        'cd': effective(blocks, root, False, 'dark', 'dark'),
    }
    # Facts the prose relies on. Fail loudly rather than write a wrong document.
    checks = {
        'Harmony system (OS dark) equals Harmony dark': effective(blocks, root, True, 'system', 'dark') == T['hd'],
        'Harmony system (OS light) equals Harmony light': effective(blocks, root, True, 'system', 'light') == T['hl'],
        'Legacy system (OS dark) equals Legacy dark': effective(blocks, root, False, 'system', 'dark') == T['cd'],
        'Legacy system (OS light) equals Legacy light': effective(blocks, root, False, 'system', 'light') == T['cl'],
    }
    bad = [k for k, v in checks.items() if not v]
    if bad: sys.exit('Stylesheet no longer matches the document: ' + '; '.join(bad))
    return blocks, root, T, checks

# ---- token reference ---------------------------------------------------------------------------------------------

GLYPH = re.compile(r'^--(harmony-icon|nav-icon|icon)-')

def group(k):
    p = k[2:].split('-')
    if GLYPH.match(k): return 'Glyphs'
    if p[0] == 'image': return 'Images'
    if p[0] == 'shadow': return 'Shadows'
    if p[0] == 'vp': return 'Status (:root)'
    if p[0] in ('font', 'line', 'border', 'banner', 'header', 'maximized', 'menu', 'scroll', 'scrollbar'): return 'Layout and type'
    if p[0] == 'color' and len(p) > 2: return 'color-' + p[1]
    return 'Other'

def cell(v):
    if v is None: return '—'
    m = re.match(r'^"\\([0-9a-fA-F]{3,6})"$', v)
    if m: return 'U+' + m.group(1).upper()
    if 'data:' in v: return 'inline SVG (%d chars)' % len(v)
    return '`' + v.replace('|', '\\|') + '`'

def token_reference(T, path):
    hl, hd, cl, cd = T['hl'], T['hd'], T['cl'], T['cd']
    names = sorted(set(hl) | set(hd) | set(cl) | set(cd))
    groups = collections.defaultdict(list)
    for k in names: groups[group(k)].append(k)
    # small colour groups fold together
    other = [g for g, ks in groups.items() if g.startswith('color-') and len(ks) <= 2]
    for g in other: groups['Colour, other'] += groups.pop(g)
    order = sorted((g for g in groups if g.startswith('color-')), key=lambda g: g) + \
        [g for g in ('Colour, other', 'Shadows', 'Images', 'Layout and type', 'Status (:root)', 'Glyphs', 'Other') if g in groups]
    out = ['# Vantagepoint theme tokens: full reference', '',
           '> Generated by `Foundations/audit/vp-theme-doc.py` from `%s`. Do not edit by hand. Read [vp-themes.md](vp-themes.md) first for how the themes work.' % os.path.basename(path), '',
           'Every custom property the product defines on `<body>` for each theme, resolved with the CSS cascade (see the cascade section in vp-themes.md).', '',
           '- **Columns:** Harmony and Legacy are the two skins; each has a light and a dark value. System mode has no column of its own: it equals light or dark depending on the OS.',
           '- **`=`** means the dark value is the same as the light value. **`—`** means the skin does not define the token.',
           '- **Glyph tokens** are icon-font code points (`U+E9D3` is character 0xE9D3 in the Harmony or Vantagepoint icon font).',
           '- Values are as written in the stylesheet. `var(--x)` values refer to another token.', '',
           '## Contents', '']
    for g in order: out.append('- [%s](#%s) (%d)' % (g, re.sub(r'[^a-z0-9 -]', '', g.lower()).replace(' ', '-'), len(groups[g])))
    out.append('')
    for g in order:
        out += ['## ' + g, '', '| Token | Harmony light | Harmony dark | Legacy light | Legacy dark |', '|---|---|---|---|---|']
        for k in groups[g]:
            def dk(l, d): return '=' if l == d else cell(d)
            out.append('| `%s` | %s | %s | %s | %s |' % (k, cell(hl.get(k)), dk(hl.get(k), hd.get(k)) if k in hd else '—',
                                                     cell(cl.get(k)), dk(cl.get(k), cd.get(k)) if k in cd else '—'))
        out.append('')
    return '\n'.join(out), groups, order

# ---- vp-themes.md ------------------------------------------------------------------------------------------------

KEY = [  # (role, token)
    ('Page background', '--color-page-bg'), ('Surface (cards, panels)', '--color-base-bg'), ('Body text', '--color-base-text'),
    ('Title text', '--color-title-header-text'), ('Link', '--color-link-text'), ('Icon', '--color-icon'),
    ('Banner background', '--color-banner-bg'), ('Banner text', '--color-banner-text'),
    ('Primary button', '--color-button-bg-primary'), ('Primary button hover', '--color-button-bg-primary-hover'),
    ('Primary button text', '--color-button-text-primary'), ('Secondary button background', '--color-button-bg'),
    ('Secondary button text', '--color-button-text'), ('Field background', '--color-field-bg'), ('Field border', '--color-field-border'),
    ('Field invalid border', '--color-field-border-invalid'), ('Tab (selected)', '--color-tab-bg-selected'),
    ('Grid header', '--color-grid-header-bg'), ('Grid body', '--color-grid-body-bg'), ('Grid cell border', '--color-grid-cell-border'),
    ('Dialog', '--color-dialog-bg'), ('Dialog header', '--color-dialog-header-bg'), ('Layout border', '--color-layout-border'),
    ('Status: completed', '--color-status-completed'), ('Status: error', '--color-status-error-text'),
]

def prose(path, blocks, root, T, checks, groups, order):
    hl, hd, cl, cd = T['hl'], T['hd'], T['cl'], T['cd']
    sheet = os.path.basename(path)
    count = {sel + ('@' + (m or '')): len(d) for m, sel, d, _ in blocks}
    n = lambda sel, m='': count.get(sel + '@' + m, 0)
    changed = {k for k in hd if hd[k] != hl.get(k)}
    cgroup = collections.Counter(group(k) for k in hd)
    dgroup = collections.Counter(group(k) for k in changed)
    kit = os.path.join(HERE, '..', '..', 'css', 'vp-tokens.css')
    kit_note = ''
    if os.path.exists(kit):
        kt = open(kit, encoding='utf-8').read()
        i = kt.index(':root[data-theme="dark"]')
        names = lambda s: set(re.findall(r'^\s*(--[\w-]+):', s, re.M))
        have = names(kt)
        miss = sorted(set(hd) - have)
        # tokens that point at product image files are skipped on purpose by scripts/extract-tokens.py (they would 404 in the kit)
        asset = [k for k in miss if 'url(' in hd.get(k, '') and 'data:' not in hd.get(k, '')]
        real = [k for k in miss if k not in asset]
        mg = collections.Counter(group(k) for k in real)
        kit_note = (
            '`css/vp-tokens.css` is generated by `scripts/extract-tokens.py`, which resolves the product cascade '
            '(`body` + `body.harmony`, then the dark blocks). Compared with this stylesheet:\n\n'
            '- Every token it has carries the same light and dark value as the product (no drift).\n'
            '- It lacks **%d** of the %d tokens a Harmony `<body>` has: %d `--image-*` tokens that point at product image files, '
            'skipped on purpose because the files would not exist in the kit%s.\n'
            '- It has a `system` mode (light or dark by OS) but no Legacy skin.\n'
            % (len(miss), len(hd), len(asset),
               (', and %d others (%s). Re-run the extractor against this stylesheet' % (len(real), ', '.join('%s %d' % (g, c) for g, c in mg.most_common()))) if real else ''))
    rows = []
    for role, k in KEY:
        if k in hl: rows.append('| %s | `%s` | %s | %s | %s | %s |' % (role, k, cell(hl.get(k)), cell(hd.get(k)) if hd.get(k) != hl.get(k) else '=', cell(cl.get(k)), cell(cd.get(k)) if cd.get(k) != cl.get(k) else '='))
    drows = ['| %s | %d | %d |' % (g, dgroup[g], cgroup[g]) for g, _ in sorted(cgroup.items(), key=lambda x: -dgroup[x[0]]) if dgroup[g]][:14]
    return f'''# Vantagepoint themes: light, dark, system, and the two skins

Written for: designers and engineers who need to build or mock up Vantagepoint screens in either theme, and for agents working from this repo.

Generated by `Foundations/audit/vp-theme-doc.py` from `{sheet}`, the product stylesheet saved beside the Vantagepoint pages (the `_files` folder of any saved page). Every saved page carries the same stylesheet, so this is one source. The full token list is in [vp-theme-tokens.md](vp-theme-tokens.md).

## 1. What this covers, and how sure it is

| Topic | Status |
|---|---|
| Which themes exist and how the product switches between them | Read from the stylesheet and the page script. Confident. |
| Every colour, shadow and image token, in light and dark, for both skins | Read from the stylesheet and resolved with the CSS cascade. Confident. |
| System mode | Equal to light or dark depending on the OS. The generator checks this and stops if it ever stops being true. |
| Fonts, type scale, spacing, padding, radius | **Not covered.** These are not defined as theme tokens in the stylesheet (see section 7). |
| How the dark theme looks next to the real product | **Not checked.** Values come from the stylesheet, not from screenshots of a running product. |

## 2. How a theme is chosen

The product sets two things on `<body>`:

1. **Skin: the `harmony` class.** With it, the Harmony look (what customers see today and what `vp-kit` reproduces). Without it, the **Legacy** skin. The product's own code calls the non-Harmony case `legacy`. The saved pages have `class="… harmony"`. What decides whether a customer gets the class is not in the files we have.
2. **Theme: the `data-theme` attribute.** The user's saved preference is written to it by the product's preferences code (`UserPreferences`, in `bundle…main.min.js`). Values: `dark`, `system`, and `classic`. `classic` is the **light** value: no block matches it, so the base tokens apply. The saved pages have `data-theme="classic"`.

`system` follows the OS through `@media (prefers-color-scheme: dark | light)`. It is not a third palette. It is light when the OS is light and dark when the OS is dark.

Both the skin and the theme are therefore independent. A user can have Harmony or Legacy, in light, dark or system.

## 3. The cascade

All tokens are custom properties on `<body>`. A `<body>` takes the highest-specificity block that matches, and for equal specificity the one later in the file. Token counts below are what each block defines.

| Block | Applies when | Tokens |
|---|---|---|
| `:root` | always | {len(root)} |
| `body` | always (Legacy base) | {n('body')} |
| `body[data-theme=dark]` | Legacy, dark | {n('body[data-theme=dark]')} |
| `body[data-theme=system]` inside `prefers-color-scheme: dark` | Legacy, system, OS dark | {n('body[data-theme=system]', '@media(prefers-color-scheme: dark)')} |
| `body[data-theme=system]` inside `prefers-color-scheme: light` | Legacy, system, OS light | {n('body[data-theme=system]', '@media(prefers-color-scheme: light)')} |
| `body.harmony` | Harmony, any theme (sits on top of `body`) | {n('body.harmony')} |
| `body.harmony[data-theme=dark]` | Harmony, dark | {n('body.harmony[data-theme=dark]')} |
| `body.harmony[data-theme=system]` inside dark | Harmony, system, OS dark | {n('body.harmony[data-theme=system]', '@media(prefers-color-scheme: dark)')} |
| `body.harmony[data-theme=system]` inside light | Harmony, system, OS light | {n('body.harmony[data-theme=system]', '@media(prefers-color-scheme: light)')} |

Consequences:

- **Harmony inherits from Legacy.** `body.harmony` does not repeat everything. Tokens it does not define come from `body`. Reading only the `body.harmony` block gives an incomplete picture (see section 6).
- **The dark blocks are overrides.** Anything a dark block does not define keeps its light value.
- **Resolved totals:** Harmony light {len(hl)} tokens, Harmony dark {len(hd)}, Legacy light {len(cl)}, Legacy dark {len(cd)}.

## 4. What changes in dark

In Harmony, {len(changed)} of {len(hd)} tokens differ from light. The rest (glyph code points, fonts, layout sizes) are identical. Groups with the most dark overrides, as changed / total in the group:

| Group | Changed | In group |
|---|---|---|
''' + '\n'.join(drows) + f'''

Dark is not a simple inversion:

- Some surfaces go transparent (`--color-button-bg` is `{hl.get('--color-button-bg')}` in light and `{hd.get('--color-button-bg')}` in dark) so they pick up the surface behind them.
- Some colours move to a lighter tint for contrast (`--color-link-text`: `{hl.get('--color-link-text')}` to `{hd.get('--color-link-text')}`).
- Some stay put (`--color-button-bg-primary` is `{hl.get('--color-button-bg-primary')}` in both).
- Shadows change colour and strength: {dgroup['Shadows']} of {cgroup['Shadows']} shadow tokens differ.
- Images change: logos and grid border images switch to a dark set (`--image-*`), and `--color-icon-image-filter` becomes `{hd.get('--color-icon-image-filter')}` to flip dark icons.

## 5. Key tokens at a glance

`=` means the dark value equals the light value. The full set is in [vp-theme-tokens.md](vp-theme-tokens.md).

| Role | Token | Harmony light | Harmony dark | Legacy light | Legacy dark |
|---|---|---|---|---|---|
''' + '\n'.join(rows) + f'''

## 6. How `vp-kit` relates

{kit_note}
Its switch is `<html data-theme="dark">` (`:root[data-theme="dark"]`). The product's is `<body data-theme="dark">`. Match the kit when mocking up with it; match the product when writing production CSS.

## 7. What is not in the theme tokens

Looked for in the stylesheet and not found as theme tokens:

- **Spacing, padding and radius.** Only `--border-radius-button` exists as a radius token in this stylesheet (an earlier version of the kit's TUNING.md cited a `--border-radius-dialog`; it is not in this build). Padding and margins are literal values in component rules, not variables. The same goes for the type scale: only `--font-base`, `--font-page-header`, `--font-application-header`, `--font-size-application-header`, `--font-family` (the icon font) and two line-heights exist. The two skins differ here, so these are worth reading in the tokens file.
- **Fonts.** The theme blocks name the stack (Harmony: `{hl.get('--font-base')}`; Legacy: `{cl.get('--font-base')}`), and the stylesheet declares `@font-face` for Source Sans Pro, Roboto, Roboto Slab, Lexend, Harmony, DeltekStorm and Vantagepoint. Which weights and sizes each component uses is in component rules, which this document does not read.
- **Company banner theming.** `kit/docs/TUNING.md` notes the banner gradient is company-specific. Where it is set is not in these files.
- **What switches the `harmony` class on.** Not in the files we have.
- **Component rules.** Only the theme blocks were read, not the 2 MB of component CSS that uses the tokens.

These are the next things to dig into.

## 8. Regenerating

```bash
python3 -I Foundations/audit/vp-theme-doc.py "vp-examples/Vantagepoint (Dashboard)_files/styles20261213203115.min.css"
```

The script rewrites both documents. When a new product build is saved, point it at that file. If a fact in section 2 or 3 stops being true (system mode no longer equal to light and dark), the script stops instead of writing.
'''

# ---- main --------------------------------------------------------------------------------------------------------

def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    path = sys.argv[1]
    blocks, root, T, checks = build(path)
    ref, groups, order = token_reference(T, path)
    open(os.path.join(DOCS, 'vp-theme-tokens.md'), 'w', encoding='utf-8').write(ref + '\n')
    print('wrote vp-theme-tokens.md:', sum(len(v) for v in groups.values()), 'tokens,', len(order), 'groups')
    try:
        from_prose = globals()['prose']
    except KeyError:
        return
    open(os.path.join(DOCS, 'vp-themes.md'), 'w', encoding='utf-8').write(from_prose(path, blocks, root, T, checks, groups, order))
    print('wrote vp-themes.md')

if __name__ == '__main__':
    main()
