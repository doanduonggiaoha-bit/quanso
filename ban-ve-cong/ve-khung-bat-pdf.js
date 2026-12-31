const {chromium}=require('playwright'),fs=require('fs');const K=JSON.parse(fs.readFileSync('kb.json'));const O='/home/user/quanso/ban-ve-cong/bat-1-1/';
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const n of []){const svg=fs.readFileSync(O+`khung-tru-${n}-1-1.svg`,'utf8').replace(/<\?xml[^>]*>/,'');
await p.setContent(`<html><head><style>@page{size:140cm 350cm;margin:0}html,body{margin:0}</style></head><body>${svg}</body></html>`);
await p.pdf({path:O+`khung-tru-${n}-1-1.pdf`,width:'140cm',height:'350cm',margin:{top:0,left:0,right:0,bottom:0}});}
// ảnh xem trước
const pv=await b.newPage({viewport:{width:1400,height:1500}});
const mk=m=>K.pts.filter((_,i)=>i%2==0).map(([x,y])=>{const d=350-y,w=140-x;if(m){x=140-x;return `<line x1="0" y1="${y}" x2="${x}" y2="${y}" stroke="#999" stroke-width=".25" stroke-dasharray="1.5 1"/><text x="${x+2}" y="${y+1.3}" font-size="3.6">${w}</text><text x="-6" y="${y+1.3}" font-size="3.2" fill="#555" text-anchor="end">${d}</text>`}return `<line x1="${x}" y1="${y}" x2="140" y2="${y}" stroke="#999" stroke-width=".25" stroke-dasharray="1.5 1"/><text x="${x-2}" y="${y+1.3}" font-size="3.6" text-anchor="end">${String(w).replace('.',',')}</text><text x="146" y="${y+1.3}" font-size="3.2" fill="#555">${d}</text>`}).join('');
const one=(d,lab,tx,mir)=>`<g transform="translate(${tx},20)">${mk(mir)}<path d="${d}" fill="#fde7e7" stroke="#d01" stroke-width=".8"/><text x="70" y="372" font-size="7" font-weight="bold" text-anchor="middle">${lab}</text></g>`;
await pv.setContent(`<html><body style="margin:0;background:#fff"><svg width="1400" height="1500" viewBox="0 0 400 430" font-family="DejaVu Sans"><text x="200" y="11" font-size="9" font-weight="bold" text-anchor="middle">VIỀN KHUNG TRỤ 1:1 THEO SỐ ĐO THỰC TẾ (cm) – nhìn từ trước</text>${one(K.L,'TRỤ TRÁI',20,false)}${one(K.R,'TRỤ PHẢI',240,true)}<text x="200" y="425" font-size="5" text-anchor="middle">Rộng 140 × cao 350 (từ chân thanh B). Trụ phải lấy gương từ số đo trụ trái.</text></svg></body></html>`);
await pv.screenshot({path:O+'xem-truoc-khung-bat.png'});await b.close()})();
