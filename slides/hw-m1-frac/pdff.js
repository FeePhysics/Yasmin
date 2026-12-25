const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [f,o] of [['hwf','hwf.pdf'],['hwf_key','hwf_key.pdf']]){await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.evaluate(()=>document.fonts.ready);
const ov=await p.evaluate(()=>[...document.querySelectorAll('.q,.pg,.list')].filter(e=>e.scrollHeight>e.clientHeight+1).length);
await p.pdf({path:o,width:'210mm',height:'297mm',printBackground:true});console.log(o,'overflow',ov)}await b.close()})()
