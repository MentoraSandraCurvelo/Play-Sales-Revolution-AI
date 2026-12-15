const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const f of ['mie16-habla-con-tecnologia','lun21-regla-10-20-70']){await p.goto('file://'+__dirname+'/'+f+'.html');await p.waitForTimeout(400);await p.screenshot({path:__dirname+'/'+f+'.jpg',type:'jpeg',quality:92});}
await b.close();})();
