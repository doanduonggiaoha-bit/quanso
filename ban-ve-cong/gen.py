import math
S=150
out=[]
def a(s): out.append(s)
W,C,b,a_top,H,E,D=6.2,4.2,1.0,0.6,3.6,0.4,0.6
bb=3.55; bt=bb-D  # banner top/bottom (y)
FX0,FY0=330,1200
def P(x,y,X0=FX0,Y0=FY0): return (X0+x*S, Y0-y*S)
def pts(l,**k): return " ".join(f"{P(x,y,**k)[0]:.1f},{P(x,y,**k)[1]:.1f}" for x,y in l)
RED="#d7261e";YEL="#ffd400";BLUE="#1f6fd1";LINE="#222"
def text(x,y,t,size=18,anchor="middle",fill="#111",weight="normal",rot=None,fam="DejaVu Sans"):
    r=f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
    a(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{r}>{t}</text>')
DIM="#0a3d91"
def dimh(x1,x2,y,label,ext_from=None):
    # x1,x2,y in px
    if ext_from is not None:
        for xx,yy in ext_from: a(f'<line x1="{xx}" y1="{yy}" x2="{xx}" y2="{y+(8 if y>yy else -8)}" stroke="{DIM}" stroke-width="1"/>')
    a(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{DIM}" stroke-width="1.4" marker-start="url(#t)" marker-end="url(#t)"/>')
    text((x1+x2)/2,y-7,label,16,fill=DIM,weight="bold")
def dimv(y1,y2,x,label,ext_from=None):
    if ext_from is not None:
        for xx,yy in ext_from: a(f'<line x1="{xx}" y1="{yy}" x2="{x+(8 if x>xx else -8)}" y2="{yy}" stroke="{DIM}" stroke-width="1"/>')
    a(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{DIM}" stroke-width="1.4" marker-start="url(#t)" marker-end="url(#t)"/>')
    text(x-7,(y1+y2)/2,label,16,fill=DIM,weight="bold",rot=-90)

Wpx,Hpx=2950,1840
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wpx}" height="{Hpx}" viewBox="0 0 {Wpx} {Hpx}">')
a('<defs><marker id="t" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="12" markerHeight="12" orient="auto"><line x1="1" y1="9" x2="9" y2="1" stroke="#0a3d91" stroke-width="1.6"/></marker>'
  f'<linearGradient id="col" x1="0" x2="1"><stop offset="0" stop-color="{RED}"/><stop offset=".45" stop-color="#f0682a"/><stop offset=".5" stop-color="{YEL}"/><stop offset=".55" stop-color="#f0682a"/><stop offset="1" stop-color="{RED}"/></linearGradient>'
  '<pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#eef1f6" stroke-width="1"/></pattern>'
  '<pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="10" stroke="#777" stroke-width="1"/></pattern></defs>')
a(f'<rect width="{Wpx}" height="{Hpx}" fill="#fff"/><rect width="{Wpx}" height="{Hpx}" fill="url(#grid)"/>')
a(f'<rect x="20" y="20" width="{Wpx-40}" height="{Hpx-40}" fill="none" stroke="#111" stroke-width="4"/>')
a(f'<rect x="32" y="32" width="{Wpx-64}" height="{Hpx-64}" fill="none" stroke="#111" stroke-width="1"/>')
text(Wpx/2,92,"BẢN VẼ CỔNG KHU TRƯNG BÀY SÁNG KIẾN, CẢI TIẾN, MÔ HÌNH HỌC CỤ HUẤN LUYỆN",34,weight="bold")
text(Wpx/2,128,"Kích thước theo ước lượng từ ảnh hiện trạng · Đơn vị: mm",18,fill="#555")

# ---------- FRONT ELEVATION ----------
# ground
gx1,gy=P(-0.5,0); gx2,_=P(W+0.5,0)
a(f'<line x1="{gx1}" y1="{gy}" x2="{gx2}" y2="{gy}" stroke="#111" stroke-width="2.5"/>')
a(f'<rect x="{gx1}" y="{gy}" width="{gx2-gx1}" height="14" fill="url(#hatch)"/>')
# carpet
cx1,cy1=P(b,0.03); cx2,_=P(W-b,0)
a(f'<rect x="{cx1}" y="{cy1}" width="{cx2-cx1}" height="{0.03*S}" fill="#3aa64a"/>')
def column(side):
    # side=0 left,1 right ; local mirrored
    def m(x): return x if side==0 else W-x
    out_top=b-a_top
    # body outline: inner straight at x=b, outer curve from (out_top,H) to (0,E)
    curve=[]
    for i in range(0,21):
        t=i/20; y=H-(H-E)*t
        x=out_top*(1-t**2.2)
        curve.append((x,y))
    poly=[(b,E),(b,H+0.05)]+[(out_top,H-0.05)] + curve[1:]
    # top slanted: inner higher
    poly=[(m(x),y) for x,y in poly]
    a(f'<polygon points="{pts(poly)}" fill="url(#col)" stroke="{BLUE}" stroke-width="5" stroke-linejoin="round"/>')
    # dove/wing hint at top
    x0,y0=P(m(out_top+0.05),H-0.08); x1,y1=P(m(b-0.05),H-0.25)
    a(f'<path d="M{x0},{y0} Q{(x0+x1)/2},{y0+30} {x1},{y1}" fill="none" stroke="#f6a94a" stroke-width="3"/>')
    # emblem
    ex,ey=P(m(out_top+a_top/2+0.02),H-0.55)
    if side==0:
        text(ex,ey+22,"☭",62,fill=YEL,weight="bold")
    else:
        text(ex,ey+24,"★",70,fill=YEL)
    words=["TRUNG THÀNH","ĐOÀN KẾT","TỰ LỰC"] if side==0 else ["SÁNG TẠO","TINH NHUỆ","QUYẾT THẮNG"]
    for i,wd in enumerate(words):
        yy=2.45-i*0.55
        t=(H-yy)/(H-E); xo=out_top*(1-t**2.2)
        cxm=m((xo+b)/2)
        ox,oy=P(cxm,yy)
        a(f'<ellipse cx="{ox}" cy="{oy}" rx="{0.31*S}" ry="{0.16*S}" fill="{RED}" stroke="{YEL}" stroke-width="3"/>')
        text(ox,oy+5,wd,(10.5 if len(wd)>9 else 12),fill=YEL,weight="bold")
    # sunflower band
    for k in range(9):
        fx=m(0.12+k*0.1+ (0.05 if k%2 else 0)*0)
        if (side==0 and fx<0.05) : continue
        fy=E+0.12+(k%2)*0.12
        px,py=P(fx,fy)
        a(f'<circle cx="{px}" cy="{py}" r="9" fill="#f7b500" stroke="#c98200"/><circle cx="{px}" cy="{py}" r="4" fill="#4a2b0b"/>')
    # plinth (brocade)
    bx,by=P(m(0) if side==0 else m(b),E)
    a(f'<rect x="{bx}" y="{by}" width="{b*S}" height="{E*S}" fill="#1aa0d8" stroke="{BLUE}" stroke-width="2"/>')
    for k in range(3):
        qx=bx+ (k+0.5)*b*S/3; qy=by+E*S/2
        a(f'<rect x="{qx-20}" y="{qy-20}" width="40" height="40" fill="#ffd94a" stroke="#e5338a" stroke-width="2"/>')
        a(f'<polygon points="{qx},{qy-17} {qx+6},{qy-6} {qx+17},{qy} {qx+6},{qy+6} {qx},{qy+17} {qx-6},{qy+6} {qx-17},{qy} {qx-6},{qy-6}" fill="#e5338a"/>')
        a(f'<circle cx="{qx}" cy="{qy}" r="4" fill="#fff"/>')
column(0); column(1)
# flags poles behind
poles=[1.6,2.35,3.1,3.85,4.6]; ftop=bb+1.5
fcols=["#f59ac2","#b6e01e",RED,"#ffd21a","#ff6a1a"]
for px_,fc in zip(poles,fcols):
    x1,y1=P(px_,bb); x2,y2=P(px_,ftop)
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#888" stroke-width="3"/>')
    a(f'<path d="M{x2},{y2} q22,10 30,0 q-6,40 -4,72 q-14,-6 -26,0 z" fill="{fc}" stroke="#444" stroke-width="1"/>')
# gongs + logo
gongs=[(1.35,0.4),(1.85,0.5),(2.4,0.5),(3.8,0.5),(4.35,0.5),(4.85,0.4)]
for gx_,d in gongs:
    cx,cy=P(gx_,bb+d/2)
    r=d/2*S
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#2f3d3a" stroke="#9fb3ad" stroke-width="3"/>')
    for rr in (0.75,0.5,0.25): a(f'<circle cx="{cx}" cy="{cy}" r="{r*rr}" fill="none" stroke="#9fb3ad" stroke-width="1.5"/>')
    for k in range(12):
        an=k*math.pi/6; a(f'<line x1="{cx}" y1="{cy}" x2="{cx+r*0.22*math.cos(an)}" y2="{cy+r*0.22*math.sin(an)}" stroke="#d8e4e0" stroke-width="1.5"/>')
lx,ly=P(3.1,bb+0.4)
a(f'<circle cx="{lx}" cy="{ly}" r="{0.4*S}" fill="{RED}" stroke="{YEL}" stroke-width="5"/><circle cx="{lx}" cy="{ly}" r="{0.3*S}" fill="#fff5d6"/>')
text(lx,ly+10,"★",36,fill=RED); text(lx,ly+36,"LOGO",12,fill="#333",weight="bold")
# banner
bx1,by1=P(b,bb); bx2,by2=P(W-b,bt)
a(f'<rect x="{bx1}" y="{by1}" width="{bx2-bx1}" height="{by2-by1}" fill="{RED}" stroke="{BLUE}" stroke-width="4"/>')
a(f'<rect x="{bx1+8}" y="{by1+8}" width="{bx2-bx1-16}" height="{by2-by1-16}" fill="none" stroke="{YEL}" stroke-width="2"/>')
text((bx1+bx2)/2,by1+36,"KHU TRƯNG BÀY",26,fill=YEL,weight="bold")
text((bx1+bx2)/2,by1+68,"SÁNG KIẾN, CẢI TIẾN, MÔ HÌNH HỌC CỤ HUẤN LUYỆN",18,fill=YEL,weight="bold")

# dims front
x0p,_=P(0,0); xbp,_=P(b,0); xcp,_=P(W-b,0); xWp,_=P(W,0)
_,y0p=P(0,0)
dimh(x0p,xWp,y0p+95,"6200",[(x0p,y0p),(xWp,y0p)])
dimh(x0p,xbp,y0p+50,"1000",[(xbp,y0p)]); dimh(xbp,xcp,y0p+50,"4200 (thông thủy)",[(xcp,y0p)]); dimh(xcp,xWp,y0p+50,"1000")
# top width a
xa1,ya=P(W-a_top,H+0.05); xa2,_=P(W,H)
_,yH=P(0,H)
dimh(P(W-b+0.0,0)[0],P(W-b+a_top,0)[0],P(0,H+0.45)[1],"600",[(P(W-b,0)[0],P(0,bb)[1]),(P(W-b+a_top,0)[0],yH)])
# vertical left
xl=x0p-60
_,yE=P(0,E)
dimv(yE,y0p,xl,"400",[(x0p,yE),(x0p,y0p)])
dimv(yH,yE,xl,"3200",[(P(b-a_top,0)[0],yH)])
dimv(yH,y0p,xl-55,"3600 (H trụ)")
_,ytop=P(0,ftop)
dimv(ytop,y0p,xl-110,"5050 (tổng cao)",[(P(1.6,0)[0],ytop)])
# right: banner
xr=xWp+60
_,ybb=P(0,bb);_,ybt=P(0,bt)
dimv(ybb,ybt,xr,"600",[(xcp,ybb),(xcp,ybt)])
dimv(ybt,y0p,xr+55,"2950 (thông thủy)",[(xWp,y0p)])
_,ylt=P(0,bb+0.8)
dimv(ytop,ybb,xr,"1500 cờ",[])
# leader labels
def lead(x1,y1,x2,y2,t,anchor="start"):
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#444" stroke-width="1"/><circle cx="{x1}" cy="{y1}" r="3" fill="#444"/>')
    a(f'<line x1="{x2}" y1="{y2}" x2="{x2+(170 if anchor=="start" else -170)}" y2="{y2}" stroke="#444" stroke-width="1"/>')
    text(x2+(4 if anchor=="start" else -4),y2-5,t,14,anchor=anchor,fill="#333")
LX=xr+130
def lab(px_,py_,ty,t):
    a(f'<polyline points="{px_},{py_} {LX-10},{ty} {LX+240},{ty}" fill="none" stroke="#444" stroke-width="1"/><circle cx="{px_}" cy="{py_}" r="3.5" fill="#444"/>')
    text(LX,ty-6,t,15,anchor="start",fill="#333")
lab(*P(3.1,bb+0.8),P(0,ftop)[1],"Logo đơn vị Ø800")
lab(*P(4.35,bb+0.5),P(0,ftop-0.45)[1],"Trống đồng Ø500 (4 cái)")
lab(*P(4.95,bb+0.3),P(0,ftop-0.9)[1],"Trống đồng Ø400 (2 cái)")
lab(*P(4.6,ftop-0.2),P(0,ftop+0.35)[1],"Cờ đuôi nheo (5 cột)")
lab(*P(5.55,2.0),P(0,2.3)[1],"Trụ ốp alu, in decal")
lab(*P(5.6,0.65),P(0,1.1)[1],"Băng hoa hướng dương")
lab(*P(5.7,0.2),P(0,0.55)[1],"Bệ thổ cẩm h=400")
text((x0p+xWp)/2,y0p+150,"MẶT ĐỨNG CHÍNH",24,weight="bold"); text((x0p+xWp)/2,y0p+176,"TL 1:50",16,fill="#555")

# ---------- SIDE VIEW ----------
SX0=1830
def Q(x,y): return P(x,y,X0=SX0,Y0=FY0)
dep=0.3; bd=0.4
sx1,sy1=Q(-bd/2,E); a(f'<rect x="{sx1}" y="{sy1}" width="{bd*S}" height="{E*S}" fill="#1aa0d8" stroke="{BLUE}" stroke-width="2"/>')
tx,ty=Q(-dep/2,H+0.05); a(f'<rect x="{tx}" y="{ty}" width="{dep*S}" height="{(H+0.05-E)*S}" fill="{RED}" stroke="{BLUE}" stroke-width="3"/>')
# frame lines inside
for yy in (0.6,1.4,2.2,3.0):
    l1,l2=Q(-dep/2,yy); r1,_=Q(dep/2,yy); a(f'<line x1="{l1}" y1="{l2}" x2="{r1}" y2="{l2}" stroke="#ffd" stroke-dasharray="6 4"/>')
# banner end + gong side
bx_,by_=Q(-0.05,bb); a(f'<rect x="{bx_}" y="{by_}" width="{0.1*S}" height="{D*S}" fill="#b51c15" stroke="#222" stroke-dasharray="6 4"/>')
gx_,gy__=Q(-0.03,bb+0.5); a(f'<rect x="{gx_}" y="{gy__}" width="{0.06*S}" height="{0.5*S}" fill="#2f3d3a"/>')

gl1,gly=Q(-0.6,0); gl2,_=Q(0.6,0); a(f'<line x1="{gl1}" y1="{gly}" x2="{gl2}" y2="{gly}" stroke="#111" stroke-width="2.5"/><rect x="{gl1}" y="{gly}" width="{gl2-gl1}" height="14" fill="url(#hatch)"/>')
d1,_=Q(-dep/2,0); d2,_=Q(dep/2,0); e1,_=Q(-bd/2,0); e2,_=Q(bd/2,0)
dimh(d1,d2,P(0,H)[1]-30,"300",[(d1,P(0,H)[1]),(d2,P(0,H)[1])])
dimh(e1,e2,gly+50,"400",[(e1,gly),(e2,gly)])
text(SX0,gly+150,"MẶT BÊN TRỤ",24,weight="bold"); text(SX0,gly+176,"TL 1:50",16,fill="#555")

# ---------- PLAN ----------
PX0,PY0=1960,560
def R(x,y): return (PX0+x*S, PY0+y*S)
# bases
for x0 in (0,W-b):
    p1=R(x0,0); a(f'<rect x="{p1[0]}" y="{p1[1]}" width="{b*S}" height="{bd*S}" fill="#cfe9f7" stroke="{BLUE}" stroke-width="2"/>')
# columns footprint (dashed for curve)
for x0,x1 in ((0,b),(W-b,W)):
    p1=R(x0,(bd-dep)/2); a(f'<rect x="{p1[0]}" y="{p1[1]}" width="{(x1-x0)*S}" height="{dep*S}" fill="{RED}" opacity=".85" stroke="#222"/>')
p1=R(b,bd/2-0.05); a(f'<rect x="{p1[0]}" y="{p1[1]}" width="{C*S}" height="{0.1*S}" fill="#b51c15" stroke="#222" stroke-dasharray="8 5"/>')
p1=R(b,-0.6); p2=R(W-b,bd+1.2); a(f'<rect x="{p1[0]}" y="{p1[1]}" width="{C*S}" height="{p2[1]-p1[1]}" fill="#3aa64a" opacity=".18"/>')
cxp,cyp=R(W/2,bd+0.9); a(f'<line x1="{cxp}" y1="{cyp+40}" x2="{cxp}" y2="{R(0,-0.4)[1]}" stroke="#333" stroke-width="2" marker-end="url(#t)"/>')
text(cxp+12,cyp+30,"Lối vào",15,anchor="start",fill="#333")
text(cxp+12,R(0,-0.45)[1]+20,"Vào khu trưng bày (nhà bạt)",14,anchor="start",fill="#333")
a0,_=R(0,0); aw,_=R(W,0); ab,_=R(b,0); ac,_=R(W-b,0); _,yy0=R(0,bd)
dimh(a0,aw,yy0+80,"6200",[(a0,yy0),(aw,yy0)]); dimh(ab,ac,yy0+40,"4200",[(ab,yy0),(ac,yy0)])
dimv(R(0,0)[1],R(0,bd)[1],a0-30,"400",[(a0,R(0,0)[1]),(a0,R(0,bd)[1])])
text((a0+aw)/2,yy0+260,"MẶT BẰNG",24,weight="bold"); text((a0+aw)/2,yy0+286,"TL 1:50",16,fill="#555")

# ---------- NOTES ----------
NX,NY=1330,1410
a(f'<rect x="{NX}" y="{NY}" width="760" height="380" fill="#fff" stroke="#111" stroke-width="1.5"/>')
text(NX+20,NY+34,"GHI CHÚ VẬT LIỆU – KẾT CẤU",19,anchor="start",weight="bold")
notes=["1. Khung trụ, băng rôn: sắt hộp 40×40×1.4, giằng 25×25 @ 600.",
"2. Mặt ốp: tấm alu / formex 5mm, dán decal in UV hoặc bạt Hiflex.",
"3. Chân trụ loe cong: uốn sắt hộp theo cung, ốp alu uốn.",
"4. Bệ thổ cẩm 1000×400×400: khung sắt, in họa tiết thổ cẩm.",
"5. Trống đồng: tấm formex cắt CNC Ø400 / Ø500, dày 10mm.",
"6. Logo Ø800 cắt CNC, gắn giữa đỉnh băng rôn.",
"7. Cột cờ đuôi nheo: ống inox Ø21, cao 1500 trên đỉnh băng rôn.",
"8. Chân trụ bắt bulông nở / chèn bao cát chống gió.",
"9. Kích thước ước lượng từ ảnh, kiểm tra lại tại hiện trường."]
for i,n in enumerate(notes): text(NX+24,NY+72+i*33,n,15.5,anchor="start",fill="#222")

# title block
TX,TY=2130,1410
a(f'<rect x="{TX}" y="{TY}" width="760" height="380" fill="#fff" stroke="#111" stroke-width="1.5"/>')
rows=[("Công trình","Cổng khu trưng bày sáng kiến"),("Hạng mục","Cổng chào – 2 trụ, băng rôn"),("Nội dung","Mặt đứng · Mặt bên · Mặt bằng"),("Tỷ lệ","1:50"),("Đơn vị","mm"),("Khổ","A3 ngang"),("Ngày","19/12/2026"),("Tờ số","01 / 01")]
for i,(k,v) in enumerate(rows):
    y=TY+i*47.5
    if i: a(f'<line x1="{TX}" y1="{y}" x2="{TX+760}" y2="{y}" stroke="#111"/>')
    text(TX+14,y+31,k,15.5,anchor="start",fill="#555"); text(TX+160,y+31,v,16.5,anchor="start",weight="bold")
a(f'<line x1="{TX+148}" y1="{TY}" x2="{TX+148}" y2="{TY+380}" stroke="#111"/>')
a('</svg>')
open('/home/user/quanso/ban-ve-cong/ban-ve-cong.svg','w').write("\n".join(out))
