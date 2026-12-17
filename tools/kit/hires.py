import numpy as np,cv2,json,re
from PIL import Image
def K(n,S):k=max(1,int(round(n*S)));return np.ones((k,k),np.uint8)
def odd(n,S):k=max(1,int(round(n*S)));return k if k%2 else k+1
def bgcol(c,S):b=int(20*S);return np.median(np.concatenate([c[:b,:b].reshape(-1,3),c[:b,-b:].reshape(-1,3)]),0)
def shirt_mask(c,S):
    h,w=c.shape[:2];f=c.astype(np.float32)/255;mx=f.max(2);mn=f.min(2);sat=(mx-mn)/(mx+1e-4)
    dbg=np.abs(c.astype(int)-bgcol(c,S)).sum(2)
    _lab=cv2.cvtColor(c,cv2.COLOR_RGB2LAB).astype(np.float32)
    chroma=np.hypot(_lab[...,1]-128,_lab[...,2]-128)
    sat=np.where(mx<0.3,chroma/40.0,sat)                  # saturation is unstable near black; use Lab chroma there
    dark=(mx<0.38)&(sat<0.35)
    gc=np.full((h,w),cv2.GC_PR_BGD,np.uint8);gc[:int(h*0.5)]=cv2.GC_BGD;gc[dbg<25]=cv2.GC_BGD
    low=np.zeros((h,w),bool);low[int(h*0.72):]=True;gc[low&dark]=cv2.GC_PR_FGD
    LB=cv2.cvtColor(c,cv2.COLOR_RGB2LAB).astype(np.int16)
    Lm=cv2.blur(LB[...,0].astype(np.float32),(odd(5,S),odd(5,S)));bm=cv2.blur(LB[...,2].astype(np.float32),(odd(5,S),odd(5,S)))
    bot=np.zeros((h,w),bool);bot[h-int(6*S):]=True
    sref=Lm[bot&dark&(sat<0.25)]
    sL=np.percentile(sref,35) if len(sref)>20 else 50.0        # this player's own shirt brightness
    bref=bm[bot&dark&(sat<0.25)];sb=np.median(bref) if len(bref)>20 else 127.0
    hair=(bm>sb+5)&(Lm>sL-6)                              # warmer AND not darker than the shirt = hair (shadow is darker)
    notshirt=(Lm<sL-22)|hair                              # clearly darker than his shirt = beard
    hard=(Lm<sL-30)|((bm>sb+8)&(Lm>sL-4))
    gc[notshirt&(gc!=cv2.GC_BGD)]=cv2.GC_PR_BGD
    gc[hard]=cv2.GC_BGD
    seed=np.zeros((h,w),bool);seed[h-int(4*S):]=True;gc[seed&dark&(sat<0.25)&~notshirt]=cv2.GC_FGD
    if (gc==cv2.GC_FGD).sum()<10:return np.zeros((h,w),np.uint8)
    cv2.grabCut(c,gc,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    m=((gc==1)|(gc==3)).astype(np.uint8);m[:int(h*0.5)]=0
    m[hard]=0
    n,lab=cv2.connectedComponents(m);k=set(np.unique(lab[-int(14*S):]))-{0};m=np.isin(lab,list(k)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,K(3,S));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,K(5,S))
    inv=(1-m).astype(np.uint8);n2,l2,st2,_=cv2.connectedComponentsWithStats(inv)
    for j in range(1,n2):
        x,y,ww,hh,ar=st2[j]
        if ar<60*S*S and y+hh<h and x>0 and x+ww<w and y>int(h*0.5): m[l2==j]=1
    # swallow dark rim against background
    mx2=mx;dk=((mx2<0.45)&(sat<0.35)).astype(np.uint8)&cv2.dilate((dbg<45).astype(np.uint8),K(5,S))
    for _ in range(int(round(2*S))):m=m|(cv2.dilate(m,K(3,1))&dk)
    return m
def collar(m,c,S):
    isbg=np.abs(c.astype(int)-bgcol(c,S)).sum(2)<45
    edge=(m>0)&(cv2.erode(m,K(3,1))==0)
    nb=cv2.dilate((~isbg&(m==0)).astype(np.uint8),K(5,S))>0
    neck=edge&nb
    n,lab,st,_=cv2.connectedComponentsWithStats(neck.astype(np.uint8),connectivity=8)
    if n<2:return np.zeros_like(m)
    big=1+np.argmax(st[1:,cv2.CC_STAT_AREA]);neck=(lab==big).astype(np.uint8)
    return cv2.dilate(neck,K(7,S))&m
def ramp(x,FW):
    up=cv2.resize(x.astype(np.float32),None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR)
    up=(cv2.GaussianBlur(up,(0,0),2.0)>0.5).astype(np.uint8)
    sd=(cv2.distanceTransform(up,cv2.DIST_L2,5)-cv2.distanceTransform(1-up,cv2.DIST_L2,5))/2.0
    return cv2.resize(np.clip(0.5+sd/FW,0,1),(x.shape[1],x.shape[0]),interpolation=cv2.INTER_AREA)
def tint(L,mm,rgb,gain):
    t=cv2.cvtColor(np.uint8(rgb).reshape(1,1,3),cv2.COLOR_RGB2LAB)[0,0].astype(np.float32)
    d=L-np.median(L[mm]) if mm.any() else L*0
    Ln=np.clip(t[0]+d*gain,0,255)
    return cv2.cvtColor(np.dstack([Ln,np.full_like(Ln,t[1]),np.full_like(Ln,t[2])]).astype(np.uint8),cv2.COLOR_LAB2RGB).astype(np.float32)
STRIPES=0
def shoulder_bands(m,c,cm,S,n):
    isbg=np.abs(c.astype(int)-bgcol(c,S)).sum(2)<45
    edge=(m>0)&(cv2.erode(m,K(3,1))==0)&(cv2.dilate(isbg.astype(np.uint8),K(3,1))>0)
    d=cv2.distanceTransform((~edge).astype(np.uint8),cv2.DIST_L2,5)/S   # in 192-px units
    w=1.6;gap=1.6;start=1.8
    b=np.zeros_like(m)
    for k in range(n):
        a0=start+k*(w+gap);b|=((d>=a0)&(d<a0+w)).astype(np.uint8)
    b&=m
    # keep away from the collar and from the lower body
    b&=(cv2.dilate(cm,K(5,S))==0).astype(np.uint8)
    h=m.shape[0];b[int(h*0.97):]=0
    return b
def kit(c,p,s,S,FW):
    m=shirt_mask(c,S);cm=collar(m,c,S)
    L=cv2.cvtColor(c,cv2.COLOR_RGB2LAB)[...,0].astype(np.float32);mm=m>0
    tL=cv2.cvtColor(np.uint8(p).reshape(1,1,3),cv2.COLOR_RGB2LAB)[0,0,0];gain=1.6 if tL>150 else 2.2
    Lb=cv2.bilateralFilter(L,odd(7,S),12,5*S);body=tint(Lb,mm,p,gain)
    cl=tint(cv2.GaussianBlur(L,(0,0),1.2*S),mm,s,gain*0.45)
    cw=(ramp(cm,FW)*ramp(m,FW*0.5+0.01).clip(0,1))[...,None]
    sh=body*(1-cw)+cl*cw
    if STRIPES:
        sb=shoulder_bands(m,c,cm,S,STRIPES)
        sw=(ramp(sb,FW*0.8)*ramp(m,FW*0.5+0.01).clip(0,1))[...,None]
        sh=sh*(1-sw)+cl*sw
    a=ramp(m,FW)[...,None]
    return (c*(1-a)+sh*a).astype(np.uint8)
