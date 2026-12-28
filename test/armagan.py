# Bir kerelik altın hediyesi: python test/armagan.py [klasör]
from ortam import *
up=lambda s:s.locator('#up').inner_text()
try:
  with sync_playwright() as p:
    b=p.webkit.launch();ileri=kayitYap(b,12,4321)
    a=ac(b,f'/#c={KOD}&ben=1',ileri,True);olana(lambda:a.locator('#orte').is_visible(),'kurulum');a.locator('#orte').click();olana(lambda:db()['kayit'],'ortak kayıt');kapat(a);bekle(2);tamam(S(a,'coin')==4321,'eşin telefonu tek başına hediye almaz')
    c=ac(b,f'/#c={KOD}&ben=2',kayitYap(b,2,77),True);kapat(c);olana(lambda:'altın geldi' in up(c),'hediye penceresi çıkar',10);CIK and (bekle(.5),c.screenshot(path=CIK/'armagan.png'));tamam(S(c,'coin')==104321,'100.000 altın eklenir')
    olana(lambda:S(a,'coin')==104321,'eşin telefonuna da ulaşır',10);bekle(1.5)
    c.reload();c.wait_for_function('window.__t&&__t.S');bekle(4);tamam('altın geldi' not in up(c),'yeniden açınca pencere çıkmaz');tamam(S(c,'coin')==104321 and S(a,'coin')==104321,'ikinci kez verilmez')
    d=ac(b,'/',kayitYap(b,5,100),True);kapat(d);bekle(2);tamam(S(d,'coin')==100,'ortak olmayan oyuna verilmez')
    # tek başına oynayan, güncellemeden sonraki ilk açılışta bir kez alır
    x=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,locale='tr-TR');x.route('**/fonts.g*/**',lambda r:r.abort());x.add_init_script("if(!localStorage.getItem('ciftlik1')){localStorage.setItem('ciftlik_yenilik','10');localStorage.setItem('ciftlik_armagan','altin3');localStorage.setItem('ciftlik1',%s)}"%json.dumps(json.dumps(kayitYap(b,12,500))))
    e=x.new_page();sayfalar.append(e);e.on('pageerror',lambda q:hatalar.append(str(q)));e.goto(U+'/?db=yok');e.wait_for_function('window.__t&&__t.S');olana(lambda:'Çiftlik büyüdü' in up(e) and '100.000 altın' in up(e),'yenilik penceresi hediyeyi yazar');CIK and (bekle(.8),e.screenshot(path=CIK/'yenilik11.png'));tamam(S(e,'coin')==100500 and S(e,'cap')==2000,'100.000 altın ve 2000 ambar')
    e.evaluate('()=>__t.flush()');e.reload();e.wait_for_function('window.__t&&__t.S');bekle(1);tamam(S(e,'coin')==100500 and 'Çiftlik büyüdü' not in up(e),'ikinci açılışta yeniden verilmez')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
