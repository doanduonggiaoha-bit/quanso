import json
from collections import Counter
pieces=[]
def add(code,L,n): pieces.extend([(code,L)]*n)
add("A",140,4);add("B",327,4);add("C",83,4)
for i,L in enumerate([80,80,61,62,72],1): add(f"D{i}",L,4)
for i,L in enumerate([111,94,83,77,74],1): add(f"E{i}",L,4)
add("G",24,28+24+12)
add("M",100,8)
add("H",400,4);add("K",54,12)
add("L",210,1)
for L,n,c in [(45,1,"P1"),(35,2,"P2"),(25,2,"P3"),(15,2,"P4")]: add(c,L,n)
ps=sorted(pieces,key=lambda p:-p[1]);bars=[]
for c,L in ps:
    for b in bars:
        if sum(x for _,x in b)+L+0.5*(len(b)+1)<=595: b.append((c,L));break
    else: bars.append([(c,L)])
plan=[]
for b in bars:
    cnt=Counter(b); plan.append([" + ".join(f"{c}({L})" + ("" if n==1 else f" ×{n}") for (c,L),n in cnt.items()), round(600-sum(x for _,x in b))])
json.dump(plan,open('/tmp/claude-0/s/283339668961/scratchpad/hd/plan.json','w'),ensure_ascii=False)
for i,p in enumerate(plan,1): print(i,*p)
