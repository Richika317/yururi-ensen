import asyncio,subprocess,sys
from playwright.async_api import async_playwright
from PIL import Image
srv=subprocess.Popen(['python3','-m','http.server','8127','-d','.'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
MOCK="""if(!localStorage.getItem('yururi-q'))localStorage.setItem('yururi-q','0');
window._raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>String(f).includes('step(dt)')&&window._stop?0:window._raf(f);window.DB={docs:new Map(),subs:[],mode:MODE,n:0};const fire=()=>setTimeout(()=>DB.subs.forEach(f=>f({docs:[...DB.docs].map(([id,v])=>({id,exists:true,data:()=>v})),metadata:{fromCache:false}})),20);window.remote=(id,v)=>{v?DB.docs.set(id,v):DB.docs.delete(id);fire()};
const deny=()=>DB.mode=='ro'?Promise.reject({code:'invalid_argument'}):null;const ref=id=>({id,set:v=>deny()||(DB.docs.set(id,v),fire(),Promise.resolve()),delete:()=>deny()||(DB.docs.delete(id),fire(),Promise.resolve()),get:()=>Promise.resolve({exists:DB.docs.has(id),data:()=>DB.docs.get(id)}),acquire:()=>deny()||Promise.resolve({acquired:!DB.busy})});
const col={doc:id=>ref(id||'r'+(++DB.n)),limit:()=>col,onSnapshot:f=>{DB.subs.push(f);fire();return()=>{}}};window.claude={use:async n=>n=='db'&&DB.mode!='none'?{collection:()=>col,doc:p=>ref(p.split('/')[1])}:n=='user'?{can:async()=>DB.mode=='ro'?null:true}:null};"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    for mode,vw,vh in [x for x in [('rw',900,760),('ro',390,780),('none',390,700)] if x[0]==sys.argv[1]]:
      c=await b.new_context(viewport={'width':vw,'height':vh}); pg=await c.new_page(); pg.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:500])); ev=pg.evaluate; N=0
      await pg.add_init_script(MOCK.replace('MODE',"'"+mode+"'")); await pg.goto('http://localhost:8127/test.html'); await pg.wait_for_selector('#b2',timeout=90000)
      await pg.click('#b2'); await pg.wait_for_timeout(700); await pg.screenshot(path=f'd_{mode}_make.png'); await pg.click('#pan header [data-a=x]'); await pg.wait_for_timeout(900); await pg.click('#talk button');await pg.click('#talk button'); await ev('window._stop=1')
      await ev("['t1','b1','rod2','tai','h2','k1'].forEach(k=>G.stow(k));G.stow('neri',15);G.S.money=12340;G.hud();G.loadMap('sea')"); await pg.wait_for_timeout(300); await pg.click('[data-m=bag]'); await pg.wait_for_timeout(500)
      print('labels',await ev("(()=>{const r=[];const f=()=>{for(let i=0;i<4;i++)G.step(1/60);const n=G.near();return [n&&n.label,document.querySelector('#act').hidden?'-':document.querySelector('#act').innerText.trim()].join(':')};return r})()"))
      ids=await ev("G.S.inv.map(e=>e.id)"); await pg.locator('#ig .iv').nth(0).click(); await pg.wait_for_timeout(400); await pg.screenshot(path=f'd_{mode}_bag.png'); await pg.click('#inf [data-a=we]'); print(mode,'worn',await ev("[G.S.look.top,G.S.inv.map(e=>e.id).join()]")); await pg.click('[data-k=hat]'); print('hat',await ev("G.S.look.hat+'|'+G.S.inv.map(e=>e.id).join()"))
      for k in ['tai','neri','t12','rod2']:
        i=await ev(f"G.S.inv.findIndex(e=>e.id=='{k}')"); await pg.locator('#ig .iv').nth(i).click(); await pg.click('#inf [data-a=put]'); await pg.wait_for_timeout(200)
      print('toast',flush=True);print('toast',(await ev("document.querySelector('#toast').innerText")).replace('\n',' / ')); await pg.click('#pan header [data-a=x]'); await pg.wait_for_timeout(900)
      print('drops',await ev("JSON.stringify([...G.W.drops.keys()])"),'db',await ev("JSON.stringify([...DB.docs.values()].map(v=>v.i+v.n))"),'local',await ev("JSON.stringify(G.S.dr.map(o=>o.i+o.n))"),'inv',await ev("G.S.inv.map(e=>e.id).join()")); await ev("G.hud();G.R.shadowMap.needsUpdate=true;G.draw()"); await pg.screenshot(path=f'd_{mode}_map.png')
      await ev("remote('x1',{i:'apple',n:1,m:'sea',x:13.2,z:11.4,t:1});remote('bad',{i:'__proto__',n:1,m:'sea',x:13,z:11});remote('bad2',{i:'tai',m:'sea',x:'<b>',z:1});remote('x2',{i:'aji',n:1,m:'farm',x:14,z:12})"); await pg.wait_for_timeout(1200)
      print('remote',await ev("[...G.W.drops.keys()].join()"),'SHD',await ev("G.SHD.size"))
      t=await ev("(async()=>{const r=[];for(const i of G.W.inter.filter(i=>[...G.W.drops.values()].some(q=>q.it==i))){await i.act();await new Promise(r=>setTimeout(r,120))}await new Promise(r=>setTimeout(r,1300));return [G.S.inv.map(e=>e.id+(e.n||'')).join(),G.W.drops.size,DB.docs.size,JSON.stringify(G.S.tk),G.S.dr.length,G.DBW]})()"); print('took',t)
      await ev("G.loadMap('farm')"); print('farm',await ev("[...G.W.drops.keys()].join()")); 
      if mode=='rw':
        await ev("DB.busy=1"); await ev("(async()=>{await G.W.drops.get('x2').it.act()})()"); print('busy pick',await ev("[G.has('aji'),document.querySelector('#toast').innerText]"))
        await ev("G.loadMap('home')"); await ev("G.dropItem(G.S.inv[0])"); print('home',await ev("JSON.stringify(G.S.dr)")); print('shop',await ev("(G.loadMap('tackle'),G.dropItem(G.S.inv[0]))"))
        await ev("G.loadMap('home');G.S.box.s1=1;G.W.inter.find(i=>i.label.includes('タンス')).act()"); await pg.wait_for_timeout(500); await pg.screenshot(path='d_store.png'); await ev("G.ui.close();G.ui.note('me')"); await pg.wait_for_timeout(300); await pg.click('#body [data-a=lk]'); await pg.wait_for_timeout(500); await pg.screenshot(path='d_look.png')
      await c.close()
    await b.close()
try: asyncio.run(main())
finally: srv.kill()
