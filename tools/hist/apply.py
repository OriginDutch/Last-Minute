import json,re,csv,collections
G={int(k):v for k,v in json.load(open('hist/grounds.json')).items()};G[162]='Market Street'
reg=json.loads(re.search(r'=(\[.*\]);?',open('clubreg.js').read(),re.S).group(1))
g=open('game.js').read().split('\n')
hk=next(i for i,l in enumerate(g) if l.startswith('const HIST='));H=json.loads(g[hk][len('const HIST='):-1])
ck=next(i for i,l in enumerate(g) if l.startswith('const CLUBREG='))
for i,new in G.items():
    old=reg[i][5];t=H[i][0]
    if old in t:
        if old=='The Playing Fields':
            t=t.replace('The Playing Fields are',new+' is').replace('The Playing Fields have',new+' has').replace('The Playing Fields',new)
        else:t=t.replace(old,new)
    H[i][0]=t;reg[i][5]=new
def rep(i,a,b):
    assert a in H[i][0],(i,a);H[i][0]=H[i][0].replace(a,b)
rep(0,"They still share Manchester Stadium with Rovers, which nobody on either side has ever enjoyed.","Rovers moved out of the shared Manchester Stadium in 1976, and both clubs still argue about who asked whom to leave.")
rep(9,"They share Cottonfield Road with Athletic, and both clubs spend a lot of money pretending the other one isn't there.","They left the shared Manchester Stadium for Cottonfield Road in 1976, the year the titles started, and nobody in blue thinks that is a coincidence.")
rep(130,"They share the Market Ground with Walford FC, which makes the derby very awkward.","Quay Meadow sits across the water from Walford's ground, close enough to hear the other crowd.")
for i,nk,a,b in [(104,'The Saxons',"they are simply known as The Castle","they have always been known as The Saxons"),(122,'The Ramparts',"The Castle were founded in 1916","The Ramparts were founded in 1916"),(216,'The Garrison',"The Castle were founded in 1935","The Garrison were founded in 1935")]:
    rep(i,a,b);reg[i][2]=nk
for i,new in [(9,'Stevie Brooks'),(39,'Bruce Fletcher'),(45,'Steve Barlow'),(150,'Gareth Pugh'),(83,'Dan Fairclough'),(28,'Pete Sandhu'),(79,'Robbie Singh')]:
    old=H[i][2];assert old in H[i][0],(i,old);H[i][0]=H[i][0].replace(old,new);H[i][2]=new
g[hk]='const HIST='+json.dumps(H,separators=(',',':'),ensure_ascii=False)+';'
creg=json.dumps(reg,separators=(',',':'),ensure_ascii=False)
g[ck]='const CLUBREG='+creg+';'
s='\n'.join(g)
m=re.search(r'^const NAMEREG=.*$',s,re.M);line=m.group(0)
ent0=re.search(r'\[\d+,\s*"[^"]*",\s*"([^"]*)"',line)
L=ent0.group(1).split('|');n0=len(L)
L=[x for x in L if x not in('Louise','Jane','Elizabeth','New')];L=['Singh' if x=='Kaur' else x for x in L];L=list(dict.fromkeys(L))
s=s.replace(line,line.replace(ent0.group(1),'|'.join(L),1))
print('surnames',n0,'->',len(L))
open('game.js','w').write(s)
src=open('clubreg.js').read();open('clubreg.js','w').write(re.sub(r'=(\[.*\]);?',lambda m:'='+creg+';',src,count=1,flags=re.S))
rows=list(csv.DictReader(open('register/clubs.csv')))
for i,r in enumerate(rows):r['stadium']=reg[i][5];r['nickname']=reg[i][2]
w=csv.DictWriter(open('register/clubs.csv','w',newline=''),fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
own={r[5]:i for i,r in enumerate(reg)}
print('dup grounds',[k for k,v in collections.Counter(r[5] for r in reg).items() if v>1])
print('foreign ground mentions',[(i,nm) for i in range(224) for nm,j in own.items() if j!=i and len(nm)>8 and nm in H[i][0]])
print('Castle nick left',[i for i in range(224) if reg[i][2]=='The Castle'])
