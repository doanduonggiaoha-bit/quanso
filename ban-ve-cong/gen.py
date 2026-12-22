# Bản vẽ cổng khu trưng bày: mặt đứng chính + mặt bên. Đơn vị bản vẽ: mm
import math
S=170                      # px / m
W,C=6.8,4.0                # rộng tổng, lòng cổng
FL=(W-C)/2                 # bề ngang phần loe chân trụ = 1.4
TOPW=0.8                   # bề rộng đỉnh trụ
HLO,HHI=3.6,3.8            # đỉnh thấp (phía trong), đỉnh cao (phía ngoài)
BW=1.0                     # bề rộng chân (bệ) trụ
E=0.3                      # cao bệ
D=0.6                      # cao bảng giữa
T=0.3                      # dày hộp
bt=HLO; bb=HLO-D           # đỉnh / đáy bảng
CIR=[0.2,0.3,0.4,0.5,0.4,0.3,0.2]
RED="#d7261e";YEL="#ffd400";BLUE="#1f6fd1";DIM="#0a3d91"
out=[];a=out.append
FX0,FY0=300,1060
def P(x,y,X0=FX0,Y0=FY0): return (X0+x*S, Y0-y*S)
def pts(l,**k): return " ".join("%.1f,%.1f"%P(x,y,**k) for x,y in l)
def text(x,y,t,size=18,anchor="middle",fill="#111",weight="normal",rot=None):
    r=f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    a(f'<text x="{x:.1f}" y="{y:.1f}" font-family="DejaVu Sans" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{r}>{t}</text>')
def ext(x1,y1,x2,y2): a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{DIM}" stroke-width="0.9"/>')
def cm(l): return str(int(l)//10) if l.isdigit() else l
def dimh(xa,xb,y,label,refs=()):
    label=cm(label)
    for xx,yy in refs: ext(xx,yy+(4 if y>yy else -4),xx,y+(8 if y>yy else -8))
    a(f'<line x1="{xa:.1f}" y1="{y:.1f}" x2="{xb:.1f}" y2="{y:.1f}" stroke="{DIM}" stroke-width="1.3" marker-start="url(#t)" marker-end="url(#t)"/>')
    text((xa+xb)/2,y-7,label,17,fill=DIM,weight="bold")
def dimv(ya,yb,x,label,refs=()):
    label=cm(label)
    for xx,yy in refs: ext(xx+(4 if x>xx else -4),yy,x+(8 if x>xx else -8),yy)
    a(f'<line x1="{x:.1f}" y1="{ya:.1f}" x2="{x:.1f}" y2="{yb:.1f}" stroke="{DIM}" stroke-width="1.3" marker-start="url(#t)" marker-end="url(#t)"/>')
    text(x-7,(ya+yb)/2,label,17,fill=DIM,weight="bold",rot=-90)

CW,CH=2250,1300
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}">')
a('<defs><marker id="t" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="12" markerHeight="12" orient="auto"><line x1="1" y1="9" x2="9" y2="1" stroke="#0a3d91" stroke-width="1.6"/></marker>'
  f'<linearGradient id="col" x1="0" x2="1"><stop offset="0" stop-color="{RED}"/><stop offset=".44" stop-color="#f0682a"/><stop offset=".5" stop-color="{YEL}"/><stop offset=".56" stop-color="#f0682a"/><stop offset="1" stop-color="{RED}"/></linearGradient>'
  '<pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="10" stroke="#777" stroke-width="1"/></pattern></defs>')
a(f'<rect width="{CW}" height="{CH}" fill="#fff"/>')
a(f'<rect x="15" y="15" width="{CW-30}" height="{CH-30}" fill="none" stroke="#111" stroke-width="3"/>')
text(CW/2,70,"BẢN VẼ CỔNG KHU TRƯNG BÀY – ĐƠN VỊ: cm",30,weight="bold")

def ground(x1,x2,y):
    a(f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="#111" stroke-width="2.5"/><rect x="{x1:.1f}" y="{y:.1f}" width="{x2-x1:.1f}" height="14" fill="url(#hatch)"/>')

# ================= MẶT ĐỨNG CHÍNH =================
ground(P(-0.4,0)[0],P(W+0.4,0)[0],FY0)
def outer_x(y):   # mép ngoài trụ trái, cong loe từ đỉnh (FL-TOPW) xuống 0 tại mặt bệ
    t=(HHI-y)/(HHI-E); return (FL-TOPW)*(1-t**2.6)
def column(side):
    m=(lambda x:x) if side==0 else (lambda x:W-x)
    curve=[(outer_x(HHI-(HHI-E)*i/40),HHI-(HHI-E)*i/40) for i in range(41)]
    poly=[(FL,E),(FL,HLO)]+curve
    a(f'<polygon points="{pts([(m(x),y) for x,y in poly])}" fill="url(#col)" stroke="{BLUE}" stroke-width="5" stroke-linejoin="round"/>')
    # biểu tượng
    ex,ey=P(m(FL-TOPW/2),HLO-0.45)
    if side==0: text(ex,ey+24,"☭",66,fill=YEL,weight="bold")
    else: text(ex,ey+26,"★",76,fill=YEL)
    words=["TRUNG THÀNH","ĐOÀN KẾT","TỰ LỰC"] if side==0 else ["SÁNG TẠO","TINH NHUỆ","QUYẾT THẮNG"]
    for i,wd in enumerate(words):
        yy=2.6-i*0.6
        ox,oy=P(m((outer_x(yy)+FL)/2),yy)
        a(f'<ellipse cx="{ox:.1f}" cy="{oy:.1f}" rx="{0.33*S}" ry="{0.17*S}" fill="{RED}" stroke="{YEL}" stroke-width="3"/>')
        text(ox,oy+5,wd,12 if len(wd)>9 else 13.5,fill=YEL,weight="bold")
    # hoa hướng dương
    for k in range(12):
        fy=E+0.1+(k%2)*0.13; fx=0.12+k*0.11
        if fx<outer_x(fy)+0.12 or fx>FL-0.1: continue
        px,py=P(m(fx),fy)
        a(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="10" fill="#f7b500" stroke="#c98200"/><circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="#4a2b0b"/>')
    # bệ thổ cẩm (rộng BW, sát mép trong)
    bx=P(m(FL-BW) if side==0 else m(FL),E)
    a(f'<rect x="{bx[0]:.1f}" y="{bx[1]:.1f}" width="{BW*S}" height="{E*S}" fill="#1aa0d8" stroke="{BLUE}" stroke-width="2"/>')
    for k in range(3):
        qx=bx[0]+(k+0.5)*BW*S/3; qy=bx[1]+E*S/2
        a(f'<rect x="{qx-22:.1f}" y="{qy-22:.1f}" width="44" height="44" fill="#ffd94a" stroke="#e5338a" stroke-width="2"/>')
        a(f'<polygon points="{qx},{qy-19} {qx+7},{qy-7} {qx+19},{qy} {qx+7},{qy+7} {qx},{qy+19} {qx-7},{qy+7} {qx-19},{qy} {qx-7},{qy-7}" fill="#e5338a"/><circle cx="{qx}" cy="{qy}" r="4" fill="#fff"/>')
column(0); column(1)
# hàng tròn (trống đồng + logo), tiếp xúc nhau, đặt trên đỉnh bảng
x=W/2-sum(CIR)/2; centers=[]
for i,d in enumerate(CIR):
    cx_=x+d/2; x+=d; centers.append(cx_)
    cx,cy=P(cx_,bt+d/2); r=d/2*S
    if i==3:
        a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{RED}" stroke="{YEL}" stroke-width="4"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.75:.1f}" fill="#fff5d6"/>')
        text(cx,cy+12,"★",34,fill=RED)
    else:
        a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#2f3d3a" stroke="#9fb3ad" stroke-width="3"/>')
        for rr in (0.72,0.45): a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*rr:.1f}" fill="none" stroke="#9fb3ad" stroke-width="1.3"/>')
        for k in range(12):
            an=k*math.pi/6; a(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{cx+r*0.25*math.cos(an):.1f}" y2="{cy+r*0.25*math.sin(an):.1f}" stroke="#d8e4e0" stroke-width="1.3"/>')
    text(cx,P(0,bt+0.5)[1]-14-(0 if i%2 else 26),f"Ø{round(d*100)}",15,fill=DIM,weight="bold")
    ext(cx,P(0,bt+d)[1]-4,cx,P(0,bt+0.5)[1]-10-(0 if i%2 else 26))
# bảng giữa
p1=P(FL,bt); p2=P(W-FL,bb)
a(f'<rect x="{p1[0]:.1f}" y="{p1[1]:.1f}" width="{p2[0]-p1[0]:.1f}" height="{p2[1]-p1[1]:.1f}" fill="{RED}" stroke="{BLUE}" stroke-width="4"/>')
a(f'<rect x="{p1[0]+8:.1f}" y="{p1[1]+8:.1f}" width="{p2[0]-p1[0]-16:.1f}" height="{p2[1]-p1[1]-16:.1f}" fill="none" stroke="{YEL}" stroke-width="2"/>')
text((p1[0]+p2[0])/2,p1[1]+42,"KHU TRƯNG BÀY",30,fill=YEL,weight="bold")
text((p1[0]+p2[0])/2,p1[1]+80,"SÁNG KIẾN, CẢI TIẾN, MÔ HÌNH HỌC CỤ HUẤN LUYỆN",20,fill=YEL,weight="bold")

# ---- kích thước mặt đứng
X=lambda v:P(v,0)[0]; Y=lambda v:P(0,v)[1]
g=FY0
dimh(X(0),X(W),g+110,"6800",[(X(0),Y(E)),(X(W),Y(E))])
dimh(X(0),X(FL),g+60,"1400",[(X(FL),g)]); dimh(X(FL),X(W-FL),g+60,"4000",[(X(W-FL),g)]); dimh(X(W-FL),X(W),g+60,"1400")
dimh(X(FL-BW),X(FL),g+25,"1000",[(X(FL-BW),g)]); dimh(X(W-FL),X(W-FL+BW),g+25,"1000",[(X(W-FL+BW),g)])
ytop=Y(HHI)-45
dimh(X(FL-TOPW),X(FL),ytop,"800",[(X(FL-TOPW),Y(HHI)),(X(FL),Y(HLO))])
dimh(X(W-FL),X(W-FL+TOPW),ytop,"800",[(X(W-FL),Y(HLO)),(X(W-FL+TOPW),Y(HHI))])
# trái: chiều cao
xl=X(0)-50
dimv(Y(E),g,xl,"300",[(X(FL-BW),Y(E)),(X(FL-BW),g)])
dimv(Y(HHI),g,xl-55,"3800",[(X(FL-TOPW),Y(HHI))])
dimv(Y(bt+0.5),g,xl-110,"4100",[(X(centers[3]),Y(bt+0.5))])
# phải: bảng, thông thủy, đỉnh thấp
xr=X(W)+50
dimv(Y(bb),g,xr,"3000",[(X(W-FL),Y(bb)),(X(W-FL+BW),g)])
dimv(Y(bt),Y(bb),xr,"600",[(X(W-FL),Y(HLO))])
dimv(Y(HHI),Y(bt),xr,"200",[(X(W-FL+TOPW),Y(HHI))])
dimv(Y(HLO),g,xr+60,"3600")
dimv(Y(HHI),g,xr+120,"3800")
text((X(0)+X(W))/2,g+175,"MẶT ĐỨNG CHÍNH",26,weight="bold")

# ================= MẶT BÊN =================
SX0,SY0=1760,FY0
def Q(x,y): return P(x,y,X0=SX0,Y0=SY0)
ground(Q(-0.7,0)[0],Q(0.7,0)[0],SY0)
q1=Q(-T/2,E); a(f'<rect x="{q1[0]:.1f}" y="{q1[1]:.1f}" width="{T*S}" height="{E*S}" fill="#1aa0d8" stroke="{BLUE}" stroke-width="2"/>')
q1=Q(-T/2,HHI); a(f'<rect x="{q1[0]:.1f}" y="{q1[1]:.1f}" width="{T*S}" height="{(HHI-E)*S}" fill="{RED}" stroke="{BLUE}" stroke-width="4"/>')
a(f'<line x1="{q1[0]:.1f}" y1="{Q(0,HLO)[1]:.1f}" x2="{q1[0]+T*S:.1f}" y2="{Q(0,HLO)[1]:.1f}" stroke="#ffd" stroke-width="1.5" stroke-dasharray="7 5"/>')
# logo nhìn cạnh (nhô lên trên đỉnh bảng)
q1=Q(-0.02,bt+0.5); a(f'<rect x="{q1[0]:.1f}" y="{q1[1]:.1f}" width="{0.04*S:.1f}" height="{(bt+0.5-HHI)*S:.1f}" fill="#555"/>')
QX=lambda v:Q(v,0)[0]; QY=lambda v:Q(0,v)[1]
dimh(QX(-T/2),QX(T/2),SY0+60,"300",[(QX(-T/2),SY0),(QX(T/2),SY0)])
dimv(QY(E),SY0,QX(-T/2)-45,"300",[(QX(-T/2),QY(E))])
dimv(QY(HHI),SY0,QX(T/2)+55,"3800",[(QX(T/2),QY(HHI))])
dimv(QY(bt+0.5),SY0,QX(T/2)+110,"4100",[(QX(0.02),QY(bt+0.5)),(QX(T/2),SY0)])
text(SX0,g+175,"MẶT BÊN",26,weight="bold")
a('</svg>')
import re
svg="\n".join(out)
def mono(m):
    tag=m.group(0)
    if tag.startswith('<text'):
        return re.sub(r'fill="#[0-9a-fA-F]+"','fill="#000"',tag)
    if 'patternTransform' in tag or tag.startswith('<line x1="0" y1="0" x2="0" y2="10"'): return tag
    tag=tag.replace('fill="url(#col)"','fill="#fff"')
    had_fill=re.search(r'fill="#(?!fff")[0-9a-fA-F]+"',tag) and not tag.startswith('<rect width=')
    tag=re.sub(r'stroke="#[0-9a-fA-F]+"','stroke="#000"',tag)
    tag=re.sub(r'stroke-width="(5|4)"','stroke-width="2.5"',tag)
    if had_fill and not tag.startswith('<line'):
        tag=re.sub(r'fill="#[0-9a-fA-F]+"','fill="#fff"',tag)
        if 'stroke=' not in tag: tag=tag.replace('/>',' stroke="#000" stroke-width="1.2"/>',1)
    return tag
svg=re.sub(r'<(text|rect|circle|ellipse|polygon|path|line|polyline)\b[^>]*>',mono,svg)
svg=svg.replace('stroke="#0a3d91"','stroke="#000"')
open('/home/user/quanso/ban-ve-cong/ban-ve-cong.svg','w').write(svg)
