const G=require(process.argv[2]);const N=20;
const xi=c=>{const r=G.squad(c.id).map(p=>p.r).sort((a,b)=>b-a).slice(0,11);return r.reduce((a,b)=>a+b,0)/11};
const giant=c=>{const h=G.HIST?null:null;return false};
function snap(){const C=G.C;const T=[];for(let t=0;t<10;t++){const cs=C.W.clubs.filter(c=>c.t===t&&c.id!==C.club);const x=cs.map(xi);const cash=cs.map(c=>c.cash/(G.aiInc?G.aiInc(c):G.TIERS[t].bud)).sort((a,b)=>a-b);T.push({xi:x.reduce((a,b)=>a+b,0)/x.length,mn:Math.min(...x),mx:Math.max(...x),cash:cash[cash.length>>1],neg:cs.filter(c=>c.cash<0).length})}const ps=Object.values(C.W.players).filter(p=>p.club);return {T,top:Math.max(...ps.map(p=>p.r)),n90:ps.filter(p=>p.r>=90).length}}
const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer('hustler',Wd.clubs.find(c=>c.t===9).id,Wd);
const out=[snap()];
for(let s=1;s<=N;s++){for(let h=0;h<2;h++){G.startWindow();G.startDay();while(!G.D.end)G.dayStep(1);G.simHalf();G.C.strikes=0;G.verdict();if(G.C.verdict.pending)G.takeStrike();G.afterVerdict()}if(s===10||s===20)out.push(snap())}
process.stdout.write(JSON.stringify(out));
