const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:948,height:800},deviceScaleFactor:2});
for(const a of process.argv.slice(2)){const [f,o]=a.split('=');await p.goto('file://'+process.cwd()+'/'+f);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:o,fullPage:true});console.log(o)}await b.close()})()
