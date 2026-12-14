const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k of ['a','b','c']){await p.goto('file://'+process.cwd()+'/frame.html#'+k);await p.reload();await p.waitForTimeout(500);await p.screenshot({path:'f-'+k+'.jpg',type:'jpeg',quality:88});}
await b.close()})();
