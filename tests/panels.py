import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':390,'height':780}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:500]))
    await pg.route('**/fonts.g*',lambda r:r.abort())
    await pg.add_init_script("localStorage.setItem('yururi-q','0')"); await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); ev=pg.evaluate
    await pg.click('#b2');await pg.wait_for_timeout(900);await pg.click('[data-a=x]');await pg.wait_for_timeout(900);await pg.click('#talk button');await pg.click('#talk button')
    await pg.click('[data-m=note]')
    for k in ['goal','fr','tm','set','me']: await pg.click(f'#body [data-k={k}]'); print(k,await ev("document.querySelector('#body').innerText.length"),end=' ')
    await pg.click('#body [data-a=di]'); print(await ev("document.querySelector('#pan h2').textContent")); await pg.click('[data-a=x]')
    await pg.click('[data-m=dex]'); await pg.click('#body [data-k=b]'); await pg.locator('.dx button').nth(5).click(); print(await ev("document.querySelector('.dt1').innerText.slice(0,60)")); await pg.click('[data-a=x]')
    await ev("G.go('home')"); await pg.wait_for_timeout(1500); print('home',await ev("document.querySelector('#stn').innerText")); await ev("G.go('sea')"); await pg.wait_for_timeout(1500)
    await ev("G.ui.train()"); await pg.click('#body [data-k=farm]'); await pg.wait_for_timeout(9000); print(await ev("[G.S.map,document.querySelector('#stn').innerText,document.querySelector('#toast').innerText]"))
    await b.close()
asyncio.run(main())
