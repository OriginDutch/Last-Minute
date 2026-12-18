const G=require(process.argv[2]);const SNAP=[];function snap(tag){const C=G.C;const T=[];for(let t=0;t<10;t++){const cs=C.W.clubs.filter(c=>c.t===t&&c.id!==C.club);const xi=cs.map(c=>{const r=G.squad(c.id).map(p=>p.r).sort((a,b)=>b-a).slice(0,11);return r.reduce((a,b)=>a+b,0)/Math.max(1,r.length)}).sort((a,b)=>a-b);const cash=cs.map(c=>c.cash/G.TIERS[t].bud).sort((a,b)=>a-b);const wb=cs.map(c=>G.squad(c.id).reduce((a,p)=>a+p.w,0)).sort((a,b)=>a-b);T.push({xi:+(xi.reduce((a,b)=>a+b,0)/xi.length).toFixed(1),mn:+xi[0].toFixed(1),mx:+xi[xi.length-1].toFixed(1),cash:+cash[cash.length>>1].toFixed(2),neg:cs.filter(c=>c.cash<0).length,wb:wb[wb.length>>1]})}const ps=Object.values(C.W.players).filter(p=>p.club);SNAP.push({tag,s:C.season,T,top:Math.max(...ps.map(p=>p.r)),n90:ps.filter(p=>p.r>=90).length})}function valueOK(p){return G.cashAvail()>=1.4*Math.round(2000*Math.pow(1.22,p.r-40))}
let errs={};let wins=0,seasonsTot=0,careers=0,deals=0,dead=0,grades={},verd={},whys={},maxT=9;
const t0=Date.now();
for(let car=0;car<5;car++){
 const Wd=G.genWorld();G.linkWorld(Wd);
 const opts=Wd.clubs.filter(c=>c.t===9);
 G.newCareer('hustler',opts[0].id,Wd);
 let C=G.C;
 snap('c'+car+' s0');for(let w=0;w<40&&C.phase!=='over';w++){if(w%10===9)snap('c'+car+' s'+((w+1)/2));
  for(const p of G.squad(G.C.club)){if(G.yl(p)===0&&!p.loan){const y=3;G.renew(p.id,y,G.renewDemand(p,y,false))}}
  if(G.C.intake)for(const id of G.C.intake.ids.slice(0,1))G.signYouth(id);
  G.startWindow();
  // pre: scout first need
  G.startDay();let D=G.D;
  let next=560;
  while(!D.end){
   G.dayStep(1);
   if(D.t>=next){next+=25;
    const nd=G.needs().map(n=>n.pos);const pos=nd[0]||'MID';
    const list=G.marketList(pos).filter(p=>!G.activeDeal(p.id)).sort((a,b)=>G.know(b).est-G.know(a).est);
    const p=list.filter(p=>G.dealKinds(p)[0]!=='loan').find(p=>{const k=G.dealKinds(p);return k.length&&(k[0]!=='buy'||G.know(p).est>0&&require(process.argv[2]).C&&p&&true)&&(k[0]==='free'||k[0]==='loan'||p.w<G.wageRoom()&&true)&&(k[0]!=='buy'||G.cashAvail()>0&&valueOK(p))});
    if(p&&D.deals.filter(d=>d.kind!=='sell'&&!['done','dead'].includes(d.stage)).length<2){const k=G.dealKinds(p)[0];const r=G.startBuy(p.id,k);}
   }
   for(const d of D.deals){if(d.turn!=='you'||['done','dead'].includes(d.stage))continue;
    if(d.kind==='sell'){if(Math.random()<.3)G.acceptBid(d);else G.walk(d);continue}
    if(d.stage==='flag'){G.medicalCall(d,true);continue}
    if(d.stage==='fee'){d.offer.fee=d.ask.fee}
    if(d.stage==='terms'){d.offer.wage=d.ask.wage}
    const e=G.sendOffer(d);if(e){errs[e]=(errs[e]||0)+1;G.walk(d);}
   }
   if(D.unsettled&&!D.unsettled.done)G.choose('unsettled','stay');
  }
  for(const d of D.deals){if(d.stage==='done')deals++;else dead++;whys[d.why]=(whys[d.why]||0)+1}
  grades[C.res.grade]=(grades[C.res.grade]||0)+1;
  G.simHalf();G.verdict();if(G.C.verdict.pending){if(Math.random()<.2)G.resign();else G.takeStrike()}
  verd[C.verdict.type]=(verd[C.verdict.type]||0)+1;
  if(C.verdict.over){G.endCareer();break}
  if(C.offers&&C.offers.length&&(C.verdict.sacked||C.offers[0].kind==='up'))G.takeJob(C.offers[0]);
  G.afterVerdict();
  maxT=Math.min(maxT,G.my().t);
 }
 careers++;seasonsTot+=C.seasons;
 const free=Object.values(C.W.players).filter(p=>p.club===null&&!p.yi).length;const sz=C.W.clubs.map(c=>G.squad(c.id).length);console.log('free',free,'ai squads',Math.min(...sz),Math.max(...sz),'mine',G.squad(C.club).length);
 console.log('career',car,'seasons',C.seasons,'best tier',C.best,'rep',C.rep,'strikes',C.strikes,'promos',C.promos,'phase',C.phase,'club',G.my().n,G.my().t);
}
console.log(errs);console.log({grades,verd,deals,dead,ms:Date.now()-t0});
console.log(Object.entries(whys).sort((a,b)=>b[1]-a[1]).slice(0,12));

require('fs').writeFileSync(process.argv[3],JSON.stringify(SNAP));console.log('grades',grades,'verd',verd);
