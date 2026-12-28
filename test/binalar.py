# Bütün binaları yan yana çizer: python test/binalar.py klasör
import subprocess,sys,pathlib
from playwright.sync_api import sync_playwright
K=pathlib.Path(__file__).parent;sun=subprocess.Popen(['node',str(K/'sunucu.js')],stdout=subprocess.PIPE,text=True);U=sun.stdout.readline().strip()
try:
  with sync_playwright() as p:
    b=p.webkit.launch();s=b.new_page(viewport={'width':1200,'height':1100});h=[];s.on('pageerror',lambda e:h.append(str(e)));s.goto(U+'/?db=yok');s.wait_for_function('window.__t',timeout=8000)
    s.evaluate("""()=>{const c=document.createElement('canvas');c.width=1200;c.height=1100;c.style='position:fixed;inset:0;z-index:99999;background:#7fc850';document.body.append(c);const g=c.getContext('2d');
     ['firin','sut','recel','degirmen','dokuma','sabun','tatlici','serbetci','kuruyemis','kahveci','ambar','ev'].forEach((k,i)=>{const s=__t.bina(k),x=160+(i%4)*295,y=270+(i/4|0)*340;g.drawImage(s.c,x-s.ox*1.35,y-s.oy*1.35,s.w*1.35,s.h*1.35);if(k!=='ev'){const q=__t.icon('b_'+k);g.drawImage(q.c,x+80,y+10,56,56)}})}""")
    s.screenshot(path=pathlib.Path(sys.argv[1])/'binalar.png');b.close();print('hata:',h)
finally:sun.kill()
