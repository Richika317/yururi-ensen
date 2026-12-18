import asyncio,sys,time
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':1000,'height':700}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:500])); pg.on('console',lambda m:print('C',m.text[:900]) if m.type in('error','warning') and 'ERR_FAILED' not in m.text and 'GPU stall' not in m.text and 'Fetch' not in m.text else None)
    await pg.route('**/fonts.g*',lambda r:r.abort())
    await pg.add_init_script("window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>window._stop?0:window._raf(f)")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); await pg.evaluate("_stop=1"); ev=pg.evaluate
    await ev("G.start(true);G.ui.close();document.querySelector('#talk button')&&0;document.querySelector('#talk').hidden=true;document.querySelector('#hud').style.opacity=0")
    V={'sea':('sea',600,30,14,14),'city':('city',1230,30,14,14),'farm':('farm',660,30,14,14),'snow':('snow',700,30,14,14),'seaz':('sea',600,10.5,14,12.5),'close':('sea',600,5,12,11.6),'pier':('sea',600,9,18,21),'farmz':('farm',960,10,20,17),'cityz':('city',1250,10.5,11,13),'snowz':('snow',600,10.5,11,13),'shop':('wcity',800,10.5,5,7),'home':('home',800,10.5,5,5),'tackle':('tackle',600,10.5,7,7),'cafe':('cafe',700,10.5,7,8),'yuki':('yuki',700,10.5,7,8),'casino':('casino',1200,10.5,5,8),'wood':('wood',700,10.5,7,8),'neko':('neko',1200,10.5,7,8),'tower':('snow',600,9,21,10),'mill':('farm',600,9,8,12),'onsen':('snow',1100,8,8,19)}
    for k in (sys.argv[1:] or V):
      m,t,z,x,y=V[k]; t0=time.time()
      r=await ev(f"(()=>{{const q=performance.now();G.S.so=1;G.S.min={t};G.loadMap('{m}');const bt=performance.now()-q;G.setZ({z});G.P.x={x};G.P.z={y};for(let i=0;i<120;i++)G.step(.03);G.light();G.R.shadowMap.needsUpdate=true;G.draw();return [bt|0,G.R.info.render.triangles,G.R.info.render.calls]}})()")
      await pg.screenshot(path=f'v_{k}.png'); print(k,r)
    await b.close()
asyncio.run(main())
