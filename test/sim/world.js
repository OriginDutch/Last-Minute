const G=require(process.argv[2]);const N=+process.argv[3]||20;
function snap(){const C=G.C;const T=[];for(let t=0;t<10;t++){const cs=C.W.clubs.filter(c=>c.t===t&&c.id!==C.club);const xi=cs.map(c=>{const r=G.squad(c.id).map(p=>p.r).sort((a,b)=>b-a).slice(0,11);return r.reduce((a,b)=>a+b,0)/r.length}).sort((a,b)=>a-b);const cash=cs.map(c=>c.cash/G.TIERS[t].bud).sort((a,b)=>a-b);T.push(`${(xi.reduce((a,b)=>a+b,0)/xi.length).toFixed(1)}(${xi[0].toFixed(0)}-${xi[xi.length-1].toFixed(0)}) $${cash[cash.length>>1].toFixed(1)}${cs.filter(c=>c.cash<0).length?' -'+cs.filter(c=>c.cash<0).length:''}`)}return T}
const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer('hustler',Wd.clubs.find(c=>c.t===9).id,Wd);
const rows=[snap()];
for(let s=1;s<=N;s++){for(let h=0;h<2;h++){G.startWindow();G.startDay();while(!G.D.end)G.dayStep(1);G.simHalf();G.C.strikes=0;G.verdict();if(G.C.verdict.pending)G.takeStrike();G.afterVerdict()}if(s%5===0)rows.push(snap())}
const giants=G.C.W.clubs.filter(c=>c.t===0&&G.topTitles&&G.topTitles(c.reg)>=8).length;
for(let t=0;t<10;t++)console.log(G.TIERS[t].n.padEnd(18),rows.map(r=>r[t].padEnd(22)).join(''));
const ps=Object.values(G.C.W.players).filter(p=>p.club);console.log('top player',Math.max(...ps.map(p=>p.r)),'90+',ps.filter(p=>p.r>=90).length);
