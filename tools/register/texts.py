import csv,random
R=random.Random(1617)
r=list(csv.DictReader(open('clubs.csv')))
MOT=["PER ARDUA SURGIMUS","SEMPER ANTE","FERRO ET FIDE","VIRTUTE CRESCIMUS","UNITATE VINCIMUS","NUMQUAM CEDERE","LABORE ET HONORE",
"PRO URBE ET PILA","CORDE ET PEDE","OMNES SIMUL","FORTITER ET RECTE","ALTIUS SEMPER","EX FUMO GLORIA","SURGIT ET VINCIT","NON SINE LABORE",
"FIDES ET CONCORDIA","VIGILATE","PRIMI INTER PARES","STAT URBS","FLUMINE FORTES","MARE ET MONTES","PER MARE PER TERRAS","IN UNO FORTIOR",
"SUB SIGNO NOSTRO","DUM SPIRO SPERO","CRESCIT EUNDO","FIRMITER","PATIENTIA VINCIT","AD SUMMUM","NEC TEMERE NEC TIMIDE",
"BY TOIL AND STEEL","STAND AS ONE","NEVER BEATEN","TRUE TO THE TOWN","WE RISE AGAIN","HEART OF THE TOWN","ONE TOWN ONE TEAM",
"STEADY AND STRONG","HOLD FAST","FROM THE PIT TO THE PITCH","OUR TOWN OUR CLUB","FORWARD TOGETHER","WORK AND WIN","FEAR NOTHING"]
R.shuffle(MOT); mi=iter(MOT)
MIX={'Elite':{'none':6,'name':6,'initials':2,'motto':1,'nameyear':1},
'Big':{'name':5,'nameyear':4,'none':2,'motto':2,'namemotto':2,'initials':1},
'Classic':{'namemotto':5,'motto':4,'nameyear':3,'name':2,'none':1,'chant':1},
'Town':{'nameyear':5,'name':5,'chant':2,'motto':1,'none':2,'initials':1},
'Village':{'chant':4,'initials':3,'name':3,'nameyear':3,'none':2,'motto':1}}
def ini(n):
    w=[x for x in n.replace('&',' ').split() if x]
    s=''.join(x[0] for x in w).upper()
    return s if s.endswith('FC') or n.endswith('FC') else s+'FC'
def chant(x):
    nk=x['nickname'].replace('The ','').upper()
    return R.choice([f"UP THE {nk}",f"COME ON YOU {nk}",f"{nk} TILL I DIE",f"WE ARE {x['town'].upper()}"])
for x in r:
    if x['symbol']=='hammers' and x['primary'] in ('claret','maroon','white') and x['secondary'] in ('claret','maroon','white','sky blue'):
        x['symbol'],x['nickname']='winding wheel','The Colliers'
sheets={}
for x in r: sheets.setdefault(x['sheet'],[]).append(x)
for sh,cl in sheets.items():
    st=sh.split()[0]; kinds=sum(([k]*v for k,v in MIX[st].items()),[]); R.shuffle(kinds)
    for x,k in zip(cl,kinds):
        n=x['name'].upper(); y=x['founded']
        if k=='none': t=''
        elif k=='name': t=n
        elif k=='nameyear': t=f"{n} | EST. {y}"
        elif k=='initials': t=ini(x['name'])
        elif k=='motto': t=next(mi)
        elif k=='namemotto': t=f"{n} | {next(mi)}"
        else: t=chant(x)
        x['textkind']=k; x['text']=t
cols=list(r[0].keys())
w=csv.DictWriter(open('clubs.csv','w',newline=''),fieldnames=cols);w.writeheader();w.writerows(r)
from collections import Counter
print(Counter(x['textkind'] for x in r)); print([ (x['name'],x['text']) for x in r if x['sheet'] in('Elite 1',)][:16])
print([(i+2,x['name'],x['symbol']) for i,x in enumerate(r) if x['symbol']=='winding wheel'])
