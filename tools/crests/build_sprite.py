import sys,csv,json,os;sys.path.insert(0,'.')
from slice import slice_sheet
from PIL import Image
import numpy as np
r=list(csv.DictReader(open('../register/clubs.csv')))
files={'Big 1':'big1_keep.png','Big 2':'big2_keep.png','Classic 1':'classic1_keep.png','Classic 2':'classic2_keep.png','Classic 3':'classic3_keep.png',
'Town 1':'town1_keep.png','Town 2':'town2_keep.png','Town 3':'town3_keep.png','Town 4':'town4_keep.png','Village 1':'village1_keep.png','Village 2':'village2_keep.png','Village 3':'village3_keep.png','Village 4':'village4_keep.png'}
cells={s:slice_sheet(f) for s,f in files.items()}
new=slice_sheet('elite1_edit2.png'); old=slice_sheet('elite1_keep.png')
cells['Elite 1']=[old[i] if i==2 else new[i] for i in range(16)]
per={}
for x in r: per.setdefault(x['sheet'],[]).append(x)
sp=Image.new('RGBA',(8*304,28*304)); mapping={}
for idx,x in enumerate(r):
    c=cells[x['sheet']][per[x['sheet']].index(x)]
    sp.paste(c,(idx%8*304,idx//8*304)); mapping[x['name']]=idx
sp.save('crests_all.png'); sp.save('crests.webp',quality=92,method=6); sp.save('crests_lossless.webp',lossless=True,method=6)
json.dump(mapping,open('crest_index.json','w'))
prev=sp.resize((8*64,28*64),Image.LANCZOS); bg=Image.new('RGB',prev.size,'#f4f1ea'); bg.paste(prev,(0,0),prev); bg.save('/home/claude/shots/all_crests.png')
small=[(x['name']) for idx,x in enumerate(r) if (np.asarray(sp.crop((idx%8*304,idx//8*304,idx%8*304+304,idx//8*304+304)))[...,3]>128).mean()<0.15]
print(len(mapping), os.path.getsize('crests.webp')//1024,'KB', 'small:',small)
