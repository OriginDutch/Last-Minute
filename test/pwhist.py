import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/b2test.html')
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]','[data-a=nclub]']:
      await pg.click(s);await pg.wait_for_timeout(600)
    await pg.evaluate("__lm.ev(\"C.tut=null\")")
    for name,shot in [('Manchester Athletic','h_giant'),(None,'h_mine')]:
      q=f"C.W.clubs.find(x=>x.n==='{name}').id" if name else "C.club"
      await pg.evaluate(f"__lm.ev(\"A.club({q})\")");await pg.wait_for_timeout(1200);await pg.evaluate("__lm.render()");await pg.wait_for_timeout(400)
      await pg.screenshot(path=f'/home/claude/shots/{shot}.png')
      await pg.evaluate("__lm.ev(\"U.sheet=null;U.back=null\");__lm.render()");await pg.wait_for_timeout(300)
    print(errs or 'no errors');await b.close()
asyncio.run(main())
