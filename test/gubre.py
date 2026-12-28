# Gübrelik, düzenli bahçe ve canlı armağanı: python test/gubre.py [klasör]
from ortam import *
up=lambda s:s.locator('#up').inner_text()
EN="()=>Object.entries(__t.DATA().GR).every(([g,d])=>(__t.S.an[g]||[]).length===d.max)"
try:
  with sync_playwright() as p:
    b=p.webkit.launch();cek=lambda s,ad,t=.5:CIK and (bekle(t),s.screenshot(path=CIK/(ad+'.png')))
    k=kayitYap(b,30,60000);k.update(ag=1,ar={'guney':1,'dogu':1},cap=2000,store={'bugday':60,'havuc':40,'patates':20,'misir':60},gub=3,land=40);k['bl'].pop('gubrelik',None);k['yer']={};T=int(time.time()*1000)
    k['plots']=[{'c':'safran','s':T,'e':T+36e6,'w':1} for _ in range(6)]+[None]*34;k['an']={g:[{'e':1}]*3 for g in('inek','tavuk','elma','kiraz','ari','limon')}
    x=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,locale='tr-TR',timezone_id='Europe/Istanbul');x.route('**/fonts.g*/**',lambda r:r.abort());x.add_init_script("if(!localStorage.getItem('ciftlik1')){localStorage.setItem('ciftlik_yenilik','11');localStorage.setItem('ciftlik_armagan','altin4');localStorage.setItem('ciftlik1',%s)}"%json.dumps(json.dumps(k)))
    a=x.new_page();sayfalar.append(a);a.on('pageerror',lambda q:hatalar.append(str(q)));a.goto(U+'/?db=yok');a.wait_for_function('window.__t&&__t.S');olana(lambda:'Bahçe düzene girdi' in up(a),'yenilik penceresi çıkar');cek(a,'yenilik12',1);kapat(a)
    tamam(a.evaluate(EN),'bütün ağaç ve hayvanlar en çok sayıda');tamam(S(a,'coin')==60000 and S(a,'ag')==2,'para değişmez, bahçe dizildi')
    for ad,X,Y,z in(('bahce',1500,1500,.62),('ciftlik',1300,1100,.42),('arsa',1640,1000,1)):a.evaluate("([x,y,z])=>{__t.kamDur();__t.bak(x,y);__t.zum(z)}",[X,Y,z]);cek(a,ad,.8)
    a.evaluate("()=>__t.openS('shop',1)");bekle(.3);a.locator('[data-a=kur][data-v=gubrelik]').click();bekle(.5);tamam(a.evaluate("()=>!!__t.S.bl.gubrelik") and S(a,'coin')==58800,'gübrelik 1.200 altına kurulur');cek(a,'kuruldu',1.5)
    a.evaluate("()=>__t.openS('cook','gubrelik')");bekle(.3);tamam(a.locator('[data-a=ck][data-v=ahir]').is_disabled(),'taze gübre yokken ahır gübresi yapılmaz');a.evaluate('()=>__t.closeS()')
    tg=S(a,'tg');a.evaluate("()=>{for(const q of __t.S.an.inek)q.e=1;for(const q of __t.S.an.tavuk)q.e=1;__t.tend('inek');__t.tend('tavuk')}");tamam(S(a,'tg')-tg==20,'6 inek 12, 8 tavuk 8 taze gübre bırakır')
    a.evaluate("()=>__t.openS('cook','gubrelik')");bekle(.3);cek(a,'gubrelik');a.locator('[data-a=ck][data-v=ahir]').click();a.locator('[data-a=ck][data-v=yesil]').click();tamam(S(a,'tg')==12 and a.evaluate("()=>__t.S.bl.gubrelik.q.length")==2,'iki iş sıraya girer, malzemesi düşer');cek(a,'sira')
    g=S(a,'gub');a.evaluate("()=>{for(const q of __t.S.bl.gubrelik.q)q.e=1;__t.openS('cook','gubrelik')}");a.locator('.act [data-a=col]').click();tamam(S(a,'gub')==g+3,'toplayınca 3 gübre gelir')
    e0=a.evaluate("()=>__t.S.plots.slice(0,6).map(p=>p.e-Date.now())");n=S(a,'gub');a.evaluate("()=>__t.openS('cook','gubrelik')");a.locator('[data-a=serp]').click();e1=a.evaluate("()=>__t.S.plots.slice(0,6).map(p=>p.e-Date.now())");tamam(S(a,'gub')==n-6 and all(y<x*.51 for x,y in zip(e0,e1)),'altı tarla birden gübrelenir')
    a.evaluate("()=>{__t.closeS();__t.openS('kafe')}");bekle(.3);t=a.locator('#sheet').inner_text();tamam('3.300' in t,'mola fiyatı seviyeyle büyür');a.evaluate("()=>{__t.closeS();__t.openS('shop',3)}");bekle(.3);tamam('10.500' in a.locator('#sheet').inner_text(),'ambar 10.500 altından başlar');a.locator('[data-a=cap]').click();bekle(.2);tamam(S(a,'cap')==2100 and '11.250' in a.locator('#sheet').inner_text(),'100 büyür, sonraki 11.250');cek(a,'arazi')
    yer=a.evaluate("()=>JSON.stringify([__t.S.yer,__t.S.tg,__t.S.gub])");a.evaluate('()=>{__t.closeS();__t.flush()}');a.reload();a.wait_for_function('window.__t&&__t.S');bekle(1);tamam(a.evaluate("()=>JSON.stringify([__t.S.yer,__t.S.tg,__t.S.gub])")==yer and 'Bahçe düzene' not in up(a),'yeniden açınca aynı, pencere bir kez');a.context.close()
    # ortak çiftlik: armağanı yalnız ikinci telefon verir, ötekine de ulaşır
    c1=ac(b,f'/#c={KOD}&ben=1',kayitYap(b,12,700),True);olana(lambda:c1.locator('#orte').is_visible(),'kurulum');c1.locator('#orte').click();olana(lambda:db()['kayit'],'ortak kayıt');kapat(c1);bekle(1.5);tamam(not c1.evaluate(EN),'birinci telefon tek başına almaz')
    c2=ac(b,f'/#c={KOD}&ben=2',kayitYap(b,2,5),True);kapat(c2);olana(lambda:'altın geldi' in up(c2),'önce altın',10);kapat(c2);olana(lambda:'doldu taştı' in up(c2),'sonra canlılar',10);cek(c2,'canli',1);tamam(c2.evaluate(EN),'hepsi en çok sayıda');olana(lambda:c1.evaluate(EN),'öteki telefona da ulaşır',10);tamam(a is not None and c1.evaluate("()=>JSON.stringify(__t.S.yer)")==c2.evaluate("()=>JSON.stringify(__t.S.yer)"),'iki telefonda ağaçlar aynı yerde')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
