import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/b2test.html')
    async def c(s):
      await pg.click(s);await pg.wait_for_timeout(500)
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]']:await c(s)
    names=lambda:pg.evaluate("[...document.querySelectorAll('[data-a=nclub] b')].map(e=>e.textContent)")
    seen=[]
    for k in range(5):
      n=await names();print(k,n);seen+=n
      if k<4:await c('[data-a=nreroll]')
    print('unique in first 4 rolls:',len(set(seen[:12])))
    await pg.screenshot(path='/home/claude/shots/pick3.png',full_page=True)
    await c('[data-a=nall]');print('all:',len(await names()))
    await pg.screenshot(path='/home/claude/shots/pickall.png',full_page=True)
    await c('[data-a=nall]');print('back to:',len(await names()))
    await c('[data-a=nclub]');print('hub:',await pg.evaluate("__lm.ev('my().n')"))
    print(errs or 'no errors');await b.close()
asyncio.run(main())
