import asyncio,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append('console:'+m.text) if m.type=='error' else None)
    await pg.goto('http://localhost:8765/b2test.html')
    async def c(s):
      await pg.click(s);await pg.wait_for_timeout(600)
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]']:await c(s)
    await c('[data-a=nclub]')
    await pg.evaluate("__lm.ev(\"C.tut=null\");__lm.render()");await pg.wait_for_timeout(300)
    await pg.evaluate("__lm.ev(\"U.hubTab='squad'\");__lm.render()");await pg.wait_for_timeout(1500)
    await pg.evaluate("__lm.render()");await pg.wait_for_timeout(500)
    await pg.screenshot(path='/home/claude/shots/k_squad.png')
    info=await pg.evaluate("""__lm.ev("({kits:document.querySelectorAll('.face[style*=\\"data:image\\"]').length,faces:document.querySelectorAll('.face').length,club:my().n,col:my().col})")""")
    print(info)
    # pixel check vs python: render one face with a fixed colour
    px=await pg.evaluate("""__lm.ev("(()=>{const u=kitURL({b:'p',i:44},{col:['#c8102e','#f4f4f0']});return u?u.length:0})()")""")
    print('kitURL len',px)
    print(errs or 'no errors')
    await b.close()
asyncio.run(main())
