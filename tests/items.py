import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':1500,'height':1000}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:400]))
    await pg.route('**/fonts.g*',lambda r:r.abort()); await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000)
    await pg.evaluate("""(()=>{document.body.innerHTML='';document.body.style.cssText='overflow:auto;background:#fffdf6;display:flex;flex-wrap:wrap;gap:4px;align-content:flex-start';const Z=G.Z;const add=u=>{const i=new Image;i.src=u;i.style.height='200px';document.body.append(i)};
      for(const[n,ry]of Z.L)add(Z.ch(n,ry));for(const id of Object.keys(G.IT)){const i=new Image;i.src=Z.icon(id);i.style.height='74px';document.body.append(i)}for(const id of Z.fu){const i=new Image;i.src=Z.th(id);i.style.height='92px';document.body.append(i)}})()""")
    await pg.wait_for_timeout(800); await pg.screenshot(path='zoo.png')
    await b.close()
asyncio.run(main())
