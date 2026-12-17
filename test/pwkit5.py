import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844})
    await pg.goto('http://localhost:8765/b2test.html')
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]','[data-a=nclub]']:
      await pg.click(s);await pg.wait_for_timeout(600)
    await pg.evaluate("""__lm.ev("for(const b of ['am','y','p','v'])kitLoad(b)")""");await pg.wait_for_timeout(2500)
    r=await pg.evaluate("""__lm.ev("(()=>{const o={gl:kglInit(),renderer:KGL.gl&&KGL.gl.getParameter(KGL.gl.RENDERER)};KIT.cache.clear();let t=performance.now();kitURL({b:'p',i:0},{col:['#c8102e','#f4f4f0']});o.first=performance.now()-t;t=performance.now();for(let i=1;i<51;i++)kitURL({b:'p',i:i*3},{col:['#c8102e','#f4f4f0']});o.per=(performance.now()-t)/50;t=performance.now();for(let i=1;i<51;i++)kitCPU({b:'p',i:i*3},[200,16,46],[244,244,240],2.2);o.cpu=(performance.now()-t)/50;return o})()")""")
    print(r);await b.close()
asyncio.run(main())
