# İki oyunu yan yana dener: python test/iki.py [ekran görüntüsü klasörü]
from ortam import *
try:
  with sync_playwright() as p:
    b=p.webkit.launch()
    ileri=kayitYap(b,9,4321);geri=kayitYap(b,2,77)
    z=ac(b,f'/#c={KOD}&ben=1');olana(lambda:(z.evaluate('()=>__t.kapa()') if 'hoş geldin' in z.locator('#up').inner_text() else None) or 'Bu çiftlik boş' in z.locator('#up').inner_text(),'boş çiftlik ortak yapılamaz');tamam(db()['kayit'] is None and z.locator('#orte').count()==0,'boş çiftlikten kayıt yazılmaz');z.context.close()
    a=ac(b,f'/#c={KOD}&ben=1',ileri)
    olana(lambda:a.locator('#up').is_visible() and 'Ortak çiftlik bu olsun mu' in a.locator('#up').inner_text(),'eşe kurulum sorusu gelir')
    tamam('4.321' in a.locator('#up').inner_text(),'soru altını gösterir');tamam(db()['kayit'] is None,'onaydan önce hiçbir şey yazılmaz')
    if CIK:a.screenshot(path=CIK/'kurulum.png')
    a.get_by_role('button',name='Evet, ortak olsun').click()
    olana(lambda:db()['kayit'],'ortak kayıt oluşur')
    tamam(json.loads(a.evaluate("()=>localStorage.getItem('ciftlik1_tek')"))['coin']==4321,'eşin yedeği alınır');tamam(S(a,'coin')==4321 and S(a,'lv')==9,'eşin çiftliği aynı kalır')
    c=ac(b,f'/#c={KOD}&ben=2',geri);olana(lambda:S(c,'coin')==4321 and S(c,'lv')==9,'ikinci telefon ortak çiftliğe katılır')
    tamam(json.loads(c.evaluate("()=>localStorage.getItem('ciftlik1_tek')"))['coin']==77,'ikinci telefonun eski çiftliği yedekte')
    kapat(a);kapat(c)
    a.evaluate("()=>__t.plant(4,'bugday')");olana(lambda:S(c,'plots[4]?.c')=='bugday','ekilen tarla diğer telefonda görünür')
    # sürüklerken gelen değişiklik
    c.evaluate("()=>{const d=__t.S.decor[0];if(!__t.kavra(d.x,d.y-4))throw Error('süs tutulamadı')}")
    a.evaluate("()=>{__t.S.coin+=500;__t.dirty()}");time.sleep(2);tamam(S(c,'coin')==4321,'sürüklerken değişiklik bekler')
    c.evaluate('()=>__t.birak(1)');olana(lambda:S(c,'coin')==4821,'bırakınca değişiklik gelir')
    # açık pencere
    c.evaluate("()=>__t.openS('ekin',4)");a.evaluate("()=>{__t.S.plots[4]=null;__t.dirty()}");olana(lambda:S(c,'plots[4]') is None,'açık penceredeki tarla boşalır');tamam(c.evaluate('()=>__t.sheet')is None,'boşalan tarlanın penceresi kapanır')
    c.evaluate("()=>__t.openS('set')");t=c.locator('#sheet').inner_text();tamam('Ortak çiftlik: bağlı' in t,'ayarlar bağlı olduğunu söyler');tamam('Kodu yükle' not in t and 'Baştan başla' not in t,'tehlikeli düğmeler gizli')
    if CIK:c.screenshot(path=CIK/'ayarlar.png')
    c.evaluate('()=>__t.closeS()')
    # aynı anda
    a.evaluate("()=>{__t.S.coin+=100;__t.dirty()}");c.evaluate("()=>{__t.S.coin-=21;__t.dirty()}");olana(lambda:S(a,'coin')==4900 and S(c,'coin')==4900,'aynı anda kazanma ve harcama toplanır')
    # çevrimdışı ve yeniden açma
    c.context.set_offline(True);c.evaluate("()=>{__t.S.coin+=50;__t.dirty()}");time.sleep(1.5);c.context.set_offline(False);c.reload();c.wait_for_function('window.__t&&__t.S');olana(lambda:S(a,'coin')==4950 and S(c,'coin')==4950,'çevrimdışı kazanç sonradan gelir',12)
    n=db()['yazma'];time.sleep(4);tamam(db()['yazma']-n<=2,'boştayken gereksiz yazma yok (%d)'%(db()['yazma']-n))
    # adreste kod yokken de bağlı kalır (ana ekran simgesi)
    a.goto(U+'/simge.png');a.goto(U+'/');a.wait_for_function('window.__t&&__t.S');olana(lambda:a.evaluate('()=>!!__t.ORT?.bagliMi()'),'simge kodsuz adresle açılınca da bağlı')
    # eşin kaydı kendiliğinden değişmez
    d=ac(b,f'/#c={KOD}&ben=1',kayitli:=dict(ileri,coin=99999));olana(lambda:'Ortak çiftliğe geç' in d.locator('#up').inner_text(),'ben=1 için geçiş sorulur');tamam(S(d,'coin')==99999,'sormadan kayıt değişmez')
    # yapıştırarak bağlanma
    e=ac(b,'/',geri);kapat(e);tamam(not e.istek,'kodsuz oyunda ağ isteği yok');e.evaluate("()=>__t.openS('set')");e.fill('#obk',f'https://x/#c={KOD}&ben=2');e.locator('[data-a=obag]').click();olana(lambda:S(e,'coin')==4950,'bağlantı yapıştırınca bağlanır')
    # yedek alınamazsa bağlanma durur
    f=ac(b,'/',geri);kapat(f);f.evaluate("()=>{const g=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k.startsWith('ciftlik1_tek'))throw Error('dolu');return g.call(this,k,v)};__t.openS('set')}");f.fill('#obk',f'#c={KOD}&ben=2');f.locator('[data-a=obag]').click();time.sleep(1.5);tamam(S(f,'coin')==77,'yedek alınamazsa çiftlik değişmez')
    # eski kayıtlar
    for u in(None,1,3,4):
        k=None if u is None else {**{x:y for x,y in ileri.items() if x!='u'},**({'u':u} if u>1 else {}),'decor':[{'k':'lale','x':548,'y':752}]}
        g=ac(b,'/',k);kapat(g);time.sleep(.6);tamam(not g.istek and (k is None or S(g,'coin')>=4321),f'kayıt sürümü {u} açılır')
    if (K.parent/'kaynak/erkek.js').exists() and 'kz2' in (K.parent/'kaynak/dunya.js').read_text('utf8'):
        import time;exec((K/'iki_karakter.py').read_text('utf8'))
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]))
    print(len(gecen),'geçti');b.close()
finally:sun.kill()
