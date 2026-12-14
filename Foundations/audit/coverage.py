#!/usr/bin/env python3
"""Which saved pages does each measured role depend on, and which pages could you skip next time?

  python3 -I Foundations/audit/coverage.py <renderDir>          # renderDir = <work>/render from audit.py run

For every role it lists the pages that contain elements of that role. Then it greedily picks the smallest set of pages that
reproduces the full run's result (same status AND same dominant value) for as many roles as possible. Use it to decide
which pages to re-save after the next Vantagepoint release. It only reasons about the role measurements: the stylesheet,
tokens, contrast and stylesheet statistics need no pages beyond the stylesheet that comes with any one saved page."""
import sys, os, json, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from roles import TYPE, SIZE, RADIUS, SPACE
from summarize import classify, space_value

SECTIONS = {'type': (TYPE, lambda e, s: f"{e['fs']}/{e['lh']}/{e['fw']}", True), 'size': (SIZE, lambda e, s: e['h'], False),
            'radius': (RADIUS, lambda e, s: e['br'][0], False), 'space': (SPACE, space_value, False)}

def counters(P):
    """{(section, role): {page: Counter(value)}}"""
    out = collections.defaultdict(dict)
    for name, d in P:
        for sect, (defs, vo, text_only) in SECTIONS.items():
            for key, spec in defs.items():
                c = collections.Counter()
                for e in d['els']:
                    if text_only and (not e['txt'] or e['icon']): continue
                    if not spec[1](e): continue
                    v = vo(e, spec)
                    if v is not None: c[v] += 1
                if c: out[(sect, key)][name] = c
    return out

def outcome(per_page, chosen):
    tot, pages = collections.Counter(), set()
    for name in chosen:
        if name in per_page: tot.update(per_page[name]); pages.add(name)
    r = classify(tot, pages)
    return (r['status'], r['value']) if r else None

def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    P = [(os.path.basename(f)[:-5], json.load(open(f))) for f in sorted(glob.glob(os.path.join(sys.argv[1], '*.json')))]
    names = [n for n, _ in P]; C = counters(P)
    full = {k: outcome(v, names) for k, v in C.items()}
    print(f'{len(P)} pages, {len(full)} roles with at least one element.\n\nRole -> pages that contain it (count, first three):')
    for (s, k), v in sorted(C.items(), key=lambda kv: len(kv[1])):
        print(f'  {s}/{k:<14} {len(v):>3} pages  {", ".join(sorted(v)[:3])}')
    def score(sel):
        exact = sum(outcome(C[k], sel) == full[k] for k in full)
        value = sum((outcome(C[k], sel) or (0, 0))[1] == full[k][1] for k in full)
        # "widespread" needs 3 pages, so reward each role's pages up to 3 or a single added page never shows a gain
        reach = sum(min(3, sum(n in C[k] for n in sel)) for k in full if full[k][0] == 'widespread')
        return (exact, value, reach)
    chosen = []
    while score(chosen)[0] < len(full):
        best = max((n for n in names if n not in chosen), key=lambda n: score(chosen + [n]), default=None)
        if best is None or score(chosen + [best]) <= score(chosen): break
        chosen.append(best)
    score = score(chosen)[0]
    print(f'\nSmallest set found that reproduces {score} of {len(full)} roles exactly (status and value): {len(chosen)} pages')
    for n in chosen: print('  ', n)
    miss = [k for k in full if outcome(C[k], chosen) != full[k]]
    if miss: print('Roles this set does not reproduce:', ', '.join(f'{s}/{k}' for s, k in miss))
    print('\nThis is a greedy search, not a proof of minimality. A set that reproduces the numbers today may not after a release changes a component.')

if __name__ == '__main__':
    main()
