import asyncio
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':700,'height':560}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:500]))
    await pg.route('**/fonts.g*',lambda r:r.abort())
    await pg.add_init_script("window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>window._stop&&String(f).includes('step(dt)')?0:window._raf(f)")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); ev=pg.evaluate; await ev("_stop=1")
    await pg.click('#b2');await pg.wait_for_timeout(500); sh=[]
    async def s(n): await ev("G.R.shadowMap.needsUpdate=true;G.draw()"); await pg.screenshot(path=f'sm_{len(sh)}.png'); sh.append(n)
    await s('make'); await pg.click('[data-a=x]');await pg.wait_for_timeout(1200);print(await ev("document.querySelector('#talk p').textContent")); await pg.click('#talk button');await pg.click('#talk button')
    # spawn table per season/time
    print(await ev("""(()=>{const o={};for(const so of [0,1,2,3])for(const m of [420,720,1260])for(const w of ['farm','snow']){G.S.so=so;G.S.day=1;G.S.min=m;if(G.W.id!=w)G.loadMap(w);o['春夏秋冬'[so]+(m/60|0)+w]=G.FISH&&Object.values(G.IT).filter(i=>i.k=='bug'&&G.bugCan(i)).map(i=>i.name).join(',')}return JSON.stringify(o,null,0)})()"""))
    await ev("G.stow('net');G.S.so=1;G.S.min=700;G.loadMap('farm');G.setZ(6)"); print('bugs',await ev("G.W.bugs.map(o=>o.d.name+' '+o.x.toFixed(1)+','+o.z.toFixed(1)).join(' / ')"))
    # catch via real button: reachability + action
    r=await ev("""(()=>{let ok=0,t=0,far=[];for(const o of G.W.bugs){t++;const p=G.path(o.x,o.z),e=p[p.length-1]||[G.P.x,G.P.z];const d=Math.hypot(e[0]-o.x,e[1]-o.z);if(d<1.6)ok++;else far.push(o.d.name+d.toFixed(1))}return [ok,t,far]})()"""); print('reach',r)
    await ev("(()=>{const o=G.W.bugs.find(b=>b.d.at=='tree')||G.W.bugs[0];window.tb=o;G.P.x=o.x+.75;G.P.z=o.z+.75;G.P.v=0;for(let i=0;i<40;i++)G.step(1/60)})()"); print('label',await ev("G.near()&&G.near().label")); await s('near')
    got=0
    for k in range(6):
      await ev("G.actDown();G.actUp()"); await ev("for(let i=0;i<14;i++)G.step(1/60)")
      if k==0: await s('swing')
      await pg.wait_for_timeout(1500); await ev("for(let i=0;i<30;i++)G.step(1/60)")
      if await ev("!document.querySelector('#talk').hidden"): got=1; break
      await ev("(()=>{const o=G.W.bugs.filter(b=>!b.gone)[0];if(!o){G.addBug();}const q=G.W.bugs.filter(b=>!b.gone)[0];G.P.x=q.x+.6;G.P.z=q.z+.6;for(let i=0;i<5;i++)G.step(1/60)})()")
    print('caught',got,await ev("[JSON.stringify(G.S.bug),G.S.inv.map(e=>e.id).join()]")); await s('caught'); await pg.locator('#talk .go').click(); print(await ev("G.S.inv.map(e=>e.id).join()"))
    await ev("G.ui.dex('b')"); await s('dex'); await ev("G.ui.close()")
    # diary
    await ev("G.S.log.push(['trip','綿風村'],['fish','マアジ'],['cat',1]);G.S.min=1200;G.loadMap('home');G.ui.sleep()"); await pg.click('#talk .go'); await pg.wait_for_timeout(400); await s('diary'); print(await ev("document.querySelector('.dia .tx').innerText")); d=await ev("G.S.day"); await pg.click('#body .go'); await pg.wait_for_timeout(1700); print('day',d,await ev("[G.S.day,G.S.min,G.S.diary.length,G.S.log.length,JSON.stringify(G.S).length]"))
    await ev("G.ui.diary()"); await ev("G.ui.close()")
    await ev("G.S.min=1080;G.loadMap('sea');G.P.x=5.5;G.P.z=11.8;G.setZ(8);for(let i=0;i<60;i++)G.step(1/60)"); await s('dusk')
    await ev("G.S.min=1290;G.loadMap('farm');G.P.x=16;G.P.z=20.5;for(let i=0;i<60;i++)G.step(1/60)"); await s('firefly')
    o=Image.new('RGB',(2800,1120))
    for i in range(len(sh)): o.paste(Image.open(f'sm_{i}.png').convert('RGB'),((i%4)*700,(i//4)*560))
    o.save('sm.png'); await b.close()
asyncio.run(main())
