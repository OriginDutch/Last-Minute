const G=require(process.argv[2]);const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer('hustler',Wd.clubs.filter(c=>c.t===9)[0].id,Wd);
const report=lab=>{const P=Object.values(G.C.W.players).filter(p=>p.club!=null&&p.club!==G.C.club);
 for(const t of [9,8,7]){const avg=G.TIERS[t].avg;const ps=P.filter(p=>G.club(p.club).t===t);const hi=ps.filter(p=>p.r>=avg+8);
  console.log(lab,'tier',t,'players',ps.length,'| 8+ above avg:',hi.length,'| ages',hi.map(p=>p.a).sort((a,b)=>a-b).join(','),'| ratings',hi.map(p=>p.r).sort((a,b)=>b-a).slice(0,8).join(','))}};
report('start');const seen={};
for(let w=0;w<12;w++){G.startWindow();G.startDay();while(!G.D.end)G.dayStep(1);G.simHalf();G.C.strikes=0;G.verdict();if(G.C.verdict.pending)G.takeStrike();G.afterVerdict();
 // track how long R4 stars stay in R4
 for(const p of Object.values(G.C.W.players)){if(p.club!=null&&p.club!==G.C.club&&G.club(p.club).t===9&&p.r>=50.5){seen[p.id]=(seen[p.id]||0)+1}}}
report('after 6 seasons');const v=Object.values(seen);console.log('R4 players rated 51+: halves spent there while 51+ (count per player):',JSON.stringify(v.reduce((o,x)=>(o[x]=(o[x]||0)+1,o),{})));
