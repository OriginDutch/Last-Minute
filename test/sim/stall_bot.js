const G=require('/home/claude/lm/game.js');const errs=[];const ce=console.error;console.error=(...a)=>{errs.push(a.map(String).join(' ').slice(0,200))};
const st={hold:{},out:{},aiStall:0,youHijack:0,hijacked:0,cantpay:0,push:0,released:0,reasonsByQ:{}};
function career(t,seasons,pushP,relP){const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer('hustler',Wd.clubs.filter(c=>c.t===t)[2].id,Wd);
 for(let w=0;w<seasons*2;w++){G.startWindow();G.startDay();const D=G.D;let next=560;
  while(!D.end){G.dayStep(1);
   if(D.t>=next){next+=30;const pos=(G.needs().map(n=>n.pos))[0]||'MID';
    // try held AI targets too
    const held=Object.keys(D.aiHold||{}).map(Number).filter(id=>!G.activeDeal(id));
    const list=[...held.map(id=>G.P(id)),...G.marketList(pos)].filter(p=>p&&!G.activeDeal(p.id)&&p.club!==G.C.club);
    const p=list[Math.floor(Math.random()*Math.min(6,list.length))];
    if(p&&D.deals.filter(d=>!['done','dead'].includes(d.stage)).length<4){const k=G.dealKinds(p).filter(x=>x!=='loan'&&x!=='pre');if(k.length)G.startBuy(p.id,k[0])}}
   for(const d of D.deals){if(['done','dead'].includes(d.stage))continue;
    if(d.turn==='hold'){if(!d._seen){d._seen=1;if(Math.random()<relP){G.holdReserve(d);st.released++}}if(Math.random()<pushP/60){st.push++;G.pushHold(d)}continue}
    if(d.turn!=='you')continue;if(d.kind==='sell'){Math.random()<.5?G.acceptBid(d):G.walk(d);continue}if(d.stage==='flag'){G.medicalCall(d,true);continue}
    if(d.stage==='fee')d.offer.fee=d.ask.fee;if(d.stage==='terms')d.offer.wage=Math.round(d.ask.wage*(Math.random()<.7?1:.9));if(G.sendOffer(d))G.walk(d)}}
  for(const d of D.deals){if(d.held){st.hold[d.held]=(st.hold[d.held]||0)+1;const o=d.stage==='done'?'signed':d.stage==='dead'?'dead':'open';st.out[d.held+':'+o]=(st.out[d.held+':'+o]||0)+1}}
  for(const f of D.feed){if(/keeps|hasn't answered|hard to get/.test(f.text))st.aiStall++;if(/HIJACK|snatch|steal|left empty-handed|waited too long/.test(f.text))st.youHijack++;if(/can't pay|couldn't pay|no money left/i.test(f.text))st.cantpay++}
  G.simHalf();G.C.strikes=0;G.verdict();if(G.C.verdict.pending)G.takeStrike();G.afterVerdict()}}
for(const t of [9,6,3,0])career(t,4,.3,.3);
console.log(JSON.stringify(st,null,0));console.log('errors:',errs.length?errs.slice(0,6):'none');
