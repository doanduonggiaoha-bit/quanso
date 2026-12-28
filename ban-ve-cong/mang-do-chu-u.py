# Chi tiết máng đỡ chữ U treo khung giữa vào trụ – đơn vị cm (kích thước nhỏ ghi mm)
CW,CH=1800,1250
o=[];a=o.append
def T(x,y,t,s=20,an="middle",w="normal",rot=None):
    r=f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    a(f'<text x="{x:.1f}" y="{y:.1f}" font-family="DejaVu Sans" font-size="{s}" text-anchor="{an}" font-weight="{w}"{r}>{t}</text>')
def R(x,y,w,h,fill="#fff",sw=2,d=None):
    dd=f' stroke-dasharray="{d}"' if d else ""
    a(f'<rect x="{min(x,x+w):.1f}" y="{min(y,y+h):.1f}" width="{abs(w):.1f}" height="{abs(h):.1f}" fill="{fill}" stroke="#000" stroke-width="{sw}"{dd}/>')
def L(x1,y1,x2,y2,w=1.5,d=None):
    dd=f' stroke-dasharray="{d}"' if d else ""
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="{w}"{dd}/>')
def dim(x1,y1,x2,y2,t,off=0,vert=False,s=19):
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="1.2" marker-start="url(#ar)" marker-end="url(#ar)"/>')
    if vert: T(x1-8+off,(y1+y2)/2,t,s,rot=-90,w="bold")
    else: T((x1+x2)/2+off,y1-8,t,s,w="bold")
def lead(x1,y1,x2,y2,t,an="start"):
    L(x1,y1,x2,y2,1.2); a(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="4"/>'); T(x2+(6 if an=="start" else -6),y2+7,t,19,an=an)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}">')
a('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z"/></marker>'
  '<pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#000" stroke-width="1.3"/></pattern></defs>')
a(f'<rect width="{CW}" height="{CH}" fill="#fff"/><rect x="12" y="12" width="{CW-24}" height="{CH-24}" fill="none" stroke="#000" stroke-width="3"/>')
T(CW/2,62,"CHI TIẾT MÁNG ĐỠ CHỮ U – GÁC KHUNG GIỮA VÀO TRỤ (KHÔNG BẮT VÍT)",30,w="bold")
T(CW/2,98,"Đơn vị: cm (kích thước nhỏ ghi mm). Mỗi trụ 1 máng; hình vẽ máng ở trụ trái, trụ phải đối xứng.",20)

# ---------- HÌNH A: MẶT BẰNG CẮT NGANG (cao độ ~330) ----------
S=15; X0=340; Y0=500   # x: 0 = mặt trong trụ; z: + = mặt trước (vẽ phía dưới)
P=lambda x,z:(X0+x*S, Y0+z*S)
T(P(2,0)[0]+60,160,"HÌNH A – MẶT CẮT NGANG CHỖ NỐI (nhìn từ trên xuống)",22,w="bold")
# trụ: thanh B trước/sau + giằng + ốp
for z0 in (12,-15):
    x,y=P(-3,z0); R(x,y,3*S,3*S,fill="url(#h)")
x,y=P(-3,-12); R(x,y,3*S,24*S,fill="none",sw=1.2,d="8 5")
T(P(-1.5,0)[0],P(0,0)[1],"giằng",16,rot=-90)
L(*P(-14,15.3),*P(-3,15.3),3); L(*P(-14,-15.3),*P(-3,-15.3),3)
T(P(-9,0)[0],P(0,0)[1]+8,"TRỤ",26,w="bold")
# thép V máng: cánh áp mặt trong trụ (x 0..0.4) + cánh ôm (z ±15.3..±15.7, x 0..4)
for sgn in (1,-1):
    pts=[(0,sgn*11.7),(0.4,sgn*11.7),(0.4,sgn*15.3),(4,sgn*15.3),(4,sgn*15.7),(0,sgn*15.7)]
    a('<polygon points="'+" ".join("%.1f,%.1f"%P(x,z) for x,z in pts)+'" fill="#000"/>')
# khung giữa: K đầu + H trước/sau + ốp
for z0 in (12,-15):
    x,y=P(0.5,z0); R(x,y,3*S,3*S,fill="url(#h)")
    x,y=P(3.5,z0); R(x,y,14*S,3*S,fill="none",sw=1.5,d="9 5")
L(*P(4.3,15.3),*P(17.5,15.3),3); L(*P(4.3,-15.3),*P(17.5,-15.3),3)
T(P(11,0)[0],P(0,0)[1]+8,"KHUNG GIỮA",26,w="bold")
x,y=P(0.5,-12); R(x,y,3*S,24*S,fill="none",sw=1.2,d="8 5")
# kích thước
dim(*P(0,19),*P(4,19),"40",off=0); ext=lambda x1,y1,x2,y2:L(x1,y1,x2,y2,0.8)
ext(*P(0,15.7),*P(0,19.6)); ext(*P(4,15.7),*P(4,19.6))
dim(P(-17,0)[0],P(0,-15.3)[1],P(-17,0)[0],P(0,15.3)[1],"khe 306 mm",vert=True)
ext(*P(-17.5,-15.3),*P(-14,-15.3)); ext(*P(-17.5,15.3),*P(-14,15.3))
dim(P(21,0)[0],P(0,-15)[1],P(21,0)[0],P(0,15)[1],"khung dày 300 mm",vert=True,off=-6)
ext(*P(17.5,-15),*P(21.5,-15)); ext(*P(17.5,15),*P(21.5,15))
lead(*P(2,15.5),P(2,15.5)[0]+60,P(0,23)[1],"Thép V 40×40×4 (cánh ôm 40 mm)")
lead(*P(0.5,-13.5),P(0.5,-13.5)[0]+90,P(0,-20)[1],"Khe hở 5 mm giữa đầu khung giữa và trụ")
T(P(2,0)[0]+60,P(0,27)[1]+8,"▲ mặt trước cổng ở phía dưới hình",18)

# ---------- HÌNH B: MẶT ĐỨNG CHỖ NỐI ----------
S2=8.2; XB=1210; YB=900   # y = cao độ
Q=lambda x,y:(XB+x*S2, YB-(y-290)*S2)
T(XB+60,160,"HÌNH B – MẶT ĐỨNG CHỖ NỐI (nhìn từ trước)",22,w="bold")
# trụ: thanh B + C xiên + ốp
x,y=Q(-3,360); R(x,y,3*S2,70*S2,fill="url(#h)")
L(*Q(0,360),*Q(-30,367.5),3); L(*Q(-3,360.8),*Q(-30,367.5),1)
T(Q(-15,330)[0],Q(0,330)[1],"TRỤ",26,w="bold")
# khung giữa (sau cánh V → nét đứt chỗ bị che)
x,y=Q(0.5,360); R(x,y,3*S2,60*S2,fill="none",sw=1.5,d="8 5")
L(*Q(0.5,360),*Q(32,360),2.5); L(*Q(0.5,300),*Q(32,300),2.5); L(*Q(3.5,357),*Q(32,357),1.2,"8 5"); L(*Q(3.5,303),*Q(32,303),1.2,"8 5")
T(Q(19,330)[0],Q(0,330)[1],"KHUNG GIỮA",24,w="bold")
# cánh V phía trước (đen) + bản đáy
x,y=Q(0,360); R(x,y,4*S2,60*S2,fill="#000")
x,y=Q(-3,300); R(x,y,7*S2,0.6*S2+3,fill="#666",sw=1.5)
L(*Q(-3,297),*Q(4,300),1.5); L(*Q(-3,300),*Q(-3,294),1.5)  # ke tam giác
a('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#bbb" stroke="#000" stroke-width="1.5"/>'%(*Q(-3,300),*Q(4,300),*Q(-3,295)))
# kích thước
dim(Q(-36,0)[0],Q(0,360)[1],Q(-36,0)[0],Q(0,300)[1],"60",vert=True)
L(*Q(-36.5,360),*Q(-3,360),0.8); L(*Q(-36.5,300),*Q(-3,300),0.8)
T(Q(-37,0)[0]-30,Q(0,300)[1]+8,"cao độ 300",18,an="end")
T(Q(-37,0)[0]-30,Q(0,360)[1]+8,"cao độ 360",18,an="end")
dim(*Q(0,288),*Q(4,288),"4"); L(*Q(0,299),*Q(0,287.5),0.8); L(*Q(4,299),*Q(4,287.5),0.8)
lead(*Q(2,345),Q(2,345)[0]+130,Q(0,372)[1],"Cánh V ôm mặt trước khung giữa")
lead(*Q(1,300.3),Q(1,300.3)[0]+150,Q(0,293)[1],"Bản đáy 5 mm (khung giữa tì lên)")
lead(*Q(-2.2,298.5),Q(-2.2,298.5)[0]-60,Q(0,286)[1],"Ke tam giác đỡ bản đáy",an="end")
# mũi tên lắp
x1,y1=Q(16,382); x2,y2=Q(16,363)
a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="5" marker-end="url(#ar)"/>')
T(x1+14,y1+40,"Thả khung giữa thẳng xuống",19,an="start",w="bold")

# ---------- VẬT TƯ + GHI CHÚ ----------
NY=995
T(40,NY,"VẬT TƯ CHO 2 MÁNG (2 trụ):",21,an="start",w="bold")
for i,t in enumerate([
 "• Thép V 40×40×4: 4 thanh dài 60 cm (2 thanh / trụ, đứng từ cao 300 đến 360).",
 "• Thép tấm 5 mm: 2 bản đáy 4 × 31 cm; 4 ke tam giác cạnh 5 cm.",
 "• Khung giữa cắt ngắn còn 399 cm (hở 5 mm mỗi đầu) để thả xuống dễ."]):
    T(60,NY+38+i*32,t,19,an="start")
T(930,NY,"CÁCH LÀM:",21,an="start",w="bold")
for i,t in enumerate([
 "1. Hàn 2 thép V vào thanh B trước và sau của trụ, cánh ôm chĩa vào lòng cổng;",
 "    khe giữa 2 cánh 306 mm (khung 300 + hở 3 mm mỗi bên).",
 "    Hàn bản đáy ở cao độ 300, có ke tam giác đỡ bên dưới.",
 "2. Hai máng phải thẳng đứng, cùng cao độ; mép trong 2 trụ cách nhau đúng 400 cm.",
 "3. Lắp: 3–4 người nâng khung giữa cao hơn 360, đưa 2 đầu vào máng, hạ thẳng xuống.",
 "4. Tháo: nhấc khung giữa thẳng lên. Ốp mặt khung giữa dừng cách đầu 4 cm."]):
    T(950,NY+38+i*32,t,19,an="start")
a('</svg>')
open('/tmp/claude-0/s/283339668961/scratchpad/mang/mang.svg','w').write("\n".join(o))
