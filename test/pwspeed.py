import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844})
    await pg.goto('http://localhost:8765/b2test.html')
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]','[data-a=nclub]']:
      await pg.click(s);await pg.wait_for_timeout(600)
    cdp=await pg.context.new_cdp_session(pg);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    r=await pg.evaluate("""__lm.ev("(()=>{const T={};let t=performance.now();const L=k=>{const n=performance.now();T[k]=Math.round(n-t);t=n};startWindow();L('startWindow');startDay();L('startDay');let n=0,mx=0;while(!D.end){const a=performance.now();dayStep(1);mx=Math.max(mx,performance.now()-a);n++}L('wholeDay');T.ticks=n;T.worstTick=Math.round(mx);simHalf();L('simHalf');verdict();afterVerdict();L('verdict');T.saveKB=Math.round(JSON.stringify(C).length/1024);let s=performance.now();save();T.saveMs=Math.round(performance.now()-s);return T})()")""")
    print(r)
    await pg.evaluate("__lm.ev(\"U.hubTab='squad'\");__lm.render()")
    t=await pg.evaluate("(()=>{const a=performance.now();__lm.render();return Math.round(performance.now()-a)})()");print('render squad ms',t)
    await b.close()
asyncio.run(main())
