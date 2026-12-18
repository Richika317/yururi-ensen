import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':700,'height':560}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:400])); pg.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
    await pg.route('**/fonts.g*',lambda r:r.abort())
    await pg.add_init_script("window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>window._stop&&String(f).includes('step(dt)')?0:window._raf(f)")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); ev=pg.evaluate; await ev("_stop=1")
    await pg.click('#b2');await pg.click('[data-a=x]');await pg.click('#talk button');await pg.click('#talk button')
    tot=0
    for m in ['sea','city','farm','snow']:
      print(m, await ev(f"""(()=>{{G.loadMap('{m}');const L=G.W.inter.filter(i=>/ひろう|とる/.test(i.label));let left=0,again=0,got=0;for(const i of L){{G.S.inv=[];G.P.x=i.x;G.P.z=i.z;G.step(.016);if(G.near()!==i){{const s=G.W.inter;G.P.x=i.x;}}const c0=G.S.inv.length;if(G.near()===i)G.actDown();else i.act();G.actUp();const c=G.S.inv.length;got+=c;G.step(.016);G.step(.016);if(G.W.inter.includes(i)||G.near()===i)left++;const n=G.near();if(n&&/ひろう|とる/.test(n.label)===false||!n){{}}i.act();if(G.S.inv.length!==c)again++}}return{{spots:L.length,items:got,stillThere:left,pickedTwice:again,labels:G.W.inter.filter(i=>/ひろう|とる/.test(i.label)).length}}}})()"""))
    await ev("G.loadMap('sea')"); print('re-enter sea:',await ev("G.W.inter.filter(i=>/ひろう/.test(i.label)).length"))
    for q in (2,1,0):
      await ev(f"G.setQ({q})"); print('Q',q,await ev("(()=>{const o=[];for(const m of ['sea','farm','snow']){const t=performance.now();G.loadMap(m);const bt=performance.now()-t|0;G.setZ(10.5);for(let i=0;i<60;i++)G.step(.03);G.R.info.autoReset=false;G.R.info.reset();G.R.shadowMap.needsUpdate=false;G.draw();const a=G.R.info.render.triangles;G.R.info.reset();G.R.shadowMap.needsUpdate=true;G.draw();o.push([m,bt,a,G.R.info.render.triangles,G.R.info.memory.geometries]);G.R.info.autoReset=true}return JSON.stringify(o)})()"))
      await pg.screenshot(path=f'q{q}.png')
    await b.close()
asyncio.run(main())
