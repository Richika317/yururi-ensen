import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8124','-d','.'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--autoplay-policy=no-user-gesture-required"])
    pg=await b.new_page(viewport={'width':390,'height':780}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:600]))
    await pg.route('**/fonts.g*',lambda r:r.abort()); await pg.add_init_script("localStorage.setItem('yururi-q','0')")
    await pg.goto('http://localhost:8124/test.html'); await pg.wait_for_selector('#b2',timeout=90000); ev=pg.evaluate
    await pg.mouse.click(200,400)
    for i in range(6):
      await pg.wait_for_timeout(2500); m=await ev("G.SRC&&G.SRC.n")
      if m: break
    print('title',m,i); await pg.click('#b2'); await pg.wait_for_timeout(600); await pg.click('#pan header [data-a=x]'); await pg.wait_for_timeout(900); await pg.click('#talk button');await pg.click('#talk button')
    await ev("G.S.money=9999;['t1','t2','t3','rod2','tai','aji'].forEach(k=>G.stow(k));G.S.box.h2=1;G.S.box.rod3=1;G.loadMap('home');G.W.inter.find(i=>i.label.includes('タンス')).act()"); await pg.wait_for_timeout(400); await pg.locator('#ig .iv').nth(3).click(); await pg.screenshot(path='e0.png')
    await pg.set_viewport_size({'width':900,'height':760}); await pg.wait_for_timeout(500); await pg.screenshot(path='e1.png'); await ev("G.ui.close()")
    for m in ['city','snow','farm','casino','wsea','home']: await ev(f"G.S.min=700;G.loadMap('{m}')"); await pg.wait_for_timeout(5000); print(m,await ev("G.SRC&&G.SRC.n"))
    await ev("G.ui.close();G.ui.hl()"); q="[...document.querySelectorAll('#body button')].map(e=>{const r=e.getBoundingClientRect();return(r.x|0)+','+(r.y|0)+','+(r.width|0)}).slice(-3).join(' ')"; a=await ev(q); await pg.click('#body [data-u="1"]:not([disabled]),#body [data-u="0"]'); print('hl',a,'|',await ev(q))
    await ev("G.ui.close();G.ui.slot()"); a=await ev(q); await pg.click('#body [data-a=sp]'); await pg.wait_for_timeout(4000); print('slot same',a==await ev(q))
    await b.close()
try: asyncio.run(main())
finally: srv.kill()
