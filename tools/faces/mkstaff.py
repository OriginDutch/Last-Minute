import random
random.seed(5151)
HEAD='''Create ONE square image with exactly ONE grid of 16 portraits: 4 columns × 4 rows of equal square cells, no gaps, no borders, no text, no numbers.

These are official club headshots of {who}, like the staff photos on a football club website. Real, ordinary-looking people photographed for the club, not models and not caricatures: natural skin, real proportions, looking at the camera with a calm face or a small closed-mouth smile. Head and shoulders, slightly turned (about 10 degrees), professional photo lighting with a soft key light and a gentle rim light, plain flat background {bg} in every cell (the same colour in all 16 cells). {clothes} No logos, no club badges, no text on clothing, no hats.

Make these 16 different fictional people, left to right, top to bottom. Each must look exactly their age and clearly different from the others, and none should resemble a real person:
'''
ethM=[('white British',12),('white Northern European',8),('white Southern European (Mediterranean)',6),('white Eastern European',4),('Black British',4),('Black West African',3),('North African / Arab',3),('South Asian',3),('East Asian',2),('Turkish',2),('Latin American',2)]
ethTop=ethM+[('Gulf Arab',3),('white American',3)]
def eth(pool): return random.choice([e for e,w in pool for _ in range(w)])
hairM=['bald','shaved head','receding, cropped short','grey swept-back hair','thinning on top','short neat side parting','grey crew cut','salt-and-pepper short hair','dark hair with grey temples','silver hair combed back','close-cropped grey afro','wavy grey hair','buzz cut','neat short hair','slicked back dark hair','curly greying hair']
hairF=['grey bob','shoulder-length dark hair','short pixie cut','straight blonde hair tied back','auburn hair in a low bun','long dark hair, side parting','silver short hair','wavy brown shoulder-length hair']
faceM=['clean-shaven','grey stubble','neat grey beard','moustache','short boxed beard','clean-shaven','goatee','salt-and-pepper beard']
extra=['reading glasses','rectangular glasses','deep laugh lines','heavy jowls','ruddy cheeks','tanned skin','weathered face','double chin','sharp jawline','tired eyes','big ears','broken nose']
def person(a0,a1,pool,fem,used):
    for _ in range(500):
        a=random.randint(a0,a1);e=eth(pool)
        if fem: h=random.choice(hairF);f=None;g='woman'
        else: h=random.choice(hairM);f=random.choice(faceM);g='man'
        if 'afro' in h and 'Black' not in e: continue
        if a<45 and any(w in h+(f or '') for w in ('grey','silver','salt')): continue
        if h in used: continue
        used.add(h);break
    ex=['reading glasses','rectangular glasses','laugh lines','tanned skin','sharp jawline','freckles'] if fem else extra
    x=(', '+random.choice(ex)) if random.random()<.4 else ''
    return f"{a} years old, {e} {g}, {h}"+(f", {f}" if f else '')+x
def sheet(n,a,b,pool,nfem):
    used=set();fem=set(random.sample(range(16),nfem))
    return [f"{i+1}. "+person(a,b,pool,i in fem,used)+"." for i in range(16)]
specs=[
 ('chairman','Chairmen of small lower-league clubs','club chairmen of small non-league and lower-league clubs: local business owners, builders, car dealers, publicans who bought their hometown club','#CBD2DA','Clothing varies per person: open-collar shirt under a navy quilted gilet, a casual blazer over a polo, a plain wool jumper over a shirt, a fleece.',(45,74),ethM,2),
 ('chairman','Chairmen of big top-flight clubs','club chairmen and owners of big professional clubs: wealthy businessmen and investors','#CBD2DA','Clothing: dark tailored suits with white or light blue shirts, some with a plain tie, some open collar.',(42,76),ethTop,3),
 ('gaffer','Managers of small lower-league clubs','football managers of small non-league and lower-league clubs: hard-working, weathered, been in the game a long time','#CCD6C8','Clothing: plain navy or black training tracksuit jacket zipped up, or a plain padded touchline jacket.',(36,66),ethM,0),
 ('gaffer','Managers of big top-flight clubs','head coaches of big professional football clubs: sharp, focused, well-groomed','#CCD6C8','Clothing: plain dark quarter-zip training top or a smart dark padded coat over a shirt.',(38,64),ethM,0),
]
for k in range(4):
    specs.append(('agent',f'Football agents {k+1} of 4','football agents: some slick super-agents, some small-time hustlers, some ex-players','#DCCEC4','Clothing varies per person: suit without tie, expensive knitwear, open-neck shirt, smart jacket over a T-shirt. A watch or a thin chain is allowed.',(28,66),ethTop,random.choice([2,2,3])))
out=["# Staff face prompts — 8 prompts (32 chairmen, 32 gaffers, 64 agents)\n\n**Each prompt in its own NEW ChatGPT chat.** One code block, one image. Different background colour per role: chairmen blue-grey, gaffers sage, agents warm sand.\n"]
for n,(role,title,who,bg,cl,(a,b),pool,nf) in enumerate(specs,1):
    lines=sheet(n,a,b,pool,nf)
    out.append(f"## Prompt {n}: {title}\n\n```\n"+HEAD.format(who=who,bg=bg,clothes=cl)+"\n".join(lines)+"\n```\n")
open('Face prompts staff.md','w').write("\n".join(out))
print(out[5][-600:])
