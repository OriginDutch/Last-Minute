import json,re,random,math
G='/home/claude/lm/game.js'
d=json.load(open('/home/claude/lm/hist/cur.json'));H,R=d['H'],d['R']
N=len(H);rnd=random.Random(1950)
START={6:1950,7:1950,8:1980,9:1980}
BLOCK=re.compile(r"never won|only (trophy|title|honour)|first title|waited|years apart|next one|long wait|ending a long|for a title|since then|drought",re.I)
def parse(s):
    o={}
    for part in filter(None,s.split('|')):
        k,v=part.split(':');o[int(k)]=[int(y) for y in v.split(',') if y]
    return o
hon=[parse(h[1]) for h in H]
tier=[r[8]-1 for r in R]
est=[r[6] for r in R]
peak=[rnd.uniform(1950,2025) for _ in range(N)]
blocked={i for i in range(N) if BLOCK.search(H[i][0])}
def won(i,y):return any(y in v for v in hon[i].values())
for dv in (6,7,8,9):
    for y in range(START[dv],2026):
        c=[];w=[]
        for i in range(N):
            if i in blocked or tier[i]<4 or est[i]+5>y or won(i,y):continue
            if any(yy in hon[i].get(dd,[]) for dd in range(dv) for yy in range(y-5,y+6)):continue
            if any(yy in hon[i].get(dd,[]) for dd in range(dv+1,10) for yy in range(y-1,y+2)):continue
            if y-1 in hon[i].get(dv,[]):continue
            gap=abs(dv-tier[i]);f=[1,.45,.12,.03][gap] if gap<4 else 0
            if not f:continue
            c.append(i);w.append(f*(math.exp(-((y-peak[i])/30)**2)+.2))
        i=rnd.choices(c,w)[0];hon[i].setdefault(dv,[]).append(y)
# invariants
for i in range(N):
    for dv,ys in hon[i].items():
        for y in ys:
            for dd,yy in hon[i].items():
                if dd<dv: assert all(abs(z-y)>5 for z in yy),(i,dv,y)
for i in blocked: assert not any(k>=6 for k in hon[i])
for i in range(N):H[i][1]='|'.join(f"{k}:"+','.join(map(str,sorted(v))) for k,v in sorted(hon[i].items()))
s=open(G).read()
s=re.sub(r"const HIST=\[.*?\];\n",lambda m:'const HIST='+json.dumps(H,separators=(',',':'),ensure_ascii=False)+';\n',s,count=1,flags=re.S)
open(G,'w').write(s)
cnt={}
for i in range(N):
    for k in hon[i]:
        if k>=6:cnt[i]=cnt.get(i,0)+len(hon[i][k])
print('titles',sum(cnt.values()),'clubs',len(cnt),'max',max(cnt.values()))
for i in sorted(cnt,key=lambda i:-cnt[i])[:8]:print(R[i][0],tier[i],H[i][1])
