// node render.js [prefiks]  -> izvoz/*.pdf (vektorski, za štampu) i izvoz/*.png (pregled, providna pozadina)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const dir=path.join(__dirname,process.env.DIR||'izvoz');const dpi=+(process.env.DPI||100);
const sve=fs.readdirSync(dir).filter(f=>f.endsWith('.html')&&(!process.argv[2]||f.startsWith(process.argv[2])));
const b=await chromium.launch();
for(const f of sve){const ime=f.replace('.html','');const html=fs.readFileSync(path.join(dir,f),'utf8');
 const m=html.match(/@page\{size:([\d.]+)mm ([\d.]+)mm/);const w=+m[1],h=+m[2];
 const p=await b.newPage({viewport:{width:Math.round(w*96/25.4),height:Math.round(h*96/25.4)},deviceScaleFactor:dpi/96});
 p.on('requestfailed',r=>console.log('FAIL',r.url()));
 await p.goto('file://'+path.join(dir,f),{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>document.body.dataset.gotovo,{timeout:20000}).catch(()=>{});await p.waitForTimeout(300);
 await p.screenshot({path:path.join(dir,ime+'.png'),});
 if(!process.env.BEZPDF)await p.pdf({path:path.join(dir,ime+'.pdf'),width:w+'mm',height:h+'mm',printBackground:true,});
 await p.close()}
await b.close();console.log('gotovo',sve.length)})();
