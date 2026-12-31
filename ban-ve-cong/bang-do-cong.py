# Bảng trống để thợ điền kích thước đường cong đo thực tế – mỗi 10 cm từ chân thanh B
W,H=1414,2000
o=[];a=o.append
def T(x,y,t,s=18,an="middle",b=False):
    a(f'<text x="{x:.1f}" y="{y:.1f}" font-family="DejaVu Sans" font-size="{s}" text-anchor="{an}" font-weight="{"bold" if b else "normal"}">{t}</text>')
def R(x,y,w,h,f="#fff",sw=1.2): a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="#000" stroke-width="{sw}"/>')
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a(f'<rect width="{W}" height="{H}" fill="#fff"/>')
T(W/2,70,"BẢNG ĐO KÍCH THƯỚC ĐƯỜNG CONG TRỤ (THỰC TẾ)",30,b=True)
T(W/2,108,"Đơn vị: cm. Đo ngang từ mép trong thanh B ra mép ngoài đường cong. Mốc 0 = chân thanh B (chỗ đáy rộng 140).",17)
T(W/2,136,"Đứng trước cổng nhìn vào để xác định trụ trái / trụ phải.",17)
X=70; cw=[120,110,280,280,280]; heads=[("Từ chân B",""),("Cao độ",""),("TRỤ TRÁI","mặt trước"),("TRỤ TRÁI","mặt sau"),("TRỤ PHẢI","mặt trước")]
heads=[("Từ chân B",""),("Cao độ",""),("TRỤ TRÁI",""),("TRỤ PHẢI",""),("GHI CHÚ","")]
cw=[150,130,310,310,374]
Y=180; HH=70; RH=46
D=list(range(0,351,10))
x=X
for (h1,h2),w in zip(heads,cw):
    R(x,Y,w,HH,"#ddd",2); T(x+w/2,Y+44,h1,21,b=True); x+=w
for i,d in enumerate(D):
    y=Y+HH+i*RH; x=X
    for j,w in enumerate(cw):
        R(x,y,w,RH,"#f3f3f3" if j<2 else "#fff")
        if j==0: T(x+w/2,y+31,str(d),21,b=True)
        if j==1: T(x+w/2,y+31,str(30+d),19)
        if j==4 and d==0: T(x+10,y+31,"đáy (thiết kế 140)",16,an="start")
        if j==4 and d==330: T(x+10,y+31,"đỉnh thanh B",16,an="start")
        if j==4 and d==350: T(x+10,y+31,"đỉnh cao mép ngoài",16,an="start")
        x+=w
R(X,Y,sum(cw),HH+len(D)*RH,"none",2.5)
y=Y+HH+len(D)*RH+40
T(X,y,"Người đo: ............................................     Ngày đo: ......../......../............",19,an="start")
T(X,y+40,"• Ghi số đến 0,5 cm (VD: 112,5). Chỗ nào không đo được thì bỏ trống. Gửi lại bảng để vẽ mẫu bạt theo khung thực tế.",16,an="start")
a('</svg>')
s="\n".join(o)
open('/tmp/claude-0/s/283339668961/scratchpad/bangdo.svg','w').write(s)
open('/tmp/claude-0/s/283339668961/scratchpad/bangdo.html','w').write('<html><head><style>@page{size:A4;margin:0}html,body{margin:0;width:210mm;height:296mm}</style></head><body>'+s.replace(f'width="{W}" height="{H}"','width="100%" height="100%"',1)+'</body></html>')
