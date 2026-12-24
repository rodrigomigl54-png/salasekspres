// Logo u vektorskom PDF-u: node napravi.js
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const img=path.resolve(__dirname,'../../public/assets/img');
const W=400,H=+(400*765/1190).toFixed(2),M=12;
const varijante=[['Salas_Ekspres_logo_plavi','salas_t.svg','transparent'],['Salas_Ekspres_logo_beli','salas_w.svg','transparent'],['Salas_Ekspres_logo_beli_na_tamnoj','salas_w.svg','#132F4E']];
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [ime,svg,bg] of varijante){
 const pw=W+2*M,ph=H+2*M;
 await p.setContent(`<html><head><style>@page{size:${pw}mm ${ph}mm;margin:0}*{margin:0;padding:0}html,body{width:${pw}mm;height:${ph}mm;background:${bg};-webkit-print-color-adjust:exact;print-color-adjust:exact}svg.l{display:block;position:absolute;left:${M}mm;top:${M}mm;width:${W}mm;height:${H}mm}</style></head><body>${fs.readFileSync(path.join(img,svg),'utf8').replace(/<\?xml[^>]*>/,'').replace('<svg','<svg class="l"')}</body></html>`,{waitUntil:'load'});
 await p.pdf({path:path.join(__dirname,ime+'.pdf'),width:pw+'mm',height:ph+'mm',printBackground:true,omitBackground:bg==='transparent',preferCSSPageSize:true});
 await p.setViewportSize({width:Math.round(pw*3.78),height:Math.round(ph*3.78)});
 await p.screenshot({path:'/tmp/claude-0/s/415744769678/scratchpad/'+ime+'.png',omitBackground:bg==='transparent'});
 console.log(ime);}
await b.close()})();
