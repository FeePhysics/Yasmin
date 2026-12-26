const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [f,o] of [['hw','การบ้าน_ติวเตรียมสอบเข้าม1_เศษส่วนและทศนิยม_SigmaP5.pdf'],['hw_key','เฉลย_การบ้าน_ติวเตรียมสอบเข้าม1_เศษส่วนและทศนิยม_SigmaP5.pdf']]){await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.evaluate(()=>document.fonts.ready);
const ov=await p.evaluate(()=>[...document.querySelectorAll('.pg,.list,.it')].filter(e=>e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1).length);
await p.pdf({path:o,width:'210mm',height:'297mm',printBackground:true});console.log(o,'overflow',ov)}await b.close()})()
