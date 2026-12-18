const G=require(process.argv[2]);const N=+process.argv[3]||20;
const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer('hustler',Wd.clubs.find(c=>c.t===9).id,Wd);
const xi=c=>{const r=G.squad(c.id).map(p=>p.r).sort((a,b)=>b-a).slice(0,11);return r.reduce((a,b)=>a+b,0)/11};
function snap(){const pl=G.C.W.clubs.filter(c=>c.t===0);const g=pl.filter(c=>G.topTitles(c.reg)>=8).map(xi),o=pl.filter(c=>G.topTitles(c.reg)<8).map(xi).sort((a,b)=>a-b);const giantsIn=G.C.W.clubs.filter(c=>G.topTitles(c.reg)>=8).map(c=>c.t).join('');return `giants ${g.length?(g.reduce((a,b)=>a+b,0)/g.length).toFixed(1):'-'} [tiers ${giantsIn}] others ${o[0].toFixed(1)}-${o[o.length-1].toFixed(1)} avg ${(o.reduce((a,b)=>a+b,0)/o.length).toFixed(1)} | in 80-85: ${o.filter(x=>x>=80&&x<=85).length}/${o.length}`}
console.log('s0 ',snap());
for(let s=1;s<=N;s++){for(let h=0;h<2;h++){G.startWindow();G.startDay();while(!G.D.end)G.dayStep(1);G.simHalf();G.C.strikes=0;G.verdict();if(G.C.verdict.pending)G.takeStrike();G.afterVerdict()}if(s%5===0)console.log('s'+s,snap())}
