#!/usr/bin/env python3
"""Compare two data.json files (an earlier audit and a new one) and print what changed in Vantagepoint.

  python3 -I Foundations/audit/diff.py <old data.json> <new data.json>

Use it after a re-run on a new product build: keep a copy of the previous data.json first (audit.py overwrites the one in
--out). It reports, in this order: the stylesheet build, tokens added / removed / changed per skin and theme, tokenisation
share, then every measured role whose status or dominant value moved. Page sets differ => role changes may be coverage, not drift."""
import sys, json

def load(p): return json.load(open(p))

def main():
    if len(sys.argv) != 3: sys.exit(__doc__)
    a, b = load(sys.argv[1]), load(sys.argv[2])
    out = []
    sa, sb = a['stylesheet'], b['stylesheet']
    out.append(f"Stylesheet: {sa['file']} ({sa['md5'][:8]}) -> {sb['file']} ({sb['md5'][:8]})" + ('   [identical]' if sa['md5'] == sb['md5'] else ''))
    out.append(f"Pages: {len(a['pages'])} -> {len(b['pages'])}" + ('' if {p['name'] for p in a['pages']} == {p['name'] for p in b['pages']} else '   [page sets differ: role changes may be coverage, not drift]'))
    for skin in ('harmonyLight', 'harmonyDark', 'legacyLight', 'legacyDark'):
        ta, tb = a['tokens'][skin], b['tokens'][skin]
        add, rem = sorted(set(tb) - set(ta)), sorted(set(ta) - set(tb))
        chg = sorted(k for k in set(ta) & set(tb) if ta[k] != tb[k])
        if add or rem or chg:
            out.append(f'\nTokens {skin}: +{len(add)} -{len(rem)} ~{len(chg)}')
            out += [f'  + {k} = {tb[k]}' for k in add[:40]] + [f'  - {k}' for k in rem[:40]] + [f'  ~ {k}: {ta[k]}  ->  {tb[k]}' for k in chg[:40]]
            if len(add) > 40 or len(rem) > 40 or len(chg) > 40: out.append('  ... (truncated at 40 per kind)')
    out.append('\nTokenised share (var() declarations / all), stylesheet:')
    for k, (u, t) in b['sheet']['varShare'].items():
        ua, ta_ = a['sheet']['varShare'].get(k, [0, 0])
        if (u, t) != (ua, ta_): out.append(f'  {k:18} {ua}/{ta_} -> {u}/{t}')
    for k in ('reducedMotion', 'forcedColors', 'tabularNums', 'outlineOff', 'focusRules', 'focusVisible', 'zDecls'):
        if a['sheet'].get(k) != b['sheet'].get(k): out.append(f"  {k}: {a['sheet'].get(k)} -> {b['sheet'].get(k)}")
    if a['sheet'].get('zIndex') != b['sheet'].get('zIndex'): out.append(f"  z-index values: {len(a['sheet']['zIndex'])} -> {len(b['sheet']['zIndex'])} distinct")
    out.append('\nMeasured roles that changed:')
    n = 0
    for s in ('type', 'size', 'radius', 'space'):
        for k in sorted(set(a[s]) | set(b[s])):
            ra, rb = a[s].get(k), b[s].get(k)
            if ra is None or rb is None: out.append(f"  {s}/{k}: {'new' if ra is None else 'gone'}"); n += 1
            elif (ra['status'], ra['value']) != (rb['status'], rb['value']):
                out.append(f"  {s}/{k}: {ra['status']} {ra['value']} ({ra['share']:.0%})  ->  {rb['status']} {rb['value']} ({rb['share']:.0%})"); n += 1
    if not n: out.append('  none')
    print('\n'.join(out))

if __name__ == '__main__':
    main()
