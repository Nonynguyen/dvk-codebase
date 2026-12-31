// Chụp trang mockup bằng Chrome chạy ngầm.  node chup_trang.mjs <thư mục ra> "<tên>|<tham số>" ...   Thêm --do=<giây> để đo tốc độ khung hình.
import {spawn} from 'node:child_process';import fs from 'node:fs';import os from 'node:os';import path from 'node:path';
const [ra,...v]=process.argv.slice(2),doS=+(v.find(x=>x.startsWith('--do='))||'').slice(5)||0,viec=v.filter(x=>!x.startsWith('--')),R=process.env.DVK_CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe',tam=fs.mkdtempSync(path.join(os.tmpdir(),'tt-'));
fs.mkdirSync(ra,{recursive:true});const c=spawn(R,['--headless=new','--remote-debugging-port=0','--user-data-dir='+tam,'--window-size=1920,1080','--hide-scrollbars','--use-angle=d3d11','--no-first-run','about:blank'],{stdio:['ignore','ignore','pipe']});
const cong=await new Promise((k,l)=>{let s='';c.stderr.on('data',d=>{s+=d;const m=s.match(/ws:\/\/[^\s]+/);if(m)k(m[0])});setTimeout(()=>l('chrome khong mo'),15000)});
const goc='http://'+new URL(cong).host,cho=ms=>new Promise(k=>setTimeout(k,ms));
const t=(await(await fetch(goc+'/json')).json()).find(x=>x.type=='page'),ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(k=>ws.onopen=k);let id=0;const p={};
ws.onmessage=m=>{const j=JSON.parse(m.data);if(j.id)p[j.id]?.(j.result||j.error);else if(j.method=='Runtime.exceptionThrown')console.log('LOI',j.params.exceptionDetails.exception?.description);else if(j.method=='Runtime.consoleAPICalled')console.log(j.params.type,j.params.args.map(a=>a.description||a.value).join(' ').slice(0,1500))};
const g=(method,params={})=>new Promise(k=>{p[++id]=k;ws.send(JSON.stringify({id,method,params}))}),js=async x=>(await g('Runtime.evaluate',{expression:x,awaitPromise:true,returnByValue:true})).result?.value;
await g('Runtime.enable');await g('Page.enable');
for(const x of viec){const [ten,q,ma]=x.split('|');if(q.includes('dt=1'))await g('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
 await g('Page.navigate',{url:'http://127.0.0.1:4047/?'+q});for(let i=0;i<100;i++){await cho(100);if(await js(q.includes('tinh')?"document.title=='san sang'":"!!(window.TT&&TT.C)&&document.getElementById('bao').hidden"))break}
 if(doS&&!q.includes('tinh')){await cho(doS*1000);console.log(ten,'FPS',await js('Math.round(window.FPS)+" net "+TT.tl'))}
 if(ma)console.log(ten,JSON.stringify(await js(ma)));
 const s=await g('Page.captureScreenshot',{format:'jpeg',quality:92});if(s.data)fs.writeFileSync(path.join(ra,ten+'.jpg'),Buffer.from(s.data,'base64'));else console.log(ten,s)}
ws.close();c.kill();await cho(300);try{fs.rmSync(tam,{recursive:true,force:true})}catch{}process.exit(0);
