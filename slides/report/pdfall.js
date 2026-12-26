// รวมรายงานรายบุคคลเป็น PDF (ทีละหน้า A4) : node pdfall.js out_dir 0 1 2 ...
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});
const [dir,...ids]=process.argv.slice(2);
for(const j of ids){await p.goto('file://'+process.cwd()+'/r_'+j+'.html');await p.waitForFunction(()=>document.body.dataset.fit);
await p.pdf({path:`${dir}/p_${String(j).padStart(2,'0')}.pdf`,format:'A4',printBackground:true,margin:{top:0,bottom:0,left:0,right:0},pageRanges:'1'})}await b.close()})()
