const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [h,o] of [['ws.html','แบบฝึกหัด_เส้นขนาน_ป5_4หน้า.pdf'],['key.html','เฉลย_แบบฝึกหัด_เส้นขนาน_ป5.pdf']]){
await p.goto('file://'+process.cwd()+'/'+h);await p.evaluate(()=>document.fonts.ready);
console.log(h,await p.evaluate(()=>{const o=[];document.querySelectorAll('.pg').forEach((pg,i)=>{if(pg.scrollHeight>pg.clientHeight+1)o.push('p'+(i+1)+' OVER')});document.querySelectorAll('.it,.sy').forEach((q,i)=>{if(q.scrollWidth>q.clientWidth+1||q.scrollHeight>q.clientHeight+1)o.push('x'+i)});return o}));
await p.pdf({path:o,width:'210mm',height:'297mm',printBackground:true,preferCSSPageSize:true});}
await b.close()})()
