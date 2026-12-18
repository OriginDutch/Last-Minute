import asyncio,sys
from playwright.async_api import async_playwright
SEED=int(sys.argv[1]) if len(sys.argv)>1 else 0
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/b2test.html')
    await pg.click('[data-a=newc]');await pg.wait_for_timeout(400)
    await pg.click('[data-a=nstyle][data-x=hustler]');await pg.wait_for_timeout(600)
    await pg.click('[data-a=nclub]');await pg.wait_for_timeout(600)
    await pg.evaluate("__lm.ev(\"C.tut=null\")")
    await pg.evaluate("__lm.ev('startWindow();startDay();while(!D.end)dayStep(1);simHalf();verdict();if(C.verdict.pending)takeStrike();afterVerdict();startWindow();startDay();while(!D.end)dayStep(1);simHalf()')")
    r=await pg.evaluate("""__lm.ev('(()=>{const t=my().t;const tb=sortTable(C.W.tables[t]);const me=C.W.tables[t].find(r=>r.id===C.club);const tgt=tb[%d];if(tgt.id!==C.club){me.pts=tgt.pts;me.gf=tgt.gf+1;me.ga=tgt.ga}runPlayoffs();C.half.po=C.po[t];C.half.pos=posOf(C.club);C.half.news=storyHalf(my(),C.half.matches,C.half.inc,C.half.dev).news;return JSON.stringify({pos:C.half.pos,seeds:C.half.po.seeds.includes(C.club),win:C.half.po.win===C.club,semis:C.half.po.semis.map(s=>[s.leg1,s.leg2,s.pens,s.pk]),fin:C.half.po.final})})()')""" % (2+SEED%4))
    print(r)
    await pg.evaluate("__lm.ev(\"U.revKey=null;U.srev=0;go('season')\")");await pg.wait_for_timeout(700)
    await pg.click('[data-a=revskip]');await pg.wait_for_timeout(300)
    await pg.evaluate("__lm.ev('U.srev=999');__lm.render()");await pg.wait_for_timeout(300)
    await pg.screenshot(path=f'/home/claude/shots/po_season{SEED}.png',full_page=True)
    await pg.wait_for_timeout(500);await pg.click('[data-a=poview]');await pg.wait_for_timeout(700)
    await pg.screenshot(path=f'/home/claude/shots/po_0_{SEED}.png')
    await pg.click('[data-a=ponext]');await pg.wait_for_timeout(1900)
    await pg.screenshot(path=f'/home/claude/shots/po_1a_{SEED}.png')
    await pg.wait_for_timeout(2800)
    await pg.screenshot(path=f'/home/claude/shots/po_1b_{SEED}.png')
    await pg.click('[data-a=ponext]');await pg.wait_for_timeout(4500)
    await pg.screenshot(path=f'/home/claude/shots/po_2_{SEED}.png',full_page=True)
    await pg.click('[data-a=ponext]');await pg.wait_for_timeout(3800)
    await pg.screenshot(path=f'/home/claude/shots/po_3_{SEED}.png',full_page=True)
    await pg.click('[data-a=verdict]');await pg.wait_for_timeout(500)
    await pg.screenshot(path=f'/home/claude/shots/po_v_{SEED}.png',full_page=True)
    print(errs or 'no errors');await b.close()
asyncio.run(main())
