import sys
from PIL import Image
import numpy as np
from scipy import ndimage
def slice_grid(path,n=4,size=304,fill=0.74,rows=None):
    cols=n;rows=rows or n
    im=np.asarray(Image.open(path).convert('RGB')).astype(int);H,W=im.shape[:2]
    d=np.abs(im[...,0]-255)+im[...,1]+np.abs(im[...,2]-255)
    alpha=np.clip((d-60)*3,0,255).astype(np.uint8);rgba=np.dstack([im.astype(np.uint8),alpha]);out=[]
    for r in range(rows):
        for c in range(cols):
            y0,y1=round(r*H/rows),round((r+1)*H/rows);x0,x1=round(c*W/cols),round((c+1)*W/cols)
            a=alpha[y0:y1,x0:x1];lab,k=ndimage.label(a>40);sizes=ndimage.sum(np.ones_like(lab),lab,range(1,k+1))
            big=max(sizes);keep=[i+1 for i in range(k) if sizes[i]>=big*0.02]
            # drop slivers of neighbours: components touching the cell edge that are small
            objs=ndimage.find_objects(lab);keep2=[]
            for i in keep:
                sl=objs[i-1];edge=sl[0].start==0 or sl[1].start==0 or sl[0].stop==a.shape[0] or sl[1].stop==a.shape[1]
                if edge and sizes[i-1]<big*0.25 and sizes[i-1]!=big:continue
                keep2.append(i)
            m=np.isin(lab,keep2);ys,xs=np.where(m)
            sl=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1))
            crop=rgba[y0:y1,x0:x1][sl].copy();crop[...,3]=crop[...,3]*m[sl]
            aa=crop[...,3]>128;area=aa.sum();h,w=aa.shape
            s=min(np.sqrt(fill*fill*size*size*0.62/area),size*0.94/max(h,w))
            img=Image.fromarray(crop,'RGBA').resize((max(1,round(w*s)),max(1,round(h*s))),Image.LANCZOS)
            cell=Image.new('RGBA',(size,size));cell.paste(img,((size-img.width)//2,(size-img.height)//2),img);out.append(cell)
    return out
