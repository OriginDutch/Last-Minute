import csv,sys
r=list(csv.DictReader(open('clubs.csv')))
STYLE={
'Elite':"ELITE club crests: modern, minimal, premium sports-brand logos. Same flat detail level on every crest: solid flat shapes, no fine line hatching, no shading. Flat vector, max 2 colours plus white, bold simple silhouette of the symbol, clean geometric outer shape, no scrolls, no mottos, no gradients, no 3D, no outlines thicker than needed. Think of how the biggest clubs redesigned their badges after 2016.",
'Big':"BIG club crests: polished, professional shield badges. Clean vector with crisp detail, 2-3 colours, a thin gold or silver trim line, one main emblem plus at most 1-2 small details (stars, stripes). Confident, established, slightly traditional.",
'Classic':"CLASSIC club crests: traditional English civic coat of arms style. Detailed heraldic drawing, 3-5 colours, quartered or ornate shields, laurels, mural crown or scroll where listed, fine lines. Old, proud, busy but still readable.",
'Town':"TOWN club crests: real English non-league football crests as seen on club shirts and websites. Clean professional vector badge, traditional shapes, simplified town arms, 2-3 flat colours with a dark outline. Solid and credible, just less polished and less detailed than league clubs.",
'Village':"VILLAGE club crests: real English grassroots/step-6 football crests as seen on club shirts and websites. Proper vector badges with a slightly old-fashioned look: traditional shapes, simple heraldic symbols, plain lettering, 2-3 flat colours. Simpler and more dated than town clubs, but always a credible real football crest.",
}
HINT={'golden fleece':'a whole ram fleece hanging from a ribbon (the heraldic golden fleece)','white rose':'a Yorkshire-style white rose','worker bee':'a bee seen from above'}
def ttext(c):
    tx=c.get('text','')
    if not tx: return " No text."
    ring=('ring' in c['shape'] or 'roundel' in c['shape'] or 'circle' in c['shape'])
    parts=[p.strip() for p in tx.split('|')]
    k=c.get('textkind')
    if k=='initials': return f' Text: monogram "{parts[0]}" small in the field above the symbol.'
    if k in('motto','chant'): return f' Text: "{parts[0]}" on a small bottom scroll.'
    out=f' Text: "{parts[0]}" '+('around the ring.' if ring else 'on a small top banner.')
    if len(parts)>1:
        out+=f' Plus "{parts[1]}" '+('small at the base.' if parts[1].startswith('EST') else 'on a small bottom scroll.')
    return out
def prompt(stat,clubs,text):
    L=[f"Create ONE square image: a 4x4 grid of 16 football club crests, each crest centred in its own equal square cell.",
       "",
       "BACKGROUND: every cell is solid flat pure magenta (#FF00FF), edge to edge, no gradient, no texture, no shadow, no grid lines, no gaps. No crest uses magenta or pink anywhere.",
       "",
       "STYLE: "+STYLE[stat],
       "",
       "RULES:",
       "- Every crest fills about 80% of its cell, same scale, front-on, perfectly centred.",
       "- Fictional clubs only. Do not copy or resemble any real football club crest.",
       "- Use exactly the shape, colours and symbol given per cell. Every crest must look clearly different from its neighbours.",
       "- Must still read clearly when shown very small (40 px).",
       "- FIELD: the field pattern named per cell is required and must be clearly visible (a split, a thick border, a cut-out symbol). Do not skip it.",
       ("- HERALDIC DRAWING: every symbol and element is drawn as a stylised heraldic charge in flat colour (rampant or passant animals, displayed wings, iconic objects). Never a realistic picture, never a cartoon or clip-art illustration. Animals never get cartoon faces, big eyes or expressions."),
       "- REAL CRESTS: every crest must look like a real professional football club crest you would see on a kit or a club website. Never a child's drawing, never clip-art, never a sticker or cartoon.",
       "- COMPOSITION: draw exactly the elements named per cell, arranged as described. Nothing extra.",
       "- READABILITY: when the field is patterned (stripes, hoops, sash, quartered, chequered), put the symbol group on a plain central panel or disc so it stays readable.",
       "- SYMBOL COLOUR: draw the main symbol in the colour named per cell.",
       "- VARIETY: every crest has its own outer silhouette exactly as named per cell. Never default to a plain shield or plain circle unless the cell says so.",
    ]
    L.append("- TEXT: each cell says exactly what text it has, or 'no text'. Spell it exactly as given, clean capital letters. Text is small and secondary: all text together takes at most a quarter of the crest, the symbol stays the dominant element. A cell with 'no text' has no letters or numbers at all.")
    L+=["","CELLS (row by row, left to right):"]
    for i,c in enumerate(clubs):
        rr,cc=divmod(i,4)
        t=ttext(c)
        sym=HINT.get(c['symbol'],c['symbol'])
        comp=c.get('composition','')
        sc=c.get('symcol','')
        symtxt=f"SYMBOL {sym}"+(f" in {sc}" if sc else "")
        if comp and not comp.startswith('single'): symtxt+=f"; COMPOSITION {comp}"
        L.append(f"{i+1}. Row {rr+1}, col {cc+1}: SHAPE {c['shape']}; FIELD {c['field']}; colours {c['primary']} + {c['secondary']}; {symtxt}.{t}")
    return "\n".join(L)
import sys
sheet=sys.argv[1]; text=len(sys.argv)>2 and sys.argv[2]=='text'
st=sheet.split()[0]
cl=[c for c in r if c['sheet']==sheet]
fn=f"/home/claude/faces/Crest prompt {sheet}{' text' if text else ''}.md"
open(fn,'w').write(f"# Crest prompt: {sheet}{' (with text)' if text else ''}\n\nOne NEW ChatGPT chat.\n\n```\n"+prompt(st,cl,text)+"\n```\n")
print(fn,len(cl))
