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
    await pg.evaluate("__lm.ev('META.lp=300;META.perks.t_ego=1;META.perks.rep=1');__lm.render()")
    await c('[data-a=view][data-x=legacy]')
    await pg.screenshot(path='/home/claude/shots/w_legacy.png',full_page=True)
    if await pg.query_selector('[data-a=perkoff]'):await c('[data-a=perkoff]')
    await pg.goto('file:///home/claude/lm/b2test.html');await pg.wait_for_timeout(500)
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]','[data-a=nclub]']:await c(s)
    await pg.evaluate("__lm.ev('C.tp=6');__lm.U.hubTab='talents';__lm.render()")
    await pg.wait_for_timeout(400)
    await c('[data-a=tal][data-x=shark]');await c('[data-a=taloff][data-x=shark]')
    await pg.screenshot(path='/home/claude/shots/x_talents.png',full_page=True)
    print(errs or 'no errors')
    await b.close()
asyncio.run(main())
