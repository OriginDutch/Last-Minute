import asyncio
from playwright.async_api import async_playwright
async def run(b,vw,vh,tag):
    pg=await b.new_page(viewport={'width':vw,'height':vh},device_scale_factor=2);errs=[];reqs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:reqs.append(r.url))
    await pg.goto('http://localhost:8765/b2test.html')
    await pg.click('[data-a=newc]');await pg.wait_for_timeout(400)
    await pg.click('[data-a=nstyle][data-x=hustler]');await pg.wait_for_timeout(600)
    await pg.evaluate("__lm.ev(\"const Wd=U.nWorld;const cid=Wd.clubs.filter(c=>c.t===0).sort((a,b)=>b.off-a.off)[0].id;C=null;newCareer('hustler',cid,Wd,{});C.tut=null;save()\")")
    await pg.evaluate("__lm.ev('for(let i=0;i<2;i++){startWindow();startDay();while(!D.end)dayStep(1);simHalf();C.strikes=0;verdict();if(C.verdict.pending)takeStrike();afterVerdict()}')")
    await pg.evaluate("__lm.ev('startWindow();startDay();while(!D.end)dayStep(1);simHalf()')")
    await pg.evaluate("__lm.ev(\"U.revKey=null;U.srev=0;go('season')\")");await pg.wait_for_timeout(700)
    await pg.evaluate("__lm.ev('U.rev=999;U.srev=999');__lm.render()");await pg.wait_for_timeout(500)
    a=await pg.evaluate("document.querySelector('.cta button').dataset.a")
    await pg.click('.cta button');await pg.wait_for_timeout(600)
    if a=='cupview':
      await pg.click('[data-a=cupskip]');await pg.wait_for_timeout(700);await pg.click('.cta button');await pg.wait_for_timeout(600)
    await pg.click('[data-a=euskip]');await pg.wait_for_timeout(900)
    # most-met opponent if any, else first foreign club in a match card
    x=await pg.evaluate("__lm.ev('(()=>{const n={};for(const m of C.euVs||[])if(isEu(m.o))n[m.o]=(n[m.o]||0)+1;const k=Object.keys(n).sort((a,b)=>n[b]-n[a])[0];return k||0})()')")
    el=pg.locator('.card [data-a=club]').filter(has_not=pg.locator(f'[data-x="{0}"]'))
    card=await pg.evaluate("[...document.querySelectorAll('.card span[data-a=club]')].map(e=>+e.dataset.x).find(v=>v>=100000)")
    await pg.click(f'.card span[data-a=club][data-x="{card}"]');await pg.wait_for_timeout(700)
    t1=await pg.evaluate("document.querySelector('.sheet h3').textContent");await pg.screenshot(path=f'/home/claude/shots/eucl_{tag}_card.png')
    await pg.evaluate("__lm.ev('U.sheet=null');__lm.render()");await pg.wait_for_timeout(300)
    row=await pg.evaluate("[...document.querySelectorAll('tr[data-a=club]')].map(e=>+e.dataset.x).find(v=>v>=100000)")
    await pg.click(f'tr[data-a=club][data-x="{row}"]');await pg.wait_for_timeout(700);t2=await pg.evaluate("document.querySelector('.sheet h3').textContent")
    await pg.evaluate(f"__lm.ev('U.sheet={{t:\"club\",id:{x or row}}}');__lm.render()");await pg.wait_for_timeout(900)
    await pg.screenshot(path=f'/home/claude/shots/eucl_{tag}_page.png',full_page=False)
    body=await pg.evaluate("document.querySelector('.sh-b')&&document.querySelector('.sh-b').scrollHeight")
    await pg.evaluate("const b=document.querySelector('.sh-b');if(b)b.scrollTop=9999");await pg.wait_for_timeout(300);await pg.screenshot(path=f'/home/claude/shots/eucl_{tag}_page2.png')
    # English club in the table still opens the normal sheet
    eng=await pg.evaluate("[...document.querySelectorAll('tr[data-a=club]')].map(e=>+e.dataset.x).find(v=>v<100000)")
    print(tag,'card->',t1,'| row->',t2,'| met',x,'| eng row',eng,'| 2x loaded',any('crestE2x' in r for r in reqs),'|',errs or 'no errors')
    await pg.close()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    await run(b,390,844,'m');await run(b,1280,900,'d');await b.close()
asyncio.run(main())
