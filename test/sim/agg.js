const fs=require('fs');const pre=process.argv[2];const R=fs.readdirSync('.').filter(f=>f.startsWith(pre)).map(f=>JSON.parse(fs.readFileSync(f)));
for(let i=0;i<3;i++){const f=k=>(R.reduce((a,r)=>a+r[i][k],0)/R.length).toFixed(1);console.log('s'+R[0][i].s,'giants',f('g'),'(min',f('gmin')+')','others',f('o'),'['+f('omin')+'-'+f('omax')+']','86+',f('n86'),'90+',f('n90'),'top',f('top'))}
