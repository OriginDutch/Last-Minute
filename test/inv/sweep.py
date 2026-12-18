import asyncio,re,sys,json
from playwright.async_api import async_playwright
BAD=re.compile(r'NaN|undefined|Infinity|\[object|\bnull\b|£-|-£\s?-')
found={};wide={}
async def scan(pg,label):
    t=await pg.evaluate("(document.querySelector('#app')||document.body).innerText+'\\n'+(document.querySelector('.sheet')?document.querySelector('.sheet').innerText:'')")
    for m in BAD.finditer(t):
        s=t[max(0,m.start()-50):m.end()+30].replace('\n',' ⏎ ')
        found.setdefault(m.group(0),[]);
        if len(found[m.group(0)])<6:found[m.group(0)].append(f'{label}: …{s}…')
    w=await pg.evaluate("[document.documentElement.scrollWidth,window.innerWidth]")
    if w[0]>w[1]+2:wide[label]=w
async def ev(pg,js):return await pg.evaluate("__lm.ev("+json.dumps(js)+")")
async def R(pg):await pg.evaluate("__lm.render()");await pg.wait_for_timeout(60)
async def main(tier,seasons):
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/b2test.html');await scan(pg,'title')
    await pg.click('[data-a=newc]');await pg.wait_for_timeout(300);await scan(pg,'new');await pg.click('[data-a=nstyle][data-x=hustler]');await pg.wait_for_timeout(400);await scan(pg,'new2')
    await ev(pg,f"const Wd=genWorld();linkWorld(Wd);const cid=Wd.clubs.filter(c=>c.t==={tier})[3].id;C=null;newCareer('hustler',cid,Wd,{{}});C.tut=null;save()")
    for s in range(seasons*2):
      await ev(pg,"startWindow();startDay();for(let i=0;i<40&&!D.end;i++)dayStep(1)")
      await ev(pg,"go('day')");
      for tab in ['chats','deals','market','squad','feed']:
        await ev(pg,f"U.tab='{tab}'");await R(pg);await scan(pg,f'day/{tab}')
      for did in (await ev(pg,"D.deals.slice(0,4).map(d=>d.id)")) or []:
        await ev(pg,f"U.sheet={{t:'deal',id:{did}}}");await R(pg);await scan(pg,'deal sheet');await ev(pg,"U.sheet=null")
      for tid in (await ev(pg,"Object.keys(D.threads).slice(0,4)")) or []:
        await ev(pg,f"U.sheet={{t:'thread',id:{json.dumps(tid)}}}");await R(pg);await scan(pg,'thread sheet');await ev(pg,"U.sheet=null")
      await ev(pg,"while(!D.end)dayStep(1);simHalf()")
      await ev(pg,"U.revKey=null;go('season');U.rev=999;U.srev=999");await R(pg);await scan(pg,'season')
      if await ev(pg,"hasCups(C.half)"):await ev(pg,"A.cupview?0:0");await ev(pg,"U.cv={key:cupKey(),n:99,on:true}");await R(pg);await scan(pg,'cups');await ev(pg,"U.cv=null")
      if await ev(pg,"hasEu(C.half)"):
        await ev(pg,"U.ev={key:cupKey(),n:99,on:true,full:true}");await R(pg);await scan(pg,'euro')
        for cid in (await ev(pg,"C.eu[myEuro()]?C.eu[myEuro()].teams.slice(0,36):[]")) or []:
          await ev(pg,f"U.sheet={{t:'club',id:{cid}}}");await R(pg);await scan(pg,'eu club sheet');await ev(pg,"U.sheet=null")
        await ev(pg,"U.ev=null")
      if await ev(pg,"!!(C.half&&C.half.po)"):await ev(pg,"U.po={key:C.id+':'+C.season,st:3,n:9,on:true}");await R(pg);await scan(pg,'playoff');await ev(pg,"U.po=null")
      await ev(pg,"C.strikes=0;verdict();go('verdict')");await R(pg);await scan(pg,'verdict')
      await ev(pg,"if(C.verdict.pending)takeStrike();afterVerdict();go('hub')")
      for tab in ['club','squad','contracts','news','talents','staff','contacts','history']:
        await ev(pg,f"U.hubTab='{tab}'");await R(pg);await scan(pg,f'hub/{tab}')
      for cid in (await ev(pg,"(()=>{const out=[];for(let t=0;t<10;t++)out.push(...leagueOf(t).slice(0,2).map(c=>c.id));return out})()")):
        await ev(pg,f"U.sheet={{t:'club',id:{cid}}}");await R(pg);await scan(pg,'club sheet');await ev(pg,"U.sheet=null")
      for pid in (await ev(pg,"(()=>{const P=Object.values(C.W.players);const out=squad(C.club).slice(0,6).map(p=>p.id);for(let i=0;i<14;i++)out.push(P[Math.floor(Math.random()*P.length)].id);return out})()")):
        await ev(pg,f"U.sheet={{t:'player',pid:{pid}}}");await R(pg);await scan(pg,'player sheet');await ev(pg,"U.sheet=null")
    for v in ['settings','hof','legacy','title']:
      await ev(pg,f"go('{v}')");await R(pg);await scan(pg,v)
    print('tier',tier,'season',await ev(pg,'C.season'),'page errors:',errs[:5] or 'none')
    await b.close()
async def go():
    for t,s in [(0,3),(5,3),(9,3)]:await main(t,s)
    print('SUSPECT TEXT:' if found else 'no suspect text');[print(' ',k,'×',len(v),'\n    '+'\n    '.join(v)) for k,v in found.items()]
    print('TOO WIDE:',wide or 'none')
asyncio.run(go())
