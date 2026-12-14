"""Role definitions: which rendered elements count as one pattern. Every rule is a plain predicate on an element
record from collect.js (t tag, c classes, anc 4 ancestors 'tag.class<…', txt has own text). The role names are ours
(inferred); the selectors are Vantagepoint's own classes. summarize.py measures each role and classifies it."""

def has(e, k): return k in e['c'].split()
def first(e): return e['c'].split()[0] if e['c'] else ''
GRID_BAR = ('div.grid-actions', 'div.tree-actions')
INPUT_TEXT = {'text-field', 'number-field', 'date-time-field', 'password-field', 'phone-number-field', 'key-format-field', 'color-picker-field'}

def in_grid_bar(e): return any(g in e['anc'] for g in GRID_BAR)
def is_action(e): return has(e, 'action-text') or has(e, 'action-popup')

# key: (label, predicate, note). Type roles: elements with their own text.
TYPE = {
    'record-name':   ('Record name', lambda e: e['t'] == 'span' and first(e) == 'text-field' and 'header-title' in e['anc'], 'Record header title'),
    'app-title':     ('Application title', lambda e: has(e, 'application-title'), 'Page title in the application header'),
    'dialog-title':  ('Dialog title', lambda e: has(e, 'ui-dialog-title'), 'jQuery UI dialog title bar'),
    'card-title':    ('Grid card title', lambda e: e['t'] == 'div' and first(e) == 'caption', 'Title of a grid panel'),
    'field-label':   ('Field label', lambda e: has(e, 'core-label'), 'Label above every form field'),
    'ro-value':      ('Field value (read-only)', lambda e: e['t'] == 'span' and first(e) in INPUT_TEXT | {'dropdown-field'} and 'header-title' not in e['anc'], 'Value of a field in view mode'),
    'input-text':    ('Field value (editing)', lambda e: e['t'] == 'input' and (first(e) in INPUT_TEXT or (first(e) == 'dropdown-field' and not has(e, 'operator'))), 'Text inside an input'),
    'grid-header':   ('Grid column header', lambda e: has(e, 'header-text'), 'Header cell text'),
    'grid-cell':     ('Grid cell', lambda e: e['t'] == 'td' and e['txt'], 'Body cell text'),
    'subsection':    ('Sub-section title', lambda e: has(e, 'subsection-title'), 'Group heading in menus and lists'),
    'button':        ('Button', lambda e: e['t'] == 'button' and has(e, 'btn'), 'Standard .btn'),
    'action':        ('Action bar button', lambda e: is_action(e) and not in_grid_bar(e), 'Record and section actions'),
    'grid-pill':     ('Grid toolbar action', lambda e: is_action(e) and in_grid_bar(e), 'Text actions in a grid toolbar'),
    'tab':           ('Tab', lambda e: e['t'] == 'a' and 'ul.nav-pills' in e['anc'], 'Record tabs'),
    'menu-item':     ('Menu item', lambda e: has(e, 'menu-item-name'), 'Navigation menu item'),
}

# Height roles: the element whose box is the control.
SIZE = {
    'button':      ('Button (.btn)', lambda e: e['t'] == 'button' and has(e, 'btn')),
    'action':      ('Action bar button', lambda e: is_action(e) and not in_grid_bar(e)),
    'grid-pill':   ('Grid toolbar action', lambda e: (is_action(e) or has(e, 'action-icon')) and in_grid_bar(e)),
    'page-add':    ('Page add button', lambda e: has(e, 'section-add')),
    'tab':         ('Tab', lambda e: e['t'] == 'a' and 'ul.nav-pills' in e['anc']),
    'input-text':  ('Text input', lambda e: e['t'] == 'input' and first(e) in INPUT_TEXT),
    'input-drop':  ('Dropdown input', lambda e: e['t'] == 'input' and first(e) == 'dropdown-field' and not has(e, 'operator')),
    'checkbox':    ('Checkbox', lambda e: first(e) in ('checkbox', 'checkbox-icon')),
    'radio':       ('Radio', lambda e: e['t'] == 'input' and e['type'] == 'radio'),
    'grid-row':    ('Grid body row', lambda e: e['t'] == 'tr' and 'table.bodyTable' in e['anc'] and not any(has(e, k) for k in ('totals-row', 'filterRow', 'emptyMessage'))),
    'grid-header': ('Grid header row', lambda e: e['t'] == 'th' and has(e, 'col-sortable')),
    'nav-item':    ('Navigation rail item', lambda e: first(e) == 'menu-item-icon'),
}

# Radius roles (top-left corner of the box).
RADIUS = {
    'input':     ('Inputs', lambda e: e['t'] == 'input' and (first(e) in INPUT_TEXT or first(e) == 'dropdown-field') and not has(e, 'operator')),
    'button':    ('Buttons (.btn)', lambda e: e['t'] == 'button' and has(e, 'btn')),
    'action':    ('Action bar buttons', lambda e: is_action(e) and not in_grid_bar(e)),
    'grid-pill': ('Grid toolbar actions', lambda e: has(e, 'action-icon') and in_grid_bar(e)),
    'tab':       ('Selected tab', lambda e: e['t'] == 'li' and has(e, 'active') and 'ul.nav-pills' in e['anc']),
    'panel':     ('Grid panel', lambda e: first(e) == 'canvas-component' and has(e, 'sectionGrid')),
    'dialog':    ('Dialog', lambda e: has(e, 'ui-dialog')),
    'menu':      ('Navigation menu item', lambda e: first(e) in ('menu-item-category', 'menu-item-action', 'menu-item-icon')),
    'checkbox':  ('Checkbox', lambda e: first(e) in ('checkbox', 'checkbox-icon')),
    'workspace': ('Workspace card', lambda e: first(e) == 'application-content'),
}

# Spacing roles: (label, predicate, which sides to read). sides: 'p' padding [t,r,b,l], 'm' margin, 'gap'.
SPACE = {
    'cell':        ('Grid cell inset', lambda e: e['t'] == 'td' and e['txt'], 'p'),
    'button':      ('Button inset', lambda e: e['t'] == 'button' and has(e, 'btn'), 'p'),
    'input':       ('Text input side padding', lambda e: e['t'] == 'input' and first(e) in INPUT_TEXT, 'p'),
    'action-bar':  ('Action bar inset', lambda e: first(e) == 'action-bar-main', 'p'),
    'action-gap':  ('Gap between actions', lambda e: first(e) in ('left-actions', 'right-actions'), 'gap'),
    'panel-inset': ('Grid panel side inset', lambda e: first(e) == 'grid-sections', 'p'),
    'panel-gap':   ('Space between grid panels', lambda e: first(e) == 'canvas-component' and has(e, 'sectionGrid'), 'm'),
    'tab-header':  ('Tab bar inset', lambda e: first(e) == 'tab-header', 'p'),
    'tab-content': ('Tab content inset', lambda e: first(e) == 'tab-content', 'p'),
    'app-header':  ('Application header inset', lambda e: first(e) == 'application-header', 'p'),
    'dialog-bar':  ('Dialog title bar inset', lambda e: first(e) == 'ui-dialog-titlebar', 'p'),
    'dialog-foot': ('Dialog footer inset', lambda e: first(e) == 'dialog-buttons', 'p'),
}
