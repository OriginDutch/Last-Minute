const G=require('../src/game.js');function valueOK(p){return G.cashAvail()>=1.4*Math.round(2000*Math.pow(1.22,p.r-40))}
let errs={};let wins=0,seasonsTot=0,careers=0,deals=0,dead=0,grades={},verd={},whys={},maxT=9;
const t0=Date.now();
for(let car=0;car<6;car++){
 const Wd=G.genWorld();G.linkWorld(Wd);
 const opts=Wd.clubs.filter(c=>c.t===5);
 G.newCareer('hustler',opts[0].id,Wd);
 let C=G.C;
 for(let w=0;w<40&&C.phase!=='over';w++){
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
    const p=list.filter(p=>G.dealKinds(p)[0]!=='loan').find(p=>{const k=G.dealKinds(p);return k.length&&(k[0]!=='buy'||G.know(p).est>0&&require('../src/game.js').C&&p&&true)&&(k[0]==='free'||k[0]==='loan'||p.w<G.wageRoom()&&true)&&(k[0]!=='buy'||G.cashAvail()>0&&valueOK(p))});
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
