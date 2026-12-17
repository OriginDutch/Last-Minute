import sys
from PIL import Image
import numpy as np
from scipy import ndimage
def slice_sheet(path, n=16, size=304, fill=0.74):
    im=np.asarray(Image.open(path).convert('RGB')).astype(int)
    d=np.abs(im[...,0]-255)+im[...,1]+np.abs(im[...,2]-255)
    alpha=np.clip((d-60)*3,0,255).astype(np.uint8)
    lab,k=ndimage.label(alpha>40)
    sizes=ndimage.sum(np.ones_like(lab),lab,range(1,k+1)); objs=ndimage.find_objects(lab)
    H=im.shape[0]; cw=H/4; rgba=np.dstack([im.astype(np.uint8),alpha]); out={}
    groups={}
    for i in range(k):
        if sizes[i]<400: continue
        sl=objs[i]; cy=(sl[0].start+sl[0].stop)/2; cx=(sl[1].start+sl[1].stop)/2
        groups.setdefault(int(cy//cw)*4+int(cx//cw),[]).append(i+1)
    for idx,labs in groups.items():
        m=np.isin(lab,labs); ys,xs=np.where(m)
        sl=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1))
        crop=rgba[sl].copy(); crop[...,3]=crop[...,3]*m[sl]
        a=crop[...,3]>128; area=a.sum()
        # scale so visual area is similar: target area = fill^2 * size^2 * 0.75, capped by box
        h,w=a.shape; s_area=np.sqrt(fill*fill*size*size*0.62/area); s_box=size*0.94/max(h,w); s=min(s_area,s_box)
        img=Image.fromarray(crop,'RGBA').resize((max(1,round(w*s)),max(1,round(h*s))),Image.LANCZOS)
        cell=Image.new('RGBA',(size,size)); cell.paste(img,((size-img.width)//2,(size-img.height)//2),img)
        out[idx]=cell
    return [out[i] for i in range(n)]
if __name__=='__main__':
    cells=slice_sheet(sys.argv[1])
    prev=Image.new('RGB',(16*52+10,120),'#f4f1ea');prev.paste(Image.new('RGB',(16*52+10,60),'#1d1f24'),(0,60))
    for k,c in enumerate(cells):
        t=c.resize((44,44),Image.LANCZOS)
        for row in (0,1): prev.paste(t,(8+k*52,row*60+8),t)
    prev.resize((prev.width*2,prev.height*2),Image.LANCZOS).save(sys.argv[2])
