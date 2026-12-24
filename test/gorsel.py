# Karakterlerin görünüş tablosunu çizer: python test/gorsel.py klasör
import subprocess,sys,pathlib
from playwright.sync_api import sync_playwright
K=pathlib.Path(__file__).parent;sun=subprocess.Popen(['node',str(K/'sunucu.js')],stdout=subprocess.PIPE,text=True);U=sun.stdout.readline().strip()
try:
  with sync_playwright() as p:
    b=p.webkit.launch();s=b.new_page(viewport={'width':1200,'height':1500});h=[];s.on('pageerror',lambda e:h.append(str(e)));s.goto(U+'/?db=yok');s.wait_for_function('window.__t',timeout=8000)
    s.evaluate("""()=>{const c=document.createElement('canvas');c.width=1200;c.height=1500;c.style='position:fixed;inset:0;z-index:99999;background:#cfe6b4';document.body.append(c);const g=c.getContext('2d'),E=__t.KR0E(),L=[];
     const t=(o,ad,...a)=>L.push([o,ad,a]);t(E,'ön');t(E,'yürür 1',1);t(E,'yürür 3',3);t(E,'arka',0,1);t(E,'göz kırpar',0,0,1);t(__t.KR0(),'kadın');
     for(const k in __t.DOLAP)if(k.startsWith('e_'))for(const v in __t.DOLAP[k])if(E[k]!==v)t({...E,[k]:v},__t.DOLAP[k][v][0]);
     t({...E,e_sac:'kivircik'},'kıvırcık arka',0,1);t({...E,e_ust:'takim',e_alt:'siyah',e_sakal:'kisa',e_sac:'yana',kas:2},'takım');t({...E,e_ust:'tulum',e_sapka:'hasir',e_ayakkabi:'lastik',e_sakal:'biyik'},'çiftçi',1);t({...E,e_ust:'kareli',e_sapka:'kasket',e_sakal:'gur',kas:0},'kareli');
     L.forEach(([o,ad,a],i)=>{g.save();g.translate(100+(i%6)*200,215+(i/6|0)*245);g.scale(1.15,1.15);__t.ciz(g,()=>__t.kisiCiz(o,...a));g.restore();g.font='15px sans-serif';g.textAlign='center';g.fillStyle='#234';g.fillText(ad,100+(i%6)*200,240+(i/6|0)*245)})}""")
    s.screenshot(path=pathlib.Path(sys.argv[1])/'karakter.png');b.close();print('hata:',h)
finally:sun.kill()
