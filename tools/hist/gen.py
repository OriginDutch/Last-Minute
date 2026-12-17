import json,re,csv,random,math
reg=json.loads(re.search(r'=(\[.*\]);?',open('/home/claude/lm/clubreg.js').read(),re.S).group(1))
rows=list(csv.DictReader(open('/home/claude/lm/register/clubs.csv')))
brit=json.load(open('/home/claude/lm/hist/brit.json'))
R=random.Random(1888)
N=len(reg)
DIV=['Premier Division','First Division','Second Division','Third Division','National Conference','Regional League']
START=[1889,1893,1921,1959,1980,1990]
WAR=set(range(1916,1920))|set(range(1940,1947))
YEARS=[[y for y in range(START[d],2026) if y not in WAR] for d in range(6)]
home={'E':0.0,'B':0.9,'C':1.8,'T':3.2,'V':4.5}
H=[home[r[9]]+R.uniform(-.6,.6) for r in reg]
est=[r[6] for r in reg]
peak=[R.uniform(1900,2015) for r in reg]
# --- the giants: fixed top-flight counts, each with a golden era
GIANT={'Manchester Athletic':(20,1985),'Liverpool City':(19,1978),'Islington':(13,1950),'Kensington':(9,2008),'Manchester Rovers':(8,2018)}
idx={r[0]:i for i,r in enumerate(reg)}
quota={}
for n,(q,pk) in GIANT.items():quota[idx[n]]=q;peak[idx[n]]=pk
# other top-flight titles: spread over the rest of the Elite and some Big clubs
rest=len(YEARS[0])-sum(quota.values())
cand=[i for i,r in enumerate(reg) if r[9] in 'EB' and i not in quota]
w=[(3.0 if reg[i][9]=='E' else 1.0)*R.uniform(.3,1.5) for i in cand]
for _ in range(rest):
    i=R.choices(cand,w)[0];quota[i]=quota.get(i,0)+1
champ={}  # (div,year)->club
won_year={}
def era(i,y,width):return math.exp(-((y-peak[i])/width)**2)
# top flight: place each club's quota in years, weighted to its era
left=dict(quota)
for y in YEARS[0]:
    c=[i for i in left if left[i]>0 and est[i]+8<=y]
    if not c:c=[i for i in left if left[i]>0]
    ww=[left[i]*(era(i,y,22 if reg[i][0] in GIANT else 35)+.03) for i in c]
    i=R.choices(c,ww)[0];left[i]-=1;champ[(0,y)]=i;won_year.setdefault(i,set()).add(y)
# lower divisions: weighted by how well the division fits the club, its era and age
for d in range(1,6):
    for y in YEARS[d]:
        c=[];ww=[]
        for i in range(N):
            if est[i]+5>y or y in won_year.get(i,()):continue
            if any(champ.get((dd,yy))==i for dd in range(d) for yy in range(y-5,y+6)):continue
            fit=abs(d-H[i]);f=1.0 if fit<.6 else .35 if fit<1.3 else .06 if fit<2.1 else 0
            if not f:continue
            c.append(i);ww.append(f*(era(i,y,40)+.15))
        i=R.choices(c,ww)[0];champ[(d,y)]=i;won_year.setdefault(i,set()).add(y)
hon=[{} for _ in range(N)]
for (d,y),i in champ.items():hon[i].setdefault(d,[]).append(y)
# --- origin sentence from the crest story theme
TH=[('Old port',"Founded in {e} by dockworkers. The harbour has been on the badge ever since."),
 ('Iron and steel',"Steelworkers formed the club in {e}, and the badge still shows where they came from."),
 ('Engineering',"Started in {e} as the works team of a local engineering firm."),
 ('Mining',"Formed by miners in {e}. The pit closed long ago, but the badge remembers."),
 ('Mill',"Mill workers founded the club in {e}, and the mill never left the badge."),
 ('Brewing',"Started in {e} as the brewery's team. The first stand was paid for with beer money."),
 ('Cathedral',"Founded in {e} by the cathedral choir. The church is still on the badge."),
 ('Castle',"The club has played in the shadow of the castle since {e}."),
 ('Market',"Formed in {e} by market traders, who played in the square after the stalls closed."),
 ('River',"Founded in {e} on the riverbank. The first pitch flooded every winter."),
 ('Forest',"Woodcutters and foresters formed the club in {e}, and the forest is still on the badge."),
 ('Old',"The badge borrows the old coat of arms of {t}, where the club was founded in {e}.")]
def story(i):
    s=rows[i]['story'] or ''
    for k,txt in TH:
        if s.startswith(k):return txt.format(e=est[i],t=reg[i][1])
    return "Founded in {e}, the club has been the heart of {t} ever since.".format(e=est[i],t=reg[i][1])
# --- one club legend each
used=set()
def legend(i):
    while True:
        n=R.choice(brit['f'])+' '+R.choice(brit['l'])
        if n not in used:used.add(n);break
    lo=max(est[i]+6,1900);hi=2008
    y0=R.randint(lo,max(lo,hi));span=R.randint(8,16)
    if R.random()<.5:stat=f"{R.randint(380,720)} games"
    else:stat=f"{R.randint(110,320)} goals"
    return [n,f"{y0}-{str(y0+span)[2:] if (y0+span)//100==y0//100 else y0+span}",stat]
OUT=[]
for i in range(N):
    h='|'.join(f"{d}:"+','.join(str(y) for y in sorted(v)) for d,v in sorted(hon[i].items()))
    OUT.append([story(i),h]+legend(i))
open('/home/claude/lm/hist/hist.js','w').write('const HIST='+json.dumps(OUT,separators=(',',':'))+';\nconst HDIV='+json.dumps(DIV)+';')
# report
top=sorted(((len(hon[i].get(0,[])),reg[i][0]) for i in range(N)),reverse=True)[:14]
print('top flight:',top)
print('clubs with no honour at all:',sum(1 for x in hon if not x),'of',N)
for n in ['Manchester Athletic','Liverpool City','Sheffield City','Clayley Athletic','Norwick Town','Uxdale Villa']:
    i=idx.get(n)
    if i is None:continue
    print(n,reg[i][9],{DIV[d]:len(v) for d,v in hon[i].items()},'|',OUT[i][0],'|',OUT[i][2:])
import os;print('size',os.path.getsize('/home/claude/lm/hist/hist.js'))
