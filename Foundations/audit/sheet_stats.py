"""Statistics over the product stylesheet: how much of each property is tokenised, value distributions, grid fit."""
import re, collections
from css import parse, to_px

TRACKED = ['color', 'background-color', 'border-color', 'font-family', 'box-shadow', 'border-radius', 'height',
           'font-size', 'line-height', 'padding', 'margin', 'gap', 'z-index']

def grid_fit(values):
    nz = [v for v in values if v]
    n = len(nz) or 1
    return {'n': len(nz), 'distinct': len(set(nz)),
            'on4': round(100 * sum(v % 4 == 0 for v in nz) / n), 'on5': round(100 * sum(v % 5 == 0 for v in nz) / n),
            'neither': round(100 * sum(v % 4 != 0 and v % 5 != 0 for v in nz) / n)}

def lengths(rules, prop_re, harmony_only=False):
    out = []
    for ctx, sel, d in rules:
        if harmony_only and 'harmony' not in sel: continue
        for p, v in d:
            if p.startswith('--') or not re.search(prop_re, p): continue
            for tok in v.replace('!important', '').split():
                x = to_px(tok)
                if x is not None: out.append(abs(x))
    return out

def stats(path):
    R = parse(path)
    use, tot = collections.Counter(), collections.Counter()
    for ctx, sel, d in R:
        for p, v in d:
            if p in TRACKED: tot[p] += 1; use[p] += 'var(' in v
    vals = lambda prop: collections.Counter(v.replace('!important', '').strip() for _, _, d in R for p, v in d if p == prop)
    fs = collections.Counter(x for x in lengths(R, r'^font-size$') if x)
    media = collections.Counter()
    for ctx, sel, d in R:
        c = ' | '.join(ctx)
        if c and ('@media' in c or '@container' in c) and 'prefers-color-scheme' not in c: media[c] += 1
    focus = [sel for _, sel, _ in R if ':focus' in sel]
    outline_off = sum(1 for _, _, d in R for p, v in d if p == 'outline' and v.strip() in ('none', '0'))
    radius = collections.Counter(x for x in lengths(R, r'radius$') if x)
    bw = collections.Counter()
    for _, _, d in R:
        for p, v in d:
            if re.fullmatch(r'border(-top|-bottom|-left|-right)?(-width)?', p):
                for t in v.split():
                    if re.fullmatch(r'[\d.]+px', t): bw[t] += 1
    raw = open(path, encoding='utf-8').read()
    return {
        'rules': len(R), 'harmonySelectors': sum('harmony' in s for _, s, _ in R),
        'varShare': {p: [use[p], tot[p]] for p in TRACKED},
        'fontSize': {'decls': tot['font-size'], 'px': sorted(fs.items()), 'units': dict(collections.Counter(
            (re.match(r'-?[\d.]+(px|rem|em|%|pt)', v.replace('!important', '').strip()) or re.match('(x)', 'x')).group(1)
            for _, _, d in R for p, v in d if p == 'font-size'))},
        'fontWeight': vals('font-weight').most_common(),
        'lineHeightDistinct': len(vals('line-height')),
        'spacing': {'padding': grid_fit(lengths(R, r'^padding')), 'margin': grid_fit(lengths(R, r'^margin')),
                    'gap': grid_fit(lengths(R, r'^(gap|row-gap|column-gap)$')),
                    'paddingHarmony': grid_fit(lengths(R, r'^padding', True))},
        'radius': sorted(radius.items(), key=lambda kv: -kv[1]),
        'borderWidth': bw.most_common(),
        'zIndex': sorted({v for v in vals('z-index') if re.fullmatch(r'-?\d+', v)}, key=int),
        'zDecls': tot['z-index'],
        'transitions': vals('transition').most_common(), 'durations': sorted(set(re.findall(r'(?<![\w.])(\d*\.?\d+m?s)\b', ' '.join(
            v for _, _, d in R for p, v in d if p.startswith('transition') or p.startswith('animation'))))),
        'media': media.most_common(),
        'focusRules': len(focus), 'focusVisible': sum(':focus-visible' in s for s in focus), 'outlineOff': outline_off,
        'shadowFocusUse': sorted({sel for _, sel, d in R for _, v in d if 'var(--shadow-focus)' in v}),
        'reducedMotion': raw.count('prefers-reduced-motion'), 'forcedColors': raw.count('forced-colors'),
        'tabularNums': raw.count('tabular-nums') + raw.count('font-variant-numeric'),
        'sassLeaks': sorted(set(re.findall(r':\s*(\$[a-z][\w-]*)', raw))),
    }
