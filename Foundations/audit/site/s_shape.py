from common import *
from s_type import bars

SHADOWS = ['--shadow-tile', '--shadow-image', '--shadow-thumb', '--shadow-tab', '--shadow-nav', '--shadow-dialog', '--shadow-nav-toolbar',
           '--shadow-side-toolbar', '--shadow-popup', '--shadow-tooltip', '--shadow-drop-target', '--shadow-focus']
RADII = [('--radius-sm', 2, 'checkbox'), ('--radius-control', 4, 'inputs, tabs'), ('--radius-md', 8, 'buttons, panels, menus (= --border-radius-button)'),
         ('--radius-lg', 12, 'overlays and dialogs (dialogs are 4 today)'), ('--radius-full', 9999, 'pills, toggles, radios (pills are 12 today)')]

def shadow_box(v):
    if not v: return ''
    prop = 'filter' if 'drop-shadow' in v else 'box-shadow'
    return f'<span class="shbox" style="{prop}:{esc(v)}"></span>'

def render(d):
    Rr, rend, sh = d['radius'], d['rendered'], d['sheet']
    hl, hd = d['tokens']['harmonyLight'], d['tokens']['harmonyDark']
    rows = []
    for k, r in sorted(Rr.items(), key=lambda kv: float(kv[1]['value'].rstrip('px%'))):
        rows.append([f'<span class="rbox" style="border-radius:{esc(r["value"])}"></span>', f'{esc(r["label"])} {badge("inferred", "Role name is ours.")}',
                     code(r['value']), badge(r['status']), evidence(r)])
    btn_tok = hl.get('--border-radius-button'); btn_leg = d['tokens']['legacyLight'].get('--border-radius-button')
    allr = sorted(((k, n) for k, n in rend['radius'] if k.endswith('px')), key=lambda kv: -kv[1])[:12]
    bw = [(k, n) for k, n in sh['borderWidth']][:8]
    shrows = [[f'<div class="shcell">{shadow_box(resolve(hl, hl.get(k)))}</div>', f'<div class="shcell shcell--dark">{shadow_box(resolve(hd, hd.get(k)))}</div>',
               code(k), code(hl.get(k)), ('' if hl.get(k) == hd.get(k) else code(hd.get(k))), badge('token')] for k in SHADOWS if k in hl]
    lit = sh['varShare']['box-shadow']
    prop = [[f'<span class="rbox" style="border-radius:{v}px"></span>', code(n), f'{v}px', esc(u), badge('proposed')] for n, v, u in RADII]
    body = f'''<h3>Radius by role, as rendered</h3>
<p>One radius token exists: <code>--border-radius-button</code> = {code(btn_tok)} Harmony, {code(btn_leg)} Legacy {badge("token")}. Every other radius is a literal.</p>
{table(["Shape", "Role", "Radius", "Status", "Evidence"], rows)}
<p>The pattern is close to the benchmark (4 for fields, 8 for buttons and containers, a pill for chips). Exceptions: dialogs are
{Rr["dialog"]["value"]} while other overlays are 8px; the workspace card is {Rr["workspace"]["value"]}, which fits no scale.</p>
<div class="grid2"><div><h4>All rendered radii (per element class)</h4>{bars(allr)}</div>
<div><h4>Border widths in the stylesheet</h4>{bars(bw)}<p class="muted">1px is the stroke; 2px marks selection; 6px is the brand top line on the workspace card. No tokens.</p></div></div>
<h3>Proposed radius roles {badge("proposed")}</h3>{table(["", "Token", "Value", "Use", ""], prop)}
<h3 id="elevation">Elevation {badge("token")} for 12 shadows</h3>
<p>{lit[0]} of {lit[1]} <code>box-shadow</code> declarations read a token. The tokens are named by component, not by level, and two use
<code>filter: drop-shadow()</code> instead of <code>box-shadow</code>. Previews below are painted with the real values on the light and dark surfaces.</p>
{table(["Light", "Dark", "Token", "Light value", "Dark value (if different)", ""], shrows, "shadows")}
<p>Gaps: no ordering of levels (a tooltip's three stacked drop-shadows read as heavy as a dialog's); {lit[1] - lit[0]} literal shadows remain;
{sum(1 for k in SHADOWS if hl.get(k) != hd.get(k))} of {len(SHADOWS)} change in dark, so the rest cast a light-theme shadow on dark surfaces. {badge("mixed")}</p>'''
    intro = '<p>Radius, borders and shadows. Radius and border width are literals apart from the button radius; shadows are half tokenised.</p>'
    return section('shape', 'Shape and elevation', intro, body,
                   verdict=f'{badge("widespread")} radius roles are clean in practice (4 / 8 / pill) · {badge("token")} 12 shadows, but no levels')
