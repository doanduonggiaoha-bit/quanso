const {chromium}=require('playwright');
(async()=>{const srv=require('http').createServer((q,s)=>{const f=require('path').join(__dirname,decodeURIComponent(q.url.split('?')[0]));require('fs').readFile(f,(e,d)=>{if(e){s.writeHead(404);return s.end();}s.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':'text/html'});s.end(d);});}).listen(8765);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const v of ['1','2','3']){const p=await b.newPage({viewport:{width:2400,height:1600}});p.on('console',m=>console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8765/index.html?v='+v);await p.waitForFunction('window.DONE',null,{timeout:120000});await p.screenshot({path:`/tmp/claude-0/s/283339668961/scratchpad/p3d/v${v}.png`});await p.close();}
await b.close();srv.close();})();
