import glob,json,numpy as np,cv2
from PIL import Image
N={'am':144,'y':334,'p':336,'v':192}
F=192/300
spr=[]
for s,n in N.items():
    im=np.array(Image.open(f'/home/claude/lm/faces/{s}.webp').convert('RGB'))
    for i in range(n):
        r,c=divmod(i,8);spr.append((s,i,im[r*192:(r+1)*192,c*192:(c+1)*192]))
files=sorted(glob.glob('/home/claude/faces/src3/*.png'))+sorted(glob.glob('/mnt/user-data/uploads/*.png'))+sorted(glob.glob('/mnt/user-data/uploads/*.jpg'))
cells=[]
for f in files:
    try:im=np.array(Image.open(f).convert('RGB'))
    except:continue
    if im.shape[:2]!=(1254,1254):continue
    if ((im[...,0]>200)&(im[...,2]>200)&(im[...,1]<90)).mean()>0.2:continue
    if 'staff' in f:continue
    for k in range(16):
        r,c=divmod(k,4);y0,x0=round(r*1254/4),round(c*1254/4)
        pad=np.pad(im,((30,30),(30,30),(0,0)),mode='edge')
        reg=pad[y0:y0+313+60,x0:x0+313+60]
        small=cv2.resize(reg,None,fx=F,fy=F,interpolation=cv2.INTER_AREA)
        th=cv2.resize(reg[36:336,36:336],(32,32),interpolation=cv2.INTER_AREA).astype(np.float32)
        cells.append(dict(f=f,k=k,y0=y0,x0=x0,small=small,th=th))
TH=np.array([c['th'].ravel() for c in cells])
print('cells',len(cells),'sheets',len(set(c['f'] for c in cells)),flush=True)
out=[]
for n,(s,i,face) in enumerate(spr):
    th=cv2.resize(face,(32,32),interpolation=cv2.INTER_AREA).astype(np.float32).ravel()
    cand=np.argsort(np.abs(TH-th).mean(1))[:8]
    tpl=face[16:176,16:176]
    best=(-2,None)
    for j in cand:
        res=cv2.matchTemplate(cells[j]['small'],tpl,cv2.TM_CCOEFF_NORMED);_,mv,_,loc=cv2.minMaxLoc(res)
        if mv>best[0]:best=(mv,j,loc)
    mv,j,loc=best;cc=cells[j]
    # crop origin in sheet coords
    ox=cc['x0']-30+(loc[0]-16*1)/F;oy=cc['y0']-30+(loc[1]-16)/F
    out.append(dict(s=s,i=i,score=round(float(mv),4),file=cc['f'],cell=cc['k'],x=round(ox,1),y=round(oy,1)))
    if n%200==0:print(n,flush=True)
json.dump(out,open('/home/claude/kit/facemap.json','w'))
sc=np.array([o['score'] for o in out])
print('score p1 %.3f p5 %.3f p50 %.3f'%tuple(np.percentile(sc,[1,5,50])))
for t in (0.95,0.9,0.8):print('below',t,(sc<t).sum())
from collections import Counter
print(Counter((o['s'],o['score']>=0.95) for o in out))
