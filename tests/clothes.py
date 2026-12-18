import asyncio,subprocess,sys,json
from playwright.async_api import async_playwright
from PIL import Image
VW,VH=int(sys.argv[1]),int(sys.argv[2])
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','.'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--autoplay-policy=no-user-gesture-required"])
    pg=await b.new_page(viewport={'width':VW,'height':VH}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:600]))
    await pg.add_init_script("if(!localStorage.getItem('yururi-q'))localStorage.setItem('yururi-q','0')")
    await pg.goto('http://localhost:8123/test.html'); await pg.wait_for_selector('#b2',timeout=90000); ev=pg.evaluate; sh=[]
    async def s(n): await pg.wait_for_timeout(350); await pg.screenshot(path=f'c_{len(sh)}.png'); sh.append(n)
    await pg.mouse.click(VW/2,VH/2); await pg.wait_for_timeout(3000); print('title music',await ev("G.SRC&&G.SRC.n"))
    await pg.click('#b2');await pg.wait_for_timeout(700); await pg.click('#wl [data-k=clo]'); await s('make'); await pg.click('#wl [data-k=b0]'); print('look',await ev("[G.S.look.bottom,JSON.stringify(G.S.box)]")); await pg.click('#pan header [data-a=x]'); await pg.wait_for_timeout(1500); await pg.click('#talk button');await pg.click('#talk button')
    print('inv',await ev("JSON.stringify(G.S.inv)"), 'net',await ev("G.has('net')"))
    await ev("(()=>{G.S.min=700;G.loadMap('sea');const o=G.W.bugs[0];G.swing(o)})()"); await pg.wait_for_timeout(500); print('no net ->',await ev("document.querySelector('#toast').innerText"),await ev("G.S.stat.bug||0"))
    await ev("G.S.money=9000;G.loadMap('tackle');G.ui.gear('rod')"); await pg.locator('[data-k=net]').click(); print('bought',await ev("G.has('net')")); await ev("G.ui.close();G.loadMap('wsea');G.ui.shop('sea')"); await pg.locator('#wl [data-a=buy]').nth(0).click(); await pg.locator('#wl [data-a=buy]').nth(1).click(); await s('shop'); print('inv',await ev("G.S.inv.map(e=>e.id).join()"),'look',await ev("G.S.look.top"))
    await ev("G.ui.close();G.ui.wear()"); await s('kigae'); await pg.locator('#wl [data-a=we]').first.click(); print('worn',await ev("[G.S.look.top,G.S.inv.map(e=>e.id+e.x+e.y).join()]")); await pg.locator('#wl [data-k=hat]').click(); print('hat off',await ev("[G.S.look.hat,G.S.inv.map(e=>e.id).join()]")); await s('kigae2')
    await ev("G.ui.close();G.stow('rod2');G.stow('neri',20);G.stow('tai');G.ui.bag()"); await pg.locator('.iv').nth(1).click(); await s('bag'); 
    r=await ev("(()=>{const q=s=>JSON.stringify([...document.querySelectorAll(s)].map(e=>{const r=e.getBoundingClientRect();return[r.x|0,r.y|0,r.width|0,r.height|0]}));window.q=()=>[q('#pan>section'),q('#inf'),q('#inf .bt button')].join('|');return window.q()})()")
    same=[]
    for i in range(await pg.locator('.iv').count()): await pg.locator('.iv').nth(i).click(); same.append(await ev("window.q()")==r)
    print('bag layout same',same)
    await ev("G.ui.close();G.loadMap('home')"); print('put',await ev("JSON.stringify(G.S.room.put)"),'labels',await ev("G.W.inter.map(i=>i.label).join()"),'cap',await ev("[G.capa(),G.boxN()]")); await pg.wait_for_timeout(2500); await s('home')
    await ev("G.W.inter.find(i=>i.label.includes('タンス')).act()"); await pg.locator('#ig .iv').nth(2).click(); await pg.click('#inf [data-a=home]'); print('box',await ev("JSON.stringify(G.S.box)")); await s('tansu'); await pg.locator('#sto [data-a=wb]').first.click(); print('from box',await ev("[G.S.look.top,JSON.stringify(G.S.box)]")); await pg.locator('#sto [data-a=out]').first.click(); print(await ev("[JSON.stringify(G.S.box),G.S.inv.map(e=>e.id).join()]"))
    await ev("G.ui.close();G.ui.note('set')"); await s('set'); await ev("G.ui.close();G.ui.ask('「マダイ」をにがしますか？','にがす',()=>{})"); await s('ask'); await ev("document.querySelector('#ask button').click()")
    await ev("G.S.min=700;G.loadMap('sea')"); await pg.wait_for_timeout(5000); print('music',await ev("G.SRC&&G.SRC.n"),'amb',await ev("Object.entries(G.AB).map(([k,g])=>k+g.value.toFixed(2)).join()"),'loaded',await ev("Object.entries(G.SND).map(([k,v])=>k+(v?v.duration.toFixed(1):'X')).join(' ')"))
    await ev("G.S.min=1300"); await pg.wait_for_timeout(5000); print('night',await ev("G.SRC&&G.SRC.n"),await ev("Object.entries(G.AB).map(([k,g])=>k+g.value.toFixed(2)).join()"))
    # old save
    old={"v":1,"money":900,"day":9,"min":600,"map":"home","look":{"skin":1,"top":"t1","bottom":"b0","shoes":"s0"},"own":["t0","t1","t4","b0","s0"],"inv":[{"id":"rod1","x":0,"y":0,"r":0},{"id":"net","x":0,"y":1,"r":0}],"box":{"tai":2},"stat":{},"netg":1,"room":{"lv":0,"wall":0,"floor":0,"walls":[0],"floors":[0],"put":[{"id":"bed","x":0,"z":0,"r":0},{"id":"shelf","x":3,"z":0,"r":0}]}}
    await ev("d=>{localStorage.setItem('yururi-ensen-1',JSON.stringify(d));Object.defineProperty(document,'hidden',{get:()=>false})}",old); await pg.reload(); await pg.wait_for_selector('#b1',timeout=90000); await pg.click('#b1'); await pg.wait_for_timeout(1000); print('old',await ev("JSON.stringify([G.S.inv,G.S.box,G.S.room.put,G.S.furn,G.S.look.top,G.has('net')])"))
    n=4 if VW>600 else 8; o=Image.new('RGB',(VW*n,VH*-(-len(sh)//n)))
    for i in range(len(sh)): o.paste(Image.open(f'c_{i}.png').convert('RGB'),((i%n)*VW,(i//n)*VH))
    o.save(f'clo_{VW}.png'); print(sh); await b.close()
try: asyncio.run(main())
finally: srv.kill()
