import json,re,random,subprocess
G='/home/claude/lm/game.js'
d=json.loads(subprocess.check_output(['node','-e',"const s=require('fs').readFileSync('%s','utf8');const H=eval(s.match(/const HIST=(\\[.*?\\]);\\n/s)[1]);const R=eval(s.match(/const CLUBREG=(\\[.*?\\]);\\n/s)[1]);process.stdout.write(JSON.stringify({H,R}))"%G]))
H,R=d['H'],d['R'];N=len(H);rnd=random.Random(1872)
BLOCK=re.compile(r"for the trophies|complete the cabinet|never won (a thing|anything|a trophy|a single|any)|only (trophy|honour)|single trophy|empty (trophy )?cabinet|nothing (in|to put in) the (trophy )?cabinet|trophyless|never lifted",re.I)
blocked={i for i in range(N) if BLOCK.search(H[i][0])}
tier=[r[8]-1 for r in R];est=[r[6] for r in R]
def tops(i):
    for part in H[i][1].split('|'):
        if part.startswith('0:'):return len([y for y in part[2:].split(',') if y])
    return 0
W={'fa':{0:1,1:.35,2:.12,3:.05,4:.015,5:.008},'lc':{0:1,1:.5,2:.15,3:.05,4:.02},'nt':{3:.4,4:1,5:.8,6:.5,7:.2},'rv':{5:.15,6:.4,7:1,8:.9,9:.8}}
START={'fa':1872,'lc':1961,'nt':1970,'rv':1975}
SKIP={'fa':set(range(1916,1920))|set(range(1940,1946))}
cup={i:{} for i in range(N)}
for k in ['fa','lc','nt','rv']:
    for y in range(START[k],2026):
        if y in SKIP.get(k,()):continue
        c=[];w=[]
        for i in range(N):
            if i in blocked or est[i]+5>y:continue
            f=W[k].get(tier[i],0)
            if not f:continue
            if k=='fa':f*=1+.08*tops(i)
            if k=='lc':f*=1+.05*tops(i)
            c.append(i);w.append(f)
        i=rnd.choices(c,w)[0];cup[i].setdefault(k,[]).append(y)
out=['|'.join(f"{k}:"+','.join(map(str,v)) for k,v in cup[i].items()) for i in range(N)]
s=open(G).read()
line='const CUPH='+json.dumps(out,separators=(',',':'))+';\n'
if 'const CUPH=' in s: s=re.sub(r"const CUPH=\[.*?\];\n",lambda m:line,s,count=1,flags=re.S)
else: s=s.replace('const HDIV=',line+'const HDIV=',1)
open(G,'w').write(s)
from collections import Counter
for k in ['fa','lc','nt','rv']:
    cnt=Counter({R[i][0]:len(cup[i].get(k,[])) for i in range(N)})
    print(k,'winners',sum(1 for i in range(N) if k in cup[i]),'top',cnt.most_common(4))
print('blocked',len(blocked))
