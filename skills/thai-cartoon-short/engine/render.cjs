const p=require('puppeteer-core'),fs=require('fs'),{pathToFileURL}=require('url');
function chrome(){
  const e=process.env;
  const list=[e.CHROME,
    '/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    ...[e.PROGRAMFILES,e['PROGRAMFILES(X86)'],e.LOCALAPPDATA].filter(Boolean).map(d=>d+'\\Google\\Chrome\\Application\\chrome.exe'),
    ...[e.PROGRAMFILES,e['PROGRAMFILES(X86)']].filter(Boolean).map(d=>d+'\\Microsoft\\Edge\\Application\\msedge.exe')];
  const hit=list.find(x=>x&&fs.existsSync(x));
  if(!hit){console.error('Chrome not found: set the CHROME environment variable to the browser executable');process.exit(1);}
  return hit;
}
(async()=>{const man=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const b=await p.launch({executablePath:chrome(),args:['--no-sandbox','--allow-file-access-from-files']});const g=await b.newPage();
for(const m of man){await g.setViewport({width:m.w,height:m.h,deviceScaleFactor:m.scale});await g.goto(pathToFileURL(m.html).href,{waitUntil:'load'});await g.evaluate(()=>document.fonts.ready);
await g.screenshot({path:m.png,omitBackground:true});}
await b.close()})().catch(e=>{console.error(e);process.exit(1)});
