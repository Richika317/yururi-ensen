import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':1800,'height':1460}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:300]) if 'style' not in str(e) else None)
    await pg.route('**/fonts.g*',lambda r:r.abort())
    await pg.add_init_script("window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>window._stop?0:window._raf(f)")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); await pg.evaluate("_stop=1")
    await pg.evaluate("""(()=>{document.body.innerHTML='';document.body.style.cssText='overflow:auto;background:#dfe9e4;display:flex;flex-wrap:wrap;gap:0;align-content:flex-start';const Z=G.Z;const add=(u,h)=>{const i=new Image;i.src=u;i.style.height=h+'px';document.body.append(i)};
      Z.L.unshift([{skin:0,hair:0,hc:0,bd:0,ns:3,fc:2,top:'t12',bottom:'b7',shoes:'s5',hat:'h1'},.5]);const C=Object.values(G.SH).filter(s=>s.c).map((s,i)=>[s.c.L,i%2?.4:-.3]);for(const[n,ry]of [...Z.L,...C])add(Z.ch(n,ry),365)
      for(let h=0;h<6;h++)add(Z.ch({skin:1,hair:h,hc:1,top:'t0',bottom:'b0',shoes:'s0',bd:h%4,ns:h%5,fc:h%4},.5),365)})()""")
    await pg.wait_for_timeout(800); await pg.screenshot(path='ppl.png')
    await b.close()
asyncio.run(main())
