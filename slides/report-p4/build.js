// node build.js out.pdf : overview.html → PDF A4 + ตรวจการล้น
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});
await p.goto('file://'+process.cwd()+'/overview.html');await p.waitForSelector('body[data-done]');await p.waitForTimeout(200);
console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.pg')].map(g=>{const ft=g.querySelector('.ft').getBoundingClientRect().top;let w=-99;g.querySelectorAll('.bd *').forEach(e=>{const r=e.getBoundingClientRect();if(r.height)w=Math.max(w,r.bottom-ft)});
const cut=[...g.querySelectorAll('.t')].filter(e=>e.scrollWidth>e.clientWidth+1).length;return {clear:-Math.round(w),cut}}))));
await p.pdf({path:process.argv[2],format:'A4',printBackground:true});await b.close()})()
