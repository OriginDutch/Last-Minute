const G=require(process.argv[2]);const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer('hustler',Wd.clubs.filter(c=>c.t===2)[0].id,Wd);
const T=(f)=>{const t=process.hrtime.bigint();f();return Number(process.hrtime.bigint()-t)/1e6};const rows=[];
for(let w=0;w<70;w++){const r={};r.win=T(()=>{G.startWindow();G.startDay()});r.day=T(()=>{while(!G.D.end)G.dayStep(1)});r.sim=T(()=>G.simHalf());r.ver=T(()=>{G.C.strikes=0;G.verdict();if(G.C.verdict.pending)G.takeStrike()});r.after=T(()=>G.afterVerdict());rows.push(r)}
const avg=(a,b)=>{const o={};for(const k in rows[0])o[k]=Math.round(rows.slice(a,b).reduce((s,r)=>s+r[k],0)/(b-a));return JSON.stringify(o)};
console.log('halves 2-11 ',avg(2,12));console.log('halves 60-69',avg(60,70));
