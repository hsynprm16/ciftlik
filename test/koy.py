# Köyü baştan sona dener: python test/koy.py [ekran görüntüsü klasörü] [1|2]. 1: onarım ve pencereler, 2: konak ve şenlik oyunları; verilmezse ikisi de
from ortam import *
PAR=sys.argv[2] if len(sys.argv)>2 else '12'
def gor(s,ad):
    if CIK:s.screenshot(path=CIK/(ad+'.png'))
def dur(s,k,*a):return s.evaluate(k,*a)
KUR="""()=>{const S=__t.S;Object.assign(S,{lv:26,coin:500000,cap:9000,yeni:0});for(const k in __t.IT)S.store[k]=80;__t.dirty()}"""
def git(s,yer,sn=12):
    if yer=='koy':s.evaluate("()=>__t.AX.git('koy')");olana(lambda:s.evaluate("()=>__t.sahne=='ciftlik'&&__t.ks.koydeMi()"),'köye gidilir',sn);bekle(.6);return
    s.evaluate("y=>__t.sahneye(y)",yer);olana(lambda:s.evaluate("()=>__t.sahne")==yer,'sahne açılır: '+yer,sn);bekle(.6)
dokun=lambda s,p,fn='tapKoy':s.evaluate("([p,f])=>__t[f](p[0],p[1])",[p,fn])
try:
  with sync_playwright() as p:
    b=p.webkit.launch()
    # köy 5. seviyeden önce kapalı, düğme çarşıya götürür
    a=ac(b,f'/#c={KOD}&ben=1',kayitYap(b,4,500));olana(lambda:a.locator('#orte').is_visible(),'ortak çiftlik kurulur');a.locator('#orte').click();olana(lambda:db()['kayit'],'kayıt oluşur');kapat(a)
    c=ac(b,f'/#c={KOD}&ben=2',kayitYap(b,2,77));olana(lambda:S(c,'lv')==4,'ikinci telefon katılır');kapat(c)
    a.locator('#carb').click();olana(lambda:dur(a,"()=>__t.sahne")=='carsi','4. seviyede düğme çarşıya götürür');a.locator('#carb').click();olana(lambda:dur(a,"()=>__t.sahne")=='ciftlik','çiftliğe dönülür');bekle(.6)
    dokun(a,[3700,1722]);tamam(dur(a,"()=>!__t.sheet"),'5. seviyeden önce köy görünür ama açılmaz');dur(a,KUR);dur(a,"()=>__t.openS('gez',1)");bekle(.4);gor(a,'yerler');a.locator('[data-a=git][data-v=koy]').click();olana(lambda:dur(a,"()=>__t.sahne=='ciftlik'&&__t.ks.koydeMi()"),'pusuladan köye gidilir, çiftlikten çıkılmaz');olana(lambda:dur(a,"()=>!!__t.RB2"),'köyün resimleri kendiliğinden iner',15);bekle(1.2);gor(a,'koy-yikik')
    olana(lambda:S(c,'lv')==26,'ikinci telefon yeni hâli alır');git(c,'koy');olana(lambda:dur(c,"()=>__t.kz2&&__t.kz2.s")=='ciftlik','öbür oyuncu çiftlikte görünür',10)
    # onarım: çeşmeyi iki telefon birlikte bitirir
    dokun(a,[3700,1722]);olana(lambda:dur(a,"()=>__t.sheet")=='kyer','çeşmenin penceresi açılır');bekle(.4);gor(a,'onarim')
    once=S(a,'coin')
    while dur(a,"()=>__t.asama('cesme')")<1:a.locator('[data-a=kver]:not(:disabled)').first.click()
    kapat(a);tamam(dur(a,"()=>__t.asama('cesme')")==1,'birinci aşama biter');tamam(S(a,'coin')>once,'malzemenin parası ve ödül gelir');olana(lambda:dur(c,"()=>__t.asama('cesme')")==1,'aşama ikinci telefona ulaşır')
    kapat(c);bekle(2);kapat(c)
    dur(c,"()=>{for(const i of[1,2])for(const k in __t.ihtiyac('cesme',i))__t.kyVer('cesme',k,999)}");olana(lambda:dur(c,"()=>__t.acik()"),'bitince kutlama çıkar');bekle(.5);gor(c,'toren');kapat(c);dur(a,"()=>{__t.closeS()}")
    olana(lambda:dur(a,"()=>__t.kazanc('cesme')")==1,'çeşme iki telefonda da canlanır');olana(lambda:dur(a,"()=>__t.acik()"),'kutlamayı öbür telefon da görür',8);bekle(2.5)
    for s in(a,c):
        for i in range(4):kapat(s);bekle(1.1)
    n=S(a,'inci');bekle(1.5);tamam(S(a,'inci')==n==S(c,'inci'),'ödül bir kez verilir');dokun(a,[3700,1722])
    for i in range(6): # önünden köylü ya da kedi geçiyorsa geçmesi beklenir
        if dur(a,"()=>__t.sheet")=='kyer':break
        dur(a,"()=>__t.closeS()");kapat(a);bekle(1);dokun(a,[3700+(-32,32,0)[i%3],1700])
    olana(lambda:dur(a,"()=>__t.sheet")=='kyer' and '%' in a.locator('#shb').inner_text(),'iki oyuncunun katkısı görünür');bekle(.4);gor(a,'katki');dur(a,"()=>__t.closeS()")
    # bütün yerler
    dur(a,"()=>{__t.S.lv=28;for(const y in __t.KOY)for(const i of[0,1,2]){for(const k in __t.IT)__t.S.store[k]=80;for(const k in __t.ihtiyac(y,i))__t.kyVer(y,k,999)}}");tamam(dur(a,"()=>__t.koyCan()")==33,'on bir yer de onarılır')
    for i in range(30):
        kapat(a);dur(a,"()=>__t.koyGor()")
        if not dur(a,"()=>__t.acik()"):break
    olana(lambda:dur(c,"()=>__t.koyCan()")==33,'onarılan köy ikinci telefonda da aynıdır');bekle(1);gor(a,'koy-canli')
    if '1' in PAR:
     # dostluk
     dur(a,"()=>{__t.S.store.recel=80;__t.openS('kdost',0)}");bekle(.3);gor(a,'dost');p0=dur(a,"()=>__t.S.do[0]||0");a.locator('[data-a=khed][data-v=recel]').click();tamam(dur(a,"()=>__t.S.do[0]")-p0 in(10,20),'sevdiği hediye 10 puan verir');tamam(a.locator('[data-a=khed]').count()==0,'günde bir hediye')
     tamam(dur(a,"()=>__t.openS('cook','mutfak')??document.querySelector('#shb').innerText.includes('3. kalpte öğretir')"),'köylü tarifi kilitli görünür');dur(a,"()=>{__t.S.do[0]=140;__t.dirty()}");tamam(dur(a,"()=>!!document.querySelector('[data-a=ck][data-v=tarhana]')"),'3. kalpte tarif açılır');dur(a,"()=>__t.closeS()")
     # tren
     dur(a,"()=>__t.koyTik()");olana(lambda:dur(a,"()=>!!__t.S.tr?.y"),'tren gelir');bekle(1);dur(a,"()=>{for(const k in __t.IT)__t.S.store[k]=80;__t.openS('ktren')}");bekle(.4);gor(a,'tren')
     while dur(a,"()=>!!__t.S.tr.y"):a.locator('[data-a=ktrv]').first.click();
     tamam(dur(a,"()=>!!__t.S.tr.at"),'tren dolunca kalkar');kapat(a);olana(lambda:dur(c,"()=>!!__t.S.tr?.at"),'ikinci telefonda da kalkar')
     # pazar
     dur(a,"()=>__t.openS('kpazar')");bekle(.3);gor(a,'pazar')
     while a.locator('[data-a=kpz]:not(:disabled)').count():a.locator('[data-a=kpz]:not(:disabled)').first.click()
     tamam(S(a,'pz.n')==12,'pazarda günlük sınır işler')
     # müze
     dur(a,"()=>{__t.closeS();for(const k in __t.ESKI)if(k!=='tac')__t.S.mz[k]=1;__t.openS('kmuze')}");bekle(.4);gor(a,'muze');dur(a,"()=>{__t.closeS();for(let i=0;i<60&&!__t.S.mz.tac;i++)__t.parcaBul(1)}");olana(lambda:S(a,'mz.tac')==1,'son parça bulunur')
     for i in range(8):bekle(1.1);kapat(a)
     # çay
     dur(a,"()=>__t.AX.kac('kcay')");tamam(S(a,'bo.x')>time.time()*1000,'çay puanı artırır')
    if '2' in PAR:
     # konak
     git(a,'konak');gor(a,'konak-bos');dur(a,"()=>{let i=0;__t.S.coin=1e6;for(const y in __t.ESYA){__t.openS('kesya',y);const L=document.querySelectorAll('[data-a=kes]');L[i++%3].click()}}");tamam(dur(a,"()=>Object.keys(__t.S.ko.y).length")==16,'on altı eşyanın hepsi konur');bekle(1.2);gor(a,'konak-salon')
     for o in('yatak','mutfak','teras'):dur(a,"o=>__t.bak(300,__t.odaY(o)+225)",o);bekle(.5);gor(a,'konak-'+o)
     dur(a,"()=>__t.tapKonak(155,__t.odaY('teras')+240)");tamam(dur(a,"()=>__t.sheet")=='kesya','eşyaya dokununca seçenekler açılır');bekle(.6);gor(a,'esya');dur(a,"()=>__t.closeS()");olana(lambda:dur(c,"()=>Object.keys(__t.S.ko.y).length")==16,'eşyalar ikinci telefonda da görünür')
     a.locator('#carb').click();olana(lambda:dur(a,"()=>__t.sahne")=='ciftlik' and dur(a,"()=>__t.ks.koydeMi()"),'konaktan köydeki yerine çıkılır');bekle(.6)
     # şenlik oyunları
     for i,t in enumerate(['kartopu','ucurtma','balikyaris','hasat']):
         kapat(a);dur(a,"t=>{__t.closeS();__t.oyunAc(t)}",t);olana(lambda:dur(a,"()=>!!__t.oyun"),t+' açılır');olana(lambda:dur(a,"()=>__t.oyun&&__t.oyun.g>=0"),t+' başlar',7);k=a.locator('#oyc').bounding_box()
         for j in range(24):
             dur(a,"([x,y])=>{const c=document.getElementById('oyc'),r=c.getBoundingClientRect(),o={clientX:r.left+x*r.width,clientY:r.top+y*r.height,pointerId:1,bubbles:true};c.dispatchEvent(new PointerEvent('pointerdown',o));setTimeout(()=>c.dispatchEvent(new PointerEvent('pointerup',o)),70)}",[(j*37%90+5)/100,(j*23%60+35)/100]);bekle(.12)
             if j==14:gor(a,'oyun-'+t)
         tamam(dur(a,"()=>!!__t.oyun&&Number.isFinite(__t.oyun.p)"),t+' oynanır');n=S(a,'sn.n') if S(a,'sn.d') else 0;dur(a,"()=>{__t.oyun.p=88;__t.oyun.t=99}");olana(lambda:dur(a,"()=>!__t.oyun&&__t.acik()"),t+' biter');tamam(S(a,'sn.n')==min(3,n+1),t+' hakkı sayılır');i==0 and (bekle(.4),gor(a,'sonuc'))
     kapat(a);dur(a,"()=>__t.oyunAc('hasat')");a.locator('#oyx').click();tamam(dur(a,"()=>!__t.oyun"),'oyundan çıkılır')
     for i in range(6):bekle(1.1);kapat(a)
    # köydeki bütün dokunma noktaları
    for ad,pt,sh in[('pazar',[3700,1872],'kpazar'),('pano',[3552,1734],'kpano'),('şenlik',[3872,1740],'ksenlik'),('konak',[3272,1690],'kyer')]:
        # önünden köylü geçiyorsa dokunuşu o alır (kdost), geçince yinelenir
        for i in range(8):
            dur(a,"()=>__t.closeS()");dokun(a,pt)
            if dur(a,"()=>__t.sheet")!='kdost':break
            bekle(5.5)
        olana(lambda:dur(a,"()=>__t.sheet")==sh,'haritada açılır: '+ad)
    dur(a,"()=>__t.closeS()");tamam(dur(a,"()=>__t.sureR('un')<__t.DATA().RC.un.t"),'değirmen unu çabuklaştırır')
    a.reload();a.wait_for_function('window.__t&&__t.S');kapat(a);tamam(dur(a,"()=>__t.koyCan()===33&&Object.keys(__t.S.ko.y).length===%d"%(16 if '2' in PAR else 0)),'yeniden açınca köy durur');bekle(3);tamam(not dur(a,"()=>__t.acik()"),'görülen kutlama yinelenmez')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
