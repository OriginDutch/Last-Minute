import asyncio,sys
from playwright.async_api import async_playwright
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
    # play until a half where I have cup matches, up to 6 halves
    for k in range(8):
      await pg.evaluate("__lm.ev('startWindow();startDay();while(!D.end)dayStep(1);simHalf()')")
      n=await pg.evaluate("__lm.ev('(C.half.cups||[]).length')")
      if n>=2: break
      await pg.evaluate("__lm.ev('C.strikes=0;verdict();if(C.verdict.pending)takeStrike();afterVerdict()')")
    print('half',await pg.evaluate("__lm.ev('C.season+\"/\"+C.half.half')"),'my cup games',n)
    await pg.evaluate("__lm.ev(\"U.revKey=null;U.srev=0;go('season')\")");await pg.wait_for_timeout(700)
    await pg.evaluate("__lm.ev('U.rev=999;U.srev=999');__lm.render()");await pg.wait_for_timeout(500)
    await pg.click('[data-a=cupview]');await pg.wait_for_timeout(2000)
    await pg.screenshot(path='/home/claude/shots/cup_1.png')
    await pg.wait_for_timeout(1500*n+1500)
    await pg.screenshot(path='/home/claude/shots/cup_2.png',full_page=True)
    nxt=await pg.evaluate("document.querySelector('.cta button').dataset.a")
    print('next',nxt)
    await pg.click('.cta button');await pg.wait_for_timeout(800)
    await pg.screenshot(path='/home/claude/shots/cup_3.png',full_page=True)
    # club page history of a giant
    await pg.evaluate("__lm.ev(\"C.verdict||(verdict());\")")
    print(errs or 'no errors');await b.close()
asyncio.run(main())
