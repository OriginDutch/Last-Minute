import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);pg=await ctx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/b2old.html')
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]','[data-a=nclub]']:
      await pg.click(s);await pg.wait_for_timeout(500)
    await pg.evaluate("__lm.ev('save()')")
    await pg.goto('http://localhost:8765/b2test.html');await pg.wait_for_timeout(1500)
    txt=await pg.evaluate("document.body.innerText.slice(0,400)")
    print(txt.replace('\n',' | ')[:300]);print(errs or 'no errors')
    await pg.screenshot(path='/home/claude/shots/oldsave.png')
    await b.close()
asyncio.run(main())
