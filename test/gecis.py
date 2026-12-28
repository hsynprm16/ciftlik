# Yayındaki sürümden yenisine geçişte kiralık çiftçinin iadesi. Önce yayındaki index.html ile resim dosyasını bir klasöre koy: OYUN_ESKI=klasör/index.html python test/gecis.py
from ortam import *
os.environ.pop('OYUN_ESKI') # yalnız sunucu eski sayfayı versin
yeni=lambda s:s.context.add_cookies([{'name':'yeni','value':'1','url':U}])
def surum(s):
    try:return s.evaluate("()=>!!window.__t?.IT?.salep")
    except Exception as e:
        if 'navigation' in str(e):return False # sayfa tam o anda kendini yeniliyor
        raise
try:
  with sync_playwright() as p:
    b=p.webkit.launch();ileri=kayitYap(b,24,54321);t=int(time.time()*1000);G=864e5;ileri['ks'].update(b={'buro':1},cl={'ciftci':{'b':t+3*G,'g':3,'t':t},'bakici':{'b':t+3*G,'g':3,'t':t}});ileri['store']={'bugday':12}
    a=ac(b,f'/#c={KOD}&ben=1',ileri);olana(lambda:a.locator('#orte').is_visible(),'yayındaki sürümde ortak çiftlik kurulur');tamam(not surum(a),'önce eski sürüm açık');a.locator('#orte').click();olana(lambda:db()['kayit'],'kayıt oluşur');kapat(a)
    c=ac(b,f'/#c={KOD}&ben=2',kayitYap(b,2,77));olana(lambda:S(c,'coin')==54321,'ikinci telefon katılır');kapat(c);bekle(1);tamam(db()['kayit'].get('s')==16 and bool(S(c,'ks.cl.ciftci')),'çiftçi iki telefonda da işte')
    yeni(a);yeni(c);a.reload();a.wait_for_function('window.__t&&__t.S');tamam(surum(a),'birinci telefon yeni sürümde');son=54321+3*800
    tamam(a.locator('#up').is_hidden(),'güncelleme penceresi çıkmaz');olana(lambda:S(a,'coin')==son,f'üç günün ücreti geri gelir ({son})');tamam(a.evaluate("()=>Object.keys(__t.S.ks.cl).join()")=='bakici','yalnız çiftçi gider')
    a.evaluate("()=>{__t.S.coin+=1;__t.dirty()}");olana(lambda:db()['kayit'].get('s')==17,'yeni sürüm yazar',12);olana(lambda:surum(c),'ikinci telefon kendiliğinden yenilenir',15);c.wait_for_function('window.__t&&__t.S')
    olana(lambda:S(c,'coin')==son+1 and S(a,'coin')==son+1,'iade iki telefonda da bir kez sayılır',10);c.evaluate("()=>{__t.S.coin+=1;__t.dirty()}");olana(lambda:S(a,'coin')==son+2,'birlikte ilerlerler');a.reload();a.wait_for_function('window.__t&&__t.S');bekle(2);tamam(S(a,'coin')==son+2==json.loads(db()['kayit']['j'])['coin'],'yeniden açınca iade tekrarlanmaz')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
