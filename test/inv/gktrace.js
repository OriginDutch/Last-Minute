const G=require(process.argv[2]);const Wd=G.genWorld();G.linkWorld(Wd);G.newCareer('hustler',Wd.clubs.filter(c=>c.t===0)[0].id,Wd);
let prev={};const why={};const ev=[];
const snap=()=>{const m={};for(const p of Object.values(G.C.W.players))if(p.pos==='GK'&&p.club!=null)m[p.id]=p.club;return m};
prev=snap();let zero=0;
for(let w=0;w<40;w++){G.startWindow();G.startDay();while(!G.D.end)G.dayStep(1);
 const mid=snap();const lost=(a,b,stage)=>{for(const id in a)if(b[id]!==a[id]){const p=G.C.W.players[id];const to=b[id];why[stage+':'+(to==null?(p?'free/retired':'gone'):to===G.C.club?'to player':'to AI')]=(why[stage+':'+(to==null?(p?'free/retired':'gone'):to===G.C.club?'to player':'to AI')]||0)+1}};
 lost(prev,mid,'window');G.simHalf();const aft=snap();lost(mid,aft,'half');
 for(const c of G.C.W.clubs){if(c.id===G.C.club)continue;const gks=G.squad(c.id).filter(p=>p.pos==='GK').length;if(!gks){zero++;if(ev.length<6)ev.push(`S${G.C.season} ${c.n} t${c.t} cash ${Math.round(c.cash)}`)}}
 G.C.strikes=0;G.verdict();if(G.C.verdict.pending)G.takeStrike();G.afterVerdict();const a2=snap();lost(aft,a2,'seasonEnd');prev=a2}
console.log('GK moves away from a club, by stage:',JSON.stringify(why,null,0));console.log('club-halves with 0 GK',zero);console.log(ev.join('\n'));
const gkc={};for(const c of G.C.W.clubs){const n=G.squad(c.id).filter(p=>p.pos==='GK').length;gkc[n]=(gkc[n]||0)+1}console.log('GK count per club at end',JSON.stringify(gkc));
