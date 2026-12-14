// Evaluated inside each saved Vantagepoint page by render.mjs. Returns computed styles of every visible element,
// plus form and dialog measurements. Plain expression (no imports); keep it side-effect free.
(() => {
  const P = parseFloat, R = e => e.getBoundingClientRect(), S = e => getComputedStyle(e);
  const cls = el => (typeof el.className === 'string' ? el.className : el.getAttribute('class') || '').trim().split(/\s+/).filter(Boolean);
  const SKIP = new Set(['SCRIPT', 'STYLE', 'LINK', 'META', 'NOSCRIPT', 'TEMPLATE', 'BR', 'svg', 'path', 'g', 'use', 'circle', 'rect', 'line', 'polyline', 'polygon', 'defs', 'clipPath', 'mask']);
  const els = [];
  for (const el of document.body.querySelectorAll('*')) {
    if (SKIP.has(el.tagName)) continue;
    const r = R(el); if (r.width < 1 || r.height < 1) continue;
    const s = S(el); if (s.visibility === 'hidden' || s.display === 'none' || P(s.opacity) === 0) continue;
    const anc = []; for (let a = el.parentElement, i = 0; a && i < 4; a = a.parentElement, i++) anc.push(a.tagName.toLowerCase() + (cls(a)[0] ? '.' + cls(a)[0] : ''));
    els.push({
      t: el.tagName.toLowerCase(), c: cls(el).slice(0, 4).join(' '), anc: anc.join('<'), role: el.getAttribute('role') || '', type: el.getAttribute('type') || '',
      txt: [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) ? 1 : 0,
      w: Math.round(r.width), h: Math.round(r.height), x: Math.round(r.left), y: Math.round(r.top),
      fs: s.fontSize, lh: s.lineHeight, fw: s.fontWeight, ff: s.fontFamily.split(',')[0].replace(/["']/g, '').trim(),
      p: [s.paddingTop, s.paddingRight, s.paddingBottom, s.paddingLeft].map(P), m: [s.marginTop, s.marginRight, s.marginBottom, s.marginLeft].map(P),
      gap: /flex|grid/.test(s.display) ? [s.rowGap, s.columnGap] : null, d: s.display,
      br: [s.borderTopLeftRadius, s.borderTopRightRadius, s.borderBottomRightRadius, s.borderBottomLeftRadius],
      bw: [s.borderTopWidth, s.borderRightWidth, s.borderBottomWidth, s.borderLeftWidth].map(P),
      sh: s.boxShadow, z: s.position !== 'static' ? s.zIndex : '', bg: s.backgroundColor,
      icon: /Harmony|DeltekStorm|Vantagepoint/.test(s.fontFamily) ? 1 : 0,
    });
  }
  // Forms: gap from a field label to its field, and the vertical step between stacked components in one column.
  const inc = (o, k) => { o[k] = (o[k] || 0) + 1; };
  const forms = { labelToField: {}, fieldStep: {} };
  for (const lab of document.querySelectorAll('.core-label')) {
    const comp = lab.closest('.core-component'); if (!comp) continue;
    const field = comp.querySelector('input, textarea, .presentation-view, .dropdown-field-container');
    if (!field) continue;
    const a = R(lab), b = R(field); if (!a.height || !b.height) continue;
    if (b.top >= a.bottom - 2) inc(forms.labelToField, Math.round(b.top - a.bottom));
  }
  const comps = [...document.querySelectorAll('.core-component')].map(c => ({ r: R(c), c })).filter(x => x.r.height > 10 && x.r.width > 50 && !x.c.closest('.kitchen-sink-header, .ks-header'));
  for (const x of comps) {
    const below = comps.filter(y => y !== x && Math.abs(y.r.left - x.r.left) < 2 && y.r.top >= x.r.bottom - 1).sort((p, q) => p.r.top - q.r.top)[0];
    if (below && below.r.top - x.r.bottom < 80) inc(forms.fieldStep, Math.round(below.r.top - x.r.bottom));
  }
  const dialog = {};
  for (const sel of ['.ui-dialog', '.ui-dialog-titlebar', '.ui-dialog-title', '.dialog-buttons']) {
    const e = document.querySelector(sel); if (!e) continue; const s = S(e), r = R(e);
    dialog[sel] = { w: Math.round(r.width), h: Math.round(r.height), p: s.padding, r: s.borderRadius, bw: s.borderTopWidth, sh: s.boxShadow !== 'none', font: `${s.fontSize}/${s.lineHeight}/${s.fontWeight}` };
  }
  // Lexend figures: width of ten 1s and ten 0s, proportional vs with tabular-nums requested.
  const sp = document.createElement('span'); sp.style.cssText = 'font:14px Lexend;position:absolute;left:-9999px;white-space:nowrap'; document.body.appendChild(sp);
  const wid = (txt, tab) => { sp.textContent = txt; sp.style.fontVariantNumeric = tab ? 'tabular-nums' : 'normal'; return +sp.getBoundingClientRect().width.toFixed(1); };
  const nums = { ones: wid('1111111111'), zeros: wid('0000000000'), onesTab: wid('1111111111', 1), zerosTab: wid('0000000000', 1) };
  sp.remove();
  const root = S(document.documentElement), body = S(document.body);
  return { title: document.title, bodyClass: document.body.className, theme: document.body.dataset.theme || '', vw: innerWidth,
           rootFs: root.fontSize, body: `${body.fontSize}/${body.lineHeight}/${body.fontWeight}`, nums, forms, dialog, els };
})()
