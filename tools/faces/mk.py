import random
random.seed(42)
eth=[('white Northern European',14),('white Southern European (Mediterranean)',10),('white Eastern European',7),('Black West African',8),('Black Caribbean',5),('North African / Arab',6),('mixed Black and white',6),('South Asian',3),('East Asian',2),('Turkish',4),('Latin American',3)]
def pick_eth():
    pool=[e for e,w in eth for _ in range(w)];return random.choice(pool)
hair={
 'young':['messy curly mop','skin fade with textured top','buzz cut','long hair tied in a small bun','curtain fringe','short afro','box braids','bleached blond crop','side parting, neat','spiky gelled hair','mullet','ginger wavy hair','short twists','mohawk fade','shaggy surfer hair','crew cut','tight curls with high top','French crop with fringe','shoulder-length straight hair','frosted tips'],
 'prime':['shaved head','skin fade with beard line','slicked back undercut','man bun','short back and sides','cornrows','curly top fade','crew cut','textured quiff','neat side parting','short dreadlocks','buzz cut','wavy shoulder-length hair','receding, cropped short','high top fade','messy medium hair','bleached buzz cut','pompadour','tight curly short hair','long hair with headband'],
 'vet':['completely bald','receding hairline, cropped','grey at the temples, short','thinning on top, combed over','shaved head with grey stubble','salt-and-pepper crew cut','grey curly hair','balding with short sides','long grey-streaked hair tied back','short grey afro','dyed-looking jet black hair','widow\'s peak, slicked back'],
 'am':['slightly overgrown hair','receding hairline','short and practical','shaved head','plain fringe','short back and sides','curly and a bit long','mullet','buzz cut','ginger short hair','thinning on top','messy side parting']}
facial={'young':['clean-shaven','faint wispy moustache','patchy stubble','clean-shaven','thin chin-strap beard','light stubble','clean-shaven','small goatee'],
 'prime':['full thick beard','short boxed beard','heavy stubble','clean-shaven','moustache','goatee','clean-shaven','designer stubble','long beard'],
 'vet':['grey stubble','full grey beard','clean-shaven','salt-and-pepper beard','moustache','goatee going grey','clean-shaven','heavy stubble'],
 'am':['full beard','three-day stubble','clean-shaven','moustache','patchy beard','stubble','clean-shaven','sideburns']}
feat=['big ears','crooked broken nose','freckles','acne marks','mole on cheek','thick unibrow','heavy eyelids','small scar on eyebrow','wide flat nose','thin hooked nose','prominent jaw','weak chin','deep-set eyes','sunburnt cheeks','dimples','tired bags under eyes','cauliflower ear','very thin face','round chubby face','high cheekbones','wide-set eyes','rosy cheeks']
build={'young':['skinny','lean','athletic','slightly chubby','lanky','stocky'],'prime':['athletic','muscular, thick neck','lean','stocky','slightly heavy','wiry'],'vet':['solid','slightly heavy','lean and weathered','stocky','pot-bellied hint in the face','wiry'],'am':['slightly overweight','stocky','average','skinny','lean','wiry']}
expr=['neutral','slight smile','serious','neutral','smirk','slight smile','calm','confident','shy half-smile','neutral']
groups=[('am','lower-league part-time footballers',3,(20,34)),('young','young footballers',5,(17,22)),('prime','footballers in their prime',5,(23,29)),('vet','veteran footballers',3,(30,36))]
used=set();out=[]
HEAD='''Create ONE square image with exactly ONE grid of 16 portraits: 4 columns × 4 rows of equal square cells, no gaps, no borders, no text, no numbers.

These are official headshots of football (soccer) players, like the squad photos on a club website or a sticker album. Every man is a footballer: healthy, fit, athletic, well-groomed for photo day, looking confidently at the camera with a calm face or a small closed-mouth smile. Head and shoulders, slightly turned (about 10 degrees), professional photo lighting with a soft key light and a gentle rim light, plain flat background #D9D3C7 in every cell. Same plain dark charcoal crew-neck training top for everyone. No logos, no jewellery, no hats, no glasses, no tattoos on the face.

Make these 16 different fictional men, left to right, top to bottom. Each must look exactly his age and clearly different from the others, and none should resemble a real footballer:
'''
n=0
for g,desc,ngrid,(a0,a1) in groups:
    for k in range(ngrid):
        n+=1;lines=[]
        for i in range(16):
            for _ in range(200):
                e=pick_eth();h=random.choice(hair[g]);f=random.choice(facial[g]);ft=random.sample(feat,2 if random.random()<.5 else 1);b=random.choice(build[g]);x=random.choice(expr);a=random.randint(a0,a1)
                if ('ginger' in h or 'blond' in h or 'frosted' in h) and not e.startswith('white'): continue
                if ('afro' in h or 'braids' in h or 'cornrows' in h or 'twists' in h or 'dreadlocks' in h or 'high top' in h) and not ('Black' in e): continue
                key=(e,h,f)
                if key not in used:
                    used.add(key);break
            if g in('vet','am') and a>=30 and 'grey' not in h and random.random()<.3: h+=', some grey'
            jb=random.choice(['butcher','fisherman','plumber','PE teacher','postman','lawyer','builder','taxi driver','electrician','barber','farmer','bus driver','accountant','chef','roofer']);job=(f", works as {'an' if jb[0] in 'aeiou' else 'a'} {jb}" if g=='am' else '')
            extra=(', '+ft[0]) if random.random()<.3 else ''
            lines.append(f"{i+1}. {a} years old, {e}, {h}, {f}{extra}.")
        out.append(f"## Prompt {n}: {desc}, grid {k+1} of {ngrid}\n\n```\n"+HEAD+"\n".join(lines)+"\n```\n")
open('Face prompts.md','w').write("# Face prompts for Last Minute\n\nSixteen prompts, one 4×4 grid of 16 faces each (256 faces). Run each prompt once. If a result has two grids, text, or a different background, regenerate that one.\n\n"+"\n".join(out))
print(n,'prompts',len(used))
