from common import *
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import roles

def layout(d):
    sh, hl = d['sheet'], d['tokens']['harmonyLight']
    media = [[code(q), n] for q, n in sh['media']]
    body = f'''<h3>App shell {badge("token")} for two sizes, literals for the rest</h3>
<div class="shell"><div class="shell__banner">Banner {esc(hl.get("--banner-height"))} <code>--banner-height</code></div>
<div class="shell__row"><div class="shell__rail">Rail {esc(hl.get("--nav-menu-width"))}<br><code>--nav-menu-width</code></div>
<div class="shell__main">Workspace · fluid · <code>calc(100vw − rail − drawer − 2 × 16px)</code><br><span class="muted">22px top radius, 6px top line</span></div>
<div class="shell__drawer">Context drawer<br>540px <span class="muted">(literal)</span></div></div></div>
<p>The pinned navigation (250px), drawer (540px) and shell gutter (16px) are repeated literals inside <code>calc()</code>. {badge("mixed")}</p>
<h3>Columns {badge("missing")}</h3>
<p>No column grid or gutter token. Pages mix percentage flex classes (<code>flex-20</code> … <code>flex-100</code>), Bootstrap 3
(<code>container-fluid</code>, <code>col-sm-N</code>) and Gridstack (dashboards).</p>
<h3>Breakpoints {badge("missing")}</h3><p>Every width and container query in the stylesheet:</p>{table(["Query", "Rules"], media)}
<p>Only the 1280px queries change behaviour (pinning the context toolbar). Nothing changes type, spacing or density with width.</p>'''
    return section('layout', 'Layout and breakpoints', '<p>Regions are fixed; there is no grid inside them.</p>', body,
                   verdict=f'{badge("mixed")} Shell partly tokenised; no column grid, no breakpoint system.')

def layering(d):
    z = d['sheet']['zIndex']
    body = f'''<p>{d["sheet"]["zDecls"]} <code>z-index</code> declarations, {len(z)} distinct values, none tokenised:</p>
<p class="zlist">{" ".join(f"<code>{v}</code>" for v in z)}</p>
<p>Values climb in leaps (9999 → 10000 → 10006, 100000 → 200001), the shape of a stack where each new overlay must beat the last.</p>'''
    return section('layering', 'Layering (z-index)', '', body, verdict=f'{badge("missing")} No named layers.')

def motion(d):
    sh = d['sheet']
    tr = [[code(v), n] for v, n in sh['transitions'][:12]]
    body = f'''<p>Durations in use: {", ".join(f"<code>{x}</code>" for x in sh["durations"])}.</p>
{table(["Most common transitions", "Uses"], tr)}
<p><code>prefers-reduced-motion</code>: <b>{sh["reducedMotion"]}</b> rules. {badge("missing")}</p>'''
    return section('motion', 'Motion', '', body, verdict=f'{badge("missing")} No duration or easing tokens; no reduced-motion support.')

def access(d):
    sh, Z, hl, rend = d['sheet'], d['size'], d['tokens']['harmonyLight'], d['rendered']
    use = sh['shadowFocusUse']
    small = [(k, n) for k, n in rend['fontSize'] if k.endswith('px') and 6 <= float(k[:-2]) < 12]
    under = [(Z[k]['label'], Z[k]['value']) for k in ('radio', 'checkbox', 'grid-pill') if k in Z and Z[k]['value'] < 24]
    body = f'''<table class="ref"><tbody>
<tr><th>Focus ring</th><td><code>--shadow-focus</code> = {code(hl.get("--shadow-focus"))}, Harmony only, used by {len(use)} rule{"s" if len(use) != 1 else ""}{", all checkboxes" if use and all("checkbox" in u for u in use) else ""}. {badge("token")}
The ring is a translucent blue; on white that is a pale tint, unlikely to reach 3:1 <span class="muted">(inferred from the value, not measured on screen)</span>.</td></tr>
<tr><th>Outlines removed</th><td>{sh["outlineOff"]} <code>outline: none / 0</code>; {sh["focusRules"]} <code>:focus</code> rules, {sh["focusVisible"]} <code>:focus-visible</code>.</td></tr>
<tr><th>Targets under 24px</th><td>{", ".join(f"{esc(l)} {v}px" for l, v in under)}. WCAG 2.5.8 (AA) allows these only with 24px of clear spacing; checkboxes usually pass through their label.</td></tr>
<tr><th>Text under 12px</th><td>{", ".join(f"{k} ×{n}" for k, n in small)} rendered elements.</td></tr>
<tr><th>Forced colours / contrast prefs</th><td>{sh["forcedColors"]} <code>forced-colors</code> rules.</td></tr></tbody></table>'''
    return section('a11y', 'Focus and accessibility', '', body, verdict=f'{badge("mixed")} A focus token exists but is used in {len(use)} place{"s" if len(use) != 1 else ""}, and its ring is likely too faint (inferred from the value).')

def method(d):
    th = d['thresholds']
    import inspect
    defs = lambda D: ''.join(f'<li><b>{esc(v[0])}</b>: <code>{esc(inspect.getsource(v[1]).strip().split("lambda e:", 1)[-1].rsplit("),", 1)[0].strip())}</code></li>' for k, v in D.items())
    harm = sum('harmony' in p['bodyClass'] for p in d['pages'])
    body = f'''<ol><li><b>Tokens</b> are read from the stylesheet's theme blocks with the cascade resolved (<code>Foundations/audit/vp-theme-doc.py</code>):
light, dark and system for Harmony and Legacy. A value marked {badge("token")} is a custom property that exists in the file.</li>
<li><b>Stylesheet statistics</b>: every declaration of {d["sheet"]["rules"]:,} rules parsed; rem converted at 10px.</li>
<li><b>Rendered measurements</b>: {len(d["pages"])} saved pages ({harm} with <code>body.harmony</code>, all <code>data-theme="{d["pages"][0]["theme"]}"</code>) opened in headless
Chrome at 1600×1000, page scripts off, network blocked, Lexend injected from <code>fonts/</code> because the saved pages lack the product's font file.
{sum(p["elements"] for p in d["pages"]):,} visible elements recorded with computed styles.</li>
<li><b>Roles</b>: each pattern is a predicate on Vantagepoint's own class names (<code>Foundations/audit/roles.py</code>). The role <i>names</i> are ours, hence {badge("inferred")}.</li>
<li><b>Status</b> is computed per role: {badge("widespread")} if one value covers ≥{th["share"]:.0%} of the role's elements on ≥{th["pages"]} pages;
{badge("consistent")} if ≥{th["share"]:.0%} on fewer pages; otherwise {badge("mixed")}.</li>
<li><b>Proposals</b> {badge("proposed")} are ours, anchored to the dominant measured values.</li></ol>
<p>Regenerate: <code>python3 -I Foundations/audit/audit.py run</code> (checks the saved pages, renders them, summarises, builds this page).
Inputs and options: <code>Foundations/audit/README.md</code>.</p>
<p>The exact rule behind every role (predicates over each element's tag <code>t</code>, classes <code>c</code> and ancestors <code>anc</code>, copied from <code>roles.py</code>):</p>
<details><summary>Type roles</summary><ul>{defs(roles.TYPE)}</ul></details><details><summary>Size roles</summary><ul>{defs(roles.SIZE)}</ul></details>
<details><summary>Radius roles</summary><ul>{defs(roles.RADIUS)}</ul></details><details><summary>Spacing roles</summary><ul>{defs(roles.SPACE)}</ul></details>'''
    return section('method', 'How the patterns were determined', '', body)

def gaps(d, claims):
    scope_txt, all_default = scope(d)
    others = '' if all_default else ' <b>Some pages differ from the default scope; measurements mix skins or themes.</b>'
    unchecked = ''.join(f'<li>{esc(t)} <span class="muted">({esc(w)})</span></li>' for w, t in claims.UNCHECKED)
    body = f'''<ul><li><b>Scope</b>: every measured page is {esc(scope_txt)}; other skins and themes were not rendered. Colour and shadow tables still show dark and Legacy values from the stylesheet.{others}</li>
<li><b>Script-driven states</b> (open menus, hover, focus, validation) and screens outside these pages.</li>
<li><b>The product's own Lexend file</b>: measurements use the package's copy.</li>
<li><b>Narrow windows</b>: every page was measured at 1600px.</li>
<li><b>Sizes set from JavaScript</b> (the bundle mentions <code>rowHeight</code>) were not traced.</li>
<li><b>Figma comparisons</b> are a dated snapshot and are not regenerated by the build.</li></ul>
<h3>Hand-written statements</h3>
<p>Most prose on this page is generated. These sentences were written by hand against this snapshot and are <b>not</b> re-verified by the build; re-read them after every regeneration.</p>
<ul>{unchecked}</ul>'''
    return section('gaps', 'Not checked', '', body)
