import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/b2test.html')
    async def c(s,w=600):
      await pg.click(s);await pg.wait_for_timeout(w)
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]','[data-a=nclub]']:await c(s)
    await pg.evaluate("__lm.ev(\"C.tut=null;U.hubTab='club'\");__lm.render()");await pg.wait_for_timeout(400)
    # league table entry
    rid=await pg.evaluate("__lm.ev('C.W.clubs.find(x=>x.t===5&&x.id!==C.club&&x.rv&&x.rv.length).id')")
    await pg.evaluate(f"__lm.ev(\"A.club({rid})\")");await pg.wait_for_timeout(1500);await pg.evaluate("__lm.render()");await pg.wait_for_timeout(500)
    await pg.screenshot(path='/home/claude/shots/club1.png')
    await pg.evaluate("document.querySelector('.sh-b').scrollTop=900");await pg.wait_for_timeout(300)
    await pg.screenshot(path='/home/claude/shots/club2.png')
    # tap a squad player -> player sheet -> club link -> back
    await c('.sh-b [data-a=pl]');print('player sheet:',await pg.evaluate("__lm.ev('U.sheet.t')"))
    await c('.sh-b [data-a=club]');print('via player club link:',await pg.evaluate("__lm.ev('U.sheet.t+\" \"+U.sheet.id')"))
    await c('.sh-h [data-a=close]');print('after close:',await pg.evaluate("__lm.ev('U.sheet&&U.sheet.t')"))
    await c('.sh-h [data-a=close]');print('after close 2:',await pg.evaluate("__lm.ev('U.sheet&&U.sheet.t')"))
    # league table tap
    n=await pg.locator('tr.tap').count();print('table rows tappable',n)
    if n: 
      await c('tr.tap >> nth=3');print('table tap ->',await pg.evaluate("__lm.ev('U.sheet&&U.sheet.t')"))
    print(errs or 'no errors');await b.close()
asyncio.run(main())
