import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import { spawn } from 'node:child_process';
const kit='/Users/chrisbrown/vp-toolkit';
const woff=fs.readFileSync(kit+'/Foundations/audit/assets/Lexend-Variable.woff2').toString('base64');
const face=`src:url(data:font/woff2;base64,${woff}) format("woff2")`;
const inject=`(async()=>{const s=document.createElement('style');s.textContent='@font-face{font-family:"Lexend";font-weight:100 900;${face}}';document.head.appendChild(s);await Promise.allSettled([400,500,600,700].map(w=>document.fonts.load(w+' 14px Lexend')));return true})()`;
const targets = JSON.parse(fs.readFileSync(''+new URL('./targets.json',import.meta.url).pathname+'','utf8'));
const CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const port=9444; const profile=fs.mkdtempSync(path.join(os.tmpdir(),'vpkit-chrome-'));
const child=spawn(CHROME,['--headless=new',`--remote-debugging-port=${port}`,`--user-data-dir=${profile}`,'--no-first-run','about:blank'],{stdio:'ignore'});
const alive=async()=>{try{return (await fetch(`http://localhost:${port}/json/version`)).ok}catch{return false}};
for(let i=0;i<60&&!(await alive());i++) await new Promise(r=>setTimeout(r,200));
const out={};
for(const [file,sels,pre] of targets){
  const t=await (await fetch(`http://localhost:${port}/json/new?about:blank`,{method:'PUT'})).json();
  const ws=new WebSocket(t.webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
  let id=0; const pend=new Map();
  ws.onmessage=m=>{const d=JSON.parse(m.data); if(pend.has(d.id)){pend.get(d.id)(d);pend.delete(d.id)}};
  const send=(method,params={})=>new Promise(res=>{const i=++id;pend.set(i,res);ws.send(JSON.stringify({id:i,method,params}))});
  await send('Network.enable'); await send('Network.setBlockedURLs',{urls:['http://*','https://*']});
  await send('Emulation.setDeviceMetricsOverride',{width:1600,height:1000,deviceScaleFactor:1,mobile:false});
  await send('Page.enable'); await send('Page.navigate',{url:'file://'+kit+'/'+file});
  await new Promise(r=>setTimeout(r,1500));
  await send('Runtime.evaluate',{expression:inject,awaitPromise:true,returnByValue:true});
  if(pre) await send('Runtime.evaluate',{expression:pre,returnByValue:true});
  const expr=`(${function(sels){
    const res={};
    for(const s of sels){
      const els=[...document.querySelectorAll(s)].slice(0,40);
      const rows=els.map(e=>{const c=getComputedStyle(e),r=e.getBoundingClientRect();
        return {h:+r.height.toFixed(1),w:+r.width.toFixed(1),fs:c.fontSize,lh:c.lineHeight,fw:c.fontWeight,pad:c.padding,rad:c.borderRadius,bw:c.borderTopWidth,gap:c.gap,mb:c.marginBottom,ff:c.fontFamily.split(',')[0],tt:c.textTransform,sh:c.boxShadow==='none'?'':'sh'}});
      const key=r=>JSON.stringify(r); const cnt={}; rows.forEach(r=>cnt[key(r)]=(cnt[key(r)]||0)+1);
      res[s]={n:els.length,variants:Object.entries(cnt).map(([k,v])=>[JSON.parse(k),v])};
    } return res}})(${JSON.stringify(sels)})`;
  const r=await send('Runtime.evaluate',{expression:expr,returnByValue:true});
  out[file]=r.result?.result?.value ?? r;
  ws.close(); await fetch(`http://localhost:${port}/json/close/${t.id}`);
}
child.kill();
fs.writeFileSync(new URL('./out.json',import.meta.url).pathname,JSON.stringify(out,null,1));
console.log('done');
