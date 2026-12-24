# Kayıt güvenliği denemeleri: python test/guvenlik.py
from ortam import *
disk=lambda s:s.evaluate("()=>JSON.parse(localStorage.getItem('ciftlik1'))")
try:
  with sync_playwright() as p:
    b=p.webkit.launch();ileri=kayitYap(b,9,4321);geri=kayitYap(b,2,77)
    a=ac(b,f'/#c={KOD}&ben=1',ileri);olana(lambda:a.locator('#orte').is_visible(),'kurulum sorulur')
    a.route('**/kayit.json',lambda r:r.fulfill(status=503,body='{}'));a.locator('#orte').click();olana(lambda:'yeniden soracağım' in a.locator('#toast').inner_text(),'kurulum başarısızlığı söylenir',15);a.unroute('**/kayit.json');olana(lambda:a.locator('#orte').is_visible(),'kurulum olmazsa yeniden sorulur',12);tamam(S(a,'coin')==4321 and db()['kayit'] is None,'başarısız kurulum çiftliği değiştirmez');a.locator('#orte').click();olana(lambda:db()['kayit'],'kurulur')
    c=ac(b,f'/#c={KOD}&ben=2',geri);olana(lambda:S(c,'coin')==4321,'katılır');kapat(a);kapat(c)
    # aynı telefonda iki sekme
    a2=a.context.new_page();a2.goto(U+f'/#c={KOD}&ben=1');a2.wait_for_function('window.__t&&__t.S');kapat(a2)
    a2.evaluate("()=>{__t.S.coin+=5000;__t.dirty()}");olana(lambda:S(c,'coin')==9321 and disk(a2)['coin']==9321,'yeni sekmenin kazancı gider')
    a.evaluate("()=>{__t.S.coin-=1;__t.flush()}");tamam(disk(a2)['coin']==9321,'eski sekme kayda yazamaz')
    a.close();a2.close();a=a2=None;time.sleep(.3)
    n=c.context;time.sleep(1.5);tamam(json.loads(db()['kayit']['j'])['coin']==9321 and S(c,'coin')==9321,'ortak çiftlik geri gitmez')
    # misafir penceresi
    c.evaluate("()=>{const g={f:0,k:'bugday',n:1,c:9,i:2,x:0,y:0,yol:[],go:0,fx:1,b:0,sab:150};__t.openS('misafir',g)}")
    e=ac(b,f'/#c={KOD}&ben=2',geri);olana(lambda:S(e,'coin')==9321,'üçüncü ekran bağlanır');kapat(e);e.evaluate("()=>{__t.S.coin+=9;__t.dirty()}");olana(lambda:S(c,'coin')==9330,'değişiklik gelir');tamam(c.evaluate('()=>__t.sheet')=='misafir','misafir penceresi açık kalır');c.evaluate('()=>__t.closeS()')
    # karışan bağlantı
    cok=dict(ileri,lv=30,coin=99999);f=ac(b,f'/#c={KOD}&ben=2',cok);olana(lambda:'daha ileride' in f.locator('#up').inner_text(),'ileri çiftlik sorulmadan değişmez');tamam(S(f,'coin')==99999 and S(f,'lv')==30,'ileri çiftlik duruyor')
    f.locator('#orth').click();time.sleep(1.2);tamam(S(f,'coin')==99999 and json.loads(db()['kayit']['j'])['lv']==9,'vazgeçince iki çiftlik de aynı kalır')
    # ayrılma
    e.evaluate("()=>__t.openS('set')");e.locator('[data-a=oayr]').click();e.locator('#orte').click();olana(lambda:S(e,'coin')==77 and S(e,'lv')==2,'ayrılınca önceki çiftlik döner');tamam(S(e,'kr.tip') is None,'önceki görünüş de döner')
    e.evaluate("()=>{__t.S.coin+=1;__t.dirty()}");e.reload();e.wait_for_function('window.__t&&__t.S');time.sleep(1.5);tamam(S(e,'coin')==78 and json.loads(db()['kayit']['j'])['coin']==9330,'ayrılan çiftlik ortak kaydı etkilemez')
    # gün farkı
    r=c.evaluate("()=>{const d=new Date(Date.now()+864e5);__t.S.gun={d:`${d.getFullYear()}-${d.getMonth()+1}-${d.getDate()}`,g:[],b:0};__t.gunluk();return __t.S.gun.g.length}");tamam(r==0,'yarının işleri silinip yeniden üretilmez')
    hatalar[:]=[h for h in hatalar if '503' not in h];tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
