"""スマホの長押し: 虫眼鏡の元になる既定動作が止まっているか、タップは今までどおり効くか"""
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    c=await b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True); pg=await c.new_page(); pg.on('pageerror',lambda e:print('ERR',str(e)[:300])); ev=pg.evaluate
    await pg.add_init_script("localStorage.setItem('yururi-q','0');window.LOG=[];addEventListener('touchstart',e=>LOG.push(e.defaultPrevented))")
    await pg.goto('http://localhost:8100/test.html'); await pg.wait_for_selector('#b2',timeout=90000); cdp=await c.new_cdp_session(pg); ok=True
    async def press(sel,ms,dx=.5,dy=.5):
      r=await ev("s=>{const r=document.querySelector(s).getBoundingClientRect();return[r.x,r.y,r.width,r.height]}",sel); x,y=r[0]+r[2]*dx,r[1]+r[3]*dy; await ev("LOG.length=0")
      await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]}); await pg.wait_for_timeout(ms); mid=await ev("[G.P.x,G.P.z,String(getSelection())]")
      await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]}); await pg.wait_for_timeout(500); return (await ev("LOG[0]")),mid
    def chk(n,v):
      nonlocal ok; ok&=bool(v); print('OK' if v else 'NG',n)
    r=await press('#b2',60); await pg.wait_for_timeout(1500); chk('タイトルのボタンが押せる',r[0] and await ev("!document.querySelector('#pan').hidden"))
    await press('#pan header [data-a=x]',60); await pg.wait_for_timeout(2500); chk('パネルの×が押せる',await ev("document.querySelector('#pan').hidden"))
    for _ in range(8):
      if await ev("document.querySelector('#talk').hidden"): break
      await press('#talk button:last-child',60); await pg.wait_for_timeout(700)
    chk('会話が進む',await ev("document.querySelector('#talk').hidden"))
    await ev("G.P.x=14;G.P.z=12.6"); await pg.wait_for_timeout(1500); a=await ev("[G.P.x,G.P.z]"); r=await press('#gl',5000,.5,.78); print('移動',a,r[1]); chk('地面の長押しで既定動作が止まる',r[0] and r[1][2]==''); chk('長押しで歩く',abs(r[1][0]-a[0])+abs(r[1][1]-a[1])>.2)
    r=await press('#stn',900); chk('駅名標の長押し',r[0]); r=await press('#todo',900); chk('目標メモの長押し',r[0])
    r=await press('[data-m=bag]',60); await pg.wait_for_timeout(900); chk('もちものが開く',r[0] and await ev("document.querySelector('#pan h2').textContent=='もちもの'"))
    n=await ev("(()=>{G.ui.close();G.stow('tai');G.ui.bag();return G.S.inv.length})()"); await pg.wait_for_timeout(500); r=await press('#ig .iv',900); chk('アイテムの長押しと選択',r[0] and await ev("document.querySelector('#inf h3')!=null"))
    r=await press('#inf [data-a=rot]',60); chk('パネルのボタンは今までどおり',r[0] is False)
    await ev("G.ui.close();G.hud()"); v=await ev("[...document.querySelectorAll('#hud *,#pan *,#talk *')].filter(e=>!e.matches('input,textarea')&&getComputedStyle(e).userSelect!='none').length"); chk('選べる文字がない',v==0)
    print('RESULT','OK' if ok else 'NG'); await b.close()
asyncio.run(main())
