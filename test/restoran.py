# Çiftlikteki lokanta, meyve bahçesi, yollar, malzemeye gitme ve tezgâhın Min/Max düğmeleri: python test/restoran.py [klasör]
from ortam import *
cek=lambda ad:CIK and a.screenshot(path=CIK/(ad+'.png'))
def bak(x,y,z,ad=None):a.evaluate("([x,y,z])=>{__t.kamDur();__t.bak(x,y);__t.zum(z)}",[x,y,z]);bekle(.5);ad and cek(ad)
def dokun(f):p=a.evaluate(f);a.touchscreen.tap(*p)
def git(s,sn=20):a.evaluate("s=>__t.sahneye(s)",s);olana(lambda:a.evaluate("()=>__t.sahne")==s and not a.locator('#perde.on').count(),s+' açıldı',sn)
try:
  with sync_playwright() as p:
    b=p.webkit.launch();k=kayitYap(b,24,2000000);k.pop('ag',None)
    k.update(land=30,ar={'guney':1},cap=5000,store={u:60 for u in['yumurta','peynir','bal','domates','patates','havuc','ekmek','levrek','biber','menemen','kunefe','sut','cilek']})
    k['an']={g:[{'e':0}]*3 for g in['tavuk','inek','koyun','keci','elma','zeytin','seftali','kiraz','nar','limon','ari']};k['bl'].update({q:{'s':3,'q':[]} for q in['sut','recel','dokuma','degirmen','sabun','tatlici','serbetci']})
    k['ks']['b']={'maden':1,'atolye':1,'restoran':1};k['ks']['rs']={'m':['ekmek'],'s':{},'p':60,'u':'','v':{'masa:b':1,'lamba:a':1},'y':{'masa':'b','lamba':'a'}}
    k['yer']={};k['decor']=[{'k':'bank','x':1240,'y':1400,'i':'d1'}]
    a=ac(b,'/?db=yok',k);bekle(1.5);kapat(a)
    tamam(a.evaluate("()=>__t.nesne().filter(o=>/^u:/.test(o.k)).every(o=>o.x>1190&&o.y>1290)"),'ağaçların hepsi gölün sağında')
    bak(1000,1000,.42,'genel');bak(384,1060,1.1,'bina');bak(1500,1420,.75,'bahce');bak(1400,860,.7,'yollar')
    # yollar: her hazır yol ana yola ya da başka bir yola değer
    tamam(a.evaluate("""()=>{const Y=__t.ks.yollar(),uz=(p,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],t=Math.max(0,Math.min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy)));return Math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)};
      const bag=new Set(Y.map((l,i)=>l.some(q=>q[1]>1190&&q[1]<1262)?i:-1).filter(i=>i>=0));for(let n=0;n<Y.length;n++)Y.forEach((l,i)=>{if(!bag.has(i)&&[...bag].some(j=>l.some(q=>Y[j].some((r,s)=>s&&uz(q,Y[j][s-1],r)<4))||Y[j].some(q=>l.some((r,s)=>s&&uz(q,l[s-1],r)<4))))bag.add(i)});return Y.length-bag.size}""")==0,'bütün toprak yollar ana yola bağlanır')
    # eski restorandan geçiş: dekorun parası döner, bina kurulu kalır
    tamam(S(a,'ks.rs.v3')==1 and S(a,'ks.b.restoran')==1 and S(a,'coin')>=2000000+3500+1500,'eski dekorun parası geri verildi')
    # binaya dokununca pencere açılır, sofra yok, salon yok
    a.evaluate("()=>{__t.S.store.elma=70;__t.S.store.kiraz=40}");dokun_bina=lambda:(bak(384,1060,1.1),kapat(a),dokun("()=>[195,422-20]"),olana(lambda:a.evaluate("()=>__t.sheet")=='kmenu','binaya dokununca lokanta penceresi açılır',12),bekle(.5))
    dokun_bina();cek('raflar0');tamam(a.locator('.bosr').count()==4,'dört boş raf var');n0=S(a,'store.elma')
    a.locator('[data-a=rskoy][data-v="kunefe:10"]').click();bekle(.2);tamam(S(a,'store.kunefe')==50,'Max ile raf dolar, ambardan düşer');a.locator('[data-a=rsdol]').click();bekle(.3);cek('raflar1');tamam(a.locator('.bosr').count()==0 and S(a,'store.elma')==n0-10,'boş raflar en çok birikenle dolar');tamam(a.locator('[data-a=rskoy]').count()==0,'yer kalmayınca konmaz')
    k0=S(a,'store.kunefe');a.locator('.raf:has-text("Künefe") [data-a=rsal]').click();bekle(.2);tamam(S(a,'store.kunefe')==k0+10 and a.locator('.bosr').count()==1,'raftan geri alınır')
    a.evaluate("()=>__t.closeS()");c0=S(a,'coin');a.evaluate("()=>__t.ks.geriSar(4)");bekle(1.2);bak(384,1060,1.1,'bina-altin');h=a.evaluate("()=>__t.ks.rsHesap(__t.S,Date.now())");tamam(h['altin']>200 and S(a,'coin')==c0,f"sen yokken satıldı, kasada {h['altin']} altın birikti")
    dokun_bina();tamam(S(a,'coin')-c0>=h['altin'],'dokununca kasadaki para bir kez alınır');c1=S(a,'coin');a.evaluate("()=>__t.closeS()");dokun_bina();tamam(S(a,'coin')-c1<200,'ikinci dokunuş aynı parayı vermez')
    a.locator('#shb .tabs button').nth(1).click();bekle(.3);cek('gelistir')
    for k in('raf','raf','adet','hiz'):a.locator(f'[data-a=rsgel][data-v={k}]').click();bekle(.2)
    tamam(a.evaluate("()=>['raf','adet','hiz'].map(k=>__t.ks.rsVal(k)).join()")=='6,15,1.25','raf, tepsi ve tabela gelişir');a.locator('#shb .tabs button').nth(0).click();bekle(.3);tamam(a.locator('.raf').count()==6,'altı raf görünür');a.locator('[data-a=rsdol]').click();bekle(.3);cek('raflar2')
    # hepsi bitince uyarı ve pusula listesi
    a.evaluate("()=>{__t.closeS();__t.ks.geriSar(900)}");bekle(1.3);bak(384,1060,1.1,'bitti');tamam(a.evaluate("()=>__t.ks.rsHesap(__t.S,Date.now()).dolu")==0 and any('Lokanta' in q[1] for q in a.evaluate("()=>__t.hazirlar().map(q=>q.slice(0,3))")),'raflar bitince "Bugün ne hazır" söyler')
    a.reload();a.wait_for_function('window.__t&&__t.S');bekle(1);kapat(a);tamam(a.evaluate("()=>__t.ks.rsHesap(__t.S,Date.now()).altin")>0,'kapatıp açınca kasa durur')
    dokun_bina();tamam(S(a,'ks.rs.r').__len__()==0,'tükenen raflar boşalır');a.evaluate("()=>__t.closeS()")
    # malzemeye dokununca üretildiği yere gidilir
    a.evaluate("()=>__t.sahneye('koy')");olana(lambda:a.evaluate("()=>__t.sahne")=='koy','köy',25);bekle(1);kapat(a);cek('koy');yer=a.evaluate("()=>Object.keys(__t.KOY).find(y=>Object.keys(__t.ihtiyac(y,0)).some(k=>__t.DATA().CR[k]&&__t.DATA().CR[k].lv<24))");a.evaluate("y=>{__t.S.plots.fill(null);__t.openS('kyer',y)}",yer);bekle(.8);cek('malzeme')
    ek=a.evaluate("y=>Object.keys(__t.ihtiyac(y,0)).find(k=>__t.DATA().CR[k])",yer);a.locator(f'.kayb[data-v={ek}]').last.click();olana(lambda:a.evaluate("()=>__t.sahne")=='ciftlik',f'{ek}: tarlaya gidildi');bekle(1);tamam(a.evaluate("()=>__t.seed()")==ek and a.locator('#seeds').is_visible(),'tohum seçili geldi');cek('tarlaya');a.evaluate('()=>__t.seedbar(0)')
    for u,s in(('ekmek','cook'),('levrek',None),('elma',None),('sut',None)):
        a.evaluate("k=>__t.ks.kaynagaGit(k)",u);bekle(1.3);tamam(a.evaluate("()=>__t.sheet")==s,u+' kaynağına gidildi');cek('git_'+u);a.evaluate("()=>{__t.closeS();__t.kapa()}")
    # tezgâh: Min ve Max
    a.evaluate("()=>__t.AX.koy(0)");a.locator('.cells button').first.click();a.locator('.miktar [data-a=mx]').click();a.locator('.miktar [data-a=fmx]').click();bekle(.3);t=a.locator('.miktar b').all_inner_texts();cek('tezgah_max');a.locator('.miktar [data-a=mn]').click();a.locator('.miktar [data-a=fmn]').click();u=a.locator('.miktar b').all_inner_texts();print(t,u);tamam(t[0]=='10' and u[0]=='1','tezgâhta adet Min ve Max');tamam(int(t[1].replace('.',''))>int(u[1].replace('.',''))*30,'tezgâhta fiyat Min ve Max');a.evaluate("()=>__t.closeS()")
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
