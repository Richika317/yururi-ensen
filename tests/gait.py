import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':1800,'height':1500}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:300]) if 'style' not in str(e) else None); pg.on('console',lambda m:print('C',m.text[:500]) if m.type in('error','warning') and 'ERR_F' not in m.text and 'GPU' not in m.text else None)
    await pg.route('**/fonts.g*',lambda r:r.abort())
    await pg.add_init_script("window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>window._stop?0:window._raf(f)")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); await pg.evaluate("_stop=1")
    await pg.evaluate("""(()=>{document.body.innerHTML='';document.body.style.cssText='overflow:auto;background:#dfe9e4;display:flex;flex-wrap:wrap;gap:0;align-content:flex-start';const Z=G.Z;
      const L={skin:1,hair:0,hc:1,top:'t1',bottom:'b1',shoes:'s0',bd:0,ns:0,sd:1.3};const row=(L,ry,frames)=>{const g=G.char(L);let t=10;for(const f of frames){const u=g.userData;Object.assign(u,f.u||{});for(let i=0;i<(f.n||12);i++){t+=1/60;G.walkAnim(g,t,f.v||0,f.w||0)}const i=new Image;i.src=Z.one(g,ry);i.style.height='290px';i.style.width='150px';i.style.objectFit='cover';document.body.append(i)}};
      const N=12,rep=(v,n)=>[{v,n:90},...Array.from({length:N-1},()=>({v,n}))];
      row(L,1.35,rep(1.6,5));row(L,1.35,rep(3.9,3));row({...L,top:'t0',bottom:'b2',hair:3},.6,rep(3.9,3));
      row(L,.6,[{n:200},{w:1,n:40},{w:1,n:8},{n:60,u:{mode:'cast',ct:.3}},{n:20,u:{mode:'fish',fk:0}},{n:30,u:{mode:'fish',fk:1}},{n:60,u:{mode:'lift',fk:0}},{n:60,u:{mode:'pet'}},{n:40,u:{mode:'pick'}},{n:40,u:{mode:'reach'}},{n:50,u:{mode:'',talk:1}},{n:20}]);
      const g5=[];for(let k=0;k<12;k++)g5.push({n:190,u:{mode:'',talk:0}});row({...L,bd:1,top:'t4',bottom:'b3',hair:0,mu:1,ns:2,fc:1,sd:4.2},.5,g5)})()""")
    await pg.wait_for_timeout(800); await pg.screenshot(path='gait.png')
    await b.close()
asyncio.run(main())
