import re,json,collections
def sheets(f):
    t=open('/home/claude/faces/'+f).read();out=[];cur=[]
    for age,eth,rest in re.findall(r'^\s*\d+\.\s*(\d+)\s*years? old,\s*([^,]+),(.*)$',t,re.M):
        cur.append((int(age),eth.strip(),rest.strip()))
        if len(cur)==16:out.append(cur);cur=[]
    return out
b1=sheets('Face prompts.md');b2=sheets('Face prompt batch 2.md');b2b=sheets('Face prompt batch 2b.md');b3=sheets('Face prompts batch 3.md')
FILE={}
up={'am':['69391ec8','32e6af6c','71884c6c'],'y':['77dedad4','8059ca0f','4dfe76bd','955a8f89','a3719d7a','569da473','3b3caa7c','12515bd8','99c0a030'],
    'p':['0dbad1c7','43dfdb16','e8dbfc94','8de897e4','9e2517ec','4bb911f0','6aa83ea4','27611396','1de75de8'],'v':['0572ab8f','bb194130','5203e408','12f28968']}
src={'am':b1[0:3],'y':b1[3:8]+[b2[0],b2[1],b2b[0],b2b[1]],'p':b1[8:13]+b2b[2:6],'v':[b1[13],b1[14],b2b[6],b2b[7]]}
for g in up:
    for k,f in enumerate(up[g]):FILE[f]=src[g][k]
for n in range(1,38):FILE[f'lm-p3-{n:02d}']=b3[n-1]
FILE['d6f81e5d']=b3[29];FILE['b61058ef']=b3[35];FILE['3ebfaf8b']=b3[36]
fm=json.load(open('/home/claude/kit/facemap.json'));out={}
for o in fm:
    if o['score']<0.95:out[f"{o['s']}{o['i']}"]=b1[15][o['i']-32];continue
    key=o['file'].rsplit('/',1)[1].replace('-image.png','').replace('.png','')
    out[f"{o['s']}{o['i']}"]=FILE[key][o['cell']]
json.dump(out,open('/home/claude/kit/ethmap.json','w'),indent=0)
print(len(out))
print(collections.Counter(v[1] for v in out.values()).most_common())
# age sanity: prompt age vs group
bad=[(k,v[0]) for k,v in out.items() if (k.startswith('y') and v[0]>23) or (k.startswith('v') and v[0]<29)]
print('age mismatches',len(bad),bad[:10])
