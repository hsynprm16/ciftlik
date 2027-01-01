# Şans çarkının Ekle / Al düğmesi, XP sayısı, alınmamış ağıllar, atölye ve market sırası: python test/cark.py [klasör]
from ortam import *
cek=lambda ad:CIK and (bekle(.5),a.screenshot(path=CIK/(ad+'.png')))
try:
  with sync_playwright() as p:
    b=p.webkit.launch();a=ac(b,'/?db=yok');kapat(a);d=a.evaluate
    yenile=lambda:(d("()=>{__t.dirty();__t.flush()}"),a.reload(),a.wait_for_function('window.__t&&__t.S'))
    d("()=>{const S=__t.S,D=__t.DATA();Object.assign(S,{lv:27,xp:1234,coin:5e5,inci:500,cap:900,yeni:0,ca:''});S.ar={guney:1};S.gd={e0:1};for(const b of Object.keys(D.BI).filter(b=>D.BI[b].lv<=20))S.bl[b]={s:3,q:[]};S.ks.b.restoran=1;S.store={elma:9,ekmek:3,bal:20,baklava:2,yumurta:40}}");yenile();kapat(a)
    y=a.locator('#xpn').inner_text();tamam(y.startswith('1.234 / ') and y.endswith('XP'),'puan sayıyla yazar: '+y);cek('xp')
    tamam(d("()=>{const e=document.querySelector('#xpn');return e.scrollWidth<=e.clientWidth}"),'puan yazısı çubuğa sığar');d("()=>{__t.S.lv=49;__t.S.xp=123456;__t.dirty()}");tamam(d("()=>{const e=document.querySelector('#xpn');return e.scrollWidth<=e.clientWidth}"),'büyük puan da sığar: '+a.locator('#xpn').inner_text());cek('xp49');d("()=>{__t.S.lv=27;__t.S.xp=1234;__t.dirty()}")
    # çark: her tür ödül düğmeye basılınca bir kez eklenir
    O=d("()=>__t.odulSec().map(o=>o.tur)");tamam(len(O)==11 and len(set(O))==8,f'çarkta {len(O)} dilim var')
    al=lambda:d("()=>{const S=__t.S;return{coin:S.coin,inci:S.inci,puan:S.xp+S.lv*1e6,depo:Object.values(S.store).reduce((a,b)=>a+b,0),sus:Object.values(S.env).reduce((a,b)=>a+b,0),gub:S.gub,yem:S.ol.n,mola:S.bo.x}}")
    ALAN=dict(coin='coin',inci='inci',xp='puan',urun='depo',sus='sus',gub='gub',yem='yem',mola='mola')
    for i,t in enumerate(O):
        d("()=>{__t.S.ca='';__t.S.bo.x=0}");kapat(a);d("()=>__t.wheel()");i==0 and cek('cark')
        o=al();d("i=>{const P=[18,13,14,9,8,6,10,7,8,4,3];let s=0;for(let j=0;j<i;j++)s+=P[j];const R=Math.random;Math.random=()=>(s+.5)/100;document.querySelector('#czb').click();Math.random=R}",i);bekle(.3);tamam(al()==o,f'{t}: dönerken eklenmez')
        olana(lambda:a.locator('#up h2').inner_text()=='Kazandın!','ödül penceresi gelir',9);tamam(al()==o,f'{t}: düğmeye basmadan eklenmez');dg=a.locator('#up .go').inner_text();tamam(dg in('Ekle','Al','Başlat'),'düğme: '+dg);t in('coin','urun') and cek('odul_'+t)
        if i==2:a.reload();a.wait_for_function('window.__t&&__t.S');bekle(1);[d("()=>{if(__t.acik()&&document.querySelector('#up h2')?.textContent!=='Kazandın!')__t.kapa()}") or bekle(.7) for _ in range(5)];olana(lambda:a.locator('#up h2').count() and a.locator('#up h2').inner_text()=='Kazandın!','oyun kapanıp açılınca ödül yine sorulur',9);o=al()
        a.locator('#up .go').click();n=al();f=[k for k in o if n[k]!=o[k]];tamam(f==[ALAN[t]] and n[ALAN[t]]>o[ALAN[t]],f'{t}: düğmeye basınca yalnız o eklenir {f}');tamam(not d("()=>localStorage.getItem('ciftlik_cark')"),'ödül bir kez verilir');kapat(a)
    # ağıllar
    d("()=>{__t.S.lv=36;__t.S.coin=9e5;__t.closeS();__t.bak(560,1660);__t.kamDur()}");cek('agil_yok');tamam(d("()=>['tavuk2','kaz','inek2','alpaka','koyun2'].every(g=>{const q=__t.pos('p:'+g);const h=__t.hit(q[0],q[1]);return!h||h[0]!=='an'})"),'alınmayan ağıla dokunulmaz');d("()=>__t.AX.an('kaz')");bekle(1);tamam(d("()=>__t.hit(...__t.pos('p:kaz'))[0]")=='an','kaz alınınca ağılı gelir');d("()=>{__t.closeS();__t.bak(560,1660);__t.kamDur()}");cek('agil_kaz')
    # atölye sırası
    d("()=>{__t.S.lv=27;__t.openS('cook','firin')}");L=d("()=>[...document.querySelectorAll('#shb .tabs [data-a=bt]')].map(b=>[b.dataset.v,b.classList.contains('kapali')])");lv=d("()=>Object.fromEntries(Object.entries(__t.DATA().BI).map(([k,v])=>[k,v.lv]))");tamam([q[1] for q in L]==sorted(q[1] for q in L) and all([lv[q[0]] for q in L if q[1]==k]==sorted(lv[q[0]] for q in L if q[1]==k) for k in(True,False)),'kurulu atölyeler önde, seviye sırasında: '+' '.join(q[0] for q in L));d("()=>document.querySelector('#shb .tabs').scrollLeft=620");cek('atolye')
    # market
    d("()=>{const S=__t.S;S.store={elma:9,ekmek:3,bal:20,baklava:2,yumurta:40,sut:6,cilek:8};__t.openS('kmenu')}");bekle(.5);tamam('Marketin' in a.locator('#sheet').inner_text() and 'okanta' not in a.locator('#sheet').inner_text(),'pencerenin adı Marketin');F=d("()=>[...document.querySelectorAll('#shb [data-a=rskoy]')].map(b=>__t.ks.rsFiyat(__t.S,b.dataset.v.split(':')[0]))");tamam(len(F)>6 and F==sorted(F,reverse=True),f'ürünler pahalıdan ucuza {F}');cek('market')
    d("()=>{__t.closeS();__t.bak(400,1050);__t.kamDur()}");cek('market_bina')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
