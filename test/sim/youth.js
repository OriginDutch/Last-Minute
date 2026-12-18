const RATE={start:.15,rotation:.09,bench:.06,none:.025};
function gauss(){let u=0,v=0;while(!u)u=Math.random();while(!v)v=Math.random();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)}
const rf=(a,b)=>a+Math.random()*(b-a),ri=(a,b)=>Math.floor(a+Math.random()*(b-a+1));
function sim(GROW,POTD,Y0,Y1,role,halves){let tot=0,pot0=0,pot1=0,N=20000;for(let i=0;i<N;i++){let a=ri(17,19),r=60,pot=Math.min(96,r+(Math.random()<.02?ri(25,35):ri(Y0,Y1)));pot0+=pot;const r0=r;
 for(let h=0;h<halves;h++){if(h%2===0&&h>0)a++;const aw=Math.max(0,Math.min(1,(27-a)/9));if(a<=27&&pot>r){const g=(pot-r)*RATE[role]*GROW+gauss()*.4;const dr=Math.max(0,Math.floor(g)+(Math.random()<g-Math.floor(g)?1:0));r=Math.min(Math.round(pot),r+dr)}
 const dp=(role==='start'?rf(0,1.2):role==='rotation'?rf(-.3,.6):role==='bench'?-rf(0,1.2):-rf(.5,2))-POTD;pot=Math.max(r,Math.min(96,pot+dp*aw))}
 tot+=r-r0;pot1+=pot}return `pot ${(pot0/N).toFixed(1)}->${(pot1/N).toFixed(1)} gain +${(tot/N).toFixed(1)}`}
for(const [n,c] of [['old',[1,0,5,15]],['new',[.85,.35,4,13]]]){console.log('==',n);for(const role of ['start','rotation','bench'])console.log(role.padEnd(9),'3 seasons:',sim(...c,role,6),' | to age 27:',sim(...c,role,18))}
function reach(GROW,POTD,Y0,Y1,role){let N=20000,hit=0,hit0=0,gap=0,gap0=0;for(let i=0;i<N;i++){let a=ri(17,19),r=60,pot=Math.min(96,r+ri(Y0,Y1));const p0=pot;
 for(let h=0;h<2*(28-a);h++){const age=a+Math.floor(h/2);const aw=Math.max(0,Math.min(1,(27-age)/9));if(age<=27&&pot>r){const g=(pot-r)*RATE[role]*GROW+gauss()*.4;const dr=Math.max(0,Math.floor(g)+(Math.random()<g-Math.floor(g)?1:0));r=Math.min(Math.round(pot),r+dr)}const dp=(role==='start'?rf(0,1.2):role==='rotation'?rf(-.3,.6):role==='bench'?-rf(0,1.2):-rf(.5,2))-POTD;pot=Math.max(r,Math.min(96,pot+dp*aw))}
 if(r>=Math.round(pot)-1)hit++;if(r>=p0-1)hit0++;gap+=pot-r;gap0+=p0-r}return `within 1 of final pot ${(100*hit/N).toFixed(0)}% (avg ${(gap/N).toFixed(1)} short) | within 1 of starting pot ${(100*hit0/N).toFixed(0)}% (avg ${(gap0/N).toFixed(1)} short)`}
console.log('--- at 28');for(const [n,c] of [['old',[1,0,5,15]],['new',[.85,.35,4,13]]])for(const role of ['start','rotation','bench'])console.log(n,role.padEnd(9),reach(...c,role));
