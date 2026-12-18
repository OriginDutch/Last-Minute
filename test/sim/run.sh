#!/bin/bash
# usage: run.sh tag  (uses /home/claude/cmp/$tag.js)
T=$1; cd /home/claude/cmp; rm -f r_${T}_*.json q_${T}_*.json
for k in 1 2 3 4; do echo "timeout 300 node w5.js /home/claude/cmp/$T.js > r_${T}_$k.json"; echo "timeout 300 node pl2.js /home/claude/cmp/$T.js > q_${T}_$k.json"; done | xargs -P 2 -I{} sh -c "{}"
node -e "
const N=['Premier League','Championship','FL1','FL2','National League','NL2','Regional 1','Regional 2','Regional 3','Regional 4'];
const R=[1,2,3,4].map(k=>JSON.parse(require('fs').readFileSync('r_${T}_'+k+'.json')));
N.forEach((n,t)=>console.log(n.padEnd(16),[0,1,2].map(i=>{const f=k=>R.reduce((a,r)=>a+r[i].T[t][k],0)/4;return (f('xi').toFixed(1)+' ['+f('mn').toFixed(0)+'-'+f('mx').toFixed(0)+'] '+f('cash').toFixed(2)+(f('neg')>=.5?' b'+f('neg').toFixed(0):'')).padEnd(26)}).join('')))"
node agg.js q_${T}_
