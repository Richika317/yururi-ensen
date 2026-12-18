import asyncio
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':420,'height':420}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:400]))
    await pg.route('**/fonts.g*',lambda r:r.abort())
    await pg.add_init_script("window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>window._stop&&String(f).includes('step(dt)')?0:window._raf(f)")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); ev=pg.evaluate; await ev("_stop=1")
    await pg.click('#b2');await pg.wait_for_timeout(400);await pg.click('[data-a=x]');await pg.wait_for_timeout(900);await pg.click('#talk button');await pg.click('#talk button')
    await ev("G.S.min=700;G.loadMap('farm');G.setZ(3.2);G.P.x=14;G.P.z=18;for(let i=0;i<20;i++)G.step(1/60)")
    await ev("window.setTimeout=()=>0;window.q={d:G.W.bugs[0].d,x:14,z:18.9,G:G.W.bugs[0].G,m:G.W.bugs[0].m};G.swing(q)")
    o=Image.new('RGB',(2940,420))
    for i in range(7):
      await ev("for(let i=0;i<6;i++)G.step(1/60);G.R.shadowMap.needsUpdate=true;G.draw()"); await pg.screenshot(path='t.png'); o.paste(Image.open('t.png').convert('RGB'),(i*420,0))
    o.save('sw.png'); await b.close()
asyncio.run(main())
