import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file:///home/claude/lm/b2test.html')
    async def c(s):
      await pg.click(s);await pg.wait_for_timeout(500)
    # make a career first
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]']:await c(s)
    await pg.screenshot(path='/home/claude/shots/g0_new.png',full_page=True)
    await c('[data-a=nclub]')
    await pg.screenshot(path='/home/claude/shots/g1_tut.png')
    club=await pg.evaluate("__lm.ev('my().n')")
    await pg.goto('file:///home/claude/lm/b2test.html');await pg.wait_for_timeout(500)
    await c('[data-a=daily]')
    await pg.screenshot(path='/home/claude/shots/g2_daily.png')
    await pg.evaluate("__lm.ev('D.t=1379');__lm.D.speed=8");await pg.wait_for_timeout(2500)
    await pg.screenshot(path='/home/claude/shots/g3_dailyres.png',full_page=True)
    await c('[data-a=dailydone]')
    club2=await pg.evaluate("__lm.ev('C&&my().n')")
    await pg.screenshot(path='/home/claude/shots/g4_title.png')
    print('career kept',club==club2,club,club2);print(errs or 'no errors')
    await b.close()
asyncio.run(main())
