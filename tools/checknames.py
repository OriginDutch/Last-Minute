import re,sys
import os;D=sys.argv[1] if len(sys.argv)>1 else '.';g=open(os.path.join(D,'game.js')).read();u=open(os.path.join(D,'ui.js')).read()
def names(s):
    n=set(re.findall(r'^\s*function\s+([A-Za-z_$][\w$]*)',s,re.M))
    for m in re.finditer(r'^(?:const|let|var)\s+([^;\n]*)',s,re.M):
        for part in re.findall(r'(?:^|,)\s*([A-Za-z_$][\w$]*)\s*=',m.group(1)):n.add(part)
    return n
d=sorted(names(g)&names(u))
if d: print('NAME CLASH between game.js and ui.js:',d);sys.exit(1)
