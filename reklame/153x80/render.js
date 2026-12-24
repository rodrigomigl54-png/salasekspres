// node render.js [prefiks]   env: DPI (podrazumevano 150), BEZPDF=1 za brz pregled
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const dir=path.join(__dirname,'izvoz');const dpi=+(process.env.DPI||150);
const sve=fs.readdirSync(dir).filter(f=>f.endsWith('.html')&&(!process.argv[2]||f.startsWith(process.argv[2])));
const b=await chromium.launch({args:['--disable-gpu']});
for(const f of sve){const ime=f.replace('.html','');
 const p=await b.newPage({viewport:{width:5783,height:3024},deviceScaleFactor:dpi/96});
 p.on('requestfailed',r=>console.log('FAIL',r.url()));
 await p.goto('file://'+path.join(dir,f),{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
 await p.screenshot({path:path.join(dir,ime+'.png')});
 if(!process.env.BEZPDF)await p.pdf({path:path.join(dir,ime+'.pdf'),width:'1530mm',height:'800mm',printBackground:true,preferCSSPageSize:true});
 console.log('gotovo:',ime);await p.close()}
await b.close()})();
