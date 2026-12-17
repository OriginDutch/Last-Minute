import random, json, csv
import geonamescache as g

R = random.Random(20261216)
REAL = {v['name'].lower() for v in g.GeonamesCache().get_cities().values() if v['countrycode'] == 'GB'}
REAL |= {x.lower() for x in """Oakham Langford Bromby Stamford Ashford Hartlepool Burnley Wickham Sandgate Penrith Dunford
Thornbury Holbeach Kingsbridge Whitby Redcar Blackpool Millwall Fleetwood Gateshead Barnet Bury Hythe Fernhill Haywood
Marsden Belmarsh Wilford Winwick Lidgate Thorncaster Ashby Oakley Granby Sandton Cheswick Holley Sudbury Bradford Redhill Oxley Whitley Hallow Kirkby Elmley Henley Ashton Stanton Brampton Hexham Selby Ripon Ely Wells Mansfield Altrincham Stockport Woking Yeovil Dagenham Chester Lancaster Kendal""".split()}

# region: share, town-name flavour, symbol flavour
REG = {
 'North East':   (0.10, ['by','ton','ley','mouth','wick','burn','castle','field'], 'coast_ind'),
 'North West':   (0.15, ['ton','ley','ham','port','wood','bridge','field','worth'], 'ind'),
 'Yorkshire':    (0.13, ['by','thorpe','ley','dale','field','caster','wick','ton'], 'ind_rural'),
 'Midlands':     (0.17, ['ton','ley','bury','hall','field','well','worth','minster'], 'ind_rural'),
 'East Anglia':  (0.08, ['ham','by','well','stead','marsh','sey','ford','field'], 'rural_coast'),
 'London':       (0.14, ['ham','gate','stead','ford','wick','well','ley','bridge'], 'civic'),
 'South East':   (0.12, ['stead','field','ford','den','hurst','gate','bury','ham'], 'rural_coast'),
 'South West':   (0.11, ['combe','mouth','bury','ford','ton','minster','port','wick'], 'coast_rural'),
}
PRE = """Ash Brad Brom Ches Cold Dun Elm Fern Gran Hart Hol Kings Lang Mars Mill Nor Oak Pen Red Sand Stan Thorn Whit Wick
Ald Bar Bel Black Bram Brook Bur Carl Clay Crom Dal Dray Eas Fal Gil Glen Hal Hay Hen Kel Kirk Lath Lid Lod Mal Mer Mor
Nether Orm Pad Pit Rad Rook Rush Sal Saxon Sel Shep Sil Skel Stow Sud Tad Tam Tor Ux Wal Wen Wes Wil Win Wold Yar""".split()

SUF = {
 'Elite':   ['City','United','Athletic','Rovers','Wanderers','Albion'],
 'Big':     ['City','United','Athletic','Rovers','Wanderers','Albion','County','Town'],
 'Classic': ['Town','County','Rovers','Athletic','Albion','Borough','Rangers','United','City'],
 'Town':    ['Town','Borough','United','Athletic','FC','Rangers','Sports'],
 'Village': ['FC','Town','Athletic','Rangers','Colliery Welfare','& District','Sports','Villa','Celtic','Swifts'],
}
SYM = {  # symbol -> nickname
 'coast': [('ship','The Mariners'),('anchor','The Anchors'),('gull','The Gulls'),('lighthouse','The Lights'),('dolphin','The Dolphins'),('fish','The Fishermen'),('crab','The Crabs')],
 'ind':   [('hammers','The Hammers'),('mining lamp','The Miners'),('cogwheel','The Cogs'),('bobbin','The Spinners'),('chimney','The Chimneys'),('anvil','The Smiths'),('locomotive','The Railwaymen'),('beehive','The Bees')],
 'rural': [('stag','The Stags'),('oak tree','The Oaks'),('wheatsheaf','The Reapers'),('ram','The Rams'),('windmill','The Millers'),('fox','The Foxes'),('heron','The Herons'),('acorn','The Acorns'),('hare','The Hares'),('badger','The Badgers')],
 'civic': [('lion','The Lions'),('wyvern','The Wyverns'),('martlet','The Martlets'),('castle','The Castle'),('bridge','The Bridgemen'),('crown','The Royals'),('rose','The Roses'),('griffin','The Griffins'),('eagle','The Eagles'),('bear','The Bears'),('cockerel','The Cockerels'),('wolf','The Wolves'),('magpie','The Magpies'),('robin','The Robins')],
}
FLAV = {'coast_ind':['coast','ind','civic'],'ind':['ind','civic'],'ind_rural':['ind','rural','civic'],
        'rural_coast':['rural','coast','civic'],'civic':['civic','ind'],'coast_rural':['coast','rural','civic']}
VILLAGE_SYM = [('mole','The Moles'),('robin','The Robins'),('bee','The Bees'),('swift','The Swifts'),('owl','The Owls'),('tractor','The Farmers'),('teapot','The Brewers'),('pint glass','The Ales'),('duck','The Ducks'),('squirrel','The Squirrels')]

LIGHT={'white','yellow','amber','sky blue','gold','tangerine','grey'}
COL = ['red','claret','maroon','royal blue','sky blue','navy','white','black','yellow','amber','tangerine','green','emerald','gold','purple','grey']
SHAPE = {
 'Elite':  ['roundel','minimal shield','circle in shield','minimal shield'],
 'Big':    ['heater shield','roundel','shield with star','heater shield'],
 'Classic':['quartered shield','shield with motto scroll','oval cartouche','shield under crown'],
 'Town':   ['plain shield','roundel with banner','shield with ball','plain shield'],
 'Village':['shield with ball','circle','rectangle badge','odd shield'],
}
STAD = {
 'Elite': ['{t} Stadium','The {t} Arena','{a} Park'],
 'Big':   ['{a} Park','{a} Road','The {a} Ground'],
 'Classic':['{a} Road','{a} Lane','{a} Park','The Old {a}'],
 'Town':  ['{a} Lane','{a} Road','{a} Rec','The {a} Ground'],
 'Village':['{a} Rec','The Playing Fields','{a} Meadow','Church Lane','Station Road','The Pavilion'],
}
STW = 'Elm Holly Ash Mill Station Church Victoria Albert Priory Abbey Castle Bridge Market Valley Meadow Moor Common Spring Brook Grange Park'.split()

SIZES = [20,24,24,24,24,24,22,22,20,20]
assert sum(SIZES) == 224
STAT = ['Elite']*16+['Big']*32+['Classic']*48+['Town']*64+['Village']*64

used=set()
def town(reg):
    ends = REG[reg][1]
    for _ in range(999):
        a,e = R.choice(PRE), R.choice(ends)
        if a[-1].lower()==e[0] or (a[-1] in 'aeiou' and e[0] in 'aeiou'): continue
        n = a+e
        p=n
        if n.lower() in REAL or n in used: continue
        used.add(n); return n

regs = list(REG); w=[REG[r][0] for r in regs]

# a few big towns host two clubs (derby)
clubs=[]
rank_tier=[]
for t,s in enumerate(SIZES): rank_tier += [t+1]*s
for i in range(224):
    st = STAT[i]
    clubs.append({'rank':i, 'stature':st, 'tier':rank_tier[i]})

# fallen giants / overachievers: swap tiers between pairs
def swap(a,b): clubs[a]['tier'],clubs[b]['tier']=clubs[b]['tier'],clubs[a]['tier']
for a,b in [(13,30),(40,75),(44,90),(60,110),(85,130),(100,150),(140,170),(155,190)]: swap(a,b)

# towns: 8 two-club cities among Elite/Big/Classic
twin = {}
for c in clubs:
    c['region'] = R.choices(regs,w)[0]
pairs = [(0,9),(3,22),(6,35),(17,50),(28,62),(41,80),(55,99),(70,118)]
for a,b in pairs: clubs[b]['region']=clubs[a]['region']
for c in clubs: c['town']=None
for a,b in pairs:
    tn = town(clubs[a]['region']); clubs[a]['town']=clubs[b]['town']=tn
for c in clubs:
    if not c['town']: c['town']=town(c['region'])

# ---- real cities for Elite + Big (ranks 0..47) ----
CITYREG={'Manchester':'North West','Liverpool':'North West','Birmingham':'Midlands','Sheffield':'Yorkshire','Nottingham':'Midlands','Bristol':'South West',
'Leeds':'Yorkshire','Newcastle':'North East','Islington':'London','Kensington':'London','Leicester':'Midlands','Southampton':'South East','Hackney':'London',
'Portsmouth':'South East','Coventry':'Midlands','Hull':'Yorkshire','Sunderland':'North East','Norwich':'East Anglia',
'Stoke':'Midlands','Derby':'Midlands','Wolverhampton':'Midlands','Bradford':'Yorkshire','Plymouth':'South West','Reading':'South East','Brighton':'South East',
'Oxford':'South East','Cambridge':'East Anglia','Ipswich':'East Anglia','Preston':'North West','Blackburn':'North West','Bolton':'North West',
'Middlesbrough':'North East','York':'Yorkshire','Lambeth':'London','Greenwich':'London','Camden':'London','Croydon':'London','Swindon':'South West',
'Luton':'South East','Peterborough':'East Anglia','Lincoln':'Midlands','Huddersfield':'Yorkshire','Exeter':'South West','Carlisle':'North West','Doncaster':'Yorkshire'}
REALSUF={'Manchester':{'United','City'},'Liverpool':{'FC',''},'Birmingham':{'City'},'Sheffield':{'United','Wednesday','FC'},'Nottingham':{'Forest'},
'Bristol':{'City','Rovers'},'Leeds':{'United'},'Newcastle':{'United'},'Leicester':{'City'},'Southampton':{'FC',''},'Portsmouth':{'FC',''},'Coventry':{'City'},
'Hull':{'City'},'Sunderland':{'AFC',''},'Norwich':{'City'},'Stoke':{'City'},'Derby':{'County'},'Wolverhampton':{'Wanderers'},'Bradford':{'City'},
'Plymouth':{'Argyle'},'Reading':{'FC',''},'Brighton':{'Albion'},'Oxford':{'United','City'},'Cambridge':{'United','City'},'Ipswich':{'Town'},
'Preston':{'North End'},'Blackburn':{'Rovers'},'Bolton':{'Wanderers'},'Middlesbrough':{'FC',''},'York':{'City'},'Swindon':{'Town'},'Luton':{'Town'},
'Peterborough':{'United'},'Lincoln':{'City'},'Huddersfield':{'Town'},'Exeter':{'City'},'Carlisle':{'United'},'Doncaster':{'Rovers'},'Croydon':{'FC'}}
NOSYM={'Newcastle':{'magpie'},'Wolverhampton':{'wolf'},'Leicester':{'fox'},'Derby':{'ram'},'Brighton':{'gull'},'Bristol':{'robin'},'Swindon':{'robin'},
'Sheffield':{'owl'},'Ipswich':{'tractor'},'Plymouth':{'ship'},'Reading':{'crown'},'Liverpool':{'eagle'},'Hull':{'tiger'},'Lincoln':{'imp'}}
NOCOL={'Manchester':{'red','sky blue'},'Liverpool':{'red','royal blue'},'Newcastle':{'black'},'Leeds':{'white'},'Sheffield':{'red'},'Birmingham':{'royal blue','claret'},
'Leicester':{'royal blue'},'Southampton':{'red'},'Portsmouth':{'royal blue'},'Coventry':{'sky blue'},'Hull':{'amber'},'Sunderland':{'red'},'Norwich':{'yellow'},
'Stoke':{'red'},'Derby':{'white'},'Wolverhampton':{'amber','gold'},'Bradford':{'claret','amber'},'Plymouth':{'green'},'Reading':{'royal blue'},'Brighton':{'royal blue'},
'Oxford':{'yellow'},'Cambridge':{'amber'},'Ipswich':{'royal blue'},'Preston':{'white'},'Blackburn':{'royal blue'},'Bolton':{'white'},'Middlesbrough':{'red'},
'York':{'red'},'Swindon':{'red'},'Luton':{'tangerine','orange'},'Peterborough':{'royal blue'},'Lincoln':{'red'},'Huddersfield':{'royal blue'},'Exeter':{'red'},
'Carlisle':{'royal blue'},'Doncaster':{'red'},'Nottingham':{'red'},'Bristol':{'red'}}
BARE={'Islington','Kensington','Hackney'}
twinA={0:'Manchester',3:'Liverpool',6:'Birmingham',17:'Sheffield',28:'Nottingham',41:'Bristol'}
partner={a:b for a,b in pairs}
byrank={c['rank']:c for c in clubs}
order=['Leeds','Newcastle','Islington','Kensington','Leicester','Southampton','Hackney','Portsmouth','Coventry','Hull','Sunderland','Norwich',
'Stoke','Derby','Wolverhampton','Bradford','Plymouth','Reading','Brighton','Oxford','Cambridge','Ipswich','Preston','Blackburn','Bolton',
'Middlesbrough','York','Lambeth','Greenwich','Camden','Croydon','Swindon','Luton','Peterborough','Lincoln','Huddersfield','Exeter','Carlisle','Doncaster']
for r,city in twinA.items():
    for k in (r,partner[r]): byrank[k]['town']=city; byrank[k]['region']=CITYREG[city]; byrank[k]['real']=True
it=iter(order)
for r in range(48):
    c=byrank[r]
    if c.get('real'): continue
    city=next(it); c['town']=city; c['region']=CITYREG[city]; c['real']=True
names=set()
for c in clubs:
    if c.get('real') and c['town'] in BARE: c['name']=c['town']; names.add(c['name']); continue
    for _ in range(50):
        s = R.choice(SUF[c['stature']])
        if c.get('real') and s in REALSUF.get(c['town'],set()): continue
        n = f"{c['town']} {s}" if s!='& District' else f"{c['town']} & District"
        if n not in names: names.add(n); c['name']=n; break
# twin-city: make sure different suffix and classic City/United derby
for a,b in pairs:
    t=clubs[a]['town']; bad=REALSUF.get(t,set())
    opts=[x for x in ['City','United','Athletic','Rovers','Albion','Wanderers','County'] if x not in bad]
    clubs[a]['name']=f"{t} {opts[0]}"; clubs[b]['name']=f"{t} {opts[1]}"

# symbols: unique (symbol) within region-tier band, spread overall
symcount={}
for c in clubs:
    if c['stature']=='Village' and R.random()<0.55:
        opts=VILLAGE_SYM
    else:
        opts=sum((SYM[f] for f in FLAV[REG[c['region']][2]]),[])
    opts=[o for o in opts if o[0] not in NOSYM.get(c['town'],set())]
    opts=sorted(opts,key=lambda x:(symcount.get(x[0],0),R.random()))
    c['symbol'],c['nickname']=opts[0]; symcount[c['symbol']]=symcount.get(c['symbol'],0)+1


CITYSYM={'Manchester Athletic':('worker bee','The Bees'),'Manchester Rovers':('cotton bobbin','The Spinners'),
'Liverpool City':('anchor','The Anchors'),'Liverpool United':('dock crane','The Dockers'),
'Birmingham United':('anvil','The Smiths'),'Birmingham Athletic':('narrowboat','The Boatmen'),
'Sheffield City':('furnace','The Steelmen'),'Sheffield Athletic':('white rose','The Roses'),
'Nottingham City':('bicycle','The Cyclists'),'Nottingham United':('castle','The Castlemen'),
'Bristol United':('suspension bridge','The Bridgemen'),'Bristol Athletic':('ship','The Seafarers'),
'Leeds':('golden fleece','The Woolmen'),'Newcastle':('mining lamp','The Pitmen'),'Sunderland':('lighthouse','The Lights'),
'Middlesbrough':('iron girder','The Ironmen'),'Islington':('angel','The Angels'),'Kensington':('crown','The Royals'),
'Hackney':('heron','The Marshmen'),'Lambeth':('mitre','The Bishops'),'Greenwich':('clock','The Meridians'),
'Camden':('electric guitar','The Rockers'),'Croydon':('biplane','The Aviators'),'Leicester':('white boar','The Boars'),
'Southampton':('ship','The Mariners'),'Portsmouth':("ship's wheel",'The Sailors'),'Coventry':('phoenix','The Phoenix'),
'Hull':('whale','The Whalers'),'Norwich':('dragon','The Snapdragons'),'Stoke':('bottle kiln','The Kilnmen'),
'Derby':('propeller','The Engineers'),'Wolverhampton':('key','The Locksmiths'),'Bradford':('mill chimney','The Millhands'),
'Plymouth':('drum','The Drummers'),'Reading':('abbey','The Abbots'),'Brighton':('pier','The Piermen'),
'Oxford':('open book','The Scholars'),'Cambridge':('crossed oars','The Rowers'),'Ipswich':("cardinal's hat",'The Cardinals'),
'Preston':('weaving shuttle','The Weavers'),'Blackburn':('loom','The Loomers'),'Bolton':('cotton bale','The Cottoners'),
'York':('longship','The Vikings'),'Swindon':('locomotive','The Railwaymen'),'Luton':('piston','The Motormen'),
'Peterborough':('bricks','The Brickmen'),'Lincoln':('cathedral','The Steeplemen'),'Huddersfield':('shears','The Clothiers'),
'Exeter':('roman helmet','The Legion'),'Carlisle':('border tower','The Borderers'),'Doncaster':('racehorse','The Racers')}
for c in clubs:
    if c.get('real'):
        k=c['name'] if c['name'] in CITYSYM else c['town']
        c['symbol'],c['nickname']=CITYSYM[k]
pairsCol=set()
def ok(a,b):
    if a==b or {a,b}=={'black','navy'}: return False
    return (a in LIGHT)!=(b in LIGHT)
for c in clubs:
    for _ in range(500):
        a,b=R.sample(COL,2)
        if R.random()<0.3: b='white' if a not in LIGHT else 'black'
        if a in NOCOL.get(c['town'],set()): continue
        if ok(a,b) and ((a,b) not in pairsCol or _>300): break
    pairsCol.add((a,b)); c['primary'],c['secondary']=a,b

for c in clubs:
    c['shape']=R.choice(SHAPE[c['stature']])
    lo,hi={'Elite':(1867,1892),'Big':(1870,1899),'Classic':(1875,1912),'Town':(1883,1950),'Village':(1890,2008)}[c['stature']]
    c['founded']=R.randint(lo,hi)
    c['stadium']=R.choice(STAD[c['stature']]).format(t=c['town'],a=R.choice(STW))

# rivals: same town first, then same region, closest tier
for c in clubs: c['rivals']=[]
for a,b in pairs: clubs[a]['rivals'].append(clubs[b]['name']); clubs[b]['rivals'].append(clubs[a]['name'])
for c in clubs:
    while len(c['rivals'])<2:
        cand=[d for d in clubs if d is not c and d['region']==c['region'] and d['name'] not in c['rivals'] and len(d['rivals'])<2]
        if not cand: break
        d=min(cand,key=lambda d:(abs(d['tier']-c['tier']),R.random()))
        if abs(d['tier']-c['tier'])>4 and c['rivals']: break
        c['rivals'].append(d['name']); d['rivals'].append(c['name'])

clubs.sort(key=lambda c:(c['tier'],c['rank']))
cols=['tier','name','town','region','stature','primary','secondary','nickname','symbol','shape','founded','stadium','rivals']
with open('/home/claude/lm/register/clubs.csv','w',newline='') as f:
    wr=csv.writer(f); wr.writerow(cols)
    for c in clubs: wr.writerow([c[k] if k!='rivals' else ' / '.join(c['rivals']) for k in cols])
json.dump(clubs,open('/home/claude/lm/register/clubs.json','w'),indent=0)
from collections import Counter
print(Counter(c['region'] for c in clubs)); print(Counter((c['tier'],c['stature']) for c in clubs if c['tier']<=5))
print(Counter(c['symbol'] for c in clubs).most_common(6)); print(sum(len(c['rivals'])==0 for c in clubs),'no rivals')
