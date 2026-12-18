import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
VW,VH=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (900,720)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':VW,'height':VH}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:500]))
    await pg.route('**/fonts.g*',lambda r:r.abort())
    await pg.add_init_script("window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>window._stop&&String(f).includes('step(dt)')?0:window._raf(f)")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); ev=pg.evaluate; sh=[]
    async def s(n):
      await pg.wait_for_timeout(250); await pg.screenshot(path=f'u_{n}.png'); sh.append(n)
      w=await ev("[document.documentElement.scrollWidth,(q=>q?q.scrollWidth-q.clientWidth:0)(document.querySelector('#body'))]")
      if w[0]>VW or w[1]>1: print('OVER',n,w)
    await pg.wait_for_timeout(1500); await s('title'); await ev("_stop=1")
    await pg.click('#b2');await pg.wait_for_timeout(500); await s('make'); await pg.click('[data-a=x]');await pg.wait_for_timeout(1300); await s('talk'); await pg.click('#talk button');await pg.click('#talk button')
    await ev("(()=>{const S=G.S;S.money=8640;S.min=640;S.day=5;for(const f of ['aji','tai','saba','tako','koi'])S.dex[f]={n:3,m:31};S.bug.bab={n:4,m:5.8};S.bug.bkab={n:1,m:7.9};S.goals={bug:1,rod:1,fish:1,pick:1};S.fr={nagi:3,hana:1};for(const n of ['nagi','sumi','hana','mio'])S.seen['n'+n]=1;G.stow('rod2');G.stow('neri',15);S.rod='rod2';S.bait='neri';for(const i of ['aji','tai','apple','shell','bab','saba','bkab'])G.stow(i);G.loadMap('sea');for(let i=0;i<30;i++)G.step(1/60);G.hud();G.draw()})()"); await s('hud')
    await ev("G.ui.bag()"); await pg.wait_for_timeout(300); await pg.locator('.iv').nth(1).click(); await s('bag'); await ev("G.ui.close();G.ui.dex('f')"); await s('dex'); await ev("G.ui.close();G.ui.dex('b')"); await s('dexb')
    for t in ['me','goal','fr','tm','set']: await ev(f"G.ui.close();G.ui.note('{t}')"); await s('n_'+t)
    await ev("G.ui.close();G.ui.train()"); await s('train'); await ev("G.ui.close();G.ui.sell(1)"); await s('sell'); await ev("G.ui.close();G.loadMap('wsea');G.ui.shop('sea')"); await s('wshop'); await ev("G.ui.close();G.loadMap('wood');G.ui.furn('wood')"); await s('furn'); await ev("G.ui.close();G.loadMap('tackle');G.clerk('tackle')"); await pg.wait_for_timeout(1200); await s('clerk'); await pg.locator('#talk button').last.click(); await s('gear')
    await ev("G.ui.close();G.loadMap('cafe');G.ui.job('drink')"); await s('job'); await ev("G.ui.close();G.loadMap('casino');G.ui.slot()"); await s('slot'); await ev("G.ui.close();G.ui.hl()"); await s('hl'); await ev("G.ui.close();G.loadMap('home');G.ui.edit();G.draw()"); await s('edit')
    n=4 if VW>600 else 8; o=Image.new('RGB',(VW*n,VH*-(-len(sh)//n)))
    for i,k in enumerate(sh): o.paste(Image.open(f'u_{k}.png').convert('RGB'),((i%n)*VW,(i//n)*VH))
    o.thumbnail((2600,2600)); o.save(f'ui_{VW}.png'); print(sh); await b.close()
asyncio.run(main())
