# Üretim yerleri: biten ürün toplanana kadar yerini tutar: python test/sira.py [klasör]
from ortam import *
try:
  with sync_playwright() as p:
    b=p.webkit.launch();a=ac(b,'/?db=yok');kapat(a)
    q=lambda:a.evaluate("()=>__t.S.bl.firin.q.length");yap=lambda:a.evaluate("()=>__t.AX.ck('ekmek')")
    kur=lambda biten,suren,s=8:a.evaluate("([n,m,s])=>{const S=__t.S,t=Date.now();S.lv=20;S.cap=2000;S.store={bugday:300};S.bl.firin={s,q:[]};for(let i=0;i<n;i++)S.bl.firin.q.push({r:'ekmek',s:1,e:2,i:'b'+i});for(let i=0;i<m;i++)S.bl.firin.q.push({r:'ekmek',s:t,e:t+6e5*(i+1),i:'s'+i});__t.closeS();__t.openS('cook','firin')}",[biten,suren,s])
    bos=lambda:a.locator('.sira .bos').count();dug=lambda:a.locator('[data-a=ck][data-v=ekmek]')
    kur(1,7);bekle(.3);tamam(bos()==0 and dug().is_disabled(),'biten ürün yerini tutar, 8 yer dolu görünür');yap();tamam(q()==8,'toplamadan yenisi başlamaz');tamam('Önce hazır olanları topla' in a.locator('body').inner_text(),'nedeni yazılır');CIK and a.screenshot(path=CIK/'sira.png')
    a.locator('.act [data-a=col]').click();bekle(.3);tamam(q()==7 and bos()==1 and a.evaluate("()=>__t.S.store.ekmek")==1,'toplayınca yer açılır');dug().click();tamam(q()==8,'boşalan yere yenisi konur')
    kur(0,8);bekle(.3);yap();tamam(q()==8 and 'Sıra dolu' in a.locator('body').inner_text(),'hepsi sürerken sıra dolu der')
    kur(2,1);bekle(.3);tamam(bos()==5,'boş yerler doğru sayılır');dug().click();tamam(q()==4,'boş yer varken üretim sürer')
    kur(12,2);bekle(.3);a.locator('.act [data-a=col]').click();tamam(q()==2 and a.evaluate("()=>__t.S.store.ekmek")==12,'eski kayıttaki fazla ürün kaybolmaz')
    # "Hepsini topla" öteki binaları da toplar, "Hazır" yalnız açık olanı
    iki=lambda cap=2000,dolu=0:(kur(2,1),a.evaluate("([c,d])=>{const S=__t.S;S.cap=c;S.store={ekmek:0,misir:d};S.gub=0;S.bl.sut={s:3,q:[{r:'peynir',s:1,e:2,i:'p'},{r:'peynir',s:1,e:9e12,i:'r'}]};S.bl.gubrelik={s:3,q:[{r:'yesil',s:1,e:2,i:'g'}]};__t.closeS();__t.openS('cook','firin')}",[cap,dolu]),bekle(.3))
    say=lambda:a.evaluate("()=>{const S=__t.S;return[S.store.ekmek||0,S.store.peynir||0,S.gub,S.bl.firin.q.length,S.bl.sut.q.length,S.bl.gubrelik.q.length]}")
    iki();d=a.locator('.act [data-a=col]');tamam('(4)' in d.inner_text(),'düğme bütün binalardaki hazırları sayar');CIK and a.screenshot(path=CIK/'hepsi.png');d.click();tamam(say()==[2,1,1,1,1,0],'bütün binalar birden toplanır, sürenler kalır '+str(say()));bekle(.2);CIK and a.screenshot(path=CIK/'hepsi2.png');tamam(a.locator('.act [data-a=col]').count()==0,'hazır kalmayınca düğme gider')
    iki();a.locator('.sira [data-a=colb]').first.click();tamam(say()==[2,0,0,1,2,1],'Hazır yazısına dokununca yalnız o bina toplanır')
    a.evaluate("()=>__t.openS('cook','mutfak')");iki(100,99);a.locator('.act [data-a=col]').click();x=say();tamam(x[0]+x[1]==1 and x[3]+x[4]==4 and x[2]==1,'ambar dolunca kalanlar binada bekler '+str(x))
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
