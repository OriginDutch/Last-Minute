exec(open('hires.py').read())
reg=json.loads(re.search(r'=(\[.*\]);?',open('/home/claude/lm/clubreg.js').read(),re.S).group(1))
def h2(h):h=h.lstrip('#');return [int(h[i:i+2],16) for i in(0,2,4)]
v=np.array(Image.open('/home/claude/lm/faces/v.webp').convert('RGB'))
rng=np.random.default_rng(9);clubs=rng.choice(len(reg),16,replace=False)
out=[]
for n,i in enumerate(range(32,48)):
    r,c=divmod(i,8);f=v[r*192:(r+1)*192,c*192:(c+1)*192]
    up=np.array(Image.fromarray(f).resize((300,300),Image.LANCZOS));S=300/192
    big=kit(up,h2(reg[clubs[n]][3]),h2(reg[clubs[n]][4]),S,2.0*S*0.6)
    out.append(np.array(Image.fromarray(big).resize((192,192),Image.LANCZOS)))
Image.fromarray(np.vstack([np.hstack(out[j:j+4]) for j in range(0,16,4)])).save('/home/claude/shots/sheet_kits_v3.png')
