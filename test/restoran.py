# Çiftlikteki restoran, meyve bahçesi, yollar, malzemeye gitme ve tezgâhın Min/Max düğmeleri: python test/restoran.py [klasör]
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
    # restorana dokununca içeri girilir
    a.evaluate("()=>__t.ks.geriSar(3)");bak(384,1060,1.1);c0=S(a,'coin');dokun("()=>{const p=__t.pos('restoran');return[195,422-20]}");olana(lambda:a.evaluate("()=>__t.sahne")=='restoran','dokununca restorana girilir',20);bekle(1.2);cek('giris');kapat(a)
    tamam(S(a,'coin')>c0,f"sen yokken kazanılan altın kasadan alındı: {S(a,'coin')-c0}")
    a.evaluate("()=>__t.openS('kmenu')");bekle(.6);cek('mutfak0');a.locator('[data-a=rsyap][data-v^="mn_serpme"]').last.click();a.locator('[data-a=rsac][data-v=mn_balik]').click();bekle(.3);a.locator('[data-a=rsyap][data-v^="mn_balik"]').last.click();a.locator('[data-a=rsyap][data-v^="mn_esnaf"]').last.click();bekle(.3);cek('mutfak1');tamam(a.evaluate("()=>__t.ks.rsStok()")>=60,'sofralar hazırlandı')
    a.locator('#shb .tabs button').nth(1).click();bekle(.3);cek('yemekler');a.locator('[data-a=rskoy][data-v^="kunefe"]').last.click()
    a.locator('#shb .tabs button').nth(2).click();bekle(.3);[a.locator('[data-a=rsgel][data-v=masa]').click() for _ in range(6)];a.locator('[data-a=rsgel][data-v=ekip]').click();bekle(.3);cek('gelistir');a.locator('#shb .tabs button').nth(3).click();bekle(1);cek('susle')
    for y,v in(('hali','b'),('bahce','a'),('kose','b'),('bar','a'),('tablo','a')):a.evaluate("([y,v])=>{__t.openS('krd',y);__t.AX.krs(v)}",[y,v]);kapat(a)
    a.evaluate("()=>__t.closeS()");bekle(7);cek('salon');tamam(a.evaluate("()=>__t.ks.rsMasa()")>=11,'masa sayısı arttı')
    # hızlı servis: bekleyen masalara art arda dokunulur
    n0=S(a,'ks.rs.p');c0=S(a,'coin')
    for _ in range(9):
        q=a.evaluate("()=>{const i=__t.ks.misafir().findIndex(m=>m.d==='iste');return i<0?null:__t.ks.RSX[i]}")
        if q:
            a.evaluate("q=>__t.bak(300,q[1])",q);a.evaluate("()=>__t.zum(.65)");e=a.evaluate("q=>{const c=document.getElementById('cv').getBoundingClientRect();return __t.ekran?__t.ekran(q[0],q[1]-30):null}",q);a.touchscreen.tap(*e)
        bekle(.12)
    cek('servis');bekle(.6);cek('servis2');n=S(a,'ks.rs.p')-n0;tamam(n>=7,f'dokunarak hızlı servis: {n} tabak, {S(a,"coin")-c0} altın');kapat(a)
    a.evaluate("()=>__t.closeS()")
    for t in range(4):
        bekle(3);n0=S(a,'ks.rs.p')
        if a.locator('#servb').is_visible():a.locator('#servb').click();bekle(2);break
    tamam(S(a,'ks.rs.p')-n0>=3,'hepsine servis düğmesi');cek('hepsi');a.evaluate("()=>__t.openS('kyldz')");bekle(.4);cek('yildiz');a.evaluate("()=>__t.closeS()")
    git('ciftlik');bekle(.6)
    # malzemeye dokununca üretildiği yere gidilir
    a.evaluate("()=>__t.sahneye('koy')");olana(lambda:a.evaluate("()=>__t.sahne")=='koy','köy',25);bekle(1);kapat(a);cek('koy');yer=a.evaluate("()=>Object.keys(__t.KOY).find(y=>Object.keys(__t.ihtiyac(y,0)).some(k=>__t.DATA().CR[k]&&__t.DATA().CR[k].lv<24))");a.evaluate("y=>{__t.S.plots.fill(null);__t.openS('kyer',y)}",yer);bekle(.8);cek('malzeme')
    ek=a.evaluate("y=>Object.keys(__t.ihtiyac(y,0)).find(k=>__t.DATA().CR[k])",yer);a.locator(f'.kayb[data-v={ek}]').last.click();olana(lambda:a.evaluate("()=>__t.sahne")=='ciftlik',f'{ek}: tarlaya gidildi');bekle(1);tamam(a.evaluate("()=>__t.seed()")==ek and a.locator('#seeds').is_visible(),'tohum seçili geldi');cek('tarlaya');a.evaluate('()=>__t.seedbar(0)')
    for u,s in(('ekmek','cook'),('levrek',None),('elma',None),('sut',None)):
        a.evaluate("k=>__t.ks.kaynagaGit(k)",u);bekle(1.3);tamam(a.evaluate("()=>__t.sheet")==s,u+' kaynağına gidildi');cek('git_'+u);a.evaluate("()=>{__t.closeS();__t.kapa()}")
    # tezgâh: Min ve Max
    a.evaluate("()=>__t.AX.koy(0)");a.locator('.cells button').first.click();a.locator('.miktar [data-a=mx]').click();a.locator('.miktar [data-a=fmx]').click();bekle(.3);t=a.locator('.miktar b').all_inner_texts();cek('tezgah_max');a.locator('.miktar [data-a=mn]').click();a.locator('.miktar [data-a=fmn]').click();u=a.locator('.miktar b').all_inner_texts();print(t,u);tamam(t[0]=='10' and u[0]=='1','tezgâhta adet Min ve Max');tamam(int(t[1].replace('.',''))>int(u[1].replace('.',''))*30,'tezgâhta fiyat Min ve Max');a.evaluate("()=>__t.closeS()")
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
