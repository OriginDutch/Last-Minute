import csv,random
import sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'clubs.csv'
R=random.Random(4243)
# theme: symbols, ground, pairs[(sing,plural)], chief(plural for 'three X'), hold[], label
T={
'port':(['ship','anchor','lighthouse','gull','crab','fish','scallop shell','dock crane','pier','longship','drum','seahorse','trident','lobster'],
  ['wavy sea lines'],[('an anchor','anchors'),('a gull','gulls')],['stars','scallop shells'],['an anchor'],'Old port'),
'river':(['heron','bridge','suspension bridge','duck','narrowboat','crossed oars','clock'],
  ['wavy river lines','a bridge arch over water'],[('a fish','fish'),('a bulrush','bulrushes')],['stars','fish'],[],'River town'),
'mining':(['mining lamp','crossed pickaxes'],
  ['a dark pit mound'],[('a mining lamp','mining lamps')],['stars','mining lamps'],['a pickaxe'],'Mining town'),
'iron':(['anvil','furnace','iron girder','hammers','flaming torch'],
  ['flames'],[('a flame','flames'),('a cogwheel','cogwheels')],['cogwheels','stars'],['a hammer'],'Iron and steel town'),
'mill':(['spinning wheel','bobbin','cogwheel','chimney','mill chimney','loom','weaving shuttle','cotton bale','shears','bee','beehive'],
  ['wavy river lines'],[('a cogwheel','cogwheels'),('a bee','bees')],['bees','cogwheels'],[],'Mill town'),
'engine':(['propeller','piston','winged wheel','bicycle','biplane','bricks','bottle kiln'],
  [],[('a cogwheel','cogwheels')],['stars','cogwheels'],[],'Engineering town'),
'market':(['wheatsheaf','windmill','shire horse','plough','ram','cockerel','racehorse'],
  ['a green mount'],[('a wheatsheaf','wheatsheaves')],['wheatsheaves','horseshoes'],['a wheatsheaf'],'Market town'),
'forest':(['oak tree','acorn','stag','stag head','fox','badger','hare','squirrel','owl','mole','wolf'],
  ['a green mount'],[('an oak tree','oak trees'),('an acorn','acorns')],['acorns','oak leaves'],[],'Forest town'),
'castle':(['castle','tower','crown','lion','bear','border tower','roman helmet'],
  ['a castle wall'],[('a sword','swords'),('a crown','crowns')],['crowns','stars'],['a sword','a key'],'Castle town'),
'church':(['mitre','cathedral','abbey',"cardinal's hat",'key','martlet'],
  [],[('a cross','crosses'),('a martlet','martlets')],['martlets','crosses'],['a key'],'Cathedral town'),
'arms':(['wyvern','griffin','eagle','magpie','rose','white rose','fleur-de-lis','swift','electric guitar','open book'],
  ['a green mount'],[('a rose','roses'),('a fleur-de-lis','fleurs-de-lis')],['roses','crowns','stars'],['a sword','a rose'],'Old town arms'),
'brew':(['barrel','hop vine'],
  [],[('a hop flower','hop flowers'),('ears of barley',None)],['hop flowers','barley ears'],[],'Brewing village'),
}
STAND={'lion','bear','wolf','fox','stag','badger','hare','squirrel','ram','cockerel','griffin','wyvern','mole','heron','duck','crab','lobster','ship','longship','lighthouse','castle','tower','chimney','mill chimney','windmill','abbey','cathedral','border tower','bottle kiln','oak tree','beehive','racehorse','shire horse','narrowboat','dock crane','pier','seahorse','owl'}
CROSS={'port':'two crossed anchors','river':'two crossed oars','mining':'two crossed pickaxes','iron':'two crossed hammers','castle':'two crossed swords','church':'two crossed keys','arms':'two crossed swords'}
CAP={'chief':3,'above':3,'between':4,'hold':4,'cross':3,'ball':2,'crown':2}
from collections import defaultdict
USE=defaultdict(lambda: defaultdict(int))
HOLDT={'iron':'a smith\'s hammer','mining':'a pickaxe','port':'an anchor','river':'an oar','market':'a wheatsheaf','castle':'a sword','church':'a key','forest':'an oak branch','arms':'a sword','mill':'a cogwheel','engine':'a cogwheel'}
HOLD={'lion','griffin','wyvern','eagle','bear','wolf','fox','magpie'}
S2T={s:k for k,v in T.items() for s in v[0]}
r=list(csv.DictReader(open('clubs_pre_story.csv')))
for x in r:
    if x['sheet']=='Elite 1': x['story']=''; continue
    s=x['symbol']; th=S2T.get(s,'arms'); syms,ground,pairs,chief,hold,label=T[th]
    ok=lambda t: s not in t and t.rstrip('s') not in s and s.split()[0][:4] not in t
    ground=[g for g in ground if ok(g)] if s in STAND else []
    if s=='beehive': ground=['a green mount']
    pairs=[p for p in pairs if (p[1] is None or ok(p[1])) and ok(p[0])]; chief=[c for c in chief if ok(c) and not ('star' in c and 'star' in x['shape'])]
    hold=[h for h in hold if ok(h)] if s in HOLD else []
    place='village' if x['stature']=='Village' else 'city' if x['stature']=='Big' else 'town'
    lab=label.replace('town',place)
    st=x['stature']
    W={'Big':([1,2],[3,7]),'Classic':([2,3,4],[3,4,3]),'Town':([1,2,3],[2,5,3]),'Village':([1,2,3],[2,4,4])}[st]
    n=R.choices(*W)[0]
    if n==1 and s in {'lion','bear','wolf','fox','stag','badger','hare','squirrel','ram','cockerel','griffin','wyvern','mole','heron','duck','crab','gull','swift','owl','magpie','eagle','martlet','seahorse','shire horse'}: n=2
    u=USE[x['sheet']]
    opts=[]
    if ground: opts.append(('above',f'{s} above {R.choice(ground)}'))
    if pairs: p=R.choice(pairs); opts.append(('between',f'{s} between two {p[1]}'))
    if chief: c=R.choice(chief); opts.append(('chief',f'three {c} in a top band'))
    if s in HOLD and th in HOLDT:
        pose='with wings displayed, holding '+HOLDT[th]+' in its claws' if s in ('eagle','magpie') else 'rampant holding '+HOLDT[th]
        opts+= [('hold',f'{s} {pose}')]*2
    elif hold: opts.append(('hold',f'{s} holding {R.choice(hold)}'))
    if s not in HOLD and s not in {'gull','fish','heron','duck','crab','swift','owl','martlet','bee','seahorse','mole','hare','badger','squirrel','stag','fox','ram','cockerel','wolf','bear','shire horse','racehorse','lobster','stag head'} and th in ('castle','arms','port','church','market','river','mill','engine') and 'crown' not in s: opts.append(('crown',f'{s} topped by a small crown'))
    if th in CROSS and CROSS[th].split()[-1][:4] not in s: opts.append(('cross',f'{s} in front of {CROSS[th]}'))
    ANIMAL={'shire horse','lion','bear','wolf','fox','stag','badger','hare','squirrel','ram','cockerel','griffin','wyvern','mole','heron','duck','crab','gull','swift','owl','magpie','eagle','martlet','bee','seahorse'}
    if st in('Town','Village') and s in ANIMAL: opts.append(('ball',f'{s} standing on a football'))
    allopts=opts[:]
    R.shuffle(allopts)
    opts=[o for o in allopts if u[o[0]]<CAP[o[0]]] or sorted([o for o in allopts if o[0]!='ball'] or allopts,key=lambda o:u[o[0]])[:1]
    if n==1 and u['single']>=1 and opts: n=2
    if n==1 or not opts:
        u['single']+=1
        comp='single bold symbol'; story=s
    elif n==4 and st=='Classic' and pairs and len(pairs+[(c,c) for c in chief])>=2 and u['quart']<4:
        a=pairs[0][0]; SG={'oak leaves':'an oak leaf','crosses':'a cross','fish':'a fish','stars':'a star','crowns':'a crown','roses':'a rose','cogwheels':'a cogwheel','bees':'a bee','acorns':'an acorn','martlets':'a martlet','wheatsheaves':'a wheatsheaf','horseshoes':'a horseshoe','scallop shells':'a scallop shell','mining lamps':'a mining lamp','hop flowers':'a hop flower','barley ears':'an ear of barley'}
        b=(pairs[1][0] if len(pairs)>1 else SG.get(chief[0],'a '+chief[0]))
        if b==a: b='a crown'
        comp=f'quartered: {s} in the first and fourth quarter, {a} and {b} in the other two'; story=f'{s}, {a}, {b}'; u['quart']+=1
    else:
        main=[o for o in opts if o[0]!='chief']
        chosen=[main[0]] if main else [opts[0]]
        if n>=3:
            extra=[o for o in opts if o not in chosen and u[o[0]]<CAP[o[0]] and (o[0]=='chief' or (chosen[0][0]=='between' and o[0]=='above'))]
            extra=[o for o in extra if not (o[0]=='chief' and chosen[0][0]=='between' and o[1].split()[1][:4] in chosen[0][1])]
            if extra: chosen.append(extra[0])
        txt=[]
        for k,t in chosen:
            u[k]+=1
            if k=='above' and any(c[0]=='between' for c in chosen): t=t.replace(f'{s} above','all standing on')
            txt.append(t)
        if all(k=='chief' for k,_ in chosen): txt.insert(0,f'{s} below')
        comp=', '.join(txt); story=comp
    x['composition']=comp; x['story']=f"{lab}: {story}"
cols=list(r[0].keys())
w=csv.DictWriter(open(OUT,'w',newline=''),fieldnames=cols);w.writeheader();w.writerows(r)
for x in r:
    if x['sheet'] in('Town 1',): print(x['name'],'|',x['composition'])
