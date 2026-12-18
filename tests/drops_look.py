import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':900,'height':640}); pg.on('pageerror',lambda e:print('ERR',str(e)[:300])); ev=pg.evaluate
    await pg.route('**/fonts.g*',lambda r:r.abort()); await pg.add_init_script("window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>window._stop?0:window._raf(f)")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); await ev("_stop=1"); await ev("G.start(true);G.ui.close();document.querySelector('#talk').hidden=true")
    await ev("(()=>{G.S.min=660;G.loadMap('sea');G.setZ(4.6);G.P.x=14;G.P.z=12.6;['tai','t1','rod2','apple','neri','net','t5','bkab','h1'].forEach(k=>{G.stow(k,k=='neri'?9:1);G.dropItem(G.S.inv.find(e=>e.id==k));G.P.a+=.5});for(let i=0;i<40;i++)G.step(1/60);G.R.shadowMap.needsUpdate=true;G.draw()})()"); print(await ev("JSON.stringify(G.S.dr.map(o=>[o.i,o.x,o.z]))")); await pg.screenshot(path='dv.png'); await b.close()
asyncio.run(main())
