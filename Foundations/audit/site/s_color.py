from common import *

KEY = [  # (role, token) — our selection of the roles a designer reaches for first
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
SURF = '--color-base-bg'
PAIRS = [  # (label, text token, background token, kind) — text 4.5:1, non-text 3:1 (WCAG 1.4.3 / 1.4.11)
    ('Body text on surface', '--color-base-text', '--color-base-bg', 'text'),
    ('Body text on page', '--color-base-text', '--color-page-bg', 'text'),
    ('Title text on page', '--color-title-header-text', '--color-page-bg', 'text'),
    ('Link on surface', '--color-link-text', '--color-base-bg', 'text'),
    ('Primary button text', '--color-button-text-primary', '--color-button-bg-primary', 'text'),
    ('Secondary button text', '--color-button-text', '--color-button-bg', 'text'),
    ('Banner text', '--color-banner-text', '--color-banner-bg', 'text'),
    ('Error text on surface', '--color-status-error-text', '--color-base-bg', 'text'),
    ('Field border on field', '--color-field-border', '--color-field-bg', 'ui'),
    ('Field border on surface', '--color-field-border', '--color-base-bg', 'ui'),
    ('Grid cell border on grid', '--color-grid-cell-border', '--color-grid-body-bg', 'ui'),
    ('Icon on surface', '--color-icon', '--color-base-bg', 'ui'),
]

def sw(v):
    """A swatch that paints the literal resolved value (works for gradients too)."""
    return f'<span class="sw" style="background:{esc(v)}"></span>' if v else '<span class="sw sw--none">—</span>'

def ratio_cell(t, b, kind, surface):
    """Translucent backgrounds are composited on the theme's own surface (--color-base-bg), not on white."""
    ft, fb, fs = parse_color(t), parse_color(b), parse_color(surface)
    if not ft or not fb or not fs: return '<span class="muted">n/a</span>'
    if fb[3] < 1: fb = over(fb, fs)
    r = contrast(ft, fb); need = 4.5 if kind == 'text' else 3.0
    ok = 'pass' if r >= need else 'fail'
    return f'<span class="ratio ratio--{ok}">{r:.2f}:1</span>'

def render(d):
    hl, hd = d['tokens']['harmonyLight'], d['tokens']['harmonyDark']
    L = lambda k: resolve(hl, hl.get(k)); D = lambda k: resolve(hd, hd.get(k))
    cols = sorted(k for k in hl if k.startswith('--color-'))
    changed = [k for k in cols if L(k) != D(k)]
    use, tot = zip(*(d['sheet']['varShare'][p] for p in ('color', 'background-color', 'border-color')))
    intro = f'''<p>Colour is Vantagepoint's one fully tokenised foundation. The Harmony skin defines <b>{len(cols)}</b> colour tokens on
<code>body.harmony</code>; <code>body[data-theme=dark]</code> overrides <b>{len(changed)}</b> of them, and <code>data-theme=system</code> follows the
OS (verified identical to light or dark). {sum(use):,} of {sum(tot):,} colour declarations ({sum(use)/sum(tot):.0%}) read a token; the rest are literals.
Full mechanism and the Legacy skin: <a href="../analysis/vp-themes.md">vp-themes.md</a>. Every value below is read from the stylesheet.</p>'''
    key_rows = [[esc(role), code(k), f'{sw(L(k))} {code(L(k))}', f'{sw(D(k))} {code(D(k))}' + (' <span class="muted">same</span>' if L(k) == D(k) else ''), badge('token')]
                for role, k in KEY if k in hl]
    pair_rows = [[esc(lbl), f'{code(t)} on {code(b)}', 'Text 4.5:1' if kind == 'text' else 'UI 3:1',
                  f'<span class="pair" style="color:{esc(L(t))};background:{esc(L(b))}">Aa</span> {ratio_cell(L(t), L(b), kind, L(SURF))}',
                  f'<span class="pair" style="color:{esc(D(t))};background:{esc(D(b))}">Aa</span> {ratio_cell(D(t), D(b), kind, D(SURF))}']
                 for lbl, t, b, kind in PAIRS if t in hl and b in hl]
    def fails(get):
        out = []
        for lbl, t, bb, kind in PAIRS:
            ft, fb, fs = parse_color(get(t)), parse_color(get(bb)), parse_color(get(SURF))
            if not (ft and fb and fs): continue
            if fb[3] < 1: fb = over(fb, fs)
            if contrast(ft, fb) < (4.5 if kind == 'text' else 3.0): out.append(lbl)
        return out
    fl, fd = fails(L), fails(D)
    fail_note = f'<p><b>Below threshold</b>, light: {esc(", ".join(fl)) or "none"}. Dark: {esc(", ".join(fd)) or "none"}.</p>'
    groups = {}
    for k in cols: groups.setdefault(k.split('-')[3] if len(k.split('-')) > 3 else 'other', []).append(k)
    det = ''
    for g, ks in sorted(groups.items()):
        rows = [[code(k), f'{sw(L(k))} {code(L(k))}', f'{sw(D(k))} {code(D(k))}', '●' if k in changed else '']
                for k in ks]
        det += f'<details><summary><b>{esc(g)}</b> <span class="muted">{len(ks)} tokens, {sum(k in changed for k in ks)} change in dark</span></summary>{table(["Token", "Light", "Dark", "Changes"], rows, "compact")}</details>'
    body = f'''<h3>Core roles {badge("inferred", "The selection and role names are ours; the tokens and values are Vantagepoint's.")}</h3>
{table(["Role", "Token", "Harmony light", "Harmony dark", "Provenance"], key_rows)}
<h3>Contrast of common pairs {badge("inferred", "Which text sits on which background is our pairing by token name, not a rule in the product.")}</h3>
<p>Computed from the token values (WCAG relative luminance; a translucent background is composited on that theme's surface,
<code>--color-base-bg</code>, and translucent text on its background). A failing pair is only a
problem where the product actually puts that text on that background, which this table does not prove.</p>
{table(["Pair", "Tokens", "Needs", "Light", "Dark"], pair_rows)}{fail_note}
<h3>All {len(cols)} colour tokens {badge("token")}</h3>
<p class="muted">Grouped by the second word of the name. ● = the dark theme overrides it.</p>{det}'''
    return section('color', 'Colour', intro, body,
                   verdict=f'{badge("token")} Clean. Tokenised, themed and generated here straight from the stylesheet.')
