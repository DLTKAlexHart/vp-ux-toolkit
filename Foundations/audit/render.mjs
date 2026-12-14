// Render saved Vantagepoint pages in headless Chrome and record computed styles (collect.js) per page.
//   node Foundations/audit/render.mjs <outDir> <page.html>...   (normally driven by audit.py)
// Page scripts are disabled and every http(s)/ws request is blocked, so nothing leaves the machine and the saved DOM
// is measured as saved. The saved pages lack the product's Lexend file, so assets/Lexend-Variable.woff2 (override: LEXEND_WOFF2)
// is injected before measuring (otherwise text falls back to Tahoma and line-height:normal heights are wrong).
// Uses a Chrome already listening on CDP_PORT (default 9222), or launches one with a throwaway profile.
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import { spawn } from 'node:child_process'; import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const [, , outDir, ...pages] = process.argv;
if (!outDir || !pages.length) { console.error('usage: node render.mjs <outDir> <page.html>...'); process.exit(1); }
fs.mkdirSync(outDir, { recursive: true });
const collect = fs.readFileSync(path.join(here, 'collect.js'), 'utf8');
const woff = fs.readFileSync(process.env.LEXEND_WOFF2 || path.join(here, 'assets/Lexend-Variable.woff2')).toString('base64');
const face = `src:url(data:font/woff2;base64,${woff}) format("woff2")`;
// Two faces: one with no weight descriptor (beats the product's broken @font-face of the same shape, being later), one 100–900.
const inject = `(async () => { const s = document.createElement('style');
  s.textContent = '@font-face{font-family:"Lexend";${face}}@font-face{font-family:"Lexend";font-weight:100 900;${face}}';
  document.head.appendChild(s);
  await Promise.allSettled([300,400,500,600,700].map(w => document.fonts.load(w + ' 14px Lexend')));
  const c = document.createElement('canvas').getContext('2d'); c.font = '14px Lexend'; const a = c.measureText('mmmmmiiiii').width;
  c.font = '14px tahoma'; return a !== c.measureText('mmmmmiiiii').width; })()`;

const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
let port = Number(process.env.CDP_PORT || 9222), child = null;
async function alive(p) { try { return (await fetch(`http://localhost:${p}/json/version`)).ok; } catch { return false; } }
if (!(await alive(port))) {
  port = 9333;
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'vp-audit-chrome-'));
  child = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
  for (let i = 0; i < 50 && !(await alive(port)); i++) await new Promise(r => setTimeout(r, 200));
}

let failed = 0;
for (const file of pages) {
  const t = await (await fetch(`http://localhost:${port}/json/new?about:blank`, { method: 'PUT' })).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => { ws.onopen = r; });
  let id = 0; const pend = new Map();
  ws.onmessage = m => { const d = JSON.parse(m.data); if (pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id); } };
  const send = (method, params = {}) => new Promise(res => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Emulation.setScriptExecutionDisabled', { value: true });
  await send('Network.enable'); await send('Network.setBlockedURLs', { urls: ['http://*', 'https://*', 'ws://*', 'wss://*'] });
  await send('Emulation.setDeviceMetricsOverride', { width: 1600, height: 1000, deviceScaleFactor: 1, mobile: false });
  await send('Page.enable'); await send('Page.navigate', { url: 'file://' + path.resolve(file) });
  await new Promise(r => setTimeout(r, 2000));
  const name = path.basename(file, '.html').replace('Vantagepoint (', '').replace(/\)/g, '').replace(/[^\w-]+/g, '_');
  const f = await send('Runtime.evaluate', { expression: inject, awaitPromise: true, returnByValue: true });
  if (f.result?.result?.value !== true) { console.error(`${name}: Lexend did not load`); failed++; }
  const r = await send('Runtime.evaluate', { expression: collect, returnByValue: true });
  const v = r.result?.result?.value;
  if (v) { v.page = name; v.file = path.basename(file); fs.writeFileSync(path.join(outDir, name + '.json'), JSON.stringify(v)); console.log(name, v.els.length); }
  else { console.error(name, 'collect failed', JSON.stringify(r).slice(0, 300)); failed++; }
  ws.close(); await fetch(`http://localhost:${port}/json/close/${t.id}`);
}
if (child) child.kill();
process.exit(failed ? 1 : 0);
