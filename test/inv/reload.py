import asyncio,json,re
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);ctx=await b.new_context(viewport={'width':390,'height':844});pg=await ctx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/b2test.html');ev=lambda js:pg.evaluate("__lm.ev("+json.dumps(js)+")")
    await ev("const Wd=genWorld();linkWorld(Wd);newCareer('hustler',Wd.clubs.filter(c=>c.t===0).sort((a,b)=>b.off-a.off)[0].id,Wd,{});C.tut=null")
    for i in range(4):await ev("startWindow();startDay();while(!D.end)dayStep(1);simHalf();C.strikes=0;verdict();if(C.verdict.pending)takeStrike();afterVerdict()")
    # stop mid-window too: save during a transfer day
    await ev("startWindow();startDay();for(let i=0;i<30;i++)dayStep(1);go('day');save()")
    before=await ev("JSON.stringify({s:C.season,club:C.club,cash:Math.round(my().cash),euh:Object.keys(C.W.euh||{}).length,vs:(C.euVs||[]).length,deals:D.deals.length,t:D.t,players:Object.keys(C.W.players).length})")
    size=await pg.evaluate("Object.keys(localStorage).map(k=>k+':'+localStorage.getItem(k).length).join(' ')")
    await pg.reload();await pg.wait_for_timeout(800)
    await pg.click('[data-a=cont]');await pg.wait_for_timeout(800)
    after=await ev("JSON.stringify({s:C.season,club:C.club,cash:Math.round(my().cash),euh:Object.keys(C.W.euh||{}).length,vs:(C.euVs||[]).length,deals:D?D.deals.length:-1,t:D?D.t:-1,players:Object.keys(C.W.players).length})")
    view=await ev("U.view")
    print('before',before);print('after ',after,'| view',view,'| same:',before==after);print('storage',size)
    # play on after reload: finish the window and two more halves, then open sheets
    await ev("while(!D.end)dayStep(1);simHalf();C.strikes=0;verdict();if(C.verdict.pending)takeStrike();afterVerdict()")
    for i in range(2):await ev("startWindow();startDay();while(!D.end)dayStep(1);simHalf();C.strikes=0;verdict();if(C.verdict.pending)takeStrike();afterVerdict()")
    ids=await ev("Object.keys(C.W.euh||{}).slice(0,10).map(Number)")
    for cid in ids:await ev(f"U.sheet={{t:'club',id:{cid}}}");await pg.evaluate("__lm.render()")
    t=await pg.evaluate("document.body.innerText");print('NaN/undefined after reload+play:',bool(re.search(r'NaN|undefined',t)),'| season now',await ev('C.season'),'| errors',errs or 'none')
    await b.close()
asyncio.run(main())
