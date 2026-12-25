# Bir kerelik altın hediyesi: python test/armagan.py [klasör]
from ortam import *
up=lambda s:s.locator('#up').inner_text()
try:
  with sync_playwright() as p:
    b=p.webkit.launch();ileri=kayitYap(b,12,4321)
    a=ac(b,f'/#c={KOD}&ben=1',ileri,True);olana(lambda:a.locator('#orte').is_visible(),'kurulum');a.locator('#orte').click();olana(lambda:db()['kayit'],'ortak kayıt');kapat(a);bekle(2);tamam(S(a,'coin')==4321,'eşin telefonu tek başına hediye almaz')
    c=ac(b,f'/#c={KOD}&ben=2',kayitYap(b,2,77),True);olana(lambda:(kapat(c) if 'altın geldi' not in up(c) else None) or 'altın geldi' in up(c),'hediye penceresi çıkar',10);CIK and (bekle(.5),c.screenshot(path=CIK/'armagan.png'));tamam(S(c,'coin')==14321,'10.000 altın eklenir')
    olana(lambda:S(a,'coin')==14321,'eşin telefonuna da ulaşır',10);bekle(1.5)
    c.reload();c.wait_for_function('window.__t&&__t.S');bekle(4);tamam('altın geldi' not in up(c),'yeniden açınca pencere çıkmaz');tamam(S(c,'coin')==14321 and S(a,'coin')==14321,'ikinci kez verilmez')
    d=ac(b,'/',kayitYap(b,5,100),True);kapat(d);bekle(2);tamam(S(d,'coin')==100,'ortak olmayan oyuna verilmez')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
