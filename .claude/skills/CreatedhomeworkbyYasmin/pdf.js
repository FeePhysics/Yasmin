// node pdf.js <ชื่อไฟล์การบ้าน.pdf> <ชื่อไฟล์เฉลย.pdf>  — แปลง hw.html / hw_key.html เป็น PDF + ตรวจล้นกรอบ
const {chromium}=require('playwright');(async()=>{const [o1,o2]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage();let bad=0;
for(const [f,o] of [['hw',o1||'hw.pdf'],['hw_key',o2||'hw_key.pdf']]){await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>({box:[...document.querySelectorAll('.pg,.list,.it')].filter(e=>e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1).length,
 line:[...document.querySelectorAll('.tx,.s')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent.slice(0,30)),
 workspace_mm:[...document.querySelectorAll('.sp')].map(e=>Math.round(e.getBoundingClientRect().height/3.78)).join(',')}));
bad+=r.box+r.line.length;await p.pdf({path:o,width:'210mm',height:'297mm',printBackground:true});console.log(o,JSON.stringify(r))}
await b.close();console.log(bad?'⚠ มีส่วนล้นกรอบ — ต้องแก้':'✓ ไม่มีส่วนล้นกรอบ')})()
