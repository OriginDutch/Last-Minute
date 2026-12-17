import csv,random,re,ast
R=random.Random(20261216)
g=open('gen.py').read()
NOCOL=ast.literal_eval(re.search(r"NOCOL=(\{.*?\})\nBARE",g,re.S).group(1))
LIGHT={'white','yellow','amber','sky blue','gold','tangerine','grey'}
COL=['red','claret','maroon','royal blue','sky blue','navy','white','black','yellow','amber','tangerine','green','emerald','gold','purple','grey']
FLAV={'North East':['coast','ind','civic'],'North West':['ind','civic'],'Yorkshire':['ind','rural','civic'],'Midlands':['ind','rural','civic'],
'East Anglia':['rural','coast','civic'],'London':['civic','ind'],'South East':['rural','coast','civic'],'South West':['coast','rural','civic']}
REPL={'coast':[('scallop shell','The Shellmen'),('seahorse','The Seahorses'),('trident','The Tridents'),('lobster','The Lobsters')],
'ind':[('crossed pickaxes','The Colliers'),('flaming torch','The Torches'),('cogwheel','The Cogs'),('beehive','The Bees')],
'rural':[('stag head','The Stags'),('ram','The Rams'),('plough','The Ploughmen'),('oak tree','The Oaks')],
'civic':[('griffin','The Griffins'),('wyvern','The Wyverns'),('tower','The Towers'),('fleur-de-lis','The Lilies')]}
EXTRA={'coast':['wavy sea lines','a gull','a small anchor','a scallop shell','a fish'],
'ind':['a cogwheel','crossed pickaxes','a flame','a small anvil','a bee'],
'rural':['a wheatsheaf','oak leaves','acorns','a stag head','a plough'],
'civic':['a rose','stars','a crown','a castle tower','a fleur-de-lis','a key','a bridge arch','a cross']}
ROSE={'Yorkshire':'a white rose','North West':'a red rose'}
BAD={'robin','dolphin','locomotive','winding wheel'}
r=list(csv.DictReader(open('clubs_pre_elements.csv')))
changed=set()
for x in r:
    if x['sheet']=='Elite 1': continue
    if x['symbol'] in BAD or (x['name']=='Gilbury Borough'):
        if x['name'].startswith('Swindon'): x['symbol'],x['nickname']='winged wheel','The Railwaymen'
        else:
            pool=sum((REPL[f] for f in FLAV[x['region']]),[])
            used={y['symbol'] for y in r if y['sheet']==x['sheet']}
            pool=[p for p in pool if p[0] not in used] or pool
            x['symbol'],x['nickname']=R.choice(pool)
        changed.add(x['name'])
# chant text follows nickname
for x in r:
    if x['name'] in changed and x.get('textkind')=='chant':
        nk=x['nickname'].replace('The ','').upper(); x['text']=f"UP THE {nk}"
# colour cap per sheet (max 4 uses), keep contrast and real-city bans
sheets={}
for x in r: sheets.setdefault(x['sheet'],[]).append(x)
for sh,cl in sheets.items():
    if sh=='Elite 1': continue
    cnt={};fam={}
    cl=sorted(cl,key=lambda x:x['name']!='Gilbury Borough')
    FAM={'amber':'warm','gold':'warm','tangerine':'warm','yellow':'warm','red':'red','claret':'red','maroon':'red','royal blue':'blue','sky blue':'blue','navy':'blue','green':'green','emerald':'green'}
    CAP={'warm':5,'red':6,'blue':6,'green':4}
    for x in cl:
        for k in ('primary','secondary'):
            c=x[k]
            if cnt.get(c,0)>=3 or fam.get(FAM.get(c),0)>=CAP.get(FAM.get(c),99):
                other=x['secondary' if k=='primary' else 'primary']
                cands=[z for z in COL if z!=other and ((z in LIGHT)!=(other in LIGHT)) and z not in NOCOL.get(x['town'],set()) and {z,other}!={'black','navy'}]
                cands=[z for z in cands if fam.get(FAM.get(z),0)<CAP.get(FAM.get(z),99) and cnt.get(z,0)<3] or cands
                cands.sort(key=lambda z:(cnt.get(z,0),R.random())); c=cands[0]; x[k]=c
            cnt[c]=cnt.get(c,0)+1
            if c in FAM: fam[FAM[c]]=fam.get(FAM[c],0)+1
# symbol colour: from own palette or white; max 2 black per sheet
for sh,cl in sheets.items():
    if sh=='Elite 1':
        for x in cl: x['symcol']=''
        continue
    blacks=0
    for x in cl:
        opts=[x['secondary']]+(['white'] if 'white' not in (x['primary'],x['secondary']) else [])+[x['primary']]
        if blacks<2 and R.random()<0.15: c='black'; blacks+=1
        else: c=opts[0] if R.random()<0.6 else opts[1]
        if c==x['primary']: c=x['secondary'] if x['secondary']!=x['primary'] else 'white'
        if c=='black' and x['primary']=='black': c='white'
        x['symcol']=c
# elements + composition
NEL={'Big':(1,2),'Classic':(2,4),'Town':(1,3),'Village':(1,3)}
for x in r:
    st=x['stature']
    if x['sheet']=='Elite 1' or st=='Elite': x['elements']=x['symbol']; x['composition']='single symbol'; continue
    W={'Big':([1,2],[4,6]),'Classic':([2,3,4],[3,4,3]),'Town':([1,2,3],[2,5,3]),'Village':([1,2,3],[2,4,4])}[st]
    n=R.choices(W[0],W[1])[0]
    pool=sum((EXTRA[f] for f in FLAV[x['region']]),[])
    if x['region'] in ROSE: pool+= [ROSE[x['region']]]*2
    pool=[p for p in pool if x['symbol'] not in p]
    ex=R.sample(pool,n-1)
    if st in('Town','Village') and R.random()<0.45: ex=(ex+['a football'])[:max(1,n-1)] if n>1 else ex
    s=x['symbol']
    if n==1: comp='single bold symbol'
    elif st=='Big': comp=R.choice([f'{s} with small {ex[0]} in the corners',f'{s} above {ex[0]}',f'{ex[0]} in a top band, {s} below'])
    elif st=='Classic':
        if n>=3 and R.random()<0.5: comp='quartered: '+', '.join([s]+ex)+' each in its own quarter'
        else: comp=R.choice([f'{s} holding {ex[0]}',f'{s} between '+' and '.join(ex),f'{s} above '+' and '.join(ex),f'{s} with '+' and '.join(ex)+' in a top band'])
    elif st=='Town': comp=R.choice([f'{s} above {ex[0]}',f'{s} with '+' and '.join(ex)+' on either side',f'{s} with '+' and '.join(ex)+' in a top band'])
    else: comp='clumsy collage of '+', '.join([s]+ex)
    x['elements']=' + '.join([s]+ex); x['composition']=comp
cols=list(r[0].keys())
w=csv.DictWriter(open('clubs.csv','w',newline=''),fieldnames=cols);w.writeheader();w.writerows(r)
from collections import Counter
print('swapped',sorted(changed))
for sh in ['Town 1','Classic 1','Village 1']:
    cl=sheets[sh]; c=Counter(z for x in cl for z in (x['primary'],x['secondary'])); print(sh,c.most_common(4))
for x in sheets['Town 1']: print(x['name'],'|',x['primary'],x['secondary'],'sym',x['symcol'],'|',x['composition'])
