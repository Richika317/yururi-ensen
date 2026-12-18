import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    for js in ["localStorage.setItem('yururi-q','0')","localStorage.setItem('yururi-q','1')"]:
      c=await b.new_context(viewport={'width':390,'height':700}); pg=await c.new_page(); pg.on('pageerror',lambda e:print('ERR',str(e)[:300])); pg.on('console',lambda m:print('C',m.text[:200]) if 'shader' in m.text else None)
      await pg.add_init_script("if(!window.name)"+js+";window.name='x'"); await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); await pg.click('#b2'); await pg.wait_for_timeout(800); await pg.evaluate("G.ui.close();document.querySelector('#talk').hidden=true"); 
      for q in (2,0,1): await pg.evaluate(f"G.setQ({q})"); await pg.wait_for_timeout(2500)
      await pg.evaluate("G.loadMap('farm')"); await pg.wait_for_timeout(2500); print(js[-3:],await pg.evaluate("[G.S.map,G.R.info.programs.length]")); await pg.screenshot(path='q.png'); await c.close()
    await b.close()
asyncio.run(main())
