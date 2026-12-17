import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':1440,'height':900});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file:///home/claude/lm/b2test.html')
    async def c(s):
      await pg.click(s);await pg.wait_for_timeout(500)
    await pg.screenshot(path='/home/claude/shots/d0_title.png')
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]','[data-a=nclub]']:await c(s)
    await pg.screenshot(path='/home/claude/shots/d1_hub.png')
    await c('[data-a=window]')
    await pg.screenshot(path='/home/claude/shots/d2_pre.png')
    await c('[data-a=startday]')
    await pg.evaluate("__lm.ev('for(let i=0;i<40;i++)dayStep(10)');__lm.render()")
    await pg.wait_for_timeout(600)
    await pg.screenshot(path='/home/claude/shots/d3_day.png')
    await pg.keyboard.press('3');await pg.wait_for_timeout(300)
    el=await pg.query_selector('.pane.mid [data-a=pl]')
    if el: await el.click();await pg.wait_for_timeout(500)
    await pg.screenshot(path='/home/claude/shots/d4_sheet.png')
    await pg.keyboard.press('Escape');await pg.wait_for_timeout(300)
    print('sheet open after esc:',await pg.evaluate("!!document.querySelector('#ov .sheet')"),'speed',await pg.evaluate("__lm.D.speed"))
    print(errs or 'no errors')
    await b.close()
asyncio.run(main())
