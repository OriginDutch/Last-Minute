import csv,subprocess
from collections import Counter
subprocess.run(['python3','story.py','/tmp/story_rb.csv'],capture_output=True)
DONE={'Elite 1','Village 1'}
cur={x['name']:x for x in csv.DictReader(open('clubs_pre_lessons2.csv'))}
keep={x['name']:x for x in csv.DictReader(open('clubs.csv'))}
new=list(csv.DictReader(open('/tmp/story_rb.csv')))
for x in new:
    if x['sheet'] in DONE:
        for k,v in keep[x['name']].items(): x[k]=v
        continue
    k=keep[x['name']]; x['symcol']=k['symcol']; x['text']=k['text']; x['textkind']=k['textkind']
    if x['stature']=='Big': x['composition']=k['composition']; x['story']=k['story']
w=csv.DictWriter(open('clubs.csv','w',newline=''),fieldnames=list(new[0].keys()));w.writeheader();w.writerows(new)
