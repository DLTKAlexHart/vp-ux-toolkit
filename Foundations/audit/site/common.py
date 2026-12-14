"""Shared helpers for the foundations site: escaping, provenance badges, evidence lines, colour contrast."""
import html, re

def esc(s): return html.escape(str(s), quote=True)

# Provenance vocabulary. Every value on the site carries exactly one of these (plus 'inferred' on names we chose).
BADGES = {
    'token':      ('Token', 'A CSS custom property defined in the product stylesheet. Value read from the file.'),
    'widespread': ('Widespread', 'No token. One value covers ≥{share:.0%} of the elements in this role, on ≥{pages} pages.'),
    'consistent': ('Consistent, limited evidence', 'No token. One value covers ≥{share:.0%} of the role, but seen on fewer than {pages} pages.'),
    'mixed':      ('Mixed', 'No token, and no value reaches {share:.0%} of the role. The distribution is shown.'),
    'inferred':   ('Inferred', 'Our name or grouping for an observed pattern. Vantagepoint has no such name.'),
    'proposed':   ('Proposed', 'Not in Vantagepoint. A recommendation.'),
    'missing':    ('Not defined', 'Vantagepoint defines nothing for this.'),
}

def badge(kind, title=None):
    label, _ = BADGES[kind]
    return f'<span class="badge badge--{kind}"{" title=" + chr(34) + esc(title) + chr(34) if title else ""}>{esc(label)}</span>'

def legend(th):
    rows = ''.join(f'<tr><td>{badge(k)}</td><td>{esc(d.format(**th))}</td></tr>' for k, (_, d) in BADGES.items())
    return f'<table class="legend"><tbody>{rows}</tbody></table>'

def evidence(r):
    """'94% of 482 elements on 56 pages' plus the runner-up values when mixed."""
    s = f"{r['share']:.0%} of {r['n']:,} elements on {r['pages']} page{'s' if r['pages'] != 1 else ''}"
    others = [f'{esc(v)} ×{n}' for v, n in r['dist'][1:4]]
    return s + (f' <span class="muted">· also {", ".join(others)}</span>' if others else '')

def table(head, rows, cls=''):
    th = ''.join(f'<th>{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    return f'<div class="table-wrap"><table class="ref {cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def section(id_, title, intro, body, verdict=None):
    v = f'<p class="verdict">{verdict}</p>' if verdict else ''
    return f'<section id="{id_}"><h2>{esc(title)}</h2>{v}<div class="intro">{intro}</div>{body}</section>'

def code(s): return f'<code>{esc(s)}</code>'

# ---- colour ---------------------------------------------------------------------------------------------------
def parse_color(v):
    """Hex or rgb(a) -> (r, g, b, a) in 0–255 / 0–1, else None."""
    if not v: return None
    v = v.strip()
    m = re.fullmatch(r'#([0-9a-fA-F]{3,8})', v)
    if m:
        h = m.group(1)
        if len(h) in (3, 4): h = ''.join(c * 2 for c in h)
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a
    m = re.fullmatch(r'rgba?\(\s*([\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)(?:[ ,/]+([\d.]+%?))?\s*\)', v)
    if m:
        a = m.group(4)
        a = (float(a[:-1]) / 100 if a and a.endswith('%') else float(a)) if a else 1
        return float(m.group(1)), float(m.group(2)), float(m.group(3)), a
    if v.lower() in ('white', '#fff'): return 255, 255, 255, 1
    if v.lower() == 'black': return 0, 0, 0, 1
    if v.lower() == 'transparent': return 0, 0, 0, 0
    return None

def over(fg, bg):
    """Composite a possibly translucent colour over an opaque one."""
    a = fg[3]
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3)) + (1,)

def luminance(c):
    def ch(x):
        x /= 255
        return x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(c[0]) + 0.7152 * ch(c[1]) + 0.0722 * ch(c[2])

def contrast(fg, bg):
    """WCAG contrast ratio of fg on bg (bg must be opaque or is composited on white)."""
    if bg[3] < 1: bg = over(bg, (255, 255, 255, 1))
    if fg[3] < 1: fg = over(fg, bg)
    a, b = luminance(fg), luminance(bg)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)

def resolve(tokens, v, depth=0):
    """Follow var(--x) / var(--x, fallback) chains inside one resolved theme map."""
    if v is None or depth > 10: return v
    m = re.fullmatch(r'\s*var\(\s*(--[\w-]+)\s*(?:,\s*(.*))?\)\s*', v)
    if not m: return v
    return resolve(tokens, tokens.get(m.group(1), m.group(2)), depth + 1)


def scope(d):
    """What the measured pages cover, derived from the data (never typed): ('Harmony skin, light theme', all_harmony_light)."""
    P = d['pages']; n = len(P)
    harm = sum('harmony' in p['bodyClass'] for p in P)
    themes = sorted({p['theme'] or 'none' for p in P})
    skin = 'Harmony skin' if harm == n else 'Legacy skin' if harm == 0 else f'{harm} Harmony and {n - harm} Legacy'
    theme = 'light theme' if themes == ['classic'] else 'themes: ' + ', '.join(themes)
    return f'{skin}, {theme}', harm == n and themes == ['classic']
