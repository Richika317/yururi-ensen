import asyncio
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':620,'height':460}); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:400]))
    await pg.route('**/fonts.g*',lambda r:r.abort())
    await pg.add_init_script("window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>window._stop&&String(f).includes('step(dt)')?0:window._raf(f)")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); ev=pg.evaluate; await ev("_stop=1")
    await pg.click('#b2');await pg.click('[data-a=x]');await pg.click('#talk button');await pg.click('#talk button'); sh=[]
    async def s(n): await ev("G.R.shadowMap.needsUpdate=true;G.draw();document.querySelector('#hud').style.opacity=0"); await pg.screenshot(path=f'act_{len(sh)}.png'); sh.append(n)
    # trace a walk from home to the pier: speed and heading continuity
    print(await ev("""(()=>{G.loadMap('sea');G.P.x=5;G.P.z=10.8;G.setZ(6);const r=G.path(18,24);G.P.path=r;const o={pts:r.map(q=>q.map(v=>+v.toFixed(1)))};let pa=G.P.g.rotation.y,mt=0,ms=0,pv=0,n=0,bad=0;const sp=[];while(G.P.path&&n++<1500){G.step(1/60);let d=G.P.g.rotation.y-pa;d=Math.atan2(Math.sin(d),Math.cos(d));pa=G.P.g.rotation.y;mt=Math.max(mt,Math.abs(d)*60);ms=Math.max(ms,Math.abs(G.P.v-pv)*60);pv=G.P.v;const N=G.W.N;if(G.W.grid[(G.P.z|0)*N+(G.P.x|0)])bad++;if(n%20==0)sp.push(+G.P.v.toFixed(1))}return JSON.stringify({...o,sec:n/60,maxTurnRadPerSec:+mt.toFixed(1),maxAccel:+ms.toFixed(1),inWall:bad,speeds:sp,end:[G.P.x,G.P.z]})})()"""))
    await ev("G.loadMap('sea');G.P.x=10;G.P.z=12;G.P.path=G.path(17,11.6);for(let i=0;i<55;i++)G.step(1/60)"); await s('run'); await ev("for(let i=0;i<7;i++)G.step(1/60)"); await s('run2')
    await ev("G.P.path=null;G.S.inv=[{id:'rod1',x:0,y:0,r:0},{id:'ebi',x:0,y:1,r:0,n:20}];G.P.x=17.9;G.P.z=24.5;G.P.a=.2;G.setZ(5);for(let i=0;i<60;i++)G.step(1/60);G.startFish();for(let i=0;i<12;i++)G.step(1/60)"); await s('cast')
    await ev("for(let i=0;i<60;i++)G.step(1/60)"); await s('wait'); await ev("(()=>{let k=0;while(G.FI&&G.FI.st!='bite'&&k++<900)G.step(1/60);G.actDown();for(let i=0;i<50;i++){if(G.FI)G.FI.hold=true;G.step(1/60)}})()"); await s('reel')
    await ev("window.dispatchEvent(new KeyboardEvent('keydown',{code:'Escape'}));G.caught(G.IT.tai)"); await pg.wait_for_timeout(900); await ev("for(let i=0;i<40;i++)G.step(1/60)"); await s('lift'); await pg.click('#talk button')
    await ev("G.P.x=9.4;G.P.z=17.5;G.W.inter.find(i=>/ねこ/.test(i.label)).act();G.P.a=3.1;for(let i=0;i<50;i++)G.step(1/60)"); await s('cat')
    await ev("G.P.x=15.7;G.P.z=13.6;G.P.a=1.57;for(let i=0;i<170;i++)G.step(1/60);G.W.inter.find(i=>/ナギ/.test(i.label)).act();for(let i=0;i<50;i++)G.step(1/60)"); await s('talk')
    o=Image.new('RGB',(2480,920))
    for i in range(8): o.paste(Image.open(f'act_{i}.png').convert('RGB'),((i%4)*620,(i//4)*460))
    o.save('act.png'); await b.close()
asyncio.run(main())
