const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [h,o,sel] of [['ws.html','ใบงาน_โจทย์ระคนเศษส่วน_ฉบับคิดง่าย_40ข้อ.pdf','.it'],['key.html','เฉลยละเอียด_โจทย์ระคนเศษส่วน_ฉบับคิดง่าย_40ข้อ.pdf','.fq']]){
await p.goto('file://'+process.cwd()+'/'+h);await p.evaluate(()=>document.fonts.ready);
console.log(h,await p.evaluate(sel=>{const o=[];document.querySelectorAll(sel).forEach((q,i)=>{const r=q.getBoundingClientRect();q.querySelectorAll('.row>*,.chain,.ans,.sg').forEach(c=>{if(c.getBoundingClientRect().right>r.right+1)o.push('w'+(i+1))});if(q.scrollHeight>q.clientHeight+1)o.push('t'+(i+1))});return [...new Set(o)]},sel));
await p.pdf({path:o,width:'210mm',height:'297mm',printBackground:true,preferCSSPageSize:true});}
await b.close()})()
