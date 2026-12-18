const G=require(process.argv[2]);
const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer('hustler',Wd.clubs.find(c=>c.t===9).id,Wd);
const xi=c=>{const r=G.squad(c.id).map(p=>p.r).sort((a,b)=>b-a).slice(0,11);return r.reduce((a,b)=>a+b,0)/11};
const out=[];function snap(s){const pl=G.C.W.clubs.filter(c=>c.t===0);const g=pl.filter(c=>G.topTitles(c.reg)>=8).map(xi),o=pl.filter(c=>G.topTitles(c.reg)<8).map(xi);const ps=Object.values(G.C.W.players);out.push({s,g:g.length?g.reduce((a,b)=>a+b,0)/g.length:0,gmin:Math.min(...g),o:o.reduce((a,b)=>a+b,0)/o.length,omin:Math.min(...o),omax:Math.max(...o),n86:ps.filter(p=>p.r>=86).length,n90:ps.filter(p=>p.r>=90).length,top:Math.max(...ps.map(p=>p.r))})}
snap(0);for(let s=1;s<=20;s++){for(let h=0;h<2;h++){G.startWindow();G.startDay();while(!G.D.end)G.dayStep(1);G.simHalf();G.C.strikes=0;G.verdict();if(G.C.verdict.pending)G.takeStrike();G.afterVerdict()}if(s%10===0)snap(s)}
process.stdout.write(JSON.stringify(out));
