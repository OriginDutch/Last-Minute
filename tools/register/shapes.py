import csv,random
R=random.Random(1216)
SH={
'Elite':['roundel with inner ring','double-ring roundel','frameless emblem (no container)','emblem breaking out of a roundel','minimal heater shield','flat-top shield with sharp point','rounded-bottom shield','notched-top shield','pentagon badge','hexagon','shield with cut-off top corners','diamond','roundel crossed by a flat horizontal band','upright oval','tall narrow shield','circle set inside a shield'],
'Big':['classic heater shield','shield with crown on top','flat-top shield with point','rounded-bottom shield','notched-top shield','pentagon badge','roundel with inner ring','double-ring roundel','upright oval','hexagon','shield with angled shoulders','diamond','shield with stars above','shield on a roundel','tall pointed badge (pointed top and bottom)','shield with ribbon below'],
'Classic':['ornate heater shield','quartered heater shield','shield under a mural crown','shield with motto scroll below','shield in a laurel wreath','oval cartouche','shield held by two small supporter animals','roundel with ornate border','notched jousting shield','French shield (flat bottom, small point)','rounded Spanish shield','shield on crossed flags','lozenge (diamond) shield','shield with knight helmet on top','double-ring roundel with shield inside','ornate octagon frame'],
'Town':['plain heater shield','roundel with top banner','shield with football at the base','flat-top shield','rounded-bottom shield','pentagon badge','upright oval','octagon','diamond','double-ring roundel','rounded square','hexagon','shield with stars above','shield with football on top','circle on a shield','pennant shape'],
'Village':['wonky hand-drawn shield','circle with clip-art football','rectangle badge','triangle pennant','star-shaped badge','octagon','upright oval','oddly tall shield','shield with clip-art laurels','double circle','rounded square','football-shaped badge','hexagon','heart-shaped shield','pentagon','scalloped circle'],
}
FL={
'Elite':['solid field','split vertically in two colours','split diagonally','thick contrasting border','symbol breaks out of the frame','thin inner outline','symbol cut out in negative space','solid field'],
'Big':['solid field','vertical stripes','split vertically','contrasting border','chevron','horizontal band across the middle','quartered','solid field'],
'Classic':['quartered','split diagonally','chevron','chequered','contrasting border','horizontal bands','split vertically','solid field with small ornaments'],
'Town':['solid field','vertical stripes','horizontal hoops','split vertically','contrasting border','chevron','diagonal sash','quartered'],
'Village':['solid field','cheap gradient','vertical stripes','chequerboard','diagonal sash','halved','wobbly stripes','starburst'],
}
r=list(csv.DictReader(open('clubs_pre_shapefix.csv')))
cnt={}
for st in SH:
    grp=[x for x in r if x['stature']==st]
    for k in range(0,len(grp),16):
        chunk=grp[k:k+16]; sh=SH[st][:]; R.shuffle(sh)
        fl=(FL[st]*3)[:16]; R.shuffle(fl)
        n=k//16+1
        for i,x in enumerate(chunk):
            x['shape']=sh[i]; x['field']=fl[i]; x['sheet']=f"{st} {n}"
cols=list(r[0].keys())
w=csv.DictWriter(open('clubs.csv','w',newline=''),fieldnames=cols);w.writeheader();w.writerows(r)
import json
print(json.dumps([[x['shape'],x['field'],x['sheet']] for x in r][:3]))
