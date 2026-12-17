exec(open('hires.py').read())
import sys
reg=json.loads(re.search(r'=(\[.*\]);?',open('/home/claude/lm/clubreg.js').read(),re.S).group(1))
def h2(h):h=h.lstrip('#');return [int(h[i:i+2],16) for i in(0,2,4)]
sp=sys.argv[1]
im=np.array(Image.open(sp).convert('RGB'))
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 5);clubs=rng.choice(len(reg),16,replace=False)
O=[];KK=[];names=[]
for k in range(16):
    r,c=divmod(k,4);cell=im[round(r*1254/4):round((r+1)*1254/4),round(c*1254/4):round((c+1)*1254/4)]
    src=cell[6:306,6:306].copy()   # ~300px crop like the game sprites
    S=src.shape[0]/192;ci=clubs[k]
    big=kit(src,h2(reg[ci][3]),h2(reg[ci][4]),S,2.0*S*0.6)
    KK.append(np.array(Image.fromarray(big).resize((192,192),Image.LANCZOS)))
    O.append(np.array(Image.fromarray(src).resize((192,192),Image.LANCZOS)));names.append(reg[ci][0])
g=lambda L:np.vstack([np.hstack(L[j:j+4]) for j in range(0,16,4)])
Image.fromarray(g(KK)).save('/home/claude/shots/sheet_kits_'+sp.rsplit("/",1)[1][:-4]+'.png')
print(names)
