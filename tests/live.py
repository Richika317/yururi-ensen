import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':390,'height':780}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:400])); pg.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
    await pg.route('**/fonts.g*',lambda r:r.abort()); await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000)
    await pg.wait_for_timeout(2500); await pg.screenshot(path='p1.png'); await pg.click('#b2'); await pg.wait_for_timeout(1500); await pg.screenshot(path='p2.png')
    await pg.click('[data-a=x]'); await pg.click('#talk button'); await pg.click('#talk button'); a=await pg.evaluate("[G.P.x,G.P.z]"); await pg.mouse.click(200,560); await pg.wait_for_timeout(9000); print(a,await pg.evaluate("[G.P.x,G.P.z,G.R.getPixelRatio()]")); await pg.screenshot(path='p3.png')
    await b.close()
asyncio.run(main())
