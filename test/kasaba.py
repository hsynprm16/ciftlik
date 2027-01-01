# İş kasabasını dener: python test/kasaba.py [ekran görüntüsü klasörü|-] [1|2|3]. 1: kurma, dağ ve takıcı, 2: pansiyon (restoran test/restoran.py'de), 3: aletler, çalışanlar, iki telefon
import sys
if len(sys.argv)>1 and sys.argv[1]=='-':sys.argv[1:2]=['']
PAR=sys.argv[2] if len(sys.argv)>2 else '123'
if len(sys.argv)>1 and not sys.argv[1]:sys.argv=sys.argv[:1]
from ortam import *
dur=lambda s,k,*a:s.evaluate(k,*a)
def gor(s,ad):
    if CIK:bekle(.35);s.screenshot(path=CIK/(ad+'.png'))
def git(s,yer):
    if yer=='koy':dur(s,"()=>__t.AX.git('koy')");olana(lambda:dur(s,"()=>__t.sahne=='ciftlik'&&__t.ks.koydeMi()"),'köye gidilir',20);bekle(.9);return
    dur(s,"y=>__t.sahneye(y)",yer);olana(lambda:dur(s,"()=>__t.sahne")==yer,'sahne açılır: '+yer,20);bekle(.9)
def temiz(s):
    for i in range(6):
        kapat(s);bekle(.25)
        if not dur(s,"()=>__t.acik()"):break
KUR="()=>{const S=__t.S;Object.assign(S,{lv:26,coin:900000,cap:9000,yeni:0});for(const k in __t.IT)S.store[k]=40;__t.dirty()}"
HEP="()=>{for(const b in __t.ks.KSB)__t.S.ks.b[b]=1;__t.S.bl.takici={s:3,q:[]};__t.S.ks.da={k:3,t:Date.now()-4*36e5-9e4,s:0};__t.S.ks.pn.o={0:1,1:2,2:3};for(const c in __t.ks.CEVHER)__t.S.ks.cv[c]=60;__t.dirty()}"
try:
  with sync_playwright() as p:
    b=p.webkit.launch()
    if '1' in PAR:
     a=ac(b,'/?db=yok',kayitYap(b,9,3000));bakD="()=>{__t.kamDur();__t.bak(__t.ks.DAG_YER[0],__t.ks.DAG_YER[1]-60,.9)}"
     dur(a,bakD);bekle(.5);gor(a,'dag-kilitli');a.touchscreen.tap(195,380);olana(lambda:dur(a,"()=>__t.sheet")=='kdag','dağa dokununca penceresi açılır');tamam(a.locator('[data-a=kdac]').count()==0,'10. seviyeden önce dağ açılmaz');dur(a,"()=>__t.closeS()")
     dur(a,KUR);dur(a,"()=>__t.ks.dagDokun()");bekle(.3);gor(a,'dag-ac');a.locator('[data-a=kdac]').click();tamam(S(a,'ks.da.k')==1,'dağ açılır');bekle(1);temiz(a);gor(a,'dag-acik')
     tamam(dur(a,"()=>__t.ks.dagSaat(__t.S,Date.now())")==3,'ilk vagon dolu gelir');dur(a,bakD);bekle(.3);a.touchscreen.tap(195,440);olana(lambda:dur(a,"()=>Object.keys(__t.S.ks.cv).length")>0,'dokununca cevher alınır');tamam(dur(a,"()=>__t.sheet")=='kdag','dağ penceresi açılır');bekle(.4);gor(a,'dag-pencere')
     for k in range(2,6):a.locator('[data-a=kdyk]').click();tamam(S(a,'ks.da.k')==k,f'dağ {k}. kademeye büyür');bekle(.2);temiz(a);dur(a,"()=>__t.openS('kdag')")
     tamam(a.locator('[data-a=kdyk]').count()==0,'en büyük dağ büyümez');dur(a,"()=>{__t.closeS();__t.S.ks.da.t-=20*36e5;__t.dirty()}");tamam(any('vagonu doldu' in q[1] for q in dur(a,"()=>__t.hazirlar().map(q=>[q[0],q[1]])")),'bugün ne hazır listesinde görünür');dur(a,bakD);bekle(1.3);gor(a,'dag-son')
     # takıcı: kur, takı yap, topla, sat
     dur(a,"()=>{const P=__t.pos('b:takici');__t.kamDur();__t.bak(P[0],P[1]-40,1.1)}");bekle(.4);gor(a,'takici-arsa');a.touchscreen.tap(195,440);olana(lambda:dur(a,"()=>__t.sheet")=='shop','takıcı arsasından dükkâna gidilir');a.locator('[data-a=kur][data-v=takici]').click();tamam(bool(dur(a,"()=>!!__t.S.bl.takici")),'takıcı kurulur');bekle(.8);temiz(a);gor(a,'takici')
     dur(a,"()=>{for(const c in __t.ks.CEVHER)__t.S.ks.cv[c]=60;__t.openS('cook','takici')}");bekle(.4);gor(a,'takilar');k0=S(a,'ks.cv.bakir');a.locator('[data-a=ck][data-v=bilezik]').click();tamam(S(a,'ks.cv.bakir')<k0,'takı cevheri keseden düşer');dur(a,"()=>{__t.S.bl.takici.q[0].e=1;__t.dirty()}");a.locator('[data-a=col]').click();tamam(S(a,'store.bilezik')==41,'takı ambara girer')
     a.locator('[data-a=tkt][data-v="2"]').click();bekle(.3);gor(a,'cevher-sat');n0=S(a,'coin');a.locator('[data-a=kcs]').first.click();tamam(S(a,'coin')>n0,'cevher satılır');dur(a,"()=>{__t.S.ks.cv={};__t.openS('cook','takici')}");a.locator('[data-r=bilezik] [data-a=kay]').first.click();olana(lambda:dur(a,"()=>__t.sheet")=='kdag','eksik cevhere dokununca dağa gidilir',5);dur(a,"()=>__t.closeS()")
     git(a,'koy');gor(a,'koy')
     for y in('pansiyon',):
         q=dur(a,"y=>__t.ks.KSB[y].at",y);dur(a,"([x,y])=>{__t.kamDur();__t.bak(x,y,1);__t.tapKoy(x,y-20)}",q);
         for i in range(6): # önünden köylü geçiyorsa geçmesi beklenir
             if dur(a,"()=>__t.sheet")!='kdost':break
             dur(a,"()=>__t.closeS()");bekle(5.5);dur(a,"([x,y])=>__t.tapKoy(x,y-20)",q)
         olana(lambda:dur(a,"()=>__t.sheet")=='kkur','haritada dokununca açılır: '+y);gor(a,'kur-'+y)
         a.locator('[data-a=kkr]').click();tamam(S(a,'ks.b.'+y)==1,'kurulur: '+y);bekle(.8);temiz(a);gor(a,'kuruldu-'+y)
     temiz(a);dur(a,"()=>{__t.kamDur();__t.bak(384,1060);__t.zum(1.1)}");bekle(1.5);temiz(a);gor(a,'arsa');a.touchscreen.tap(195,400);olana(lambda:dur(a,"()=>__t.sheet")=='kkur','restoran çiftlikteki arsasında açılır',12);gor(a,'kur-restoran');a.locator('[data-a=kkr]').click();tamam(S(a,'ks.b.restoran')==1,'restoran çiftlikte kurulur');bekle(.5);gor(a,'kutlama');temiz(a)
    if '2' in PAR:
     a=ac(b,'/?db=yok',kayitYap(b,20,3000));dur(a,KUR);dur(a,HEP)
     git(a,'koy');git(a,'pansiyon');gor(a,'pans');n0=S(a,'coin')
     dur(a,"()=>__t.ks.tapPans(__t.ks.PX(0),__t.ks.PY(0)-40)");tamam(dur(a,"()=>__t.sheet")=='koda','oda penceresi açılır');bekle(.8);gor(a,'oda');a.locator('[data-a=kkn]').click();tamam(S(a,'coin')>n0,'misafir öder');bekle(.6)
     dur(a,"()=>__t.ks.tapPans(__t.ks.PX(3),__t.ks.PY(3)-40)");bekle(.8);gor(a,'oda-ac');a.locator('[data-a=kod]').click();tamam(S(a,'ks.pn.o[3]')==1,'oda açılır');temiz(a)
     dur(a,"()=>__t.ks.tapPans(__t.ks.PX(5),__t.ks.PY(5)-40)");tamam(a.locator('[data-a=kod]:disabled').count()==1,'odalar sırayla açılır');dur(a,"()=>__t.closeS()");bekle(1);gor(a,'pans-2')
     dur(a,"()=>__t.ks.tapPans(300,1160)");olana(lambda:dur(a,"()=>__t.sahne")=='ciftlik','pansiyondan çıkılır',20)
    if '3' in PAR:
     a=ac(b,f'/#c={KOD}&ben=1',kayitYap(b,20,500));olana(lambda:a.locator('#orte').is_visible(),'ortak çiftlik kurulur');a.locator('#orte').click();olana(lambda:db()['kayit'],'kayıt oluşur');kapat(a);dur(a,KUR);dur(a,HEP)
     c=ac(b,f'/#c={KOD}&ben=2',kayitYap(b,2,77));olana(lambda:S(c,'lv')==26,'ikinci telefon katılır');temiz(c);tamam(S(c,'ks.b.pansiyon')==1,'binalar ikinci telefonda da var')
     dur(a,"()=>__t.openS('cook','takici')");a.locator('[data-a=tkt][data-v="1"]').click();tamam(dur(a,"()=>__t.sheet")=='kalet','aletler sekmesi açılır');gor(a,'aletler')
     n=a.locator('[data-a=kal]').count();tamam(n==8,'sekiz alet listelenir')
     for k in('sulama','orak','sulama','orak','sulama','orak','tencere'):
         dur(a,"()=>{for(const c in __t.ks.CEVHER)__t.S.ks.cv[c]=60;__t.openS('kalet',0)}");a.locator(f'[data-a=kal][data-v={k}]').click();bekle(.15);k=='tencere' and gor(a,'alet-hazir');temiz(a)
     tamam(S(a,'ks.al.sulama')==3 and S(a,'ks.al.orak')==3,'aletler son kademeye çıkar');tamam(dur(a,"()=>__t.ks.sureR('ekmek')<__t.DATA().RC.ekmek.t"),'tencere pişirmeyi kısaltır')
     # kaldırılan iş bürosu hiçbir yerde görünmez; lunaparkta günde bir tur atılır, ödülü iki telefonda bir kez sayılır
     tamam(dur(a,"()=>!__t.ks.KSB.buro&&!('cl'in __t.S.ks)&&!__t.DATA().V.includes('kburo')"),'iş bürosu yok')
     dur(a,"()=>{__t.S.lv=30;for(const y of['firin','klinik','lunapark'])for(const i of[0,1,2]){for(const k in __t.IT)__t.S.store[k]=40;for(const k in __t.ihtiyac(y,i))__t.kyVer(y,k,999)}__t.dirty()}");tamam(dur(a,"()=>['firin','klinik','lunapark'].every(y=>__t.kazanc(y))"),'fırın, klinik ve lunapark onarılır');olana(lambda:dur(c,"()=>__t.kazanc('lunapark')")==1,'ikinci telefonda da onarılmış görünür',12);temiz(a);temiz(c)
     dur(a,"()=>__t.closeS()");dur(a,"()=>{__t.kamDur();__t.bak(3522,2010,1);__t.tapKoy(3580,2040)}");olana(lambda:dur(a,"()=>__t.sheet")=='kyer','lunaparka dokununca penceresi açılır',8);bekle(.6);gor(a,'lunapark-pencere')
     olana(lambda:S(a,'coin')==S(c,'coin'),'altınlar eşit',12);n0=S(a,'coin');i0=S(a,'inci');a.locator('[data-v=kluna]').click();tamam(S(a,'coin')-n0==1000 and S(a,'inci')-i0==1,f"tur altın ve inci verir {S(a,'coin')-n0}");tamam(dur(a,"()=>__t.lunaDon()"),'dönme dolap hızlanır');bekle(.8);gor(a,'lunapark-tur');dur(a,"()=>__t.openS('kyer','lunapark')");tamam(a.locator('[data-v=kluna]:disabled').count()==1,'günde bir tur')
     dur(a,"()=>__t.closeS()");olana(lambda:S(c,'coin')==n0+1000 and bool(S(c,'dg.luna')),'tur ikinci telefonda da bir kez sayılır',12);dur(a,"()=>{__t.bak(3490,1640);__t.kamDur();__t.zum(.62)}");bekle(.4);gor(a,'firin-onu')
     # iki telefon aynı vagonu boşaltır: cevher bir kez sayılır
     olana(lambda:dur(c,"()=>__t.ks.dagSaat(__t.S,Date.now())")==4,'dolan vagon ikinci telefonda da görünür',12)
     top="()=>Object.values(__t.S.ks.cv).reduce((a,b)=>a+b,0)";olana(lambda:dur(a,top)==dur(c,top),'keseler eşit',10);t0=dur(a,top);dur(a,"()=>__t.ks.dagTopla()");t1=dur(a,top);dur(c,"()=>__t.ks.dagTopla()")
     bekle(3);w=[dur(q,"()=>JSON.stringify([Object.entries(__t.S.ks.cv).sort(),__t.S.ks.da.s])") for q in(a,c)];tamam(w[0]==w[1] and w[0].endswith(',4]') and t1>t0 and dur(a,top)==t1,'aynı vagon iki kez sayılmaz '+w[0])
     # tarlada aletler
     temiz(a);dur(a,"()=>{const S=__t.S,t=Date.now();for(let i=0;i<S.land;i++)S.plots[i]={c:'bugday',e:t+9e5,w:0};__t.dirty();__t.water(3)}")
     tamam(dur(a,"()=>typeof __t.water")=='function','sulama kancası var');tamam(dur(a,"()=>__t.S.plots.slice(0,__t.S.land).every(p=>p.w)"),'altın sulama kabı bütün tarlaları sular');bekle(.4);gor(a,'tarla-sulandi')
     dur(a,"()=>{const S=__t.S;for(let i=0;i<S.land;i++)S.plots[i].e=1;__t.boya(3)}");tamam(dur(a,"()=>__t.S.plots.slice(0,__t.S.land).every(p=>!p)"),'hızlı orak bütün ekinleri biçer');bekle(.4);gor(a,'tarla-bicildi')
     olana(lambda:dur(c,"()=>!!__t.S.ks.al.orak"),'aletler ikinci telefonda da var',10)
    a.reload();a.wait_for_function('window.__t&&__t.S');temiz(a);tamam(dur(a,"()=>Object.keys(__t.S.ks.b).length")==2,'yeniden açınca kasaba durur')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
