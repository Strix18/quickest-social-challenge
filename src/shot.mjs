import {createRequire} from 'module';import {pathToFileURL} from 'url';import fs from 'fs';
const [,,mod,out,mode]=process.argv;const {chromium}=createRequire(mod+'/')('playwright-core');
const b=await chromium.launch({channel:'chrome'});
const open=async(f,h)=>{const p=await b.newPage({viewport:{width:1080,height:h}});await p.goto(pathToFileURL(f).href,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);return p};
if(mode==='test'){const a=await open('post.html',1350);await a.screenshot({path:'../Quickest post.png'});
 const p=await open('reel.html',1920);let i=0;for(const t of [0.3,2.6,4.6,5.25,6.3,7.6,8.6,9.6]){await p.evaluate(t=>render(t),t);await p.screenshot({path:`${out}/s${i++}.png`})}}
else{fs.mkdirSync(out,{recursive:true});await Promise.all([0,1,2,3].map(async w=>{const p=await open('reel.html',1920);for(let i=w;i<300;i+=4){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`${out}/f${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:95})}}))}
await b.close();
