import asyncio,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/b2test.html');ev=lambda js:pg.evaluate("__lm.ev("+json.dumps(js)+")")
    await ev("const Wd=genWorld();linkWorld(Wd);newCareer('hustler',Wd.clubs.filter(c=>c.t===5)[2].id,Wd,{});C.tut=null;startWindow();startDay();for(let i=0;i<30;i++)dayStep(1);go('day');D.speed=0")
    did=await ev("(()=>{const xa=xiOf(C.club).avg;const p=marketList(null).filter(p=>p.club&&!activeDeal(p.id)&&dealKinds(p).includes('buy')&&!refuses(p)).sort((a,b)=>Math.abs(a.r-xa)-Math.abs(b.r-xa))[0];const d=startBuy(p.id,'buy').d;d.offer.fee=d.min.fee;startHold(d,'club','replace');U.sheet={t:'deal',id:d.id};return d.id})()")
    await pg.evaluate("__lm.render()");await pg.wait_for_timeout(500);await pg.screenshot(path='/home/claude/shots/hold1.png')
    c0=await ev("cashAvail()");await pg.click('[data-a=holdres]');await pg.wait_for_timeout(300);c1=await ev("cashAvail()")
    print('release money: cashAvail up by',c1-c0,'| reserve now',await ev(f"D.deals.find(d=>d.id==={did}).hold.reserve"))
    await pg.screenshot(path='/home/claude/shots/hold2.png')
    await ev("U.sheet=null;U.tab='deals'");await pg.evaluate("__lm.render()");await pg.wait_for_timeout(300)
    print('deal list shows:',await pg.evaluate("(document.body.innerText.match(/On hold[^\\n]*/)||['-'])[0]"))
    await ev(f"U.sheet={{t:'deal',id:{did}}}");await pg.evaluate("__lm.render()");await pg.wait_for_timeout(300)
    await pg.click('[data-a=holdpush]');await pg.wait_for_timeout(400)
    print('after push:',await ev(f"(()=>{{const d=D.deals.find(d=>d.id==={did});return d.stage+'/'+d.turn}})()"))
    await pg.screenshot(path='/home/claude/shots/hold3.png')
    print('errors:',errs or 'none');await b.close()
asyncio.run(main())
