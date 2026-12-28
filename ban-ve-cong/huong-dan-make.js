const fs=require('fs');
const D=require('docx');
const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,WidthType,AlignmentType,BorderStyle,ShadingType,VerticalAlign,LevelFormat,ImageRun,HeadingLevel,PageBreak,Footer,PageNumber}=D;
const F="Times New Roman", SZ=26;
const plan=JSON.parse(fs.readFileSync('plan.json','utf8'));
const B={style:BorderStyle.SINGLE,size:6,color:"000000"};
const borders={top:B,bottom:B,left:B,right:B};
const TW=9638; // A4 21cm - 2*2cm lề
function cell(t,w,{bold=false,align=AlignmentType.LEFT,fill=null}={}){
  return new TableCell({width:{size:w,type:WidthType.DXA},borders,verticalAlign:VerticalAlign.CENTER,
    shading:fill?{type:ShadingType.CLEAR,fill,color:"auto"}:undefined,margins:{top:40,bottom:40,left:80,right:80},
    children:[].concat(t).map(x=>new Paragraph({alignment:align,children:[new TextRun({text:x,bold,font:F,size:24})]}))});
}
function table(widths,head,rows,center=[]){
  const tw=widths.reduce((a,b)=>a+b,0);
  return new Table({width:{size:tw,type:WidthType.DXA},columnWidths:widths,rows:[
    new TableRow({tableHeader:true,children:head.map((h,i)=>cell(h,widths[i],{bold:true,align:AlignmentType.CENTER,fill:"E7E6E6"}))}),
    ...rows.map(r=>{const o=Array.isArray(r)?{cells:r}:r;return new TableRow({cantSplit:true,children:o.cells.map((t,i)=>cell(t,widths[i],{bold:o.bold,align:center.includes(i)?AlignmentType.CENTER:AlignmentType.LEFT,fill:o.fill}))})})]});
}
const run=(x,o={})=>typeof x==="string"?new TextRun({text:x,font:F,size:o.size||SZ,bold:o.bold,italics:o.italics}):x;
const p=(t,o={})=>new Paragraph({alignment:o.align??AlignmentType.JUSTIFIED,spacing:{before:o.before??0,after:o.after??100,line:300},keepNext:o.keepNext,children:[].concat(t).map(x=>run(x,o))});
const b=(t)=>new Paragraph({numbering:{reference:"b",level:0},alignment:AlignmentType.JUSTIFIED,spacing:{after:60,line:300},children:[].concat(t).map(x=>run(x))});
const n=(ref,t)=>new Paragraph({numbering:{reference:ref,level:0},alignment:AlignmentType.JUSTIFIED,spacing:{after:60,line:300},children:[].concat(t).map(x=>run(x))});
const bo=(t)=>new TextRun({text:t,font:F,size:SZ,bold:true});
const h1=(t)=>new Paragraph({heading:HeadingLevel.HEADING_1,children:[new TextRun({text:t})]});
const h2=(t)=>new Paragraph({heading:HeadingLevel.HEADING_2,children:[new TextRun({text:t})]});
const img=(f,w,h,cap)=>[new Paragraph({alignment:AlignmentType.CENTER,keepNext:true,spacing:{before:120,after:40},children:[new ImageRun({type:"png",data:fs.readFileSync(f),transformation:{width:w,height:h}})]}),
  p(cap,{italics:true,align:AlignmentType.CENTER,size:22,after:160})];
let nref=0; const steps=[]; const N=()=>{const r="n"+(++nref);steps.push(r);return r;};

const body=[];
body.push(p("HƯỚNG DẪN THI CÔNG",{bold:true,size:36,align:AlignmentType.CENTER,after:40}));
body.push(p("CỔNG KHU TRƯNG BÀY SÁNG KIẾN, CẢI TIẾN, MÔ HÌNH HỌC CỤ HUẤN LUYỆN",{bold:true,size:26,align:AlignmentType.CENTER,after:40}));
body.push(p("Khung thép hộp 30×30×1.4 – lắp ghép tháo rời · Đơn vị trong tài liệu: cm",{italics:true,align:AlignmentType.CENTER,after:200}));

body.push(h1("1. TỔNG QUAN"));
body.push(table([4200,5438],["Thông số","Giá trị (cm)"],[
 ["Rộng tổng cổng","680"],["Lòng cổng (giữa 2 trụ)","400"],["Chân trụ loe / bệ trụ","140 / 100 (bệ cao 30)"],
 ["Đỉnh trụ: rộng / cao thấp / cao cao","80 / 360 / 380"],["Khung giữa (bảng chữ)","400 × 60, đáy ở cao 300"],
 ["Hàng tròn trên khung giữa","Ø50 ở giữa, hai bên Ø40, Ø30, Ø20"],["Cao tổng (đến đỉnh logo)","410"],["Chiều dày toàn bộ cổng","30"]],[1]));
body.push(p("",{after:60}));
body.push(p(["Cổng chia thành ",bo("3 cụm rời"),": 2 trụ (mỗi trụ gồm khung trụ và bệ hàn liền) và 1 khung giữa (đã hàn khung đỡ logo). Khung giữa bắt vào 2 trụ bằng 8 bu lông M8 nên tháo ra được khi vận chuyển."]));
body.push(p(["Mỗi cụm là một ",bo("hộp 2 mặt"),": khung mặt trước và khung mặt sau giống nhau, nối với nhau bằng các thanh giằng G dài 24 cm (2 thanh hộp 3 cm + giằng 24 cm = dày 30 cm)."]));
body.push(...img('tong.png',640,341,"Hình 1. Bản vẽ tổng – mặt đứng chính và mặt bên (đơn vị cm)"));

body.push(h1("2. DỤNG CỤ VÀ BẢO HỘ"));
[["Máy cắt bàn đá Ø355 (cắt thanh), máy cắt cầm tay Ø100 (cắt vát, chỉnh), máy mài."],
 ["Máy hàn que, que hàn Ø2.5; kìm, kẹp chữ C (ít nhất 4 cái), búa gõ xỉ."],
 ["Máy khoan, mũi khoan sắt Ø9 (bu lông M8) và Ø12 (tắc kê M10); máy khoan bê tông, mũi Ø12."],
 ["Thước dây 5 m, thước ê ke vuông, thước thủy, dây dọi, bút sơn/phấn, dây căng."],
 ["Cờ lê 13 (bu lông M8), cờ lê 17 (tắc kê M10); 2 thang chữ A."],
 ["Bảo hộ: mặt nạ hàn, kính cắt, găng tay da, giày bảo hộ, bình chữa cháy nhỏ."]].forEach(t=>body.push(b(t)));

body.push(h1("3. VẬT TƯ"));
body.push(table([600,3200,2500,800,1000,1538],["STT","Vật tư","Quy cách","ĐVT","SL","Ghi chú"],[
 {cells:["1","Thép hộp mạ kẽm","30×30×1.4, cây 6 m","cây","22","Có 1 cây dự phòng"],bold:true},
 ["2","Que hàn","Ø2.5","bó","1",""],["3","Đá cắt sắt lớn","Ø355","viên","2",""],["4","Đá cắt sắt nhỏ","Ø100","viên","6",""],
 ["5","Đá mài","Ø100","viên","2",""],["6","Bình xịt chống gỉ","400 ml","bình","2","Xịt mối hàn"],
 ["7","Bu lông + đai ốc + long đền","M8 × 80","bộ","8","Nối khung giữa"],["8","Bu lông nở (tắc kê sắt)","M10 × 100","bộ","8","Neo chân bệ"]],[0,3,4]));

body.push(h1("4. BẢNG CẮT THÉP"));
body.push(p("Ký hiệu thanh khớp với Hình 2 và Hình 3. Chiều dài là kích thước cắt gợi ý: nên cắt dư 0,5–1 cm, ướm trên mẫu rồi mài cho khít. Các thanh C và D phải ướm theo mẫu phóng 1:1 vì hai đầu cắt vát."));
body.push(table([900,3700,1500,1100,2438],["Ký hiệu","Tên thanh","Dài (cm)","Số lượng","Ghi chú"],[
 ["A","Thanh đáy mặt trụ","140","4","1 thanh / mặt"],["B","Thanh đứng mép trong trụ","327","4","Mặt áp khung giữa"],
 ["C","Thanh đỉnh xiên trụ","83","4","Vát 2 đầu"],
 ["D1","Viền cong, đoạn 380 → 300","80","4","Vát 2 đầu"],["D2","Viền cong, đoạn 300 → 220","80","4","Vát 2 đầu"],
 ["D3","Viền cong, đoạn 220 → 160","61","4","Vát 2 đầu"],["D4","Viền cong, đoạn 160 → 100","62","4","Vát 2 đầu"],
 ["D5","Viền cong, đoạn 100 → 30","72","4","Vát 2 đầu"],
 ["E1","Sườn ngang ở cao 90","111","4",""],["E2","Sườn ngang ở cao 150","94","4",""],["E3","Sườn ngang ở cao 210","83","4",""],
 ["E4","Sườn ngang ở cao 270","77","4",""],["E5","Sườn ngang ở cao 330","74","4",""],
 ["G","Giằng nối 2 mặt / thanh đứng bệ","24","64","28 trụ, 24 bệ, 12 khung giữa"],
 ["M","Thanh dài bệ","100","8","4 thanh / bệ"],["H","Thanh ngang khung giữa","400","4","2 thanh / mặt"],
 ["K","Thanh đứng khung giữa","54","12","6 thanh / mặt, cách 80"],["L","Thanh ngang đỡ logo","210","1",""],
 ["P1 – P4","Cột đỡ hình tròn","45 / 35 / 25 / 15","1 / 2 / 2 / 2","Dưới Ø50 / Ø40 / Ø30 / Ø20"],
 {cells:["","Tổng cộng","≈ 103,7 m","148 thanh",""],bold:true}],[0,2,3]));

body.push(h2("Sơ đồ cắt từ cây 6 m"));
body.push(p(["Cắt theo sơ đồ dưới đây hết ",bo("18 cây"),", còn ",bo("4 cây nguyên")," để dự phòng cắt hỏng hoặc làm thêm khung đỡ tấm ốp. Cắt các thanh dài trước, đoạn thừa dùng cho thanh ngắn. Viết ký hiệu lên từng thanh sau khi cắt."]));
body.push(table([1000,7238,1400],["Cây số","Các đoạn cắt (ký hiệu và dài cm)","Dư (cm)"],plan.map((r,i)=>[String(i+1),r[0],String(r[1])]),[0,2]));

body.push(h2("Bảng tọa độ phóng mẫu trụ 1:1"));
body.push(p("Bề rộng trụ đo ngang từ mép trong (thanh B) ra mép ngoài, tại từng cao độ tính từ mặt đất. Cao độ 30 là mặt trên của bệ. Dòng ghi “điểm gãy” là đầu các thanh D của viền cong."));
const co=[[380,"80,0",1],[360,"80,0"],[330,"80,4"],[300,"81,3",1],[270,"83,0"],[250,"84,6"],[220,"87,8",1],[210,"89,2"],[180,"94,0"],[160,"97,9",1],[150,"100,1"],[120,"107,7"],[100,"113,6",1],[90,"116,8"],[60,"127,5"],[30,"140,0",1]];
const half=8, W3=[1600,1600,1619,1600,1600,1619];
const rowsC=[];for(let i=0;i<half;i++){const a=co[i],c=co[i+half];rowsC.push({cells:[String(a[0]),a[1],a[2]?"điểm gãy":"",String(c[0]),c[1],c[2]?"điểm gãy":""]});}
body.push(table(W3,["Cao độ","Rộng","","Cao độ","Rộng",""],rowsC,[0,1,2,3,4,5]));

body.push(h1("5. CÁC BƯỚC THI CÔNG"));
body.push(h2("Bước 1. Chuẩn bị và phóng mẫu 1:1"));
let r=N();
["Chọn nền bê tông phẳng khoảng 5 × 5 m, quét sạch.",
 "Kẻ một đường thẳng làm mép trong trụ (thanh B). Vuông góc với nó, tại chân kẻ đường mặt bệ (cao độ 30).",
 "Từ đường mặt bệ, đánh dấu lên trên các cao độ trong bảng tọa độ. Tại mỗi cao độ đo ngang ra bề rộng tương ứng, chấm điểm.",
 "Nối các điểm gãy (380, 300, 220, 160, 100, 30) bằng đường thẳng: đó là viền ngoài D1 – D5. Kẻ đỉnh xiên C từ điểm 380 (rộng 80) đến mép trong ở cao 360.",
 "Kẻ các sườn E ở cao độ 90, 150, 210, 270, 330. Kiểm tra lại: đáy rộng 140, đỉnh rộng 80, mép trong cao 330 (từ 30 đến 360)."].forEach(t=>body.push(n(r,t)));
body.push(p(["Cả 4 khung mặt trụ có ",bo("cùng một hình"),", chỉ cần một mẫu. Trụ phải là trụ trái lật ngược lại."],{before:60}));
body.push(...img("h1.png",285,383,"Hình 2. Khung 1 mặt trụ – ký hiệu thanh và cao độ"));

body.push(h2("Bước 2. Cắt thép"));
r=N();
["Cắt theo sơ đồ cắt cây 6 m, cắt thanh dài (H, B, A) trước.",
 "Thanh A, B, E, G, H, K, M, L, P: cắt vuông góc. Thanh C và D: đặt lên mẫu, vạch góc vát ở hai đầu rồi mới cắt.",
 "Các thanh cùng ký hiệu phải dài bằng nhau: kẹp chụm lại, kiểm tra và mài cho bằng.",
 "Mài bavia đầu cắt, ghi ký hiệu bằng bút sơn."].forEach(t=>body.push(n(r,t)));

body.push(h2("Bước 3. Hàn 4 khung mặt trụ"));
r=N();
["Đặt thanh A, B, C, D1 – D5 lên mẫu, kẹp cố định. Hàn đính mỗi mối nối 1 – 2 điểm.",
 "Đo kiểm: đáy 140, đỉnh 80, đường chéo, chiều cao 330 / 350. Sai lệch không quá 0,5 cm thì mới hàn tiếp.",
 "Đặt các sườn E1 – E5 vào đúng cao độ, hàn đính.",
 "Hàn hoàn thiện các mối nối. Thép dày 1,4 mm dễ thủng: dùng que Ø2.5, dòng hàn nhỏ (khoảng 70 – 90 A), hàn đoạn ngắn và hàn xen kẽ hai bên để khung không bị vênh.",
 "Khung thứ 2, 3, 4: đặt chồng thanh lên khung thứ nhất làm khuôn để 4 khung giống hệt nhau."].forEach(t=>body.push(n(r,t)));

body.push(h2("Bước 4. Ghép 2 mặt thành hộp trụ"));
r=N();
["Dựng 2 khung mặt trụ đứng song song, cách nhau sao cho mặt ngoài đến mặt ngoài đúng 30 cm.",
 "Hàn giằng G (24 cm) nối 2 mặt tại 14 điểm: 4 góc khung (2 đầu thanh A, đỉnh trụ, đỉnh thanh B) và 2 đầu của mỗi sườn E.",
 "Hàn giằng ở các góc trước, kiểm tra trụ không bị xoắn (đặt trụ nằm trên nền phẳng, 4 góc đều chạm nền), rồi hàn các giằng còn lại."].forEach(t=>body.push(n(r,t)));

body.push(h2("Bước 5. Làm bệ và hàn vào chân trụ"));
r=N();
["Mỗi bệ: 2 khung mặt 100 × 30 (mỗi khung 2 thanh M + 3 thanh đứng G ở 2 đầu và giữa), nối 2 khung bằng 6 giằng G.",
 "Đặt trụ lên bệ: mép trong của bệ thẳng với mép trong trụ (thanh B). Phần loe của trụ nhô ra ngoài bệ 40 cm.",
 "Hàn thanh A của trụ vào thanh M trên của bệ, hàn cả mặt trước và mặt sau.",
 "Khoan sẵn 4 lỗ Ø12 xuyên qua thanh M dưới của bệ (cách 2 đầu khoảng 15 cm, ở cả mặt trước và mặt sau) để bắt tắc kê khi lắp dựng."].forEach(t=>body.push(n(r,t)));

body.push(h2("Bước 6. Làm khung giữa và khung đỡ logo"));
r=N();
["Mỗi mặt: 2 thanh H (400) trên và dưới, 6 thanh đứng K (54) cách đều 80 cm, có 2 thanh K nằm ở 2 đầu.",
 "Đo đường chéo của khung: 2 đường chéo phải bằng nhau (chênh không quá 0,5 cm). Khung dài 400 nên dễ cong: kiểm tra thẳng bằng dây căng.",
 "Nối 2 mặt bằng 12 giằng G tại trên và dưới mỗi thanh K.",
 "Khung đỡ logo (mặt trước): hàn 7 cột P đứng trên thanh H trên, tại tâm các hình tròn. Tính từ đầu trái khung giữa, tâm hình tròn lần lượt ở 95, 120, 155, 200, 245, 280, 305 cm. Hàn thanh L ngang nối các cột ở cao 10 cm trên mặt khung."].forEach(t=>body.push(n(r,t)));
body.push(...img('h2.png',620,434,"Hình 3. Khung giữa, khung đỡ logo, bệ và mặt cắt giằng"));

body.push(h2("Bước 7. Lắp thử và khoan lỗ bu lông"));
r=N();
["Đặt 2 trụ nằm hoặc dựng trên nền phẳng, mép trong cách nhau đúng 400 cm.",
 "Đưa khung giữa vào giữa: mặt trên khung giữa bằng đỉnh thanh B (cao 360), mặt trước khung giữa thẳng mặt trước trụ. Kẹp chặt.",
 "Tại mỗi đầu khoan 4 lỗ Ø9 xuyên qua thanh K đầu khung giữa và thanh B của trụ: 2 lỗ ở mặt trước, 2 lỗ ở mặt sau, cách mép trên và mép dưới khung giữa 10 cm.",
 "Bắt thử 8 bu lông M8 × 80, kiểm tra cổng vuông và đúng kích thước rồi tháo ra. Đánh dấu cặp lắp “T – T” (trái) và “P – P” (phải) để lắp lại đúng chỗ."].forEach(t=>body.push(n(r,t)));

body.push(h2("Bước 8. Hoàn thiện khung"));
r=N();
["Gõ xỉ, mài phẳng các mối hàn ở mặt sẽ ốp tấm.",
 "Xịt chống gỉ toàn bộ mối hàn, vết cắt, lỗ khoan (thép mạ kẽm chỉ cần xịt những chỗ này).",
 "Kiểm tra lại kích thước tổng theo bản vẽ trước khi ốp mặt."].forEach(t=>body.push(n(r,t)));

body.push(h2("Bước 9. Ốp mặt và dán hình"));
r=N();
["Ốp tấm (alu, formex hoặc bạt in, theo phương án của đơn vị) lên mặt trước và mặt sau từng cụm, bắt vít vào khung.",
 "Ốp viền hông của trụ (mép cong và mép trong) bằng dải tấm rộng 30 cm, uốn theo viền cong.",
 "Không ốp che lỗ bu lông ở mép trong trụ và hai đầu khung giữa; để lại ô hở hoặc nắp tháo được.",
 "Gắn logo Ø50 và trống đồng Ø40, Ø30, Ø20 vào các cột P bằng vít."].forEach(t=>body.push(n(r,t)));

body.push(h2("Bước 10. Vận chuyển và lắp dựng tại chỗ"));
r=N();
["Vận chuyển 3 cụm riêng. Mỗi trụ khoảng 55 kg (2 người khiêng), khung giữa khoảng 45 kg (2 – 3 người).",
 "Đánh dấu trên nền vị trí 2 bệ: mép trong 2 bệ cách nhau 400 cm, mặt trước 2 bệ thẳng hàng (căng dây).",
 "Dựng trụ thứ nhất vào vị trí, chống tạm. Kiểm tra trụ thẳng đứng theo 2 phương bằng thước thủy hoặc dây dọi. Dựng trụ thứ hai tương tự.",
 "Dùng 2 thang chữ A, 3 – 4 người nâng khung giữa lên, đặt vào giữa 2 trụ. Bắt 8 bu lông M8 theo dấu T – T, P – P, siết đều.",
 "Kiểm tra lại cổng thẳng đứng và vuông. Khoan nền bê tông Ø12 sâu 8 – 10 cm qua lỗ có sẵn ở bệ, đóng 8 tắc kê M10 và siết chặt.",
 "Nếu nền là đất hoặc cỏ: đè bao cát lên chân bệ và chằng dây từ đỉnh trụ xuống cọc ở phía trước và phía sau."].forEach(t=>body.push(n(r,t)));

body.push(h2("Bước 11. Kiểm tra trước khi bàn giao"));
body.push(table([600,4200,3638,1200],["STT","Hạng mục","Yêu cầu","Đạt"],[
 ["1","Rộng tổng / lòng cổng","680 / 400, sai lệch ≤ 1 cm",""],["2","Chiều cao trụ","360 / 380, sai lệch ≤ 1 cm",""],
 ["3","Đáy khung giữa / thông thủy","300 tính từ mặt đất",""],["4","Độ thẳng đứng trụ","Lệch ≤ 1 cm trên toàn chiều cao",""],
 ["5","Mối hàn","Kín, không nứt, không thủng, đã xịt chống gỉ",""],["6","Bu lông M8 nối khung giữa","Đủ 8 bộ, có long đền, đã siết chặt",""],
 ["7","Neo chân","Đủ 8 tắc kê hoặc có bao cát và dây chằng",""],["8","Tấm ốp, logo, trống đồng","Chắc chắn, không lung lay, không cạnh sắc",""]],[0,3]));

body.push(h1("6. AN TOÀN"));
["Mang đủ bảo hộ khi cắt và hàn. Không hàn gần vật dễ cháy (bạt, decal, sơn); để sẵn bình chữa cháy.",
 "Kiểm tra dây điện máy hàn, máy cắt trước khi làm; không để dây nằm trong nước.",
 "Khi nâng khung giữa phải có người giữ thang; không đứng dưới khung khi chưa bắt bu lông.",
 "Khi có gió lớn hoặc mưa bão: chằng thêm dây hoặc tháo khung giữa xuống.",
 "Tháo dỡ làm ngược lại: tháo tắc kê, tháo khung giữa trước, sau đó hạ 2 trụ."].forEach(t=>body.push(b(t)));

const numbering={config:[{reference:"b",levels:[{level:0,format:LevelFormat.BULLET,text:"•",alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:560,hanging:280}}}}]},
 ...steps.map(r=>({reference:r,levels:[{level:0,format:LevelFormat.DECIMAL,text:"%1.",alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:560,hanging:360}}}}]}))]};
const doc=new Document({numbering,
 styles:{default:{document:{run:{font:F,size:SZ}}},paragraphStyles:[
  {id:"Heading1",name:"Heading 1",basedOn:"Normal",next:"Normal",quickFormat:true,run:{font:F,size:28,bold:true},paragraph:{spacing:{before:280,after:120},keepNext:true,outlineLevel:0}},
  {id:"Heading2",name:"Heading 2",basedOn:"Normal",next:"Normal",quickFormat:true,run:{font:F,size:26,bold:true,italics:true},paragraph:{spacing:{before:200,after:80},keepNext:true,outlineLevel:1}}]},
 sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1134,bottom:1134,left:1134,right:1134}}},
  footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({children:["Trang ",PageNumber.CURRENT," / ",PageNumber.TOTAL_PAGES],font:F,size:20})]})]})},
  children:body}]});
Packer.toBuffer(doc).then(x=>fs.writeFileSync('/home/user/quanso/ban-ve-cong/huong-dan-thi-cong.docx',x));
