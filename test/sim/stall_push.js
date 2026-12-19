const G=require('/home/claude/lm/game.js');let yes=0,no=0,why={};
for(let i=0;i<300;i++){const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer('hustler',Wd.clubs.filter(c=>c.t===5)[2].id,Wd);G.C.tut=null;G.startWindow();G.startDay();for(let k=0;k<30;k++)G.dayStep(1);
 const xa=G.xiOf(G.C.club).avg;const p=G.marketList(null).filter(p=>p.club&&!G.activeDeal(p.id)&&G.dealKinds(p).includes('buy')&&!G.refuses(p)).sort((a,b)=>Math.abs(a.r-xa)-Math.abs(b.r-xa))[0];
 const d=G.startBuy(p.id,'buy').d;d.stage='fee';d.offer.fee=d.min.fee;G.startHold(d,'player','offers');G.pushHold(d);if(d.stage==='dead'){no++;const k=String(d.why).slice(0,30);why[k]=(why[k]||0)+1}else yes++}
console.log('yes',yes,'no',no,'=',(yes/300*100).toFixed(0)+'%');console.log(why)
