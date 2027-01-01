#!/usr/bin/env node
// 지도 릴스 오버레이 렌더러(투명 PNG). node studio/mapreel.js <cfg.json> <map.json> <outDir> [t,t,...]  시각을 주면 그 장면만
const{chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const[,,cf,mf,out,ts]=process.argv,cfg=JSON.parse(fs.readFileSync(cf)),map=JSON.parse(fs.readFileSync(mf));fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.join(__dirname,'templates','mapreel.html'));
const r=await p.evaluate(([m,c])=>window.init(m,c),[map,cfg]);console.log(JSON.stringify(r));
const fps=cfg.fps||30,total=r.end+(cfg.outro||0),L=ts?ts.split(',').map(Number):Array.from({length:Math.round(total*fps)},(_,i)=>i/fps);
for(let i=0;i<L.length;i++){await p.evaluate(t=>window.seek(t),L[i]);await p.screenshot({path:path.join(out,String(i+1).padStart(4,'0')+'.png'),omitBackground:true})}
await b.close()})();
