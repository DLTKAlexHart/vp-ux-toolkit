from common import *
from s_type import bars

PROPOSED = [('--space-0-5', 2, '1–3 nudges'), ('--space-1', 4, '4, 5'), ('--space-1-5', 6, '6 (grid cell, input sides)'),
            ('--space-2', 8, '8, 9, 10 (button, action bar)'), ('--space-3', 12, '12, 14 (header, tab bar)'),
            ('--space-4', 16, '15, 16, 18 (panel inset and gap, dialog footer)'), ('--space-5', 20, '20 (tab content)'),
            ('--space-6', 24, '24, 25 (drawer)'), ('--space-8', 32, '30, 32 (field step)')]
FIGMA_SPACING = [2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 16, 17, 18, 20, 24, 25, 34]   # Figma "Spacing" collection, read 14 Dec 2026

def family(v):
    v = float(v)
    if v % 20 == 0: return 'both'
    if v % 4 == 0: return 'four'
    if v % 5 == 0: return 'five'
    return 'neither'

def demo(value):
    nums = [float(x) for x in str(value).replace('px', '').split() if x.replace('.', '').isdigit()]
    if not nums: return ''
    t, r = nums[0], nums[1] if len(nums) > 1 else nums[0]
    b, l = (nums[2], nums[3]) if len(nums) == 4 else (t, r)
    return f'<span class="padbox" style="padding:{t:g}px {r:g}px {b:g}px {l:g}px"><span></span></span>'

def render(d):
    sh, rend, S = d['sheet'], d['rendered'], d['space']
    vs = sh['varShare']
    pad = sorted(((k, n) for k, n in rend['padding'] if float(k) >= 1 and float(k) == int(float(k))), key=lambda kv: -kv[1])[:16]
    tot = sum(n for _, n in rend['padding']) or 1
    fam = {f: sum(n for k, n in rend['padding'] if family(k) == f) for f in ('four', 'five', 'both', 'neither')}
    rows_fit = [[esc(lbl), f'{g["n"]:,}', g['distinct'], f'{g["on4"]}%', f'{g["on5"]}%', f'{g["neither"]}%'] for lbl, g in
                (('Stylesheet padding', sh['spacing']['padding']), ('Stylesheet margin', sh['spacing']['margin']),
                 ('Stylesheet gap', sh['spacing']['gap']), ('Stylesheet padding in .harmony rules', sh['spacing']['paddingHarmony']))]
    padbars = ''.join(f'<div class="bar"><span class="bar__k">{esc(k)}px</span><span class="bar__track"><span class="bar__fill fam--{family(k)}" '
                      f'style="width:{100 * n / pad[0][1]:.1f}%"></span></span><span class="bar__n">{n}</span></div>' for k, n in pad)
    role_rows = [[demo(r['value']), f'{esc(r["label"])} {badge("inferred", "Role name is ours.")}', code(r['value']), badge(r['status']), evidence(r)]
                 for k, r in S.items()]
    lf, fs = d['forms']['labelToField'], d['forms']['fieldStep']
    lf_top = max(lf.items(), key=lambda kv: kv[1]); lf_n = sum(lf.values())
    steps = sorted(fs.items(), key=lambda kv: -kv[1])[:8]
    prop_rows = [[f'<span class="spacebar" style="width:{v}px"></span>', code(n), f'{v}px <span class="muted">({v / 10:g}rem)</span>', esc(rep), badge('proposed')] for n, v, rep in PROPOSED]
    intro = f'''<p><b>There are no spacing tokens.</b> {vs["padding"][0]} of {vs["padding"][1]:,} <code>padding</code>, {vs["margin"][0]} of {vs["margin"][1]}
<code>margin</code> and {vs["gap"][0]} of {vs["gap"][1]} <code>gap</code> declarations use <code>var()</code>. Every space is a literal, and the literals follow two
grids: an older 5px grid (5, 10, 15, 20) and a newer 4px grid (4, 8, 12, 16). The Harmony overrides lean to 4px but replaced only some rules.</p>'''
    body = f'''<h3>Two grids</h3>
<p>"On 4" = multiple of 4, "on 5" = multiple of 5; multiples of 20 count as both. Lengths in px after converting rem at 10px.</p>
{table(["Source", "Non-zero lengths", "Distinct", "On 4", "On 5", "Neither"], rows_fit)}
<div class="grid2"><div><h4>Rendered padding values</h4><p class="muted">Counted once per element type and first class, so one grid's 7,000 cells don't dominate.
<span class="key fam--four">4-grid</span> <span class="key fam--five">5-grid</span> <span class="key fam--both">both</span> <span class="key fam--neither">neither</span></p>{padbars}</div>
<div><h4>Share of rendered padding by grid</h4><div class="bars">{"".join(f'<div class="bar"><span class="bar__k">{lbl}</span><span class="bar__track"><span class="bar__fill fam--{f}" style="width:{100 * fam[f] / max(fam.values()):.1f}%"></span></span><span class="bar__n">{fam[f]} <span class="muted">({100 * fam[f] / tot:.0f}%)</span></span></div>' for lbl, f in (("4-grid only", "four"), ("5-grid only", "five"), ("both", "both"), ("neither", "neither")))}</div>
<p>"Neither" is mostly <b>6px</b> (the grid cell inset) and 1–3px nudges.</p></div></div>
<h3>Spacing by role, as rendered</h3>
<p>Each role is a set of elements picked by Vantagepoint's own class names; the blue box shows the measured padding to scale.</p>
{table(["To scale", "Role", "Value (px, T R B L)", "Status", "Evidence"], role_rows, "space")}
<h3>Forms</h3>
<ul><li><b>Label to field</b>: {lf_top[0]}px in {lf_top[1]} of {lf_n} measurements. The label's 16px line height carries the gap. {badge("widespread")}</li>
<li><b>Field to field</b> (vertical step in a column): {", ".join(f"{k}px ×{v}" for k, v in steps)}. No stack rule. {badge("mixed")} <span class="muted">Includes the Component Library's demo layouts, which inflate the spread.</span></li></ul>
<h3>Figma Spacing collection</h3>
<p>{len(FIGMA_SPACING)} values: {", ".join(map(str, FIGMA_SPACING))}. A catalogue of values seen in the kit (both grids plus nudges), not a scale.
<code>var(--space-17)</code> and <code>var(--space-25)</code> are cited as code syntax but exist nowhere. <span class="muted">Read 14 Dec 2026.</span></p>
<h3>Proposed scale {badge("proposed")}</h3>
<p>4px base with 2px and 6px half-steps, so the common values move by at most 2px. The largest visible change is 15 → 16.</p>
{table(["", "Token", "Value", "Absorbs (observed)", ""], prop_rows)}'''
    return section('spacing', 'Spacing', intro, body,
                   verdict=f'{badge("missing")} No tokens and two competing grids. Individual components are consistent with themselves ({sum(r["status"] == "widespread" for r in S.values())} of {len(S)} roles are widespread); the system is not.')
