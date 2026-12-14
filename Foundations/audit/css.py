"""Minimal parser for the minified Vantagepoint stylesheet.

parse(path) -> [(at_rule_context: [str], selector: str, decls: [(prop, value)])]
Property names are lower-cased except custom properties, which are case-sensitive in CSS
(the stylesheet has both --vp-tooltip-frame-radius-tl and -TL).
"""
import re

def split_decls(body):
    parts, cur, depth, q = [], '', 0, None
    for ch in body:
        if q:
            cur += ch
            if ch == q: q = None
            continue
        if ch in '"\'': q = ch; cur += ch; continue
        if ch == '(': depth += 1
        if ch == ')': depth -= 1
        if ch == ';' and depth == 0: parts.append(cur); cur = ''; continue
        cur += ch
    if cur.strip(): parts.append(cur)
    out = []
    for x in parts:
        m = re.match(r'\s*([-\w]+)\s*:\s*(.*?)\s*$', x, re.S)
        if m:
            p = m.group(1)
            out.append((p if p.startswith('--') else p.lower(), m.group(2)))
    return out

def parse(path):
    t = open(path, encoding='utf-8').read()
    t = re.sub(r'/\*.*?\*/', '', t, flags=re.S)
    rules, stack, start, q, par = [], [], 0, None, 0
    for i, c in enumerate(t):
        if q:
            if c == q: q = None
        elif c in '"\'': q = c
        elif c == '(': par += 1
        elif c == ')': par -= 1
        elif par > 0: pass
        elif c == '{':
            stack.append((t[start:i].strip(), i)); start = i + 1
        elif c == '}':
            if stack:
                sel, s = stack.pop(); body = t[s + 1:i]
                if '{' not in body:
                    d = split_decls(body)
                    if d: rules.append(([x[0] for x in stack], sel, d))
            start = i + 1
    return rules

def to_px(tok, root=10):
    """'1.4rem' -> 14.0, '12px' -> 12.0, '0' -> 0.0; anything else -> None. 1rem = 10px (62.5% root)."""
    m = re.fullmatch(r'(-?[\d.]+)(px|rem)?', tok.strip())
    if not m: return None
    n = float(m.group(1))
    if m.group(2) == 'rem': return n * root
    if m.group(2) == 'px' or n == 0: return n
    return None
