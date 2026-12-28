const {chromium}=require('playwright');
(async()=>{const srv=require('http').createServer((q,s)=>{const f=require('path').join(__dirname,decodeURIComponent(q.url.split('?')[0]));require('fs').readFile(f,(e,d)=>{if(e){s.writeHead(404);return s.end();}s.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':'text/html'});s.end(d);});}).listen(8768);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const v of ['1','2','3']){const p=await b.newPage({viewport:{width:2000,height:1400}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8768/moc4.html?v='+v);await p.waitForFunction('window.DONE',null,{timeout:120000});await p.screenshot({path:`/tmp/claude-0/s/283339668961/scratchpad/p3d/q${v}.png`});await p.close();}
await b.close();srv.close();})();
