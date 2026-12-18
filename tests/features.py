import asyncio,json
from playwright.async_api import async_playwright
OLD={"v":1,"money":777,"day":3,"min":600,"map":"home","look":{"top":"t1"},"own":["t0","t1","b0","s0"],"bag":{"magu":3,"shell":4,"aji":2},"dex":{"aji":{"n":2,"m":20}},"furn":{"chair":1},"room":{"lv":0,"wall":0,"floor":0,"walls":[0],"floors":[0],"put":[{"id":"bed","x":0,"z":0,"r":0}]},"stat":{},"goals":{},"seen":{"sea":1},"taken":{},"fr":{},"req":{},"snd":1,"buff":0}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={'width':820,'height':640}); pg.on('pageerror',lambda e:print('ERR',e.stack[:400] if e.stack else e))
    await pg.route('**/fonts.g*',lambda r:r.abort())
    await pg.add_init_script("window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>window._stop&&String(f).includes('step(dt)')?0:window._raf(f)")
    n=[0];ev=pg.evaluate
    async def sh(name):
      await ev("G.step(.001);G.light();G.R.render(G.scene,G.cam);document.querySelector('#toast').replaceChildren()"); await pg.screenshot(path=f'f_{n[0]:02d}_{name}.png'); n[0]+=1
    sim=lambda s:ev(f"(()=>{{for(let i=0;i<{int(s/.03)};i++)G.step(.03)}})()")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=60000); await ev("_stop=1")
    await pg.click('#b2');await pg.click('[data-a=x]');await pg.click('#talk button');await pg.click('#talk button')
    # no rod
    await ev("G.P.x=17.9;G.P.z=24;G.P.a=1.57;G.startFish()"); print('norod',await ev("[!!G.FI,document.querySelector('#toast').textContent]"))
    await sim(1);await sh('sea')
    # reachability everywhere + hours
    for m in ['sea','city','farm','snow','home','tackle','wsea','wood','cafe','wcity','neko','barn','kaze','sled','yuki','casino']:
      r=await ev(f"""(()=>{{G.S.min=1140;G.loadMap('{m}');const bad=[];for(const i of G.W.inter){{const p=G.path(i.x,i.z),e=p[p.length-1]||[G.P.x,G.P.z];if(Math.hypot(e[0]-i.x,e[1]-i.z)>=i.r)bad.push(i.label)}}return [G.W.inter.length,bad]}})()""")
      if r[1]: print('BAD',m,r)
    # tackle shop via door
    await ev("G.S.min=240;G.enter('tackle')"); print(await ev("document.querySelector('#talk p')&&document.querySelector('#talk h3').textContent")); await pg.click('#talk button')
    await ev("G.S.min=500;G.enter('tackle')"); await pg.wait_for_timeout(2500); await sim(1); await sh('tackle')
    await ev("G.clerk('tackle')"); await pg.wait_for_timeout(900); await sh('clerk'); await pg.click('#talk .go'); await pg.click('[data-a=b][data-k=rod1]'); await sh('gear'); await pg.click('[data-a=tab][data-k=bait]'); await pg.click('[data-a=b][data-k=neri][data-n="20"]'); await sh('bait'); await ev("G.ui.close()"); print('inv',await ev("JSON.stringify(G.S.inv)"))
    for m in ['wood','cafe','wsea','wcity','neko','barn','kaze','sled','yuki']:
      await ev(f"G.S.min={1200 if m=='neko' else 780};G.loadMap('{m}')"); await sim(.6); await sh(m)
    # bag puzzle
    await ev("for(const i of ['tai','nushi','ika','unagi','zari','apple','boot'])G.stow(i);G.loadMap('sea');G.ui.bag()"); await sh('bag')
    print(await ev("JSON.stringify(G.S.inv.map(e=>[e.id,e.x,e.y,e.r]))"))
    # drag apple to hand then back; rotate
    async def drag(id,x,y,key=False):
      bx=await ev(f"(()=>{{const i=G.S.inv.findIndex(e=>e.id=='{id}'),r=document.querySelector(`#ig .iv[data-i='${{i}}'] i`).getBoundingClientRect(),g=document.querySelector('#ig').getBoundingClientRect();return [r.x+8,r.y+8,g.x+3,g.y+3,G.ui.b.c]}})()")
      await pg.mouse.move(bx[0],bx[1]); await pg.mouse.down(); await pg.mouse.move(bx[0]+20,bx[1]+20); 
      if key: await pg.keyboard.press('r')
      await pg.mouse.move(bx[2]+(x+.15)*bx[4],bx[3]+(y+.15)*bx[4],steps=4); return bx
    await drag('apple',3,0); await sh('drag'); await pg.mouse.up(); print(await ev("JSON.stringify(G.S.inv.filter(e=>e.id=='apple'))"))
    await ev("G.S.inv=G.S.inv.filter(e=>e.id=='rod1'||e.id=='neri');G.ui.bdraw()"); await drag('rod1',3,2); await pg.mouse.up(); print('moved',await ev("JSON.stringify(G.S.inv[G.S.inv.length-1])")); await pg.click('[data-a=rot]'); print('rot->hand',await ev("[G.S.inv.length,G.ui.b.hand.length]")); await sh('hand'); await pg.click('[data-a=x]'); print('box',await ev("JSON.stringify(G.S.box)"))
    await ev("G.S.box={};G.stow('rod1')")
    # overflow on catch
    await ev("while(G.stow('apple').length==0);G.P.x=17.9;G.P.z=24;G.caught(G.IT.tai)"); await pg.wait_for_timeout(500); await pg.click('#talk .go'); await pg.wait_for_timeout(200); await sh('over'); await pg.click('[data-a=x]'); 
    await ev("G.S.inv=G.S.inv.filter(e=>e.id!='apple')")
    # fishing distribution by condition
    res=await ev("""(()=>{const out={};const run=(map,x,z,day,min,bait)=>{G.S.day=day;G.S.min=min;if(G.W.id!=map)G.loadMap(map);G.S.inv=[{id:'rod1',x:0,y:0,r:0},{id:bait,x:0,y:1,r:0,n:20}];G.S.bait=bait;const c={};for(let i=0;i<150;i++){G.P.x=x;G.P.z=z;G.startFish();if(!G.FI)return 'none';c[G.FI.fish.name]=(c[G.FI.fish.name]||0)+1;window.dispatchEvent(new KeyboardEvent('keydown',{code:'Escape'}))}return c};
    out['春昼エビ海']=run('sea',17.9,24,1,700,'ebi');out['冬朝ルアー海']=run('sea',17.9,24,22,400,'lure');out['夏夜ひかり灯坂']=run('city',18.5,16.5,8,1300,'hika');out['春昼ルアー綿風']=run('farm',17.5,18.6,1,700,'lure');out['冬夜ひかり白鐘']=run('snow',19.4,18.5,22,1300,'hika');return out})()""")
    for k,v in res.items(): print(k,v)
    cov=await ev("""(()=>{const z={};for(const w of ['sea','canal','pond','ice'])for(const s of '0123')for(const t of 'mdn'){const k=G.FISH.filter(f=>f.w.includes(w)&&f.se.includes(s)&&f.t.includes(t)).length;if(k<2)z[w+s+t]=k}return z})()"""); print('thin',cov)
    # real fishing with simple play rate per rod
    print('win rate',await ev("""(()=>{const o={};G.loadMap('sea');for(const rod of ['rod1','rod2','rod3','rod4'])for(const fi of ['aji','tai','magu']){let w=0,tt=0;for(let k=0;k<40;k++){G.S.inv=[{id:rod,x:0,y:0,r:0},{id:'neri',x:0,y:1,r:0,n:20}];G.S.rod=rod;G.S.bait='neri';G.P.x=17.9;G.P.z=24;G.startFish();G.FI.fish={...G.IT[fi],junk:1};let n=0;while(G.FI&&G.FI.st!='bite'&&n++<600)G.step(.02);G.actDown();let q=[],res=0;n=0;while(G.FI&&n++<4000){const f=G.FI;q.push(f.zone);const z=q.length>14?q.shift():q[0];f.hold=f.pos+f.vel*.2<z;res=f.prog;G.step(.016)}tt+=n*.016;if(res>.9)w++;document.querySelector('#talk').hidden=true;G.ui.close&&0;const b=document.querySelector('#talk div button');b&&b.click()}o[rod+fi]=[w/40,+(tt/40).toFixed(1)]}return o})()"""))
    for d,t in [(1,700),(15,700),(22,1230)]:
      await ev(f"G.S.day={d};G.S.min={t};G.loadMap('farm');G.setZ(26);G.P.x=14;G.P.z=14"); await sim(2); await sh(f'season{d}')
    await ev("G.setZ(13);G.S.min=1079;G.loadMap('wsea')"); await sim(2); await pg.wait_for_timeout(700); print('closing',await ev("document.querySelector('#talk p').textContent")); await pg.click('#talk button'); await pg.wait_for_timeout(700); print(await ev("[G.S.map,G.P.x,G.P.z]"))
    await sh('night'); 
    await pg.set_viewport_size({'width':390,'height':780}); await ev("for(const i of ['tai','magu','unagi'])G.stow(i);G.loadMap('home');G.ui.bag()"); await pg.wait_for_timeout(200); await sh('pbag'); await ev("G.ui.close();G.ui.gear()"); await sh('pgear'); await ev("G.ui.close();G.S.min=800;G.loadMap('kaze')"); await sim(.5); await sh('pshop')
    # migration
    await ev(f"localStorage.setItem('yururi-ensen-1',JSON.stringify({json.dumps(OLD)}));Object.defineProperty(document,'hidden',{{get:()=>false}})"); await pg.reload(); await pg.wait_for_selector('#b1',timeout=60000); await pg.click('#b1'); print('mig',await ev("JSON.stringify([G.S.money,G.S.map,G.S.inv,G.S.box,G.S.bag,G.S.dex])"))
    await b.close()
asyncio.run(main())
