# Kuyu, su deposu, ekerken adet, fiyat sırası: python test/su.py [klasör]
from ortam import *
su="()=>__t.S.su"
try:
  with sync_playwright() as p:
    b=p.webkit.launch();k=kayitYap(b,12,54321);k.update(dz=1,su=2,sd=0,land=12,store={'bugday':12,'havuc':3,'domates':7,'elma':2,'ekmek':4})
    T="()=>{const n=Date.now();for(let i=0;i<12;i++)__t.S.plots[i]={c:'domates',s:n,e:n+9e5,w:0};__t.dirty()}"
    a=ac(b,'/?db=yok',k,True);kapat(a);cek=lambda ad:CIK and (bekle(.4),a.screenshot(path=CIK/(ad+'.png')))
    a.evaluate(T);dok=lambda i:a.evaluate("i=>__t.tap(...[__t.pos('t:'+i)].map(q=>[q[0],q[1]-4])[0])",i)
    dok(0);tamam(a.evaluate(su)==1,'sulamak 1 su harcar');dok(1);dok(2);tamam(a.evaluate(su)==0 and not a.evaluate('()=>__t.S.plots[2].w'),'su bitince sulanmaz');tamam('Depoda su kalmadı' in a.locator('#toast').inner_text(),'uyarı çıkar');bekle(1.6);cek('kuyu_bos')
    a.evaluate("()=>__t.tap(__t.pos('kuyu')[0],__t.pos('kuyu')[1]-20)");tamam(a.evaluate('()=>__t.cekiyor()'),'kuyuya dokununca kova iner');bekle(.3);cek('kuyu_cek');olana(lambda:a.evaluate(su)==2,'bir dokunuş bir kova getirir',5);bekle(1.5);tamam(a.evaluate(su)==2 and not a.evaluate('()=>__t.cekiyor()'),'kendiliğinden ikinci kova çekilmez')
    kuyu="()=>__t.tap(__t.pos('kuyu')[0],__t.pos('kuyu')[1]-20)";a.evaluate(kuyu);bekle(.45);a.evaluate(kuyu);olana(lambda:a.evaluate(su)==6,'kova gelirken dokununca sıradaki kova da çekilir',5);bekle(1);tamam(a.evaluate(su)==6,'iki dokunuş iki kova')
    a.evaluate('()=>{__t.S.su=19}');a.evaluate(kuyu);olana(lambda:a.evaluate(su)==20,'son kova depoyu taşırmaz',5);a.evaluate(kuyu);tamam(not a.evaluate('()=>__t.cekiyor()'),'depo doluyken çekilmez');cek('kuyu_dolu')
    a.evaluate('()=>{__t.S.ks.al.sulama=2;__t.dirty()}');dok(2);tamam(a.evaluate(su)==10 and a.evaluate('()=>__t.S.plots.filter(p=>p&&p.w).length')==12,'sulama kabı her tarla için su harcar')
    a.evaluate(T);a.evaluate('()=>{__t.S.su=5}');dok(4);tamam(a.evaluate(su)==0 and a.evaluate('()=>__t.S.plots.filter(p=>p&&p.w).length')==5,'su yettiği kadar tarla sulanır')
    a.evaluate("()=>__t.tap(__t.pos('depo')[0],__t.pos('depo')[1]-20)");bekle(.5);cek('depo');c=a.evaluate('()=>__t.S.coin');a.locator('[data-a=depob]').click();tamam(a.evaluate('()=>[__t.S.sd,__t.suCap(),__t.S.coin]')==[1,40,c-500],'depo büyür, parası düşer')
    a.locator('[data-a=cek]').click();tamam(a.evaluate('()=>__t.cekiyor()'),'depo sayfasından da çekilir');olana(lambda:a.evaluate(su)==4,'büyük deponun kovası da büyük',5);bekle(.5);cek('depo_cek');a.evaluate('()=>{__t.S.su=40}')
    for i in(2,4):a.evaluate("i=>{__t.S.sd=i;__t.dirty()}",i);cek(f'depo_{i}')
    a.evaluate('()=>__t.S.plots.fill(null)');a.evaluate('()=>__t.seedbar(1)');bekle(.4);tamam('12 tane var' in a.locator('#seedl [data-k=bugday]').inner_text(),'ekerken ambardaki sayı görünür');cek('ekim');a.evaluate("()=>{__t.seedbar(0);__t.openS('koy',0)}");bekle(.4);cek('raf');a.evaluate("()=>__t.openS('shop',3)");bekle(.3);tamam(a.locator('[data-a=depob]').count()==1,'dükkânda da depo var');cek('arazi')
    a.evaluate('()=>{__t.closeS();__t.S.sd=0;__t.S.ks.al={}}');a.evaluate(T);a.evaluate('()=>{__t.S.su=5}');bekle(.6);cek('sula_dugme');tamam(a.locator('#sulab s').inner_text()=='12','düğme susuz tarla sayısını gösterir');a.locator('#sulab').click();sul='()=>__t.S.plots.filter(p=>p&&p.w).length';tamam(a.evaluate(sul)==5 and not a.evaluate('()=>__t.cekiyor()'),'yeten kadar sular, kuyudan kendisi çekmez');tamam('kuyudan su çek' in a.locator('#toast').inner_text(),'kuyuyu hatırlatır');cek('sulaniyor');a.locator('#sulab').click();tamam(a.evaluate(sul)==5,'su yokken düğme bir şey yapmaz');a.evaluate('()=>{__t.S.su=20}');a.locator('#sulab').click();tamam(a.evaluate(sul)==12,'su varken hepsi sulanır');bekle(.4);tamam(a.locator('#sulab').is_hidden(),'sulanacak tarla kalmayınca düğme gider')
    a.evaluate(T);a.evaluate("()=>{__t.S.su=20;const q=__t.pos('t:1');__t.kamDur();__t.bak(q[0],q[1]);__t.zum(1.2)}");bekle(.5);m=a.mouse;m.move(195-58,422);m.down();m.move(195+115,422,steps=8);m.up();bekle(.2);tamam(a.evaluate(sul)==4 and a.evaluate(su)==16,'parmakla kaydırınca sıra sulanır '+str(a.evaluate(sul)))
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
