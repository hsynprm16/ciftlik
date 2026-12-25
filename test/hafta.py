# Haftalık hedef ve sen yokken özeti: python test/hafta.py [klasör]
from ortam import *
foto=lambda s,ad:CIK and (bekle(.45),s.screenshot(path=CIK/(ad+'.png')))
up=lambda s:s.locator('#up').inner_text()
sh_=lambda s:s.locator('#sheet').text_content()
paket="()=>{const[x,y]=__t.paketler().find(p=>p[2]);__t.tap(x,y-10)}"
es="()=>{const k=__t.kz2;__t.tap(k.x,k.y-50)}"
try:
  with sync_playwright() as p:
    b=p.webkit.launch();ileri=kayitYap(b,12,4321);ileri['st']={'balik':1};geri=kayitYap(b,2,77)
    a=ac(b,f'/#c={KOD}&ben=1',ileri);olana(lambda:a.locator('#orte').is_visible(),'kurulum');a.locator('#orte').click();olana(lambda:db()['kayit'],'ortak kayıt')
    c=ac(b,f'/#c={KOD}&ben=2',geri);olana(lambda:S(c,'coin')==4321,'katılır');kapat(a);kapat(c);olana(lambda:a.evaluate('()=>__t.yanimda()') and c.evaluate('()=>__t.yanimda()'),'ikisi de oyunda')
    # haftalık hedef
    olana(lambda:S(a,'hf') and S(c,'hf') and S(a,'hf.d')==a.evaluate('()=>__t.haftaD()') and S(a,'hf')==S(c,'hf'),'haftanın hedefi iki telefonda aynı');w=S(a,'hf.w');K=sorted(w,key=lambda k:-w[k]);print(w);tamam(len(K)==3,'üç ürün istenir')
    a.evaluate("()=>{const S=__t.S;S.cap=9000;for(const k in S.hf.w)S.store[k]=200;__t.dirty()}");olana(lambda:S(c,'store').get(K[0])==200,'ambar ulaşır')
    a.evaluate("()=>__t.openS('ach',2)");foto(a,'hafta0');n0=S(a,'coin');a.locator(f'[data-a=kat][data-v="{K[0]}:1"]').click();tamam(S(a,'coin')>n0 and S(a,'store')[K[0]]==199,'katkı ambardan düşer, altını ödenir')
    c.evaluate("k=>__t.katki(k,3)",K[0]);olana(lambda:S(a,'hf.p')[ '1'][K[0]]==1 and S(a,'hf.p')['2'].get(K[0])==3 and S(c,'hf.p')['1'].get(K[0])==1,'aynı anda verilenler toplanır')
    tamam('Bu hafta' in sh_(a),'pencere açık kalır');foto(a,'hafta');a.evaluate('()=>__t.closeS()');inci=S(a,'inci')
    a.evaluate("k=>__t.katki(k,999)",K[0]);a.evaluate("k=>__t.katki(k,999)",K[1]);olana(lambda:S(c,'hf.p')['1'].get(K[1])==w[K[1]],'katkı gider');tamam(S(a,'hf.p')['1'][K[0]]==w[K[0]]-3,'gerekenden fazlası alınmaz')
    # son ürünü ikisi aynı anda bitirir
    y=w[K[2]]//2;a.evaluate("([k,n])=>__t.katki(k,n)",[K[2],y]);c.evaluate("([k,n])=>__t.katki(k,n)",[K[2],w[K[2]]-y])
    olana(lambda:S(a,'hf.o')==1 and S(c,'hf.o')==1,'birlikte tamamlanır');olana(lambda:'tamam!' in up(a) and 'tamam!' in up(c),'kutlama iki telefonda da çıkar');foto(a,'odul');bekle(1.5)
    sus=a.evaluate("()=>Object.entries(__t.S.env).filter(q=>q[0].startsWith('h_'))");tamam(len(sus)==1 and sus[0][1]==1,'hatıra süsü bir tane');fark=S(a,'inci')-inci;tamam(fark>=5 and S(a,'inci')==S(c,'inci'),'inci ödülü');kapat(a);kapat(c);bekle(1.5);tamam(a.locator('#up').is_hidden() and c.locator('#up').is_hidden(),'kutlama bir kez')
    k=sus[0][0];c.evaluate("()=>__t.openS('shop',2)");tamam(c.locator('[data-a=de][data-v^=h_]').count()==1,'mağazada yalnız kazanılan hatıra var');foto(c,'magaza');c.evaluate("k=>__t.AX.de(k)",k);bekle(.6);c.locator('#placeok').click();olana(lambda:any(d['k']==k for d in S(a,'decor')),'hatıra yerleşir, karşıda da görünür')
    m=S(c,'coin');c.evaluate("k=>{__t.AX.de(k);__t.openS('decor',__t.S.decor.find(d=>d.k===k))}",k);tamam(c.locator('[data-a=rm]').count()==0,'hatıra satılamaz');c.evaluate('()=>{__t.AX.rm();__t.closeS()}');tamam(any(d['k']==k for d in S(c,'decor')) and S(c,'coin')==m and not S(c,'env').get(k),'hatıra çoğalmaz, kaybolmaz')
    # sen yokken
    bekle(1.2);o=a.evaluate("()=>{document.dispatchEvent(new Event('visibilitychange'));return __t.ozGeri(31)}");kis=a.evaluate("()=>__t.ozGeri(5)");kimlik=a.context;a.goto(U+'/simge.png');a.evaluate("o=>localStorage.setItem('ciftlik_son',o)",o)
    c.evaluate("()=>{const S=__t.S;S.kim[2].hasat=(S.kim[2].hasat||0)+12;S.kim[2].siparis=(S.kim[2].siparis||0)+3;__t.dirty()}");bekle(1.6)
    a.goto(U+'/');a.wait_for_function('window.__t&&__t.S');olana(lambda:'Sen yokken Hüseyin' in up(a),'dönünce özet çıkar',10);tamam('12 tarla' in up(a) and '3 sipariş' in up(a),'özet yapılanları sayar');foto(a,'ozet')
    a.locator('#ozk').click();olana(lambda:c.evaluate('()=>__t.banaGelen().map(q=>q.k).join()')=='kalp','kalp gider');bekle(2);tamam(a.locator('#up').is_hidden(),'özet bir kez çıkar')
    a.goto(U+'/simge.png');a.evaluate("o=>localStorage.setItem('ciftlik_son',o)",json.dumps({**json.loads(kis),'t':time.time()*1000-5*60e3}));a.goto(U+'/');a.wait_for_function('window.__t&&__t.S');bekle(4);tamam(a.locator('#up').is_hidden(),'kısa aradan sonra özet çıkmaz')
    n=db()['yazma'];bekle(3);tamam(db()['yazma']-n<=1,'boşuna yazma yok');tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
