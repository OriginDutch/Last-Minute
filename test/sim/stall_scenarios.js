const G=require('/home/claude/lm/game.js');const errs=[];console.error=(...a)=>errs.push(a.join(' ').slice(0,200));
const R=Math.random;const force=v=>G._setRand(()=>v);const free=()=>G._setRand(R);
function setup(t){const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer('hustler',Wd.clubs.filter(c=>c.t===t)[2].id,Wd);G.C.tut=null;G.startWindow();G.startDay();for(let i=0;i<30;i++)G.dayStep(1);}
function target(){const xa=G.xiOf(G.C.club).avg;return G.marketList(null).filter(p=>p.club&&!G.activeDeal(p.id)&&G.dealKinds(p).includes('buy')&&!G.refuses(p)).sort((a,b)=>Math.abs(a.r-xa)-Math.abs(b.r-xa))[0]}
function deal(p){const r=G.startBuy(p.id,'buy');return r.d}
const last=k=>{const th=G.D.threads[k];return th?th.msgs[th.msgs.length-1].text:''};
let out=[];
// 1. push for an answer: yes/no rate
{let yes=0,no=0;for(let i=0;i<60;i++){setup(5);const p=target();const d=deal(p);d.stage='fee';d.offer.fee=d.min.fee;G.startHold(d,'player','offers');G.pushHold(d);if(d.stage==='dead')no++;else yes++}out.push(`push on 'offers': yes ${yes} / no ${no} (expected yes ~36%)`)}
// 2. can't pay: released money, spent, then he says yes
{setup(5);const p=target();const d=deal(p);d.offer.fee=d.min.fee;d.stage='fee';G.startHold(d,'club','replace');G.holdReserve(d);G.my().cash=0;force(0.01);G.holdEnd(d,true);free();out.push(`can't pay: stage=${d.stage} | agent says: "${last('a'+d.ag)}"`)}
// 2b. same but money kept aside: should go through to terms
{setup(5);const p=target();const d=deal(p);d.offer.fee=d.min.fee;d.stage='fee';G.startHold(d,'club','replace');force(0.01);G.holdEnd(d,true);free();out.push(`money kept aside, club says yes: stage=${d.stage} turn=${d.turn} | club: "${last('c'+d.club)}"`)}
// 3. bigger club comes in during a 'bigger' stall
{setup(7);const p=target();const d=deal(p);d.stage='fee';G.startHold(d,'player','bigger');const c0=p.club;force(0.0001);G.holdTick(d);free();out.push(`bigger club came in: stage=${d.stage} moved=${p.club!==c0} | "${last('a'+d.ag)}"`)}
// 4. 'offers' stall, AI offers more, you don't raise -> he goes there
{setup(5);const p=target();const d=deal(p);d.stage='fee';d.offer.fee=d.min.fee;G.startHold(d,'player','offers');const c0=p.club;force(0.0001);G.holdTick(d);free();const a1=last('a'+d.ag);const st1=d.stage+'/'+d.turn+' rival '+!!d.aiRival;
 while(!G.D.end&&!['dead','done'].includes(d.stage))G.dayStep(1);out.push(`AI matched during stall: after match ${st1} | "${a1}" | after waiting: stage=${d.stage} moved=${p.club!==c0&&p.club!==G.C.club}`)}
// 5. stalled AI move vs your deal
for(const [lab,prep] of [['you in medical',d=>{d.stage='medical';d.turn='them';d.due=1999}],['you in terms, lower wage',d=>{d.stage='terms';d.turn='you';d.offer.wage=1;d.due=1999}]]){setup(5);const p=target();const to=G.C.W.clubs.find(c=>c.id!==G.C.club&&c.id!==p.club&&c.t===G.my().t);
 const mv={pid:p.id,to:to.id,fee:1000,w:5000,held:true,until:G.D.t,from:p.club};const d=deal(p);prep(d);const c0=p.club;G.D.ev.unshift({at:G.D.t,type:'aimove',data:mv});G.dayStep(1);
 out.push(`stalled AI move, ${lab}: your deal ${d.stage} | player now at ${p.club===to.id?'the AI club':p.club===c0?'his old club':'?'} | news: ${G.D.feed[0].text}`)}
// 6. AI move stalls on its own: hold + news
{setup(5);const p=target();const to=G.C.W.clubs.find(c=>c.id!==G.C.club&&c.id!==p.club&&c.t===G.my().t);const mv={pid:p.id,to:to.id,fee:1000,w:5000};force(0.001);G.D.ev.unshift({at:G.D.t,type:'aimove',data:mv});G.dayStep(1);free();
 const r=G.startBuy(p.id,'buy');out.push(`AI move stalls: held=${!!(G.D.aiHold||{})[p.id]} news: ${G.D.feed[0].text} | agent when you call: "${last('a'+p.ag)}"`)}
console.log(out.join('\n'));console.log('errors:',errs.length?errs:'none');
