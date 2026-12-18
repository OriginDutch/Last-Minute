// Invariant checker: runs bot careers and checks the whole game state after every half.
const G=require(process.argv[2]||'../game.js');
const TSIZE=[20,24,24,24,24,24,22,22,20,20];
const F={};const fail=(k,msg)=>{const f=F[k]||(F[k]={n:0,ex:[]});f.n++;if(f.ex.length<4)f.ex.push(msg)};
function scan(o,path,seen,depth){if(depth>9||o==null)return;if(typeof o==='number'){if(!Number.isFinite(o))fail('nonfinite',path+'='+o);return}
 if(typeof o==='function'){fail('function-in-state',path);return}if(typeof o!=='object'||seen.has(o))return;seen.add(o);if(!Array.isArray(o)&&Object.getPrototypeOf(o)!==Object.prototype&&Object.getPrototypeOf(o)!==null)fail('non-plain-object',path+' '+(o.constructor&&o.constructor.name));if(Array.isArray(o)){o.forEach((v,i)=>{if(v===undefined)fail('undef-in-array',path);scan(v,path+'['+i+']',seen,depth+1)})}else for(const k in o)scan(o[k],path+'.'+k,seen,depth+1)}
function check(tag){const C=G.C,W=C.W;const ctx=`${tag} S${C.season}`;
 scan(C,'C',new Set(),0);
 const ids=new Set(W.clubs.map(c=>c.id));
 // tiers
 const per=Array(10).fill(0);W.clubs.forEach(c=>per[c.t]++);per.forEach((n,t)=>{if(n!==TSIZE[t])fail('tier-size',`${ctx} tier ${t}: ${n}`)});
 // players
 const sq={};for(const p of Object.values(W.players)){
  if(p.r<1||p.r>96||p.r!==Math.round(p.r))fail('rating-range',`${ctx} ${p.n} r=${p.r}`);
  if(p.a<14||p.a>45)fail('age-range',`${ctx} ${p.n} a=${p.a}`);
  if(p.club!=null){if(!ids.has(p.club))fail('bad-club',`${ctx} ${p.n} club=${p.club}`);if(!(p.w>0))fail('wage',`${ctx} ${p.n} w=${p.w}`);(sq[p.club]=sq[p.club]||[]).push(p)}
  else if(p.lo)fail('free-with-loan',`${ctx} ${p.n}`);
  if(p.lo&&p.lo.from!=null&&!ids.has(p.lo.from))fail('bad-loan-from',`${ctx} ${p.n}`);
  if(p.lo&&p.lo.from===p.club)fail('loan-to-self',`${ctx} ${p.n}`);
  if(p.club!=null&&!(p.ct>=0))fail('contract',`${ctx} ${p.n} ct=${p.ct}`);}
 for(const c of W.clubs){const s=G.squad(c.id);if(s.length<14||s.length>34)fail('squad-size',`${ctx} ${c.n} (t${c.t}) ${s.length}${c.id===C.club?' MINE':''}`);
  if(!s.some(p=>p.pos==='GK'))fail('no-gk',`${ctx} ${c.n} t${c.t}${c.id===C.club?' MINE':''} sq ${s.length} ${JSON.stringify(s.reduce((o,p)=>(o[p.pos]=(o[p.pos]||0)+1,o),{}))} loanedOut GK ${Object.values(W.players).filter(p=>p.lo&&p.lo.from===c.id&&p.pos==='GK').length}`);
  if(!Number.isFinite(c.cash))fail('cash-nan',`${ctx} ${c.n}`);
  if(c.id!==C.club&&c.cash<0)fail('ai-negative-cash',`${ctx} ${c.n} t${c.t} cash ${Math.round(c.cash)} income ${Math.round(G.aiInc?G.aiInc(c):0)}`);
  const s2=sq[c.id]||[];if(s2.length!==s.length)fail('squad-index',`${ctx} ${c.n} squad() ${s.length} vs players ${s2.length}`)}
 // tables
 Object.entries(W.tables).forEach(([t,T])=>{t=+t;if(T.length!==TSIZE[t])fail('table-len',`${ctx} t${t} ${T.length}`);let gf=0,ga=0;const P=new Set();
  for(const r of T){if(!ids.has(r.id))fail('table-bad-id',`${ctx} t${t}`);else if(W.clubs.find(c=>c.id===r.id).t!==t)fail('table-tier',`${ctx} t${t} ${r.id}`);
   if(r.w+r.d+r.l!==r.p)fail('wdl',`${ctx} t${t}`);if(r.pts!==3*r.w+r.d)fail('pts',`${ctx} t${t} ${r.pts} vs ${3*r.w+r.d}`);gf+=r.gf;ga+=r.ga;P.add(r.p)}
  if(gf!==ga)fail('gf-ga',`${ctx} t${t} ${gf}/${ga}`);if(P.size>1)fail('played-unequal',`${ctx} t${t} ${[...P]}`);
  const full=2*(T.length-1);if(tag==='h2'&&[...P][0]!==full)fail('season-length',`${ctx} t${t} p=${[...P][0]} want ${full}`)});
 // career
 if(!(C.rep>=0&&C.rep<=100))fail('rep-range',`${ctx} ${C.rep}`);if(!(C.mood>=0&&C.mood<=100))fail('mood-range',`${ctx} ${C.mood}`);
 // cups + Europe after second half
 if(tag==='h2'){
  if(C.cups&&C.cups.s===C.season)for(const cu of G.CUPS){const st=C.cups[cu.k];if(!st.win)fail('cup-no-winner',`${ctx} ${cu.k}`);else if(!ids.has(st.win))fail('cup-bad-winner',`${ctx} ${cu.k}`)}
  if(C.eu&&C.eu.s===C.season){const all=new Set();for(const ec of G.EUROC){const st=C.eu[ec.k];if(st.teams.length!==36)fail('eu-36',`${ctx} ${ec.k} ${st.teams.length}`);
    for(const id of st.teams){if(all.has(id))fail('eu-dup',`${ctx} ${ec.k} ${G.clubName(id)}`);all.add(id)}
    if(st.skip){fail('eu-skip',`${ctx} ${ec.k}`);continue}
    const hm={},aw={};for(const f of st.fx){hm[f.h]=(hm[f.h]||0)+1;aw[f.a]=(aw[f.a]||0)+1;if(f.sc.some(x=>x<0||x!==Math.round(x)))fail('eu-score',`${ctx}`);
     const cc=id=>G.isEu(id)?null:'ENG';}
    for(const id of st.teams)if(hm[id]!==4||aw[id]!==4)fail('eu-4-4',`${ctx} ${ec.k} ${G.clubName(id)} ${hm[id]}/${aw[id]}`);
    const tb=G.euTable(ec.k);for(const r of tb){if(r.p!==8)fail('eu-p8',`${ctx}`);if(r.pts!==3*r.w+r.d)fail('eu-pts',ctx)}
    const want={po:8,r16:8,qf:4,sf:2,fin:1};for(const R of st.ko){if(R.ties.length!==want[R.rk])fail('eu-ko-size',`${ctx} ${ec.k} ${R.rk} ${R.ties.length}`)}
    const fin=st.ko.find(r=>r.rk==='fin');if(!fin||!st.win||![fin.ties[0].a,fin.ties[0].b].includes(st.win))fail('eu-winner',`${ctx} ${ec.k}`)}
   const H=W.euh||{};let n=0,w6={};for(const id in H)for(const x of H[id])if(x[0]===C.season){n++;if(x[2]===6)w6[x[1]]=(w6[x[1]]||0)+1}
   if(n!==108)fail('euh-count',`${ctx} ${n}`);for(const ec of G.EUROC)if(w6[ec.k]!==1)fail('euh-winner',`${ctx} ${ec.k} ${w6[ec.k]}`)}
  for(const m of C.euVs||[])for(const g of m.g)if(g[0]<0||g[1]<0)fail('euvs-neg',ctx);
 }}

// ---- round 2: state carried between checks
let PREV=null,SNAP=null;const SIZE=[];
function check2(tag){const C=G.C,W=C.W;const ctx=`${tag} S${C.season}`;const P=W.players;
 for(const p of Object.values(P)){if(p.club!=null&&p.a>=41)fail('old-player',`${ctx} ${p.n} ${p.a} t${G.club(p.club).t}`);
  if(p.club!=null&&!p.lo&&p.ct!=null){const yl=G.yl(p);if(yl>6)fail('contract-long',`${ctx} ${p.n} ${yl}y`);if(yl<0)fail('contract-expired-still-at-club',`${ctx} ${p.n} ${yl}y t${G.club(p.club).t}${p.club===C.club?' MINE':''}`)}
  if(p.lo&&C.winN-p.lo.w>2)fail('loan-stuck',`${ctx} ${p.n} since window ${p.lo.w} now ${C.winN}`);
  if(p.pot!=null&&p.pot<p.r-1&&p.a<28)fail('pot-below-r-young',`${ctx} ${p.n} a${p.a} r${p.r} pot${p.pot}`)}
 const names={};for(const c of W.clubs){if(names[c.n])fail('dup-club-name',`${ctx} ${c.n}`);names[c.n]=1}
 if(tag==='h2'){SNAP={tiers:Object.fromEntries(W.clubs.map(c=>[c.id,c.t])),order:Object.fromEntries(Object.entries(W.tables).map(([t,T])=>[t,T.slice().sort((a,b)=>b.pts-a.pts||(b.gf-b.ga)-(a.gf-a.ga)||b.gf-a.gf).map(r=>r.id)]))}}
 if(tag==='after'&&SNAP&&C.win==='summer'){ // season just rolled over
  for(let t=0;t<10;t++){const ord=SNAP.order[t];const up=ord.filter(id=>t>0&&G.club(id).t===t-1),down=ord.filter(id=>t<9&&G.club(id).t===t+1);
   if(t>0&&up.length!==3)fail('promo-count',`${ctx} from t${t}: ${up.length}`);if(t<9&&down.length!==3)fail('releg-count',`${ctx} from t${t}: ${down.length}`);
   for(const id of up){const pos=ord.indexOf(id);if(pos>5)fail('promo-wrong',`${ctx} t${t} pos ${pos+1} went up`)}
   for(const id of down){const pos=ord.indexOf(id);if(pos<ord.length-3)fail('releg-wrong',`${ctx} t${t} pos ${pos+1} went down`)}
   const champs=W.clubs.filter(c=>(c.hon||[]).some(h=>h.k==='champ'&&h.s===C.season-1&&h.t===t)).length;if(champs!==1)fail('champ-count',`${ctx} t${t}: ${champs}`)}
  if(PREV){for(const id in PREV.r){const p=P[id];if(!p)continue;if(p.a!==PREV.a[id]+1)fail('age-step',`${ctx} ${p.n} ${PREV.a[id]}->${p.a}`);const d=p.r-PREV.r[id];if(d>12||d<-12)fail('rating-jump',`${ctx} ${p.n} a${p.a} ${PREV.r[id]}->${p.r}`)}}
  PREV={r:{},a:{}};for(const p of Object.values(P)){PREV.r[p.id]=p.r;PREV.a[p.id]=p.a}
  const n=Object.keys(P).length,free=Object.values(P).filter(p=>p.club==null).length;SIZE.push([C.season,n,free,JSON.stringify(C).length])}}
// bot career (same as test.js, condensed)
const STYLE=process.argv[5]||'hustler',MODE=process.argv[6]||'';const TIME=[];
function career(startT,seasons){const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer(STYLE,Wd.clubs.filter(c=>c.t===startT)[0].id,Wd);const C=G.C;
 for(let w=0;w<seasons*2&&G.C.phase!=='over';w++){
  for(const p of G.squad(G.C.club)){if(G.yl(p)===0&&!p.loan){G.renew(p.id,3,G.renewDemand(p,3,false))}}
  if(G.C.intake)for(const id of G.C.intake.ids.slice(0,1))G.signYouth(id);
  const t0=Date.now();G.startWindow();G.startDay();const D=G.D;let next=560;
  if(MODE==='seller')for(const p of G.squad(G.C.club))if(p.pos!=='GK'&&!p.loan){try{G.listPlayer(p.id)}catch(e){fail('list-throws',String(e).slice(0,80))}}
  while(!D.end){G.dayStep(1);
   if(D.t>=next){next+=25;const pos=(G.needs().map(n=>n.pos))[0]||'MID';const list=G.marketList(pos).filter(p=>!G.activeDeal(p.id));
    const p=list.find(p=>{const k=G.dealKinds(p);return k.length&&k[0]!=='loan'&&(k[0]!=='buy'||G.cashAvail()>1.4*Math.round(2000*Math.pow(1.22,p.r-40)))});
    if(p&&D.deals.filter(d=>d.kind!=='sell'&&!['done','dead'].includes(d.stage)).length<2)G.startBuy(p.id,G.dealKinds(p)[0])}
   for(const d of D.deals){if(d.turn!=='you'||['done','dead'].includes(d.stage))continue;if(d.kind==='sell'){if(MODE==='seller'||Math.random()<.3)G.acceptBid(d);else G.walk(d);continue}
    if(d.stage==='flag'){G.medicalCall(d,true);continue}if(d.stage==='fee')d.offer.fee=d.ask.fee;if(d.stage==='terms')d.offer.wage=d.ask.wage;if(G.sendOffer(d))G.walk(d)}
   if(D.unsettled&&!D.unsettled.done)G.choose('unsettled','stay')}
  G.simHalf();check(G.C.win==='summer'?'h1':'h2');check2(G.C.win==='summer'?'h1':'h2');G.C.strikes=0;G.verdict();
  if(G.C.verdict.pending)G.takeStrike();if(G.C.verdict.over){G.endCareer();break}
  if(G.C.offers&&G.C.offers.length&&(G.C.verdict.sacked||G.C.offers[0].kind==='up'))G.takeJob(G.C.offers[0]);
  G.afterVerdict();check('after');check2('after');TIME.push(Date.now()-t0)}
 return {seasons:G.C.season,club:G.my().n,t:G.my().t}}
const runs=(process.argv[3]||'9,4,0').split(',').map(Number);const S=+process.argv[4]||20;
for(const t of runs){PREV=null;SNAP=null;const r=career(t,S);console.log('  players/free/save chars by season:',SIZE.filter((x,i)=>i%5===0||i===SIZE.length-1).map(x=>x.join('/')).join('  '));SIZE.length=0;console.log('career from tier',t,'->',JSON.stringify(r))}
const tt=TIME.length;console.log('ms per half: first 10 avg',Math.round(TIME.slice(0,10).reduce((a,b)=>a+b,0)/10),'last 10 avg',Math.round(TIME.slice(-10).reduce((a,b)=>a+b,0)/10));
const ks=Object.keys(F);console.log(ks.length?'FAILURES:':'all checks passed');for(const k of ks)console.log(` ${k} ×${F[k].n}: ${F[k].ex.join(' | ')}`);
