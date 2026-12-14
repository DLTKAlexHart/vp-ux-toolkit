#!/usr/bin/env python3
"""Re-run the Vantagepoint foundations audit end to end.

  python3 -I Foundations/audit/audit.py check [PATH ...]      # validate the inputs only; changes nothing
  python3 -I Foundations/audit/audit.py run   [PATH ...]      # check, render, summarise, build the site

PATH is a saved page (.html) or a folder searched recursively for saved pages. Default: vp-examples/
Options for `run`:
  --out DIR         where data.json, index.html, site.css and the font are written (default Foundations/reference)
  --work DIR        scratch folder for per-page measurements (default: <tmp>/vp-audit)
  --stylesheet CSS  use this stylesheet instead of the one saved beside the pages
  --skip-render     reuse the measurements already in <work>/render (same pages, same stylesheet)
  --allow-mixed-builds   continue when the pages were saved from different product builds (not recommended)

Everything the audit needs from you is explained in Foundations/audit/README.md ("What you must provide").
Exit codes: 0 ok, 1 inputs or a step failed, 2 the site built but a hand-written statement is stale (see site/claims.py)."""
import os, sys, re, glob, json, shutil, hashlib, argparse, subprocess, tempfile, collections

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
DEFAULT_PAGES = os.path.join(REPO, 'vp-examples')
DEFAULT_OUT = os.path.join(REPO, 'Foundations', 'reference')
THEME_DOC = os.path.join(HERE, 'vp-theme-doc.py')
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')

def md5(path): return hashlib.md5(open(path, 'rb').read()).hexdigest()

def page_name(path):
    """Must match the naming in render.mjs, because that is the file the measurements are written to."""
    stem = os.path.basename(path)[:-5].replace('Vantagepoint (', '').replace(')', '')
    return re.sub(r'[^\w-]+', '_', stem, flags=re.ASCII)

def find_pages(paths):
    out = []
    for p in paths or [DEFAULT_PAGES]:
        p = os.path.abspath(p)
        if os.path.isdir(p):
            for root, dirs, files in os.walk(p):
                dirs[:] = sorted(x for x in dirs if not x.endswith('_files'))   # never descend into a saved page's assets
                out += [os.path.join(root, f) for f in sorted(files) if f.endswith('.html') and not f.startswith('saved_resource')]
        elif p.endswith('.html'):
            out.append(p)
    return out

def stylesheet_of(page):
    found = sorted(glob.glob(os.path.join(page[:-5] + '_files', 'styles*.min.css')))
    return found[-1] if found else None

def body_attrs(page):
    """Skin and theme as written in the saved HTML (the render records the real values; this is an early warning)."""
    head = open(page, encoding='utf-8', errors='replace').read()
    m = re.search(r'<body\b([^>]*)>', head, re.I | re.S)
    if not m: return None, None
    cls = re.search(r'class\s*=\s*"([^"]*)"', m.group(1)); th = re.search(r'data-theme\s*=\s*"([^"]*)"', m.group(1))
    return (cls.group(1) if cls else ''), (th.group(1) if th else '')

def check(pages, stylesheet=None, allow_mixed=False):
    """Returns (errors, warnings, info, css_path). Prints nothing."""
    E, W, I = [], [], []
    if not pages: E.append('No saved pages found. Give a .html file or a folder of saved pages (see README: "What you must provide").')
    if not os.path.exists(THEME_DOC): E.append(f'Missing {THEME_DOC} (reads the theme tokens; it is part of this repo).')
    try:
        v = subprocess.run(['node', '--version'], capture_output=True, text=True).stdout.strip()
        if int(v.lstrip('v').split('.')[0]) < 22: E.append(f'Node {v} is too old; render.mjs needs Node 22+ (global WebSocket).')
        else: I.append(f'node {v}')
    except Exception: E.append('node is not installed or not on PATH.')
    cdp = False
    try:
        import urllib.request
        cdp = urllib.request.urlopen(f'http://localhost:{os.environ.get("CDP_PORT", "9222")}/json/version', timeout=1).status == 200
    except Exception: pass
    if cdp: I.append('Chrome already listening on the CDP port; it will be reused.')
    elif os.path.exists(CHROME): I.append('Chrome found; the renderer will launch it headless.')
    else: E.append(f'Chrome not found at "{CHROME}". Install Chrome or set CHROME=/path/to/chrome.')

    names, sheets, skins = collections.defaultdict(list), {}, []
    for pg in pages:
        names[page_name(pg)].append(pg)
        if not os.path.isdir(pg[:-5] + '_files'): E.append(f'{rel(pg)}: no "{os.path.basename(pg[:-5])}_files" folder beside it. Save with "Webpage, Complete", not "HTML only".'); continue
        css = stylesheet_of(pg)
        if not css: E.append(f'{rel(pg)}: its _files folder has no styles*.min.css. The page was not saved from the product, or was saved before it finished loading.')
        else: sheets[pg] = css
        cls, th = body_attrs(pg)
        if cls is None: W.append(f'{rel(pg)}: could not read the <body> tag; skin and theme will be taken from the render.')
        else: skins.append(('harmony' in cls.split(), th))
    for n, ps in names.items():
        if len(ps) > 1: E.append(f'Two pages would write the same measurement file "{n}.json": ' + ', '.join(rel(p) for p in ps) + '. Rename one.')
    if skins:
        harm = sum(h for h, _ in skins); themes = collections.Counter(t or 'none' for _, t in skins)
        if harm != len(skins): W.append(f'{len(skins) - harm} of {len(skins)} pages are not the Harmony skin. Measurements will mix skins; the site says so but the roles are defined for Harmony.')
        if set(themes) != {'classic'}: W.append(f'Page themes: {dict(themes)}. The audit and site assume the light theme ("classic").')
    css_path = os.path.abspath(stylesheet) if stylesheet else None
    if css_path and not os.path.exists(css_path): E.append(f'--stylesheet {stylesheet} does not exist.')
    elif sheets:
        by = collections.Counter(md5(c) for c in set(sheets.values()))
        if len(by) > 1:
            (W if (allow_mixed or css_path) else E).append(f'The pages carry {len(by)} different stylesheets (product builds): ' +
                ', '.join(sorted({os.path.basename(c) for c in sheets.values()})) + '. Save every page again from one build, or pass --stylesheet and --allow-mixed-builds.')
        if not css_path:
            common = collections.Counter(sheets.values()).most_common(1)[0][0]
            css_path = common
    if css_path: I.append(f'stylesheet {os.path.basename(css_path)} (md5 {md5(css_path)[:12]})')
    lib = sum('Component Library' in os.path.basename(p) for p in pages)
    I.append(f'{len(pages)} pages: {len(pages) - lib} product screens, {lib} component-library pages')
    if 0 < len(pages) < 3: W.append('Fewer than 3 pages: no role can reach "widespread" (it needs 3 pages), so every status will read "consistent" or "mixed".')
    elif 0 < len(pages) < 10: W.append('Few pages: coverage of components will be thin; see README "How many pages do I need?".')
    return E, W, I, css_path

def rel(p):
    try: return os.path.relpath(p, REPO)
    except ValueError: return p

def show(E, W, I):
    for i in I: print('  ok  ', i)
    for w in W: print('  WARN', w)
    for e in E: print('  FAIL', e)

def sh(cmd, **kw):
    print('  $', ' '.join(rel(c) if os.path.isabs(c) else c for c in cmd))
    return subprocess.run(cmd, **kw).returncode

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('command', choices=['check', 'run'])
    ap.add_argument('paths', nargs='*')
    ap.add_argument('--out', default=DEFAULT_OUT); ap.add_argument('--work', default=os.path.join(tempfile.gettempdir(), 'vp-audit'))
    ap.add_argument('--stylesheet'); ap.add_argument('--skip-render', action='store_true'); ap.add_argument('--allow-mixed-builds', action='store_true')
    a = ap.parse_args()

    pages = find_pages(a.paths)
    print('1. Checking inputs')
    E, W, I, css = check(pages, a.stylesheet, a.allow_mixed_builds)
    show(E, W, I)
    if E: print('\nInputs are not usable. Fix the FAIL lines above.'); return 1
    if a.command == 'check': print('\nInputs look usable.' + (' (Warnings above do not block a run.)' if W else '')); return 0

    render_dir = os.path.join(os.path.abspath(a.work), 'render'); out = os.path.abspath(a.out); os.makedirs(out, exist_ok=True)
    if a.skip_render:
        have = len(glob.glob(os.path.join(render_dir, '*.json')))
        print(f'2. Skipping render; reusing {have} measurements in {render_dir}')
        if have != len(pages): print(f'FAIL: {have} measurements but {len(pages)} pages. Run without --skip-render.'); return 1
    else:
        print(f'2. Rendering {len(pages)} pages in headless Chrome (about {max(1, len(pages) * 3 // 60)} min)')
        shutil.rmtree(render_dir, ignore_errors=True); os.makedirs(render_dir)     # stale pages must never leak into a new run
        if sh(['node', os.path.join(HERE, 'render.mjs'), render_dir] + pages): print('FAIL: render.mjs reported a problem (see above, e.g. "Lexend did not load").'); return 1
        got = len(glob.glob(os.path.join(render_dir, '*.json')))
        if got != len(pages): print(f'FAIL: {got} measurements for {len(pages)} pages.'); return 1

    print('3. Summarising measurements and the stylesheet')
    data = os.path.join(out, 'data.json')
    if sh([sys.executable, '-I', os.path.join(HERE, 'summarize.py'), render_dir, css, data], stdout=subprocess.DEVNULL): print('FAIL: summarize.py'); return 1
    d = json.load(open(data))
    cnt = collections.Counter(r['status'] for sect in ('type', 'size', 'radius', 'space') for r in d[sect].values())
    print(f'   roles measured: {sum(cnt.values())} ({dict(cnt)}); pages {len(d["pages"])}')
    harm = sum('harmony' in p['bodyClass'].split() for p in d['pages']); themes = {p['theme'] for p in d['pages']}
    if harm != len(d['pages']) or themes != {'classic'}: print(f'   WARN rendered pages: {harm} Harmony of {len(d["pages"])}, themes {sorted(themes)}')

    print('4. Building the site')
    rc = sh([sys.executable, '-I', os.path.join(HERE, 'site', 'build.py'), '--data', data, '--out', out])
    if rc == 2: print('\nBuilt, but hand-written statements are stale (listed above). Fix site/*.py text, or site/claims.py, then rerun step 4.'); return 2
    if rc: print('FAIL: build.py'); return 1
    print(f'\nDone. Open {rel(os.path.join(out, "index.html"))} (any static server or file://).')
    return 0

if __name__ == '__main__':
    sys.exit(main())
