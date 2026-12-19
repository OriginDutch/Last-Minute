// Generates every message under every combination of tags many times and checks the result.
const G=require(process.argv[2]||'../game.js');
const PHR=G.PHR,say=G.say;
const VARS={DIV:'the Championship',DIVN:'Championship',NCLUB:'Redcastle',AVG:'7.2',G:14,OPP:'Kingsford',SC:'3–1',CUP:'FA Cup',CUPU:'FA CUP',ROUND:'third round',SURNAME:'Oakes',CLAIM:82,POSA:'a defender',POSN:'defender',WAGE:'£2,500',AF:'£40k',SPLIT:60,OPT:'£3m',SO:15,KEEP:40,DEAL:'£1.2m in two instalments',PX:'Lee Marsh',PRICE:'£800k',MIN:25,WHY:'You did me a favour.',AMT:'£2.6m',WK:'£50k',CASH:'£4m',WR:'£20k',A:'Tom Hale',B:'Ray Pike',MAX:2,N:15,N1:'an attacker',N2:'a defender',N3:'a keeper',SHORT:'defenders',LIST:'Jon Fry (2 games at Oxbury)',ARE:'is',THEM:'him',WHERE:', Oxbury',LO:62,HI:66,PLAYER:'Ian Oakes',CLUB:'Harbour City',TO:'Ashford United',FROM:'Elmton Town',BY:'Upton Rovers',FEE:'£1.2m',TIME:'22:41',POS:'DEF',AGE:24,OUT:'Mark Ullman',NEM:'Victor Crane',AGENT:'Sol Amari',R:61,AMOUNT:'£50k'};
const TAGS=[...new Set(Object.values(PHR).flat().flatMap(v=>[...(v.c||[]),...(v.n||[])]))];
const top=Object.keys(PHR).filter(k=>{const sec=k.slice(0,k.lastIndexOf('.'));return ['news','rumour'].includes(sec)||!k.includes('.')}).filter(k=>/^(news|rumour)\./.test(k));
// messages = keys referenced from game code (the ones say() is called with)
const src=require('fs').readFileSync(process.argv[2]||'../game.js','utf8');
const used=[...new Set([...[...src.matchAll(/say\((?:[a-z]+\?)?'([a-z_.]+)'(?::'([a-z_.]+)')?/g)].flatMap(m=>[m[1],m[2]]),
 ...[...src.matchAll(/sayA\([^,]+,'([a-z_]+)'/g)].map(m=>'chat.agent.'+m[1]),...[...src.matchAll(/sayC\([^,]+,'([a-z_]+)'/g)].map(m=>'chat.club.'+m[1])].filter(k=>k&&!/^chat\.(agent|club)\.$/.test(k)))];
for(const k of Object.keys(PHR))if(/^(report|fans|review|gazette|snews)\.|^chat\.mgr\.brief\d/.test(k)&&!used.includes(k))used.push(k);
const missing=used.filter(k=>!PHR[k]&&!/(\.|_)$/.test(k));
const bad={};const add=(k,why,s)=>{(bad[why]=bad[why]||[]);if(bad[why].length<6)bad[why].push(`${k}: "${s}"`)};
const secTags=sec=>[...new Set(Object.entries(PHR).filter(([k])=>k.startsWith(sec+'.')).flatMap(([,v])=>v.flatMap(x=>[...(x.c||[]),...(x.n||[])])))];
const combosFor=k=>{const T=secTags(k.slice(0,k.lastIndexOf('.')));const c=[[]];for(const t of T)for(const x of c.slice())if(x.length<3)c.push([...x,t]);return c};
let n=0;const seen={};
for(const k of used){if(!PHR[k])continue;seen[k]=new Set();
 for(const tg of combosFor(k))for(let i=0;i<4;i++){const s=say(k,VARS,tg);n++;seen[k].add(s);
  if(/\{[^}]*\}/.test(s))add(k,'unfilled slot',s);
  if(/  /.test(s))add(k,'double space',s);
  if(/\b[Aa] (?=[aeiouAEIOU])/.test(s)&&!/\b[Aa] (eu|un|on|us)/i.test(s))add(k,'"a" before vowel',s);
  if(/\b[Aa] 8/.test(s))add(k,'"a" before 8x',s);
  if(/\b[Aa]n (?=[b-df-hj-np-tv-zB-DF-HJ-NP-TV-Z])/.test(s)&&!/\b[Aa]n (h(our|onest))/.test(s))add(k,'"an" before consonant',s);
  if(/\b(and|or|of|for|the)(?=[0-9£A-Za-z])/.test(s.replace(/\b(android|order|offer|often|form|fore|for(m|ce|tune|get|ward|eign)|there|their|them|then|they|these|theirs|other|origin)/gi,''))&&/\b(and|or|the)[0-9£]|andyou|and[A-Z]/.test(s))add(k,'glued words',s);
  if(/[.!?] [a-z]/.test(s))add(k,'lowercase after full stop',s);
  if(!/[.!?)"]$/.test(s)&&!k.startsWith('review.'))add(k,'no end punctuation',s);
  if(/^[a-z]/.test(s))add(k,'lowercase start',s);
  if(/[,:]\./.test(s)||/\.\./.test(s.replace(/\.\.\./g,'')))add(k,'loose punctuation',s);
  if(/\b(\w+) \1\b/i.test(s.replace(/HERE WE GO/,'')))add(k,'repeated word',s);
  if(/for nothing for|on a free for|£0/.test(s))add(k,'free/fee mixup',s);
 }}
console.log(`${n} messages generated from ${used.length} message types (${TAGS.length} tags: ${TAGS.join(', ')})`);
console.log('variety (different sentences per type):',Object.entries(seen).map(([k,v])=>k.split('.').pop()+' '+v.size).join(', '));
if(missing.length)console.log('MISSING in phrases.txt:',missing.join(', '));
const ks=Object.keys(bad);console.log(ks.length?'PROBLEMS:':'no problems');for(const k of ks)console.log(` ${k}:\n   `+bad[k].join('\n   '));
