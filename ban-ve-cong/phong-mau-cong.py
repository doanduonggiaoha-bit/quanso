# Bản vẽ phóng mẫu đường cong trụ 1:1 – đơn vị cm
import math
def ox(y): t=(380-y)/350; return 60*(1-t**2.6)   # khoảng cách từ mép ngoài chân trụ
CW,CH=1700,2400; S=4.2
out=[];a=out.append
def T(x,y,t,s=22,an="middle",w="normal",rot=None,fill="#000"):
    r=f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    a(f'<text x="{x:.1f}" y="{y:.1f}" font-family="DejaVu Sans" font-size="{s}" text-anchor="{an}" font-weight="{w}" fill="{fill}"{r}>{t}</text>')
def L(x1,y1,x2,y2,w=1.5,d=None):
    dd=f' stroke-dasharray="{d}"' if d else ""
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="{w}"{dd}/>')
def arrow(x1,y,x2):  # đường kích thước ngang có mũi tên
    a(f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="#000" stroke-width="1.3" marker-start="url(#ar)" marker-end="url(#ar)"/>')
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}">')
a('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#000"/></marker></defs>')
a(f'<rect width="{CW}" height="{CH}" fill="#fff"/><rect x="15" y="15" width="{CW-30}" height="{CH-30}" fill="none" stroke="#000" stroke-width="3"/>')
T(CW/2,75,"PHÓNG MẪU ĐƯỜNG CONG TRỤ 1:1 – ĐƠN VỊ: cm",34,w="bold")
T(CW/2,115,"Trụ trái nhìn từ trước (trụ phải lật ngược lại). Cao độ đo từ mặt đất; cao độ 30 = mặt trên bệ.",22)
Y0=1990  # pixel của cao độ 0
def panel(X0,mode):
    P=lambda x,y:(X0+x*S,Y0-y*S)
    curve=[P(ox(380-350*i/200),380-350*i/200) for i in range(201)]
    a('<polyline points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in curve)+'" fill="none" stroke="#000" stroke-width="5"/>')
    L(*P(140,30),*P(140,360),w=5); L(*P(0,30),*P(140,30),w=5); L(*P(60,380),*P(140,360),w=5)
    # thang cao độ bên phải
    xr=P(140,0)[0]+70
    L(xr,P(0,30)[1],xr,P(0,380)[1])
    T(xr+10,P(0,380)[1]-30,"Cao độ",20,an="start",w="bold")
    hs=[380,360,340,320,300,280,260,240,220,200,180,160,140,120,100,80,60,40,30]
    for y in hs:
        yy=P(0,y)[1]; L(xr-8,yy,xr+8,yy); T(xr+14,yy+7,str(y),19,an="start")
    if mode==1:
        T(P(70,0)[0],P(0,400)[1]-40,"CÁCH 1: ĐO TỪ MÉP TRONG",26,w="bold")
        T(P(70,0)[0],P(0,400)[1]-8,"(bề rộng tính từ thanh B ra mép ngoài)",19)
        for y in hs:
            w=140-ox(y); x1,yy=P(ox(y),y); x2,_=P(140,y)
            if y not in (30,380): arrow(x2,yy,x1+3)
            a(f'<circle cx="{x1:.1f}" cy="{yy:.1f}" r="6" fill="#000"/>')
            T(x1-12,yy+8,f"{w:.1f}".replace(".",","),21,an="end",w="bold")
        T(P(140,0)[0]+18,P(0,210)[1],"MÉP TRONG (thanh B)",20,rot=90,w="bold")
        T(P(70,0)[0],P(0,30)[1]+45,"140 (đáy, thanh A)",21,w="bold")
        T(P(100,0)[0],P(0,383)[1]-14,"80 (đỉnh)",21,w="bold")
    else:
        T(P(70,0)[0],P(0,400)[1]-40,"CÁCH 2: ĐỘ VÕNG TỪ DÂY CĂNG",26,w="bold")
        T(P(70,0)[0],P(0,400)[1]-8,"(và chiều dài cắt sườn ngang E)",19)
        L(*P(60,380),*P(0,30),w=2,d="14 8")
        for y in [360,340,320,300,280,260,240,220,200,180,160,140,120,100,80,60,40]:
            xc=60*(y-30)/350; d=ox(y)-xc; x1,yy=P(xc,y); x2,_=P(ox(y),y)
            L(x1,yy,x2,yy,w=1.3); a(f'<circle cx="{x2:.1f}" cy="{yy:.1f}" r="5" fill="#000"/>')
            T(x1-10,yy+8,f"{d:.1f}".replace(".",","),21,an="end",w="bold")
        mx,my=P(12,250); T(mx-40,my,"dây căng thẳng",19,rot=-80,an="middle")
        for i,(y,c) in enumerate([(90,111),(150,94),(210,83),(270,77),(330,74)],1):
            x1,yy=P(ox(y)+3,y); x2,_=P(137,y)
            L(x1,yy,x2,yy,w=4)
            T((x1+x2)/2,yy-10,f"E{i} = {c}",21,w="bold")
        T(P(70,0)[0],P(0,30)[1]+45,"Độ võng lớn nhất ≈ 20 cm ở cao 180–200",21,w="bold")
panel(120,1); panel(880,2)
# ghi chú
ny=2080
for i,t in enumerate([
 "• Cách 1: kẻ đường mép trong, tại mỗi cao độ đo ngang ra đúng bề rộng ghi trên hình, chấm điểm rồi nối thành đường cong trơn.",
 "• Cách 2: căng dây từ điểm đỉnh (cao 380, rộng 80) xuống điểm chân (cao 30, rộng 140);",
 "   đo ngang từ dây vào phía mép trong đúng độ võng để kiểm tra thanh khi uốn.",
 "• Bề rộng là kích thước phủ bì (đến mép ngoài thanh thép). Sườn E cắt ngắn hơn bề rộng 6 cm (lọt giữa 2 thanh hộp 3 cm).",
 "• Chiều dài đường cong 358 cm: nếu uốn liền 1 thanh thì cắt khoảng 365 cm cho mỗi mặt trụ (cần 4 thanh)."]):
    T(60,ny+i*48,t,22,an="start")
a('</svg>')
open('/tmp/claude-0/s/283339668961/scratchpad/cong/phong-mau.svg','w').write("\n".join(out))
