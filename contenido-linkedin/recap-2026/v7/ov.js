const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/overlays.html');const keys=await p.evaluate(()=>window.KEYS);require('fs').mkdirSync('ov',{recursive:true});
for(const k of keys){await p.goto('file://'+process.cwd()+'/overlays.html#'+encodeURIComponent(k));await p.reload();await p.waitForTimeout(200);await p.screenshot({path:'ov/'+k+'.png',omitBackground:true});}
await b.close();console.log(keys.length)})();
