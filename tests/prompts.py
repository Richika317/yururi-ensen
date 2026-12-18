import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':390,'height':780}); pg.on('pageerror',lambda e:print('ERR',str(e)[:300])); ev=pg.evaluate
    await pg.route('**/fonts.g*',lambda r:r.abort()); await pg.add_init_script("localStorage.setItem('yururi-q','0');window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>String(f).includes('step(dt)')&&window._stop?0:window._raf(f)")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); await ev("_stop=1"); await pg.click('#b2'); await pg.wait_for_timeout(500); await pg.click('#pan header [data-a=x]'); await pg.wait_for_timeout(900); await pg.click('#talk button');await pg.click('#talk button')
    act="(()=>{for(let i=0;i<5;i++)G.step(1/60);const a=document.querySelector('#act');return a.hidden?'(なし)':a.innerText.trim()})()"
    for inv in ['','net','rod1']:
      if inv: await ev(f"G.S.inv=[];G.stow('{inv}')")
      await ev("G.loadMap('sea');(()=>{for(let z=10;z<27;z++)for(let x=2;x<26;x++){G.P.x=x+.5;G.P.z=z+.5;}})()")
      r=await ev("(()=>{G.W.inter=[];const f=()=>{for(let i=0;i<3;i++)G.step(1/60);const a=document.querySelector('#act');return a.hidden?'(なし)':a.innerText.trim()};const b=G.W.bugs[0];G.P.x=b.x+.6;G.P.z=b.z+.6;const A=f();const o=new Set();G.W.bugs=[];for(let z=8;z<27;z+=1)for(let x=2;x<26;x+=1){G.P.x=x+.5;G.P.z=z+.5;o.add(f())}return [A,[...o].join('/')]})()")
      print(inv or 'なし','| 虫のそば:',r[0],'| 歩き回って出たボタン:',r[1])
    await b.close()
asyncio.run(main())
