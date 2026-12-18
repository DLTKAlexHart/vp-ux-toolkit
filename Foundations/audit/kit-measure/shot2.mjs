import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import { spawn } from 'node:child_process';
const kit='/Users/chrisbrown/vp-toolkit';
const CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const port=9445; const profile=fs.mkdtempSync(path.join(os.tmpdir(),'vpkit-chrome-'));
const child=spawn(CHROME,['--headless=new',`--remote-debugging-port=${port}`,`--user-data-dir=${profile}`,'--no-first-run','about:blank'],{stdio:'ignore'});
const alive=async()=>{try{return (await fetch(`http://localhost:${port}/json/version`)).ok}catch{return false}};
for(let i=0;i<60&&!(await alive());i++) await new Promise(r=>setTimeout(r,200));
const jobs=[
 ['templates/hub-record.html',null,'body','hub'],
 ['templates/dashboard-shell.html',null,'body','dash'],
 ['templates/settings-form.html','document.querySelectorAll("[hidden]").forEach(e=>e.hidden=false)','.vp-dialog','dlg'],
];
for(const [file,pre,sel,name] of jobs){
  const t=await (await fetch(`http://localhost:${port}/json/new?about:blank`,{method:'PUT'})).json();
  const ws=new WebSocket(t.webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
  let id=0; const pend=new Map();
  ws.onmessage=m=>{const d=JSON.parse(m.data); if(pend.has(d.id)){pend.get(d.id)(d);pend.delete(d.id)}};
  const send=(method,params={})=>new Promise(res=>{const i=++id;pend.set(i,res);ws.send(JSON.stringify({id:i,method,params}))});
  await send('Network.enable'); await send('Network.setBlockedURLs',{urls:['http://*','https://*']});
  await send('Emulation.setDeviceMetricsOverride',{width:1200,height:760,deviceScaleFactor:2,mobile:false});
  await send('Page.enable'); await send('Page.navigate',{url:'file://'+kit+'/'+file});
  await new Promise(r=>setTimeout(r,1500));
  if(pre) await send('Runtime.evaluate',{expression:pre});
  const expr=`(()=>{let e=${sel.startsWith('.')?`document.querySelector(${JSON.stringify(sel)})`:`[...document.querySelectorAll('.demo')].find(d=>d.textContent.includes(${JSON.stringify(sel)}))`};const r=e.getBoundingClientRect();return {x:r.x,y:r.y+scrollY,width:r.width,height:r.height}})()`;
  let c={x:0,y:0,width:1200,height:760};if(sel!=='body'){const r=await send('Runtime.evaluate',{expression:expr,returnByValue:true});c=r.result.result.value;}
  const shot=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{...c,scale:1}});
  fs.writeFileSync(new URL(`./${name}.png`,import.meta.url).pathname,Buffer.from(shot.result.data,'base64'));
  // dark contrast probe
  if(name==='dlg-dark'){const p=await send('Runtime.evaluate',{expression:`(()=>{const t=document.querySelector('.vp-dialog__title');const h=document.querySelector('.vp-dialog__header:not([hidden])');return [getComputedStyle(t).color,getComputedStyle(h).backgroundColor]})()`,returnByValue:true});console.log('dark title',p.result.result.value)}
  ws.close(); await fetch(`http://localhost:${port}/json/close/${t.id}`);
}
child.kill(); console.log('shots done');
