import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8126','-d','.'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(); await pg.goto('http://localhost:8126/tex/grass.jpg')
    print(await pg.evaluate("""async()=>{const o={},c=new OfflineAudioContext(2,44100,44100);for(const n of ['m_city','m_snow','m_sea','m_farm','m_home','m_night','m_title','m_shop','m_casino','a_cri','a_wind'])try{const b=await c.decodeAudioData(await (await fetch('/audio/'+n+'.mp3')).arrayBuffer());o[n]=b.duration.toFixed(2)}catch(e){o[n]=String(e)}return o}""")); await b.close()
try: asyncio.run(main())
finally: srv.kill()
