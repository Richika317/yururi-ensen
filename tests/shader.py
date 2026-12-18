import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':300,'height':300}); L=[]
    pg.on('console',lambda m:L.append(m.text)); await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_timeout(9000)
    for t in L:
      if 'shader error' in t:
        x=t.split('\n'); print(x[1][:60]); print('\n'.join([l[:260] for l in x if l.split(':')[0].isdigit() and 1118<int(l.split(':')[0])<1160])); break
    await b.close()
asyncio.run(main())
