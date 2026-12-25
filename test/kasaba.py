# İş kasabasını dener: python test/kasaba.py [ekran görüntüsü klasörü|-] [1|2|3]. 1: kurma ve maden, 2: restoran ve pansiyon, 3: aletler, çalışanlar, iki telefon
import sys
if len(sys.argv)>1 and sys.argv[1]=='-':sys.argv[1:2]=['']
PAR=sys.argv[2] if len(sys.argv)>2 else '123'
if len(sys.argv)>1 and not sys.argv[1]:sys.argv=sys.argv[:1]
from ortam import *
dur=lambda s,k,*a:s.evaluate(k,*a)
def gor(s,ad):
    if CIK:bekle(.35);s.screenshot(path=CIK/(ad+'.png'))
def git(s,yer):dur(s,"y=>__t.sahneye(y)",yer);olana(lambda:dur(s,"()=>__t.sahne")==yer,'sahne açılır: '+yer,20);bekle(.9)
def temiz(s):
    for i in range(6):
        kapat(s);bekle(.25)
        if not dur(s,"()=>__t.acik()"):break
KUR="()=>{const S=__t.S;Object.assign(S,{lv:26,coin:900000,cap:9000,yeni:0});for(const k in __t.IT)S.store[k]=40;__t.dirty()}"
HEP="()=>{for(const b in __t.ks.KSB)__t.S.ks.b[b]=1;__t.S.ks.pn.o={0:1,1:2,2:3};for(const c in __t.ks.CEVHER)__t.S.ks.cv[c]=60;__t.dirty()}"
try:
  with sync_playwright() as p:
    b=p.webkit.launch()
    if '1' in PAR:
     a=ac(b,'/?db=yok',kayitYap(b,9,3000));git(a,'koy');dur(a,"()=>{__t.bak(1850,1000);__t.kamDur();__t.zum(.62)}");gor(a,'kilitli')
     dur(a,"()=>__t.ks.ksAc('maden')");tamam(dur(a,"()=>__t.sheet")=='kkur' and a.locator('[data-a=kkr]').count()==0,'10. seviyeden önce maden açılmaz');dur(a,"()=>__t.closeS()")
     dur(a,KUR)
     for y in('maden','atolye','restoran','buro','pansiyon'):
         q=dur(a,"y=>__t.ks.KSB[y].at",y);dur(a,"([x,y])=>{__t.bak(x,y);__t.tapKoy(x,y-20)}",q);olana(lambda:dur(a,"()=>__t.sheet")=='kkur','haritada dokununca açılır: '+y);gor(a,'kur-'+y) if y in('maden','pansiyon') else None
         a.locator('[data-a=kkr]').click();tamam(S(a,'ks.b.'+y)==1,'kurulur: '+y);bekle(.4);y=='restoran' and gor(a,'kutlama');temiz(a)
     bekle(1);dur(a,"()=>{__t.bak(1850,1000);__t.kamDur();__t.zum(.62)}");gor(a,'harita-dogu');dur(a,"()=>{__t.bak(1850,1350);__t.kamDur();__t.zum(.62)}");gor(a,'harita-guney');dur(a,"()=>{__t.bak(1300,800);__t.kamDur();__t.zum(.62)}");gor(a,'harita-orta')
     q=dur(a,"()=>__t.ks.KSB.maden.at");dur(a,"([x,y])=>__t.tapKoy(x,y-20)",q);olana(lambda:dur(a,"()=>__t.sahne")=='maden','madene haritadan girilir',20);bekle(1);gor(a,'maden-ilk')
     # katlar: merdivene inen sütunu kaz
     for kat in range(1,8):
         dur(a,"()=>{__t.S.ks.md.e[1]=[30,Date.now()]}")
         y=dur(a,"()=>{const m=__t.ks.mdMerdiven(__t.S.ks.md.k),L=[];for(let i=m%5;i<=m;i+=5)L.push(i);return L}")
         for i in y:
             dur(a,"i=>__t.ks.tapMaden(__t.ks.MDX(i),__t.ks.MDY(i)-10)",i);bekle(.22)
             if not dur(a,"i=>__t.ks.mdAcik(i)",i):raise SystemExit(f'✖ kare açılmadı {kat} {i}')
             if dur(a,"()=>__t.S.ks.md.e[1][0]")<8:dur(a,"()=>{__t.S.ks.md.e[1]=[30,Date.now()]}")
         bekle(.4);kat in(1,5) and gor(a,f'maden-{kat}')
         dur(a,"i=>__t.ks.tapMaden(__t.ks.MDX(i),__t.ks.MDY(i))",y[-1]);olana(lambda:S(a,'ks.md.k')==kat+1,f'{kat+1}. kata inilir',12);bekle(.8);temiz(a)
     tamam(dur(a,"()=>Object.keys(__t.S.ks.cv).length")>0,'cevher çıkar');bekle(.6);gor(a,'maden-8')
     dur(a,"()=>{__t.S.ks.md.e[1]=[0,Date.now()];__t.ks.mdKaz(0)}");tamam(dur(a,"()=>__t.sheet")=='kmaden','enerji bitince azık penceresi açılır');gor(a,'azik');a.locator('[data-a=kaz]:not(:disabled)').first.click();tamam(S(a,'ks.md.e[1][0]')==10,'azık enerji verir');dur(a,"()=>__t.closeS()")
     for k in(12,17):dur(a,"k=>{__t.S.ks.md={...__t.S.ks.md,k,r:[0,1,2,3,4,6,7,8,12]};__t.sahneye('koy')}",k);olana(lambda:dur(a,"()=>__t.sahne")=='koy','köye çıkılır',20);bekle(.8);git(a,'maden');gor(a,f'maden-{k}')
     a.locator('#carb').click();olana(lambda:dur(a,"()=>__t.sahne")=='koy','düğmeyle köye çıkılır',20)
    if '2' in PAR:
     a=ac(b,'/?db=yok',kayitYap(b,20,3000));dur(a,KUR);dur(a,HEP);git(a,'koy');git(a,'restoran');gor(a,'rest-bos')
     n0=S(a,'coin');dur(a,"()=>__t.ks.tapRest(__t.ks.RSX[0][0],__t.ks.RSX[0][1]-20)");olana(lambda:S(a,'ks.rs.p')==1,'masaya dokununca servis edilir',12);tamam(S(a,'coin')>n0,'müşteri öder');gor(a,'rest-servis')
     dur(a,"()=>__t.ks.tapRest(300,340)");tamam(dur(a,"()=>__t.sheet")=='kmenu','menü açılır');gor(a,'menu')
     for i in range(8):a.locator('[data-a=kmn]').nth(i).click()
     tamam(dur(a,"()=>__t.S.ks.rs.m.length")<=6,'menü altı yemekle sınırlı');dur(a,"()=>__t.closeS()")
     for y,t in(('bar',[300,400]),('kose',[506,390]),('tablo',[118,276]),('lamba',[300,464])):dur(a,"q=>__t.ks.tapRest(...q)",t);tamam(dur(a,"()=>__t.sheet")=='krd','dekor penceresi: '+y);y=='kose' and (bekle(1),gor(a,'dekor'));a.locator('[data-a=krs]').first.click();tamam(S(a,'ks.rs.y.'+y)=='a','dekor konur: '+y);temiz(a)
     bekle(1);gor(a,'rest-dekor-a')
     dur(a,"()=>{Object.assign(__t.S.ks.rs,{p:220,y:{masa:'c',bar:'c',kose:'c',tablo:'c',lamba:'c'}});for(const y of['masa','bar','kose','tablo','lamba'])__t.S.ks.rs.v[y+':c']=1;__t.dirty()}");bekle(1.5);gor(a,'rest-5-yildiz')
     i=S(a,'inci');dur(a,"()=>__t.ks.tapRest(300,570)");olana(lambda:S(a,'inci')==i+1,'ünlü misafir inci bırakır',12);gor(a,'unlu');temiz(a);dur(a,"()=>{__t.S.ks.rs.y.masa='b'}")
     dur(a,"()=>{Object.assign(__t.S.ks.rs.y,{bar:'b',kose:'b',tablo:'b',lamba:'b'});__t.dirty();__t.openS('kyldz')}");gor(a,'yildiz');dur(a,"()=>__t.closeS()");bekle(1);gor(a,'rest-dekor-b')
     git(a,'koy');git(a,'pansiyon');gor(a,'pans');n0=S(a,'coin')
     dur(a,"()=>__t.ks.tapPans(__t.ks.PX(0),__t.ks.PY(0)-40)");tamam(dur(a,"()=>__t.sheet")=='koda','oda penceresi açılır');bekle(.8);gor(a,'oda');a.locator('[data-a=kkn]').click();tamam(S(a,'coin')>n0,'misafir öder');bekle(.6)
     dur(a,"()=>__t.ks.tapPans(__t.ks.PX(3),__t.ks.PY(3)-40)");bekle(.8);gor(a,'oda-ac');a.locator('[data-a=kod]').click();tamam(S(a,'ks.pn.o[3]')==1,'oda açılır');temiz(a)
     dur(a,"()=>__t.ks.tapPans(__t.ks.PX(5),__t.ks.PY(5)-40)");tamam(a.locator('[data-a=kod]:disabled').count()==1,'odalar sırayla açılır');dur(a,"()=>__t.closeS()");bekle(1);gor(a,'pans-2')
     dur(a,"()=>__t.ks.tapPans(300,1160)");olana(lambda:dur(a,"()=>__t.sahne")=='koy','pansiyondan çıkılır',20)
    if '3' in PAR:
     a=ac(b,f'/#c={KOD}&ben=1',kayitYap(b,20,500));olana(lambda:a.locator('#orte').is_visible(),'ortak çiftlik kurulur');a.locator('#orte').click();olana(lambda:db()['kayit'],'kayıt oluşur');kapat(a);dur(a,KUR);dur(a,HEP)
     c=ac(b,f'/#c={KOD}&ben=2',kayitYap(b,2,77));olana(lambda:S(c,'lv')==26,'ikinci telefon katılır');temiz(c);tamam(S(c,'ks.b.pansiyon')==1,'binalar ikinci telefonda da var')
     git(a,'koy');git(c,'koy');dur(a,"()=>__t.ks.ksAc('atolye')");tamam(dur(a,"()=>__t.sheet")=='kalet','atölye açılır');gor(a,'aletler')
     n=a.locator('[data-a=kal]').count();tamam(n==8,'sekiz alet listelenir')
     for k in('sulama','orak','sulama','orak','sulama','orak','tencere'):
         dur(a,"()=>{for(const c in __t.ks.CEVHER)__t.S.ks.cv[c]=60;__t.openS('kalet',0)}");a.locator(f'[data-a=kal][data-v={k}]').click();bekle(.15);k=='tencere' and gor(a,'alet-hazir');temiz(a)
     tamam(S(a,'ks.al.sulama')==3 and S(a,'ks.al.orak')==3,'aletler son kademeye çıkar');tamam(dur(a,"()=>__t.ks.sureR('ekmek')<__t.DATA().RC.ekmek.t"),'tencere pişirmeyi kısaltır')
     dur(a,"()=>__t.openS('kalet',1)");gor(a,'takilar');a.locator('[data-a=ktk]').nth(2).click();olana(lambda:dur(a,"()=>__t.oyun?.tur")=='ors','örs oyunu açılır');olana(lambda:dur(a,"()=>__t.oyun?.g>=0"),'geri sayım biter')
     for i in range(5):
         dur(a,"()=>{const c=document.getElementById('oyc'),r=c.getBoundingClientRect(),o={clientX:r.left+r.width/2,clientY:r.top+r.height/2,pointerId:1,bubbles:true};c.dispatchEvent(new PointerEvent('pointerdown',o));c.dispatchEvent(new PointerEvent('pointerup',o))}");bekle(.12);i==2 and gor(a,'ors');bekle(.5)
     olana(lambda:S(a,'ks.cv.yuzuk')==1,'takı keseye konur',8);gor(a,'taki');temiz(a);dur(a,"()=>__t.openS('kalet',2)");gor(a,'sat');n0=S(a,'coin');a.locator('[data-a=kcs]').first.click();tamam(S(a,'coin')>n0,'takı satılır');dur(a,"()=>__t.closeS()")
     dur(a,"()=>__t.ks.ksAc('buro')");bekle(.3);gor(a,'buro')
     for k in('ciftci','bakici','asci','madenci','garson'):a.locator(f'[data-a=kis][data-v="{k}:3"]').click();tamam(dur(a,"k=>!!__t.S.ks.cl[k]",k),'işe girer: '+k)
     dur(a,"()=>{for(const k in __t.S.ks.cl)__t.S.ks.cl[k].t-=5*36e5;__t.dirty();__t.openS('kburo')}");bekle(.3);gor(a,'buro-sepet');n=a.locator('[data-a=ksp]').count();tamam(n==3,'üç sepet birikir')
     for i in range(3):a.locator('[data-a=ksp]').first.click()
     tamam(a.locator('[data-a=ksp]').count()==0,'sepetler boşalır '+a.evaluate("()=>document.body.innerText.slice(-300)+JSON.stringify([__t.S.ks.cl,__t.S.cap,Object.values(__t.S.store).reduce((a,b)=>a+b),Date.now()])")[-420:].replace(chr(10),' ')*bool(a.locator('[data-a=ksp]').count()));dur(a,"()=>__t.closeS()");olana(lambda:dur(c,"()=>Object.keys(__t.S.ks.cl).length")==5,'çalışanlar ikinci telefonda da görünür',10);bekle(.6);dur(a,"()=>{__t.bak(1900,1130);__t.kamDur();__t.zum(.62)}");gor(a,'buro-onu')
     # iki telefon aynı madende
     git(a,'maden');git(c,'maden');dur(a,"()=>__t.ks.mdKaz(0)");dur(c,"()=>__t.ks.mdKaz(4)");olana(lambda:all(dur(s,"()=>__t.S.ks.md.r.length")==2 for s in(a,c)),'iki oyuncunun kazdığı birleşir',12);olana(lambda:dur(c,"()=>__t.kz2&&__t.kz2.s")=='maden','madende birbirlerini görürler',10);gor(c,'maden-iki')
     # tarlada aletler
     git(a,'koy');git(a,'ciftlik');temiz(a);dur(a,"()=>{const S=__t.S,t=Date.now();for(let i=0;i<S.land;i++)S.plots[i]={c:'bugday',e:t+9e5,w:0};__t.dirty();__t.water(3)}")
     tamam(dur(a,"()=>typeof __t.water")=='function','sulama kancası var');tamam(dur(a,"()=>__t.S.plots.slice(0,__t.S.land).every(p=>p.w)"),'altın sulama kabı bütün tarlaları sular');bekle(.4);gor(a,'tarla-sulandi')
     dur(a,"()=>{const S=__t.S;for(let i=0;i<S.land;i++)S.plots[i].e=1;__t.boya(3)}");tamam(dur(a,"()=>__t.S.plots.slice(0,__t.S.land).every(p=>!p)"),'hızlı orak bütün ekinleri biçer');bekle(.4);gor(a,'tarla-bicildi')
     olana(lambda:dur(c,"()=>!!__t.S.ks.al.orak"),'aletler ikinci telefonda da var',10)
    a.reload();a.wait_for_function('window.__t&&__t.S');temiz(a);tamam(dur(a,"()=>Object.keys(__t.S.ks.b).length")==5,'yeniden açınca kasaba durur')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
