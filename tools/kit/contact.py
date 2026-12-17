import json,re,numpy as np,cv2
from PIL import Image
N={'am':144,'y':334,'p':336,'v':192}
reg=json.loads(re.search(r'=(\[.*\]);?',open('/home/claude/lm/clubreg.js').read(),re.S).group(1))
def h2(h):h=h.lstrip('#');return np.array([int(h[i:i+2],16) for i in(0,2,4)],np.uint8)
def lab(rgb):return cv2.cvtColor(rgb.reshape(1,1,3),cv2.COLOR_RGB2LAB)[0,0].astype(np.float32)
def paint(face,pk,p,s):
    A=pk[...,3:4]/255.;CW=pk[...,2:3]/255.
    DB=(pk[...,0].astype(np.float32)-128)/2;DC=(pk[...,1].astype(np.float32)-128)/2
    def t(D,rgb,g):
        T=lab(rgb);Ln=np.clip(T[0]+D*g,0,255)
        return cv2.cvtColor(np.dstack([Ln,np.full_like(Ln,T[1]),np.full_like(Ln,T[2])]).astype(np.uint8),cv2.COLOR_LAB2RGB).astype(np.float32)
    g=1.6 if lab(p)[0]>150 else 2.2
    sh=t(DB,p,g)*(1-CW)+t(DC,s,g*0.45)*CW
    return (face*(1-A)+sh*A).astype(np.uint8)
rng=np.random.default_rng(1)
stats=[]
for s,n in N.items():
    F=np.array(Image.open(f'/home/claude/lm/faces/{s}.webp').convert('RGB'))
    P=np.array(Image.open(f'out/k{s}.webp'))
    out=np.zeros_like(F)
    for i in range(n):
        r,c=divmod(i,8);sl=(slice(r*192,(r+1)*192),slice(c*192,(c+1)*192))
        ci=rng.integers(len(reg))
        out[sl]=paint(F[sl],P[sl],h2(reg[ci][3]),h2(reg[ci][4]))
        a=P[sl][...,3]>128
        rows=np.where(a.any(1))[0]
        top=192-rows.min() if len(rows) else 0
        stats.append(dict(s=s,i=i,area=a.mean(),top=int(top),collar=float((P[sl][...,2]>128).mean()),
            bottom=float(a[-3:].mean())))
    Image.fromarray(out).save(f'/home/claude/shots/contact_{s}.png')
json.dump(stats,open('stats.json','w'))
ar=np.array([x['area'] for x in stats]);tp=np.array([x['top'] for x in stats]);cl=np.array([x['collar'] for x in stats]);bt=np.array([x['bottom'] for x in stats])
print('area pct p1 %.2f p50 %.2f p99 %.2f'%tuple(np.percentile(ar*100,[1,50,99])))
print('shirt top height px p1 %d p50 %d p99 %d max %d'%tuple(np.percentile(tp,[1,50,99,100])))
flags=[(x['s'],x['i'],why) for x in stats for why in
 (['no shirt'] if x['area']<0.01 else [])+(['tall (leak?)'] if x['top']>70 else [])+(['no collar'] if x['collar']<0.002 and x['area']>=0.01 else [])+(['bottom gap'] if x['bottom']<0.5 and x['area']>=0.01 else [])]
print(len(flags),'flags');print(flags)
json.dump(flags,open('flags.json','w'))
