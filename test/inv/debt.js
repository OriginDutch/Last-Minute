const G=require(process.argv[2]);const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer('hustler',Wd.clubs.filter(c=>c.t===0)[0].id,Wd);
const R=[];const runs={};
for(let w=0;w<40;w++){G.startWindow();G.startDay();while(!G.D.end)G.dayStep(1);G.simHalf();G.C.strikes=0;G.verdict();if(G.C.verdict.pending)G.takeStrike();G.afterVerdict();
 for(const c of G.C.W.clubs){if(c.id===G.C.club)continue;const inc=G.aiInc(c);if(c.cash<0){R.push(c.cash/inc);runs[c.id]=(runs[c.id]||0)+1}}}
R.sort((a,b)=>a-b);console.log('club-halves in debt',R.length,'of',40*223,'| worst (in seasons of income)',R.slice(0,5).map(x=>x.toFixed(2)).join(' '),'| median',R.length?R[R.length>>1].toFixed(2):'-');
const lr=Object.values(runs).sort((a,b)=>b-a);console.log('clubs ever in debt',lr.length,'| longest (halves)',lr.slice(0,5).join(' '));
