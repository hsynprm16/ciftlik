# Ustalık yıldızları, "Doldur" düğmesi, "Bugün ne hazır?" listesi: python test/usta.py [klasör]
from ortam import *
cek=lambda ad:CIK and (bekle(.5),a.screenshot(path=CIK/(ad+'.png')))
try:
  with sync_playwright() as p:
    b=p.webkit.launch();a=ac(b,'/?db=yok');kapat(a);d=a.evaluate
    d("()=>{const S=__t.S;S.lv=20;S.cap=2000;S.store={bugday:17,yumurta:9};S.us={ekmek:24};S.bl.firin={s:8,q:[{r:'ekmek',s:1,e:2,i:'a'}]};__t.closeS();__t.openS('cook','firin')}");bekle(.3)
    y=lambda:a.locator('[data-r=ekmek] .usyld');tamam('24/25' in y().inner_text(),'tarifte ustalık sayacı görünür');dl=lambda:a.locator('[data-a=dls][data-v=ekmek]')
    tamam(dl().inner_text().strip()=='Doldur 5','Doldur malzemenin yettiğini yazar');cek('yildiz0');dl().click();tamam(d("()=>[__t.S.bl.firin.q.length,__t.S.store.bugday]")==[6,2],'boş yerler malzeme yettiğince dolar');tamam(dl().count()==0,'malzeme bitince düğme gider')
    s0=d("()=>__t.sureR('ekmek')");a.locator('.act [data-a=col]').click();bekle(.4);tamam('Ustalık yıldızı' in a.locator('#up').inner_text(),'yıldız kutlanır');cek('kutlama');kapat(a);tamam(d("()=>__t.sureR('ekmek')")<s0*.91 and '25/100' in y().inner_text(),'birinci yıldız süreyi kısaltır')
    d("()=>{const S=__t.S;S.us.ekmek=100;S.store.ekmek=5;S.store.bugday=300;S.bl.firin.q=[];__t.dirty()}");dl().click();tamam(d("()=>__t.S.bl.firin.q.length")==8,'8 yer tek dokunuşta dolar');cek('dolu');d("()=>{const S=__t.S;S.us.kurabiye=300;S.us.simit=30;S.store.yumurta=9;__t.dirty();document.querySelector('#shb').scrollTop=330}");cek('kart')
    c=S(a,'coin');d("()=>{__t.openS('barn');document.querySelector('#shb [data-v=ekmek]').click()}");bekle(.2);a.locator('[data-a=sat]').click();tamam(S(a,'coin')-c==31,'ikinci yıldızda pahalıya satılır');a.reload();a.wait_for_function('window.__t&&__t.S');kapat(a);tamam(d("()=>__t.S.us.ekmek")==100,'yıldızlar kayıtta kalır')
    # hazır işler
    d("""()=>{const S=__t.S,G=__t.DATA().GR,t=Date.now();for(const b in __t.ks.KSB)S.ks.b[b]=1;for(const y in __t.KOY)__t.KOY[y].m.forEach((m,i)=>{for(const k in m)S.kt[y+':'+i+':'+k]=m[k]});S.lv=26;for(const k in __t.DATA().IT)S.store[k]=9;for(const g in G)S.an[g]=[{e:1},{e:0}];S.plots[0]={c:'bugday',s:0,e:1,w:0};S.bl.firin.q=[{r:'ekmek',s:1,e:2,i:'z'}];S.tz[0]={k:'ekmek',n:1,c:9,e:1,f:0};S.te={cr:[{k:'ekmek',n:1,d:0,c:5,x:1}],end:t+9e6};S.gift.d='';S.ca='';__t.closeS();__t.dirty()}""")
    olana(lambda:int(a.locator('#gezb s').inner_text() if a.locator('#gezb s').count() else 0)>=12,'pusulada bekleyen iş sayısı');a.locator('#gezb').click();bekle(.4);L,m=d("()=>{__t.openS('gez');return[__t.hazirlar().map(q=>q[1]),document.querySelectorAll('[data-a=hz]').length]}");print('   ',m,L);tamam(len(L)>=14 and m==len(L),'hazır işler listelenir');cek('hazir');d("()=>document.querySelector('#shb').scrollTop=700");cek('hazir2')
    for i in range(len(L)):
        d("()=>{for(let i=0;i<9&&__t.acik();i++)__t.kapa();if(__t.sf()!=='ciftlik')__t.sahneye('ciftlik')}");a.wait_for_function("()=>__t.sahne==='ciftlik'&&!document.querySelector('#perde').classList.contains('on')");
        if not d("ad=>{__t.openS('gez');const b=[...document.querySelectorAll('#shb .ac')].find(e=>e.querySelector('h3').textContent===ad);b?.querySelector('[data-a=hz]').click();return!!b}",L[i]):continue
        bekle(.9 if i<12 else 1.4)
        tamam(not hatalar and (d("()=>__t.sheet")!='gez'),'götürür: '+L[i])
    d("()=>{for(let i=0;i<9&&__t.acik();i++)__t.kapa();__t.openS('gez',1)}");tamam(a.locator('[data-a=git]').count()>=15,'yerler ikinci sekmede')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
