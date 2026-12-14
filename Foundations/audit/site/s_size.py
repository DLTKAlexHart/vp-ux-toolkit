from common import *
from s_type import bars

LADDER = [('--size-control-sm', 24, 20, '23 grid pill, 24 tab, 24 multiselect, 25 jQuery button'),
          ('--size-control-md', 32, 28, '26 dropdown, 28 text input, 32 button'),
          ('--size-control-lg', 40, 36, '42 page add button, 40 title bars'),
          ('--size-row', 32, 28, '31 / 33 grid body rows'), ('--size-row-header', 36, 32, '36 header, 35 filter, 34 totals')]

def render(d):
    Z, rend, hl = d['size'], d['rendered'], d['tokens']['harmonyLight']
    peak = max(r['value'] for r in Z.values())
    rows = []
    for k, r in sorted(Z.items(), key=lambda kv: kv[1]['value']):
        rows.append([f'<span class="hbar" style="height:{r["value"]}px"></span>', f'{esc(r["label"])} {badge("inferred", "Role name is ours.")}',
                     f'<b>{r["value"]}px</b>', badge(r['status']), evidence(r)])
    icons = sorted(((k, n) for k, n in rend['iconSize'] if k.endswith('px') and float(k[:-2]) >= 6), key=lambda kv: float(kv[0][:-2]))
    shell = [('Banner height', '--banner-height'), ('Navigation rail width', '--nav-menu-width'), ('Header padding', '--header-padding'), ('Maximized padding', '--maximized-padding'), ('Scrollbar width', '--scroll-width')]
    shell_rows = [[esc(l), code(k), code(hl.get(k, '—')), code(d['tokens']['legacyLight'].get(k, '—')), badge('token')] for l, k in shell if k in hl]
    lad = [[code(n), f'{v}px', f'{c}px', esc(rep), badge('proposed')] for n, v, c, rep in LADDER]
    btn = [Z[k]['value'] for k in ('grid-pill', 'tab', 'button', 'action', 'page-add') if k in Z]
    intro = f'''<p>No control height, row height or icon size is a token. The only size tokens are the app-shell dimensions below. Heights here are
measured boxes, so they include borders.</p>'''
    body = f'''<h3>Control heights, as rendered</h3>
{table(["To scale", "Role", "Height", "Status", "Evidence"], rows, "sizes")}
<ul><li><b>Clickable controls come in {len(set(btn))} heights</b> ({", ".join(f"{v}px" for v in sorted(set(btn)))}) across buttons, actions, pills and tabs.
Each family is consistent with itself; the families don't share a ladder.</li>
<li><b>Fields don't match the buttons beside them</b>: text inputs {Z["input-text"]["value"]}px, dropdowns {Z["input-drop"]["value"]}px, buttons {Z["button"]["value"]}px.</li>
<li><b>Grid row height is emergent</b>: 6px cell padding + <code>line-height: normal</code> + the tallest cell content. The same grid renders
{", ".join(f"{v}px ×{n}" for v, n in Z["grid-row"]["dist"][:3])}.</li>
<li><b>No density mode</b>: no class, variable or query changes control or row sizes.</li></ul>
<h3>App shell sizes {badge("token")}</h3>{table(["Size", "Token", "Harmony", "Legacy", "Provenance"], shell_rows)}
<h3>Icons</h3><p>The Harmony icon font renders at {len(icons)} sizes. No icon-size token. {badge("mixed")}</p>{bars(icons)}
<h3>Proposed ladder, with density {badge("proposed")}</h3>
<p>One ladder for every control, and a compact mode that rewrites it, as SAP and Salesforce do. Values chosen to match the
dominant measured sizes (32 button, 24 tab, 36 header).</p>{table(["Token", "Default", "Compact", "Absorbs (observed)", ""], lad)}'''
    return section('sizing', 'Sizing and density', intro, body,
                   verdict=f'{badge("mixed")} Each control family is consistent, but there is no shared ladder and no density mode. Only the shell is tokenised.')
