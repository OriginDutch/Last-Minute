// Generates every message under every combination of tags many times and checks the result.
const G=require(process.argv[2]||'../game.js');
const PHR=G.PHR,say=G.say;
const VARS={PLAYER:'Ian Oakes',CLUB:'Harbour City',TO:'Ashford United',FROM:'Elmton Town',BY:'Upton Rovers',FEE:'£1.2m',TIME:'22:41',POS:'DEF',AGE:24,OUT:'Mark Ullman',NEM:'Victor Crane',AGENT:'Sol Amari',R:61,CLAIM:68,AMOUNT:'£50k'};
const TAGS=[...new Set(Object.values(PHR).flat().flatMap(v=>[...(v.c||[]),...(v.n||[])]))];
const top=Object.keys(PHR).filter(k=>{const sec=k.slice(0,k.lastIndexOf('.'));return ['news','rumour'].includes(sec)||!k.includes('.')}).filter(k=>/^(news|rumour)\./.test(k));
// messages = keys referenced from game code (the ones say() is called with)
const src=require('fs').readFileSync(process.argv[2]||'../game.js','utf8');
const used=[...new Set([...src.matchAll(/say\((?:[a-z]+\?)?'([a-z_.]+)'(?::'([a-z_.]+)')?/g)].flatMap(m=>[m[1],m[2]]).filter(Boolean))];
const missing=used.filter(k=>!PHR[k]);
const bad={};const add=(k,why,s)=>{(bad[why]=bad[why]||[]);if(bad[why].length<6)bad[why].push(`${k}: "${s}"`)};
const combos=[[]];for(const t of TAGS)for(const c of combos.slice())if(c.length<3)combos.push([...c,t]);
let n=0;const seen={};
for(const k of used){if(!PHR[k])continue;seen[k]=new Set();
 for(const tg of combos)for(let i=0;i<6;i++){const s=say(k,VARS,tg);n++;seen[k].add(s);
  if(/\{[^}]*\}/.test(s))add(k,'unfilled slot',s);
  if(/  /.test(s))add(k,'double space',s);
  if(/\b[Aa] (?=[aeiouAEIOU])/.test(s)&&!/\b[Aa] (Eu|Un|On|Us)/.test(s))add(k,'"a" before vowel',s);
  if(/\b[Aa]n (?=[b-df-hj-np-tv-zB-DF-HJ-NP-TV-Z])/.test(s)&&!/\b[Aa]n (h(our|onest))/.test(s))add(k,'"an" before consonant',s);
  if(!/[.!?)"]$/.test(s))add(k,'no end punctuation',s);
  if(/^[a-z]/.test(s))add(k,'lowercase start',s);
  if(/[,:]\./.test(s)||/\.\./.test(s.replace(/\.\.\./g,'')))add(k,'loose punctuation',s);
  if(/\b(\w+) \1\b/i.test(s.replace(/HERE WE GO/,'')))add(k,'repeated word',s);
  if(/for nothing for|on a free for|£0/.test(s))add(k,'free/fee mixup',s);
 }}
console.log(`${n} messages generated from ${used.length} message types (${TAGS.length} tags: ${TAGS.join(', ')})`);
console.log('variety (different sentences per type):',Object.entries(seen).map(([k,v])=>k.split('.').pop()+' '+v.size).join(', '));
if(missing.length)console.log('MISSING in phrases.txt:',missing.join(', '));
const ks=Object.keys(bad);console.log(ks.length?'PROBLEMS:':'no problems');for(const k of ks)console.log(` ${k}:\n   `+bad[k].join('\n   '));
