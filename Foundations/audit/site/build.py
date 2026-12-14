"""Build the foundations site (index.html + site.css + font) from data.json.
  python3 -I Foundations/audit/site/build.py [--data Foundations/reference/data.json] [--out Foundations/reference]
Normally driven by Foundations/audit/audit.py. Exits 2 if a hand-written statement no longer matches the data (see claims.py).
Every value on the page comes from data.json (stylesheet + rendered measurements) except the Figma snapshots and the
proposals, which are labelled as such."""
import os, sys, json, re, shutil, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import *
import s_color, s_type, s_space, s_size, s_shape, s_misc, claims

REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
DEFAULT_OUT = os.path.join(REPO, 'Foundations', 'reference')
SAFE = re.compile(r'^[^;{}<>]*$')   # token values written into a <style> block must not break out of it

def token_css(d):
    def block(sel, T):
        lines = [f'  {k}: {v};' for k, v in T.items() if (k.startswith(('--color-', '--shadow-', '--font-', '--border-radius'))) and SAFE.match(v) and 'url(' not in v]
        return f'{sel} {{\n' + '\n'.join(lines) + '\n}'
    return block('.vp', d['tokens']['harmonyLight']) + '\n' + block('[data-theme="dark"] .vp', d['tokens']['harmonyDark'])

def overview(d, sections):
    T, Z, S = d['type'], d['size'], d['space']
    count = lambda D, s: sum(r['status'] == s for r in D.values())
    rows = [[f'<a href="#{i}">{esc(t)}</a>', v] for i, t, v in sections]
    body = f'''<p><b>Short answer: clean enough to document honestly, not clean enough to call a system.</b> Colour and font families are real tokens.
Most other foundations are consistent <i>within</i> each component family but have no shared scale and no tokens, so this reference
documents what renders and labels every value with where it came from.</p>
<p>Across the {len(T) + len(Z) + len(S)} measured roles: {count(T, "widespread") + count(Z, "widespread") + count(S, "widespread")} widespread,
{count(T, "consistent") + count(Z, "consistent") + count(S, "consistent")} consistent on limited evidence,
{count(T, "mixed") + count(Z, "mixed") + count(S, "mixed")} mixed.</p>
{table(["Foundation", "Verdict"], rows)}
<p class="muted">The labels are defined in <a href="#method">Method</a>.</p>'''
    return section('overview', 'Overview', '', body)

def top(d, scope_txt):
    """One card: title and details, how to use the page, limits. The Labels table follows it."""
    return f'''<header class="snapshot" id="top"><h1>Vantagepoint foundations</h1>
<p class="lead">What the product actually does today, as input to your design decisions.</p>
<p class="meta"><span>Snapshot {esc(d["generated"])}</span><span>Build <code>{esc(d["stylesheet"]["file"])}</code></span><span>{len(d["pages"])} saved pages</span><span>{esc(scope_txt)}</span></p>
<p class="meta"><span>Related:</span><a href="../analysis/vp-foundations.md">Narrative analysis</a><a href="../analysis/vp-themes.md">Themes</a><a href="../analysis/design-system-foundations-benchmark.md">Benchmark</a></p>
<div id="about"><h2>How to use this reference</h2>
<p>This is a reference for what Vantagepoint's interface does today: its colour, type, spacing, sizing, shape, elevation, layering, motion and focus.
It was measured from the product's stylesheet and {len(d["pages"])} saved screens. It is not an official Deltek specification.</p>
<p>It is meant to support design decisions, not make them. When you are choosing a value, find the foundation you are working on and read the label
beside each value to see how strong the precedent is. A {badge("token")} is Vantagepoint's standard, a {badge("widespread")} value is an established pattern, and
{badge("mixed")} means Vantagepoint has no clear precedent. Treat that as input alongside your own judgement. If the product disagrees with this page, trust
the product. Labels are defined in <a href="#method">Method</a>.</p></div>
</header>'''

def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--data', help='data.json from summarize.py (default: <out>/data.json)')
    ap.add_argument('--out', default=DEFAULT_OUT, help='directory to write index.html, site.css and the font into')
    a = ap.parse_args()
    OUT = os.path.abspath(a.out); os.makedirs(OUT, exist_ok=True)
    d = json.load(open(a.data or os.path.join(OUT, 'data.json')))
    results = claims.run(d)
    scope_txt, _ = scope(d)
    parts = [('color', 'Colour', s_color), ('type', 'Typography', s_type), ('spacing', 'Spacing', s_space),
             ('sizing', 'Sizing and density', s_size), ('shape', 'Shape and elevation', s_shape)]
    html_parts, verdicts = [], []
    for id_, title, mod in parts:
        h = mod.render(d); html_parts.append(h)
        verdicts.append((id_, title, re.search(r'<p class="verdict">(.*?)</p>', h, re.S).group(1)))
    for fn, id_, title in ((s_misc.layout, 'layout', 'Layout and breakpoints'), (s_misc.layering, 'layering', 'Layering'),
                           (s_misc.motion, 'motion', 'Motion'), (s_misc.access, 'a11y', 'Focus and accessibility')):
        h = fn(d); html_parts.append(h); verdicts.append((id_, title, re.search(r'<p class="verdict">(.*?)</p>', h, re.S).group(1)))
    html_parts += [s_misc.method(d), s_misc.gaps(d, claims)]
    nav = ''.join(f'<a href="#{i}">{esc(t)}</a>' for i, t in [('about', 'How to use this reference'), ('overview', 'Overview')] + [(i, t) for i, t, _ in verdicts] + [('method', 'Method'), ('gaps', 'Not checked')])
    page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vantagepoint foundations (audit, {esc(d["generated"])})</title>
<link rel="stylesheet" href="site.css">
<style>
/* Real Vantagepoint Harmony tokens, generated from {esc(d["stylesheet"]["file"])} */
{token_css(d)}
</style></head>
<body class="vp"><div class="layout">
<nav class="toc" aria-label="Sections"><p class="toc__title">VP foundations</p>{nav}
<button type="button" class="theme-toggle" aria-pressed="false" onclick="var on=document.documentElement.dataset.theme==='dark';document.documentElement.dataset.theme=on?'':'dark';this.setAttribute('aria-pressed',String(!on))">Dark examples</button></nav>
<main>
{claims.banner(results)}
{top(d, scope_txt)}
{overview(d, verdicts)}
{"".join(html_parts)}
<footer class="muted">Generated by <code>Foundations/audit/</code> (<code>audit.py run</code>) from <code>data.json</code>. Do not edit by hand. Re-audit guide: <code>Foundations/audit/README.md</code>.</footer>
</main></div>
<script src="nav.js"></script></body></html>'''
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page)
    shutil.copy(os.path.join(HERE, 'site.css'), os.path.join(OUT, 'site.css'))
    shutil.copy(os.path.join(HERE, 'nav.js'), os.path.join(OUT, 'nav.js'))
    shutil.copy(os.path.join(HERE, '..', 'assets', 'Lexend-Variable.woff2'), os.path.join(OUT, 'Lexend-Variable.woff2'))
    bad = [(w, t) for w, t, ok in results if not ok]
    print(f'wrote {os.path.join(OUT, "index.html")} ({len(page) // 1024} KB); hand-written claims: {len(results) - len(bad)}/{len(results)} verified')
    for w, t in bad: print(f'  STALE [{w}] {t}')
    sys.exit(2 if bad else 0)

if __name__ == '__main__':
    main()
