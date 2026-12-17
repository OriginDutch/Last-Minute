import sys,json,numpy as np,cv2
from PIL import Image
from multiprocessing import Pool
exec(open('/home/claude/kit/hires.py').read())
N={'am':144,'y':334,'p':336,'v':192}
FM=json.load(open('/home/claude/kit/facemap.json'))
_sheets={}
def sheet(f):
    if f not in _sheets:_sheets[f]=np.array(Image.open(f).convert('RGB'))
    return _sheets[f]
def masks(src,S,FW):
    m=shirt_mask(src,S);cm=collar(m,src,S)
    L=cv2.cvtColor(src,cv2.COLOR_RGB2LAB)[...,0].astype(np.float32);mm=m>0
    med=np.median(L[mm]) if mm.any() else 0
    Lb=cv2.bilateralFilter(L,odd(7,S),12,5*S)-med
    Ls=cv2.GaussianBlur(L,(0,0),1.2*S)-med
    a=ramp(m,FW);cw=ramp(cm,FW)*ramp(m,FW*0.5+0.01).clip(0,1)
    return a,cw,Lb,Ls
def job(o):
    s,i=o['s'],o['i']
    if o['score']>=0.95:
        sh=sheet(o['file'])
        M=np.float32([[1,0,-o['x']],[0,1,-o['y']]])
        src=cv2.warpAffine(sh,M,(300,300),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    else:
        im=sheet(f'/home/claude/lm/faces/{s}.webp');r,c=divmod(i,8)
        src=np.array(Image.fromarray(im[r*192:(r+1)*192,c*192:(c+1)*192]).resize((300,300),Image.LANCZOS))
    S=300/192
    a,cw,Lb,Ls=masks(src,S,2.0*S*0.6)
    dn=lambda x:np.array(Image.fromarray(x.astype(np.float32),mode='F').resize((192,192),Image.LANCZOS))
    A=np.clip(dn(a),0,1);CW=np.clip(dn(cw),0,1);DB=dn(Lb);DC=dn(Ls)
    # pack: R body shade, G collar shade (L delta*2+128), B collar weight, A shirt alpha
    pk=np.dstack([np.clip(DB*2+128,0,255),np.clip(DC*2+128,0,255),CW*255,A*255]).round().astype(np.uint8)
    pk[A<1/255]=0
    return s,i,pk
if __name__=='__main__':
    with Pool(2) as p:res=p.map(job,FM,chunksize=8)
    out={s:np.zeros((((n+7)//8)*192,1536,4),np.uint8) for s,n in N.items()}
    for s,i,pk in res:
        r,c=divmod(i,8);out[s][r*192:(r+1)*192,c*192:(c+1)*192]=pk
    import os;os.makedirs('/home/claude/kit/out',exist_ok=True)
    for s,a in out.items():
        Image.fromarray(a,'RGBA').save(f'/home/claude/kit/out/k{s}.webp',lossless=True,quality=100,method=4)
        print(s,a.shape,os.path.getsize(f'/home/claude/kit/out/k{s}.webp')//1024,'KB')
