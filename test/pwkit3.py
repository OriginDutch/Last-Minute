import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844})
    cdp=await pg.context.new_cdp_session(pg);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    await pg.goto('http://localhost:8765/b2test.html')
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]','[data-a=nclub]']:
      await pg.click(s);await pg.wait_for_timeout(600)
    await pg.evaluate("""__lm.ev("for(const b of ['am','y','p','v'])kitLoad(b)")""");await pg.wait_for_timeout(2500)
    t=await pg.evaluate("""__lm.ev("(()=>{KIT.cache.clear();const t0=performance.now();for(let i=0;i<50;i++)kitURL({b:'p',i:i*3},{col:['#c8102e','#f4f4f0']});return performance.now()-t0})()")""")
    print('50 new kits, 4x CPU throttle: %.0f ms (%.1f ms each)'%(t,t/50))
    await b.close()
asyncio.run(main())
