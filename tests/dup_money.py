import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':820,'height':900}); pg.on('pageerror',lambda e:print('ERR',e)); ev=pg.evaluate
    await pg.route('**/fonts.g*',lambda r:r.abort())
    await pg.add_init_script("window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>window._stop&&String(f).includes('step(dt)')?0:window._raf(f)")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=60000); await ev("_stop=1")
    await pg.click('#b2');await pg.click('[data-a=x]');await pg.click('#talk button');await pg.click('#talk button')
    # A: drag while the same item is stored
    await ev("G.S.stat={};G.loadMap('home');G.S.inv=[];G.S.box={};G.stow('tai');G.ui.bag()")
    bx=await ev("(()=>{const r=document.querySelector('#ig .iv i').getBoundingClientRect();return[r.x+9,r.y+9]})()")
    await pg.mouse.click(*bx)
    for k in range(5):
      r=await ev("(()=>{const t=document.querySelector('#ig .iv i');if(!t)return null;const q=t.getBoundingClientRect();return[q.x+9,q.y+9]})()")
      if not r: break
      await pg.mouse.move(*r); await pg.mouse.down(); await pg.mouse.move(r[0]+70,r[1]+3,steps=3)
      await ev("(()=>{const h=document.querySelector('[data-a=home]');h&&h.click()})()"); await pg.mouse.up()
    print('A tai total (1 expected):',await ev("G.cnt('tai')+(G.S.box.tai||0)")); await ev("G.ui.close()")
    # B: sleep money loop
    await ev("G.S.room.put.push(...Array.from({length:6},(_,i)=>({id:['piano','tub','tree','kota','chand','slot'][i],x:1,z:1,r:0})))"); m=await ev("G.S.money")
    for _ in range(5):
      await ev("G.ui.sleep()"); 
      if await pg.locator('#talk .go').count()==0: await pg.click('#talk button'); break
      await pg.click('#talk .go'); await pg.wait_for_timeout(1100)
    print('B money from only sleeping x5:',await ev("G.S.money")-m, 'day', await ev("G.S.day"))
    # C: sell each item by clicking, money vs stock
    await ev("G.S.stat={};for(const k in {a:1})G.S.inv=[];['shell','apple','pear','star','crys','petal','mush','boot','bottle','zari'].forEach(i=>G.stow(i));G.ui.sell()"); n=0
    while await pg.locator('[data-a=one]').count() and n<40: await pg.locator('[data-a=one]').first.click(); n+=1
    print('C sell clicks (10 expected):',n)
    # D: gather twice by leaving and re-entering
    await ev("G.ui.close();G.S.inv=[];G.S.taken={}")
    c=await ev("(()=>{let t=0;for(let r=0;r<4;r++){G.loadMap('farm');for(const i of [...G.W.inter])if(/とる|ひろう/.test(i.label)){i.act();t++;G.S.inv=[]}}return t})()"); await pg.wait_for_timeout(200); print('D gathers over 4 re-entries (15 expected):',c)
    await b.close()
asyncio.run(main())
