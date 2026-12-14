"""Summarise rendered pages + the stylesheet into one data file for the foundations site.
  python3 -I Foundations/audit/summarize.py <renderDir> <stylesheet.css> <out.json>
Classification of every role is computed here, with the thresholds below, so the site never hand-assigns a status."""
import sys, os, json, glob, hashlib, collections, importlib.util, datetime
sys.path.insert(0, os.path.dirname(__file__))
from roles import TYPE, SIZE, RADIUS, SPACE
from sheet_stats import stats

WIDESPREAD_SHARE, WIDESPREAD_PAGES = 0.75, 3   # one value covers >= 75% of the role's elements, seen on >= 3 pages

def classify(counter, pages):
    n = sum(counter.values())
    if not n: return None
    top, k = counter.most_common(1)[0]
    share = k / n
    status = 'widespread' if share >= WIDESPREAD_SHARE and len(pages) >= WIDESPREAD_PAGES else \
             'consistent' if share >= WIDESPREAD_SHARE else 'mixed'
    return {'status': status, 'value': top, 'share': round(share, 2), 'n': n, 'pages': len(pages),
            'dist': counter.most_common(6), 'samplePages': sorted(pages)[:3]}

def measure(P, defs, value_of, text_only=False):
    out = {}
    for key, spec in defs.items():
        label, pred = spec[0], spec[1]
        c, pages = collections.Counter(), set()
        for name, d in P:
            for e in d['els']:
                if text_only and (not e['txt'] or e['icon']): continue
                if not pred(e): continue
                v = value_of(e, spec)
                if v is None: continue
                c[v] += 1; pages.add(name)
        r = classify(c, pages)
        if r: r['label'] = label; r['note'] = spec[2] if defs is TYPE else ''; out[key] = r
    return out

def fmt(x): return f'{x:g}'
def space_value(e, spec):
    side = spec[2]
    if side == 'gap': return None if not e['gap'] else ' '.join(e['gap'])
    if side == 'm': return fmt(e['m'][2])
    p = e['p']
    if p[0] == p[2] and p[1] == p[3]: return fmt(p[0]) if p[0] == p[1] else f'{fmt(p[0])} {fmt(p[1])}'
    return ' '.join(fmt(x) for x in p)

def global_dist(P):
    fs, lh, fw, fam, icon = (collections.Counter() for _ in range(5))
    pad, gap, rad, seen = collections.Counter(), collections.Counter(), collections.Counter(), set()
    for name, d in P:
        for e in d['els']:
            if e['txt'] and not e['icon']:
                fs[e['fs']] += 1; lh[e['lh']] += 1; fw[e['fw']] += 1; fam[e['ff']] += 1
            if e['icon']: icon[e['fs']] += 1
            key = (e['t'], e['c'].split()[0] if e['c'] else '')
            if (key, 'p', tuple(e['p'])) not in seen and any(e['p']):
                seen.add((key, 'p', tuple(e['p'])))
                for v in e['p']:
                    if v: pad[fmt(v)] += 1
            if e['gap'] and e['gap'] != ['normal', 'normal'] and (key, 'g', tuple(e['gap'])) not in seen:
                seen.add((key, 'g', tuple(e['gap']))); gap[e['gap'][1]] += 1
            if e['br'][0] != '0px' and (key, 'r', e['br'][0]) not in seen:
                seen.add((key, 'r', e['br'][0])); rad[e['br'][0]] += 1
    return {k: v.most_common() for k, v in dict(fontSize=fs, lineHeight=lh, fontWeight=fw, family=fam, iconSize=icon,
                                                   padding=pad, gap=gap, radius=rad).items()}

def theme_tokens(css):
    spec = importlib.util.spec_from_file_location('vptheme', os.path.join(os.path.dirname(__file__), 'vp-theme-doc.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    blocks, root, T, checks = m.build(css)
    return {'harmonyLight': T['hl'], 'harmonyDark': T['hd'], 'legacyLight': T['cl'], 'legacyDark': T['cd']}

def main():
    rdir, css, out = sys.argv[1:4]
    P = [(os.path.basename(f)[:-5], json.load(open(f))) for f in sorted(glob.glob(os.path.join(rdir, '*.json')))]
    agg = lambda key: dict(sum((collections.Counter(d[key]) for _, d in P if isinstance(d.get(key), dict)), collections.Counter()))
    forms = {k: dict(sum((collections.Counter(d['forms'][k]) for _, d in P), collections.Counter())) for k in ('labelToField', 'fieldStep')}
    data = {
        'generated': datetime.date.today().isoformat(),
        'stylesheet': {'file': os.path.basename(css), 'md5': hashlib.md5(open(css, 'rb').read()).hexdigest()},
        'thresholds': {'share': WIDESPREAD_SHARE, 'pages': WIDESPREAD_PAGES},
        'pages': [{'name': n, 'file': d['file'], 'bodyClass': d['bodyClass'], 'theme': d['theme'], 'elements': len(d['els'])} for n, d in P],
        'body': collections.Counter(d['body'] for _, d in P).most_common(),
        'rootFs': collections.Counter(d['rootFs'] for _, d in P).most_common(),
        'nums': P[0][1]['nums'], 'forms': forms,
        'dialog': next((d['dialog'] for _, d in P if '.dialog-buttons' in d['dialog']), {}),
        'type': measure(P, TYPE, lambda e, s: f"{e['fs']}/{e['lh']}/{e['fw']}", text_only=True),
        'size': measure(P, SIZE, lambda e, s: e['h']),
        'radius': measure(P, RADIUS, lambda e, s: e['br'][0]),
        'space': measure(P, SPACE, space_value),
        'rendered': global_dist(P),
        'sheet': stats(css),
        'tokens': theme_tokens(css),
    }
    json.dump(data, open(out, 'w'), indent=1)
    print('wrote', out, len(P), 'pages')
    for sect in ('type', 'size', 'radius', 'space'):
        for k, r in data[sect].items(): print(f"{sect:6} {k:12} {r['status']:10} {str(r['value']):18} {r['share']:.0%} of {r['n']} on {r['pages']} pages")

if __name__ == '__main__':
    main()
