const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=1;i<=8;i++){const f='error-'+String(i).padStart(2,'0');await p.goto('file://'+__dirname+'/'+f+'.html');await p.waitForTimeout(300);await p.screenshot({path:__dirname+'/'+f+'.jpg',type:'jpeg',quality:90});}
await b.close();})();
