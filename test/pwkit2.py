import asyncio,base64,io,numpy as np
from PIL import Image
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.on('response',lambda r:errs.append('404 '+r.url) if r.status==404 else None)
    await pg.goto('http://localhost:8765/b2test.html')
    for s in ['[data-a=newc]','[data-a=nstyle][data-x=hustler]','[data-a=nclub]']:
      await pg.click(s);await pg.wait_for_timeout(600)
    await pg.evaluate("""__lm.ev("for(const b of ['am','y','p','v'])kitLoad(b)")""");await pg.wait_for_timeout(1500)
    # pixel comparison for p44 red/white
    u=await pg.evaluate("""__lm.ev("kitURL({b:'p',i:44},{col:['#c8102e','#f4f4f0']})")""")
    js=np.array(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')).astype(int)
    exec(open('/home/claude/kit/contact.py').read().split('rng=')[0],globals())
    F=np.array(Image.open('/home/claude/lm/faces/p.webp').convert('RGB'));P=np.array(Image.open('/home/claude/lm/faces/kp.webp'))
    r,c=divmod(44,8);py=paint(F[r*192:(r+1)*192,c*192:(c+1)*192],P[r*192:(r+1)*192,c*192:(c+1)*192],h2('#c8102e'),h2('#f4f4f0')).astype(int)
    d=np.abs(js-py).max(2);m=P[r*192:(r+1)*192,c*192:(c+1)*192,3]>0
    print('js vs python diff in shirt: mean %.1f p99 %d'%(d[m].mean(),np.percentile(d[m],99)))
    # big portraits for several colours
    html=await pg.evaluate("""__lm.ev("(()=>{const cols=[['#c8102e','#f4f4f0'],['#f2c500','#1a1a1a'],['#1b2a4a','#f4f4f0'],['#5b2a86','#f2c500'],['#2e8b3d','#f4f4f0'],['#f4f4f0','#c8102e']];const fs=[{b:'y',i:5},{b:'p',i:100},{b:'v',i:3},{b:'am',i:10},{b:'p',i:44},{b:'y',i:200}];return fs.map((f,k)=>`<div class=face style='display:inline-block;margin:4px;width:120px;height:120px;background-image:url(${kitURL(f,{col:cols[k]})});background-size:100% 100%'></div>`).join('')})()")""")
    await pg.evaluate("h=>{document.body.innerHTML='<div style=\"padding:10px;background:#EDE6DA\">'+h+'</div>'}",html)
    await pg.wait_for_timeout(400);await pg.screenshot(path='/home/claude/shots/k_big.png',clip={'x':0,'y':0,'width':390,'height':280})
    print(errs or 'no errors');await b.close()
asyncio.run(main())
