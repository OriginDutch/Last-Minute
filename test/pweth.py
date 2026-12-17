import asyncio,json
from playwright.async_api import async_playwright
JS=r"""(()=>{const W=C.W,out={tiers:{},faces:{}};for(const k in W.players){const p=W.players[k];if(!p.club)continue;const t=club(p.club).t;
 const o=out.tiers[t]||(out.tiers[t]={n:0,home:0});o.n++;if(p.o===0||p.o===5)o.home++;
 const f=faceRaw(p);const e=ETH[f.b][f.i];const g=p.o===0?'British':p.o===25||p.o===26?'JapKor':p.o===8||p.o===17||p.o===21?'WestAfr':p.o===4?'Italian':'other';
 const q=out.faces[g]||(out.faces[g]={});q[e]=(q[e]||0)+1}
 for(const t in out.tiers)out.tiers[t]=Math.round(out.tiers[t].home/out.tiers[t].n*100)+'%';return out})()"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/b2test.html')
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]','[data-a=nclub]']:
      await pg.click(s);await pg.wait_for_timeout(600)
    r=await pg.evaluate("s=>__lm.ev(s)",JS);print(json.dumps(r,indent=0))
    await pg.evaluate("__lm.ev(\"C.tut=null;U.hubTab='squad'\");__lm.render()");await pg.wait_for_timeout(1500);await pg.evaluate("__lm.render()");await pg.wait_for_timeout(500)
    await pg.screenshot(path='/home/claude/shots/eth_squad.png',full_page=True)
    print(errs or 'no errors');await b.close()
asyncio.run(main())
