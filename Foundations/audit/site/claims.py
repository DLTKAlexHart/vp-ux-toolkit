"""Hand-written statements on the site, and what the build can do about them.

Most of the page is generated from data.json. A few sentences were written by hand after reading the data. After a
re-run on a new Vantagepoint build, they could silently go stale. This module is the guard:

  CHECKS     statements the build re-tests against the new data. A failing check is printed, shown at the top of the
             page as a red "stale claims" banner, and makes `audit.py run` exit non-zero. Fix the sentence (or the
             check) before publishing.
  UNCHECKED  statements no script can test. They are listed on the page under "Not checked" so a reader knows they are
             human judgement, and a re-running agent must re-read each one against the new data.

Add a check here whenever you add a hand-written claim that a number in data.json can confirm or refute."""

def _lookup(d, f):
    try: return bool(f(d))
    except Exception: return False

def _neither_top(d):
    rows = [(k, n) for k, n in d['rendered']['padding'] if float(k) >= 1 and float(k) == int(float(k))
            and float(k) % 4 and float(k) % 5]
    return max(rows, key=lambda kv: kv[1])[0] == '6'

def _shadow_tokens(d):
    import re, sys, os
    sys.path.insert(0, os.path.dirname(__file__))
    import s_shape
    return all(k in d['tokens']['harmonyLight'] for k in s_shape.SHADOWS)

# (where the sentence lives, the statement, test over data.json)
CHECKS = [
    ('s_space: intro', 'Padding literals sit on both a 4px and a 5px grid (each at least 25% of stylesheet padding lengths).',
     lambda d: d['sheet']['spacing']['padding']['on4'] >= 25 and d['sheet']['spacing']['padding']['on5'] >= 25),
    ('s_space: intro', 'Harmony padding rules lean to the 4px grid.',
     lambda d: d['sheet']['spacing']['paddingHarmony']['on4'] > d['sheet']['spacing']['paddingHarmony']['on5']),
    ('s_space: intro', 'There are no spacing tokens (under 1% of padding, and no margin or gap, reads var()).',
     lambda d: d['sheet']['varShare']['padding'][0] / max(1, d['sheet']['varShare']['padding'][1]) < 0.01
     and d['sheet']['varShare']['margin'][0] == 0 and d['sheet']['varShare']['gap'][0] == 0),
    ('s_space: grids', '"Neither" rendered padding is mostly 6px.', _neither_top),
    ('s_misc: layering', 'z-index climbs in leaps 9999 → 10000 → 10006 and 100000 → 200001.',
     lambda d: all(str(v) in d['sheet']['zIndex'] or v in d['sheet']['zIndex'] for v in (9999, 10000, 10006, 100000, 200001))),
    ('s_misc: motion', 'There is no prefers-reduced-motion rule.', lambda d: d['sheet']['reducedMotion'] == 0),
    ('s_misc: a11y', 'There is no forced-colors rule.', lambda d: d['sheet']['forcedColors'] == 0),
    ('s_type: numerals', 'Lexend has no tabular figures and the stylesheet never asks for them.',
     lambda d: d['nums']['ones'] == d['nums']['onesTab'] and d['nums']['zeros'] == d['nums']['zerosTab']
     and d['nums']['ones'] != d['nums']['zeros'] and d['sheet']['tabularNums'] == 0),
    ('s_type: families', 'The date picker renders in Helvetica Neue.',
     lambda d: any(f == 'Helvetica Neue' for f, _ in d['rendered']['family'])),
    ('s_type: intro', 'Root font size is 10px (62.5%) on every page and body text is 14px/20px/400.',
     lambda d: d['rootFs'] == [['10px', len(d['pages'])]] and d['body'] == [['14px/20px/400', len(d['pages'])]]),
    ('s_type: ramp', 'Field values in view mode are not widespread (a "mixed" role).', lambda d: d['type']['ro-value']['status'] == 'mixed'),
    ('s_shape: radius', 'Dialogs render a 4px radius and the workspace card 22px.',
     lambda d: d['radius']['dialog']['value'] == '4px' and d['radius']['workspace']['value'] == '22px'),
    ('s_shape: radius', 'The one radius token is 8px in Harmony and 20px in Legacy.',
     lambda d: d['tokens']['harmonyLight']['--border-radius-button'] == '8px' and d['tokens']['legacyLight']['--border-radius-button'] == '20px'),
    ('s_shape: elevation', 'All 12 listed --shadow-* tokens exist in Harmony.', _shadow_tokens),
    ('s_a11y: focus', '--shadow-focus is a 3px ring built on #4C92D9.',
     lambda d: '3px' in d['tokens']['harmonyLight']['--shadow-focus'] and '4c92d9' in d['tokens']['harmonyLight']['--shadow-focus'].lower()),
    ('s_size: shell', 'Shell tokens --banner-height, --nav-menu-width, --header-padding, --maximized-padding, --scroll-width exist.',
     lambda d: all(k in d['tokens']['harmonyLight'] for k in ('--banner-height', '--nav-menu-width', '--header-padding', '--maximized-padding', '--scroll-width'))),
    ('s_misc: layout', 'A 1280px media query exists.', lambda d: any('1280' in q for q, _ in d['sheet']['media'])),
]

UNCHECKED = [
    ('s_misc: layout', 'The pinned navigation (250px), drawer (540px) and shell gutter (16px) are repeated literals inside calc().'),
    ('s_misc: layout', 'Only the 1280px queries change behaviour; nothing changes type, spacing or density with width.'),
    ('s_misc: layout', 'Pages mix percentage flex classes, Bootstrap 3 and Gridstack for columns.'),
    ('s_size', 'No class, variable or query changes control or row sizes (no density mode).'),
    ('s_size', 'Grid row height is 6px cell padding + line-height: normal + the tallest cell content.'),
    ('s_shape', 'Other overlays are 8px while dialogs are 4px; 1px is the stroke, 2px marks selection, 6px is the brand top line.'),
    ('s_shape', 'A tooltip stacks several drop-shadows (comparison with the dialog shadow is not measured).'),
    ('s_type', 'Strong text uses 600 and 700 interchangeably; the date picker is third-party (xdsoft).'),
    ('s_space', '"The label\'s 16px line height carries the gap" between label and field.'),
    ('s_a11y', 'The focus ring is unlikely to reach 3:1 on white (inferred from the colour value, not measured on screen).'),
    ('s_misc: layering', 'The stack is built so each new overlay must beat the last.'),
    ('build.py: about', 'The "How to use this reference" guidance (what to do for each label, and that some precedents fail accessibility) is our policy text, not measured.'),
    ('every section', 'The one-line verdict at the top of each section, and the overview paragraph, are judgement on the data.'),
    ('s_*: proposals', 'Every "Proposed" table (spacing scale, control ladder, radius roles) is our recommendation, anchored by hand to the dominant values.'),
    ('s_type / s_space', 'Figma comparisons (text styles, Spacing collection) are constants read from Figma on the date shown; they are not regenerated.'),
    ('s_color', 'Which text/background pairs to test, and which roles are "core", are our selection by token name.'),
]

def run(d):
    """Return [(where, statement, ok)] for every check."""
    return [(w, t, _lookup(d, f)) for w, t, f in CHECKS]

def banner(results):
    bad = [(w, t) for w, t, ok in results if not ok]
    if not bad: return ''
    items = ''.join(f'<li><b>{w}</b>: {t}</li>' for w, t in bad)
    return (f'<div class="stale" role="alert"><b>{len(bad)} hand-written statement{"s" if len(bad) != 1 else ""} no longer match the data.</b> '
            f'Do not publish until the text is fixed.<ul>{items}</ul></div>')
