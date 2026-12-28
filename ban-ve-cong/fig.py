import math
def ox(y): t=(380-y)/350; return 60*(1-t**2.6)
def T(x,y,t,s=20,a="middle",w="normal",rot=None):
    r=f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="DejaVu Sans" font-size="{s}" text-anchor="{a}" font-weight="{w}"{r}>{t}</text>'
def L(x1,y1,x2,y2,w=5,d=None):
    dd=f' stroke-dasharray="{d}"' if d else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="{w}" stroke-linecap="square"{dd}/>'
def svg(w,h,body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#fff"/>{"".join(body)}</svg>'
def lab(x,y,t): return f'<rect x="{x-24}" y="{y-16}" width="48" height="30" rx="6" fill="#fff" stroke="#000" stroke-width="1.5"/>'+T(x,y+7,t,18,w="bold")

# ---- Hình 1: khung 1 mặt trụ (trụ trái, nhìn từ trước)
S=2.6; X0=260; Y0=1110
P=lambda x,y:(X0+x*S,Y0-y*S)
b=[]
b.append(T(450,40,"KHUNG 1 MẶT TRỤ (làm 4 khung giống nhau)",26,w="bold"))
b.append(T(450,70,"Nhìn từ trước, trụ trái. Đơn vị: cm. Chiều cao đo từ mặt đất.",17))
# bệ (nét đứt)
bx,by=P(40,30); b.append(f'<rect x="{bx}" y="{by}" width="{100*S}" height="{30*S}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="10 6"/>')
b.append(T(P(90,15)[0],P(90,15)[1]+8,"BỆ (khung riêng)",16))
# A,B,C
b.append(L(*P(0,30),*P(140,30))); b.append(L(*P(140,30),*P(140,360))); b.append(L(*P(140,360),*P(60,380)))
br=[380,300,220,160,100,30]
for i,(y1,y2) in enumerate(zip(br,br[1:]),1):
    b.append(L(*P(ox(y1),y1),*P(ox(y2),y2)))
    mx,my=P((ox(y1)+ox(y2))/2,(y1+y2)/2); b.append(lab(mx-38,my,f"D{i}"))
for y in br:
    x,yy=P(ox(y),y); b.append(f'<circle cx="{x}" cy="{yy}" r="7" fill="#000"/>')
for i,y in enumerate([90,150,210,270,330],1):
    b.append(L(*P(ox(y),y),*P(140,y),w=4)); mx,my=P((ox(y)+140)/2,y); b.append(lab(mx,my-22,f"E{i}"))
b.append(lab(P(70,30)[0],P(70,30)[1]-24,"A")); b.append(lab(P(140,200)[0]+38,P(140,200)[1],"B")); b.append(lab(P(100,370)[0],P(100,370)[1]-30,"C"))
# thang cao độ bên phải
xr=P(140,0)[0]+110
b.append(L(xr,P(0,30)[1],xr,P(0,380)[1],w=1.5))
for y in [30,90,100,150,160,210,220,270,300,330,360,380]:
    yy=P(0,y)[1]; b.append(L(xr-8,yy,xr+8,yy,w=1.5)); b.append(T(xr+16,yy+6,str(y),16,a="start"))
b.append(T(xr+10,P(0,388)[1]-8,"Cao độ",16,a="start",w="bold"))
b.append(T(P(140,0)[0]-10,P(0,240)[1],"Mép trong (áp khung giữa)",15,a="end"))
b.append(T(X0-10,Y0+80,"●  điểm gãy khúc của viền cong – đo theo bảng tọa độ",16,a="start"))
open('h1.svg','w').write(svg(900,1210,b))

# ---- Hình 2: khung giữa + khung đỡ logo, bệ, mặt cắt giằng
S=2.0; X0=90; Y0=330
P=lambda x,y:(X0+x*S,Y0-y*S)
b=[]
b.append(T(500,40,"KHUNG GIỮA 400 × 60 (1 mặt) VÀ KHUNG ĐỠ LOGO",24,w="bold"))
b.append(L(*P(0,0),*P(400,0))); b.append(L(*P(0,60),*P(400,60)))
for i in range(6):
    x=i*80; b.append(L(*P(x,0),*P(x,60),w=4))
b.append(lab(*P(200,0)[0:1],P(0,0)[1]+30) if False else lab(P(200,0)[0],P(200,0)[1]+30,"H"))
b.append(lab(P(200,60)[0],P(200,60)[1]+28,"H"))
b.append(lab(P(120,30)[0],P(120,30)[1],"K"))
for x in (0,400):
    for y in (10,50):
        cx,cy=P(x,y); b.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#fff" stroke="#000" stroke-width="3"/>')
b.append(T(P(0,0)[0],P(0,0)[1]+58,"○ lỗ bu lông M8 (cách mép 10)",15,a="start"))
for i in range(5):
    x1,y=P(i*80,0); x2,_=P((i+1)*80,0); b.append(T((x1+x2)/2,y+90,"80",16))
b.append(L(*P(0,-35),*P(400,-35),w=1.2)); b.append(T(P(200,-35)[0],P(200,-35)[1]-6+50,"",1))
# logo frame
cs=[(95,20),(120,30),(155,40),(200,50),(245,40),(280,30),(305,20)]
ph={20:15,30:25,40:35,50:45}
b.append(L(*P(95,70),*P(305,70),w=4)); b.append(lab(P(325,70)[0],P(325,70)[1]+4,"L"))
for cx,d in cs:
    x,y=P(cx,60+d/2); b.append(f'<circle cx="{x}" cy="{y}" r="{d/2*S}" fill="none" stroke="#000" stroke-width="1.5" stroke-dasharray="8 5"/>')
    b.append(L(*P(cx,60),*P(cx,60+ph[d]),w=4))
    b.append(T(P(cx,0)[0],P(0,60+d+6)[1],f"Ø{d}",14))
b.append(T(P(0,0)[0],P(0,0)[1]+120,"Cột đỡ P (dưới tâm mỗi hình tròn) cao 15 / 25 / 35 / 45 cho Ø20 / Ø30 / Ø40 / Ø50.",15,a="start"));b.append(T(P(0,0)[0],P(0,0)[1]+142,"Thanh L dài 210, hàn ngang ở cao 10 trên mặt khung giữa.",15,a="start"))

# bệ
BX,BY=90,560; s=2.4
b.append(T(BX,BY-20,"BỆ 100 × 30 × 30 (nhìn trước)",20,a="start",w="bold"))
b.append(f'<rect x="{BX}" y="{BY}" width="{100*s}" height="{30*s}" fill="none" stroke="#000" stroke-width="5"/>')
b.append(L(BX+50*s,BY,BX+50*s,BY+30*s,w=4)); b.append(lab(BX+25*s,BY-2,"M")); b.append(lab(BX+75*s,BY+30*s+4,"M"))
b.append(T(BX+100*s+12,BY+40,"đứng G",15,a="start"))
# mặt cắt giằng
SX,SY=560,560; s=6
b.append(T(SX,SY-20,"MẶT CẮT: 2 MẶT KHUNG + GIẰNG G",20,a="start",w="bold"))
b.append(f'<rect x="{SX}" y="{SY}" width="{3*s}" height="{3*s}" fill="#000"/>')
b.append(f'<rect x="{SX+27*s}" y="{SY}" width="{3*s}" height="{3*s}" fill="#000"/>')
b.append(f'<rect x="{SX+3*s}" y="{SY}" width="{24*s}" height="{3*s}" fill="#fff" stroke="#000" stroke-width="2"/>')
b.append(T(SX+15*s,SY+3*s/2+6,"G = 24",15,w="bold"))
b.append(T(SX+1.5*s,SY+3*s+26,"mặt trước",14)); b.append(T(SX+28.5*s,SY+3*s+26,"mặt sau",14))
b.append(L(SX,SY+3*s+45,SX+30*s,SY+3*s+45,w=1.2)); b.append(T(SX+15*s,SY+3*s+66,"tổng dày 30",15))
open('h2.svg','w').write(svg(1000,700,b))
