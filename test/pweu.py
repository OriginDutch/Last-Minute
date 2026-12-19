import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/b2test.html')
    await pg.click('[data-a=newc]');await pg.wait_for_timeout(400)
    await pg.click('[data-a=nstyle][data-x=hustler]');await pg.wait_for_timeout(600)
    await pg.evaluate("__lm.ev(\"const Wd=U.nWorld;const cid=Wd.clubs.filter(c=>c.t===0).sort((a,b)=>b.off-a.off)[0].id;C=null;newCareer('hustler',cid,Wd,{});C.tut=null;save()\")")
    await pg.evaluate("__lm.ev('startWindow();startDay();while(!D.end)dayStep(1);simHalf()')")
    print('half1 eu',await pg.evaluate("__lm.ev('C.half.eu.length+\" cups \"+C.half.cups.length+\" \"+my().n')"))
    await pg.evaluate("__lm.ev(\"U.revKey=null;U.srev=0;go('season')\")");await pg.wait_for_timeout(700)
    await pg.evaluate("__lm.ev('U.rev=999;U.srev=999');__lm.render()");await pg.wait_for_timeout(500)
    a=await pg.evaluate("document.querySelector('.cta button').dataset.a");print('season cta',a)
    await pg.click('.cta button');await pg.wait_for_timeout(600)
    if a=='cupview':
      await pg.click('[data-a=cupskip]');await pg.wait_for_timeout(700);await pg.click('.cta button');await pg.wait_for_timeout(600)
    await pg.wait_for_timeout(3000);await pg.screenshot(path='/home/claude/shots/eu_1.png')
    await pg.click('[data-a=euskip]');await pg.wait_for_timeout(800)
    await pg.screenshot(path='/home/claude/shots/eu_2.png',full_page=True)
    print('eu cta',await pg.evaluate("document.querySelector('.cta button').dataset.a"))
    await pg.click('.cta button');await pg.wait_for_timeout(700)
    await pg.evaluate("__lm.ev('if(C.verdict&&C.verdict.pending)takeStrike();afterVerdict();startWindow();startDay();while(!D.end)dayStep(1);simHalf()')")
    n2=await pg.evaluate("__lm.ev('C.half.eu.length')");print('half2 eu',n2)
    if not n2:print('(out of Europe after the league phase: no European screen in half 2)');print(errs or 'no errors');await b.close();return
    await pg.evaluate("__lm.ev(\"U.revKey=null;U.srev=0;go('season')\")");await pg.wait_for_timeout(700)
    await pg.evaluate("__lm.ev('U.rev=999;U.srev=999');__lm.render()");await pg.wait_for_timeout(500)
    a=await pg.evaluate("document.querySelector('.cta button').dataset.a");print('season cta',a)
    await pg.click('.cta button');await pg.wait_for_timeout(600)
    if a=='cupview':
      await pg.click('[data-a=cupskip]');await pg.wait_for_timeout(700);await pg.screenshot(path='/home/claude/shots/eu_cup2.png',full_page=True);await pg.click('.cta button');await pg.wait_for_timeout(600)
    await pg.click('[data-a=euskip]');await pg.wait_for_timeout(800)
    await pg.screenshot(path='/home/claude/shots/eu_3.png',full_page=True)
    print(errs or 'no errors');await b.close()
asyncio.run(main())
