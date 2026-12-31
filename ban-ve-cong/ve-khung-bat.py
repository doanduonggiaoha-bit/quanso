# Vẽ viền khung trụ 1:1 (cm) từ số đo thực tế để thiết kế bạt trong CorelDRAW
import json,sys
L={0:140,10:135,20:130,30:124,40:120,50:117,60:112,70:110,80:106,90:102,100:99,110:96,120:93,130:90,140:89,150:87,160:85,170:83,180:81,190:80,200:79,210:78,220:77,230:77,240:76,250:76,260:76,270:76,280:76,290:76,300:77,310:78,320:79,330:80,340:81,350:82}
import numpy as np
from scipy.interpolate import UnivariateSpline
_d=sorted(L);_wt=np.ones(len(_d));_wt[0]=_wt[-1]=10
SP=UnivariateSpline(_d,[L[k] for k in _d],w=_wt,k=3,s=6)   # làm mượt, lệch số đo < 1 cm
MEAS=dict(L); L={d:round(float(SP(d)),2) for d in range(0,351,5)}; L[0]=140.0
D=sorted(L); H=350; BTOP=330; W0=max(L.values())
def pts(mirror):
    # x: 0 = mép ngoài chân (trụ trái); trụ phải lật gương
    P=[(W0-L[d],H-d) for d in D]
    return [(W0-x,y) for x,y in P] if mirror else P
def curve(P):
    s=""
    for i in range(len(P)-1):
        p0=P[max(i-1,0)];p1=P[i];p2=P[i+1];p3=P[min(i+2,len(P)-1)]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        s+=f" C {c1[0]:.3f},{c1[1]:.3f} {c2[0]:.3f},{c2[1]:.3f} {p2[0]:.3f},{p2[1]:.3f}"
    return s
def path(mirror):
    P=pts(mirror); bx=0 if mirror else W0
    return f"M {bx},{H} L {P[0][0]:.3f},{P[0][1]:.3f}"+curve(P)+f" L {bx},{H-BTOP} Z"
for name,m,vn in (("tru-trai",False,"trụ trái"),("tru-phai",True,"trụ phải")):
    svg=f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W0}cm" height="{H}cm" viewBox="0 0 {W0} {H}">
<title>Viền khung {vn} 1:1 (đã làm mượt) – đơn vị cm, nhìn từ trước</title>
<path id="vien-khung-{name}" d="{path(m)}" fill="none" stroke="#000" stroke-width="0.2"/>
</svg>'''
    open(f"bat-1-1/khung-{name}-1-1-muot.svg","w").write(svg)
json.dump({"W":W0,"H":H,"L":path(False),"R":path(True),"pts":[(140-MEAS[d],350-d) for d in sorted(MEAS)],"sm":{d:round(float(SP(d)),1) for d in sorted(MEAS)}},open("/tmp/claude-0/s/283339668961/scratchpad/kb.json","w"))
