# Yayındaki sürümden yenisine geçiş. Önce: git show <eski>:index.html > eski.html ; OYUN_ESKI=eski.html python test/guncelleme.py
from ortam import *
AL=['coin','inci','xp','lv','land','store','ar','an','bl','pet','gar','nord','gd','kr','name','kt','do','ko','mz']
al=lambda s:{k:s.evaluate("k=>JSON.parse(JSON.stringify(__t.S[k]??null))",k) for k in AL}
yeni=lambda s:s.context.add_cookies([{'name':'yeni','value':'1','url':U}])
def hazir(s):s.wait_for_function('window.__t&&__t.S');kapat(s)
def yenilendi(s):
    try:return s.evaluate("()=>!!window.__t&&!!__t.ks.rsHesap")
    except Exception as e:
        if 'navigation' in str(e):return False # sayfa tam o anda kendini yeniliyor
        raise
surum=lambda s:s.evaluate("()=>!!__t.ks.rsHesap")
try:
  with sync_playwright() as p:
    b=p.webkit.launch();ileri=kayitYap(b,26,54321);ileri.update(inci=77,store={'bugday':12,'kunefe':3,'safran':5},ar={'guney':1,'dogu':1},land=22,pet={'kopek':1},gi='son');ileri['bl'].update({k:{'s':4,'q':[]} for k in['sut','recel','sabun','tatlici']});ileri.update(kt={'cesme:0:bugday':9},do={0:60});ileri['ks'].update(b={'maden':1,'restoran':1},rs={'m':['ekmek'],'s':{'0':5},'p':60,'u':'','v':{'bar:b':1},'y':{'bar':'b'}});ileri['an']={'elma':[{'e':0}]*3,'inek':[{'e':0},{'e':0}],'manda':[{'e':0}]}
    a=ac(b,f'/#c={KOD}&ben=1',ileri);olana(lambda:a.locator('#orte').is_visible(),'eski sürümde ortak çiftlik kurulur');tamam(not surum(a),'önce eski sürüm açık');a.locator('#orte').click();olana(lambda:db()['kayit'],'kayıt oluşur');kapat(a)
    c=ac(b,f'/#c={KOD}&ben=2',kayitYap(b,2,77));olana(lambda:S(c,'coin')==54321,'ikinci telefon katılır');kapat(c);bekle(1.5);once=al(a);eskiD=sorted(d['k'] for d in S(a,'decor'));tamam(db()['kayit'].get('s')==9,'eski sürüm kaydı')
    # yeni sürüm yayınlanır: birinci telefon açılışta alır, ikincisi o sırada eski sürümle açık durur
    yeni(a);yeni(c);c.evaluate("()=>{__t.S.coin+=100;__t.S.store.elma=6;localStorage.setItem('ciftlik1',JSON.stringify(__t.S))}");tamam(not surum(c),'ikinci telefon hâlâ eski sürümde')
    a.reload();a.wait_for_function('window.__t&&__t.S');olana(lambda:'Restoran çiftliğe geldi' in a.locator('#up').inner_text(),'yenilik penceresi çıkar');CIK and a.screenshot(path=CIK/'yenilik.png');hazir(a);tamam(surum(a),'birinci telefon yeni sürümde');tamam(S(a,'kg')==1 and sorted(d['k'] for d in S(a,'decor'))==eskiD,'yerleşim ve süsler duruyor');tamam(S(a,'cap')==2000,'ambar 2000 olur');tamam(S(a,'ks.rs.v2')==1 and S(a,'ks.rs.y.bar')=='b' and a.evaluate('()=>__t.ks.rsYildiz()')>=2 and a.evaluate('()=>__t.ks.rsStok()')==20,'restoran yıldızı ve dekoruyla çiftliğe gelir');tamam(a.evaluate("()=>__t.nesne().filter(o=>/^u:elma/.test(o.k)).every(o=>o.x>1190)"),'ağaçlar gölün sağına taşınır');s2=al(a)
    for k in AL:tamam(s2[k]==once[k],f'güncellemede aynı kalır: {k} '+('' if s2[k]==once[k] else str((once[k],s2[k]))[:200]))
    c.evaluate('()=>{if(window.__t&&__t.S)__t.dirty()}') # derleme yazınca telefon tam burada yenileniyor olabilir
    a.evaluate("()=>{const S=__t.S;S.coin+=1000;S.lv=27;S.store.findik=4;S.an.findik=[{e:5}];S.bl.kuruyemis={s:3,q:[]};__t.dirty()}");olana(lambda:db()['kayit'].get('s')==14,'yeni sürüm yazar',12)
    # ikinci telefon hiçbir şeye dokunulmadan kendi yenilenir
    olana(lambda:yenilendi(c),'ikinci telefon kendiliğinden yenilenir',12);hazir(c)
    olana(lambda:S(c,'coin')==55421 and S(c,'store.findik')==4,'yenilenen telefon son hâli alır');olana(lambda:S(a,'coin')==55421 and S(a,'store.elma')==6,'eski sürümdeyken kazanılan kaybolmaz, karşıya ulaşır');tamam(c.evaluate("()=>!!__t.S.bl.kuruyemis&&__t.S.an.findik.length===1"),'yeni bina ve ağaç iki telefonda da var')
    c.evaluate("()=>{__t.S.coin+=7;__t.dirty()}");olana(lambda:S(a,'coin')==55428,'iki yeni telefon birlikte ilerler');bekle(2.5)
    olana(lambda:S(a,'dz')==1 and S(c,'dz')==1 and S(c,'su')==20,'derlenmiş çiftlik yeniden derlenmez, depo dolu gelir',12);bekle(2.5);n=db()['yazma'];bekle(2.5);tamam(db()['yazma']-n<=1,'boşuna yazma yok');u=json.loads(db()['kayit']['j']);tamam(u['yer']==a.evaluate('()=>JSON.parse(JSON.stringify(__t.S.yer))')==c.evaluate('()=>JSON.parse(JSON.stringify(__t.S.yer))'),'yerleşim iki telefonda aynı');tamam(u['ks']['rs']['p']==S(a,'ks.rs.p')==S(c,'ks.rs.p') and u['ks']['rs']['st']==S(c,'ks.rs.st'),'restoran iki telefonda aynı')
    olana(lambda:S(a,'hf') and S(a,'hf')==S(c,'hf'),'haftalık hedef iki telefona da gelir',8);tamam(S(c,'hd')==[],'hediye kutusu boş başlar');tamam(u['lv']==27 and u['inci']>=77,'seviye ve inci eksilmez');tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
