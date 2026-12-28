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
    IZ="()=>{window.__i=[__t.S.su];clearInterval(window.__z);window.__z=setInterval(()=>{const s=__t.S.su;if(s!==__i.at(-1))__i.push(s)},5)}";iz="()=>__i"
    kuyu="()=>__t.tap(__t.pos('kuyu')[0],__t.pos('kuyu')[1]-20)";a.evaluate(IZ);t0=time.time();a.evaluate(kuyu);tamam(a.evaluate('()=>__t.cekiyor()'),'kuyuya dokununca su gelmeye başlar');bekle(1.2);cek('kuyu_cek');a.evaluate(kuyu);tamam(a.evaluate('()=>__t.cekiyor()'),'ikinci dokunuş çekmeyi bozmaz')
    olana(lambda:a.evaluate(su)==20,'tek dokunuşla depo dolar',30);tamam(16<time.time()-t0<27,'su saniyede yaklaşık bir gelir (%.0f sn)'%(time.time()-t0));bekle(.3);d=a.evaluate(iz);tamam(d==list(range(21)),'su birer birer artar, atlamaz '+str(d));tamam(not a.evaluate('()=>__t.cekiyor()'),'dolunca durur');a.evaluate(kuyu);tamam(not a.evaluate('()=>__t.cekiyor()'),'depo doluyken çekilmez');cek('kuyu_dolu')
    a.evaluate('()=>{__t.S.ks.al.sulama=2;__t.dirty()}');dok(2);tamam(a.evaluate(su)==10 and a.evaluate('()=>__t.S.plots.filter(p=>p&&p.w).length')==12,'sulama kabı her tarla için su harcar')
    a.evaluate(T);a.evaluate('()=>{__t.S.su=5}');dok(4);tamam(a.evaluate(su)==0 and a.evaluate('()=>__t.S.plots.filter(p=>p&&p.w).length')==5,'su yettiği kadar tarla sulanır')
    a.evaluate("()=>__t.tap(__t.pos('depo')[0],__t.pos('depo')[1]-20)");bekle(.5);cek('depo');c=a.evaluate('()=>__t.S.coin');a.locator('[data-a=depob]').click();tamam(a.evaluate('()=>[__t.S.sd,__t.suCap(),__t.S.coin]')==[1,40,c-500],'depo büyür, parası düşer')
    a.locator('[data-a=cek]').click();tamam(a.evaluate('()=>__t.cekiyor()'),'depo sayfasından da çekilir');bekle(.5);cek('depo_cek');a.evaluate('()=>{__t.S.su=34}');olana(lambda:a.evaluate(su)==40,'büyük depo da tek dokunuşla dolar',30);a.evaluate('()=>{__t.S.sd=5;__t.S.su=188;__t.closeS()}');a.evaluate(IZ);t0=time.time();a.evaluate(kuyu);olana(lambda:a.evaluate(su)==200,'en büyük depo dolar',40);bekle(.3);d=a.evaluate(iz);tamam(all(y-x==1 for x,y in zip(d,d[1:])),'büyük depoda da su birer birer gelir (%d sn)'%(time.time()-t0));a.evaluate("()=>{__t.S.sd=1;__t.S.su=40;__t.openS('depo')}")
    for i in(2,4):a.evaluate("i=>{__t.S.sd=i;__t.dirty()}",i);cek(f'depo_{i}')
    a.evaluate('()=>__t.S.plots.fill(null)');a.evaluate('()=>__t.seedbar(1)');bekle(.4);tamam('12 tane var' in a.locator('#seedl [data-k=bugday]').inner_text(),'ekerken ambardaki sayı görünür');cek('ekim');a.evaluate("()=>{__t.seedbar(0);__t.openS('koy',0)}");bekle(.4);cek('raf');a.evaluate("()=>__t.openS('shop',3)");bekle(.3);tamam(a.locator('[data-a=depob]').count()==1,'dükkânda da depo var');cek('arazi')
    a.evaluate('()=>{__t.closeS();__t.S.sd=0;__t.S.ks.al={}}');a.evaluate(T);a.evaluate('()=>{__t.S.su=5}');bekle(.6);cek('sula_dugme');tamam(a.locator('#sulab s').inner_text()=='12','düğme susuz tarla sayısını gösterir');a.locator('#sulab').click();sul='()=>__t.S.plots.filter(p=>p&&p.w).length';tamam(a.evaluate(sul)==5 and a.evaluate('()=>__t.cekiyor()'),'yeten kadar sular, kuyu kendiliğinden çeker');cek('sulaniyor');olana(lambda:a.evaluate(sul)==12,'gelen her su sıradaki tarlaya gider',20);bekle(.4);tamam(a.locator('#sulab').is_hidden(),'sulanacak tarla kalmayınca düğme gider')
    a.evaluate(T);a.evaluate("()=>{__t.S.su=20;const q=__t.pos('t:1');__t.kamDur();__t.bak(q[0],q[1]);__t.zum(1.2)}");bekle(.5);m=a.mouse;m.move(195-58,422);m.down();m.move(195+115,422,steps=8);m.up();bekle(.2);tamam(a.evaluate(sul)==4 and a.evaluate(su)==16,'parmakla kaydırınca sıra sulanır '+str(a.evaluate(sul)))
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
