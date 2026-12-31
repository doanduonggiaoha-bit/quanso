# Bảng kích thước đường cong trụ, mỗi 10 cm, đo từ mép trong thanh B – đơn vị cm
W,H=1414,2000
def w(d):
    y=(30+d)/100; t=(3.8-y)/3.5; return round((1.4-0.6*(1-t**2.6))*100,1)
D=list(range(0,331,10)); V=[w(d) for d in D]
o=[];a=o.append
def T(x,y,t,s=18,an="middle",b=False,rot=None):
    r=f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    a(f'<text x="{x:.1f}" y="{y:.1f}" font-family="DejaVu Sans" font-size="{s}" text-anchor="{an}" font-weight="{"bold" if b else "normal"}"{r}>{t}</text>')
def L(x1,y1,x2,y2,sw=1.5,ex=""): a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="{sw}" {ex}/>')
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z"/></marker></defs>')
a(f'<rect width="{W}" height="{H}" fill="#fff"/><rect x="12" y="12" width="{W-24}" height="{H-24}" fill="none" stroke="#000" stroke-width="3"/>')
T(W/2,62,"KÍCH THƯỚC ĐƯỜNG CONG TRỤ – MỖI 10 cm (ĐƠN VỊ: cm)",30,b=True)
T(W/2,98,"Đo ngang từ mép trong thanh B ra đường cong. Mốc 0 = chân thanh B (chỗ đáy rộng 140, cao độ 30).",18)
T(W/2,124,"Trụ trái nhìn từ trước; trụ phải lật ngược lại. Kích thước phủ bì – dùng để cắt bạt / phóng mẫu.",18)
# ---- hình
S=4.6; XB=760; Y0=1840   # XB = mép trong B; y = khoảng cách từ chân B
P=lambda wd,d:(XB-wd*S, Y0-d*S)
pts=[P(V[i],D[i]) for i in range(len(D))]+[P(80,350)]
a('<polyline points="'+" ".join("%.1f,%.1f"%p for p in pts)+'" fill="none" stroke="#000" stroke-width="4"/>')
L(XB,Y0,XB,Y0-330*S,4); L(*P(140,0),XB,Y0,4); L(*P(80,350),XB,Y0-330*S,4)
T(XB+22,Y0-165*S,"MÉP TRONG THANH B",20,b=True,rot=90)
T((P(140,0)[0]+XB)/2,Y0+32,"140 (đáy, thanh A) – mốc 0",19,b=True)
for i,(d,v) in enumerate(zip(D,V)):
    x,y=P(v,d)
    if 0<d<330: L(x,y,XB,y,0.9,'marker-start="url(#ar)" marker-end="url(#ar)"' if d%20==0 else 'stroke-dasharray="4 4"')
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4"/>')
    T(x-10,y+6,f"{v:.1f}".replace(".",","),15 if d%20 else 17,an="end",b=d%20==0)
    L(XB+60,y,XB+72,y,1.2); T(XB+80,y+6,str(d),15,an="start")
L(XB+66,Y0,XB+66,Y0-330*S,1.2); T(XB+66,Y0-330*S-60,"Từ chân B",17,b=True)
T(XB+66,Y0-330*S-38,"(cm)",15)
# ---- bảng
TX=1000; TY=300; RH=44
cols=[(TX,90,"Từ chân B"),(TX+90,90,"Cao độ"),(TX+180,150,"Rộng từ mép B")]
for x,cw,h in cols:
    a(f'<rect x="{x}" y="{TY-RH}" width="{cw}" height="{RH}" fill="#ddd" stroke="#000" stroke-width="1.5"/>'); T(x+cw/2,TY-RH/2+6,h,15,b=True)
for i,(d,v) in enumerate(zip(D,V)):
    y=TY+i*RH
    for j,(x,cw,_) in enumerate(cols):
        a(f'<rect x="{x}" y="{y}" width="{cw}" height="{RH}" fill="{"#f2f2f2" if i%2 else "#fff"}" stroke="#000" stroke-width="1"/>')
        T(x+cw/2,y+RH/2+7,[str(d),str(30+d),f"{v:.1f}".replace(".",",")][j],19,b=(j==2))
y=TY+len(D)*RH
a(f'<rect x="{TX}" y="{y}" width="330" height="{RH}" fill="#fff" stroke="#000" stroke-width="1"/>'); T(TX+165,y+RH/2+7,"330→350 (cao 360→380): rộng 80",17)
# ghi chú
for i,t in enumerate([
 "• Kẻ đường mép trong (thanh B) thẳng đứng, đánh dấu mốc 0 ở chân B rồi cứ 10 cm một vạch đi lên.",
 "• Tại mỗi vạch đo ngang ra đúng số trong bảng, chấm điểm, rồi dùng thước dẻo / thanh nhôm nối thành đường cong trơn.",
 "• Đây là kích thước phủ bì khung thép. Bạt bắn ra mặt sau thì cộng thêm phần gấp mép (thường 3–5 cm) ở mép cong."]):
    T(40,1905+i*28,t,16,an="start")
a('</svg>')
open('/tmp/claude-0/s/283339668961/scratchpad/cong10.svg','w').write("\n".join(o))
