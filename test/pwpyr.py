import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/b2test.html')
    await pg.click('[data-a=newc]');await pg.wait_for_timeout(500)
    await pg.click('[data-a=nstyle][data-x=hustler]');await pg.wait_for_timeout(800)
    await pg.screenshot(path='/home/claude/shots/pyr_pick.png')
    await pg.click('[data-a=nclub]');await pg.wait_for_timeout(800)
    await pg.evaluate("__lm.ev(\"C.tut=null;U.hubTab='club'\");__lm.render()");await pg.wait_for_timeout(1500);await pg.evaluate("__lm.render()");await pg.wait_for_timeout(400)
    await pg.screenshot(path='/home/claude/shots/pyr_hub.png',full_page=True)
    info=await pg.evaluate("__lm.ev('({tiers:TIERS.map((t,i)=>t.n+\":\"+leagueOf(i).length).join(\", \"),me:my().n+\" \"+TIERS[my().t].n,players:Object.keys(C.W.players).length})')")
    print(info)
    # sim one whole season fast via engine and look at the table + playoffs
    await pg.evaluate("__lm.ev('for(let k=0;k<2;k++){startWindow();startDay();while(!D.end)dayStep(1);simHalf();verdict();if(C.verdict.pending)takeStrike();if(k===0)afterVerdict()}')")
    po=await pg.evaluate("__lm.ev('JSON.stringify(Object.fromEntries(Object.entries(C.po||{}).slice(0,3).map(([t,x])=>[TIERS[t].n,{final:club(x.final.a).n+\" \"+x.final.score.join(\"-\")+(x.final.pens?\" (pens) \":\" \")+club(x.final.b).n,win:club(x.win).n}])))')")
    print(po)
    await pg.evaluate("__lm.ev(\"U.hubTab='club'\");__lm.render()");await pg.wait_for_timeout(600)
    await pg.screenshot(path='/home/claude/shots/pyr_table.png',full_page=True)
    print(errs or 'no errors');await b.close()
asyncio.run(main())
