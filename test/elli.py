# 27-50. seviyelerin içeriği oyunun içinde: python test/elli.py [klasör]
from ortam import *
cek=lambda ad:CIK and (bekle(.6),a.screenshot(path=CIK/(ad+'.png')))
try:
  with sync_playwright() as p:
    b=p.webkit.launch();a=ac(b,'/?db=yok');kapat(a);d=a.evaluate
    yenile=lambda:(d("()=>{__t.dirty();__t.flush()}"),a.reload(),a.wait_for_function('window.__t&&__t.S'),kapat(a))
    ESKI="mutfak firin sut recel dokuma degirmen sabun tatlici serbetci kuruyemis gubrelik kahveci".split()
    d("""E=>{const S=__t.S;Object.assign(S,{lv:26,cap:4000,coin:3e6,yeni:0,ar:{guney:1,dogu:1}});for(const k of E)S.bl[k]={s:3,q:[]};S.bl.kahveci&&delete S.bl.kahveci}""",ESKI);yenile()
    d("()=>__t.openS('shop',0)");bekle(.4);y=a.locator('#sheet').inner_text();tamam('Kaz' in y and 'İkinci kümes' in y,'dükkânda yeni hayvanlar kilitli de olsa görünür');cek('dukkan26');d("()=>__t.closeS()")
    d("()=>__t.openS('cook','firin')");bekle(.3);tamam(a.locator('#sheet .tabs').first.locator('button').count()==d("()=>Object.values(__t.DATA().BI).filter(q=>!q.es).length"),'seviyesi gelmeyen ikinci bina atölye sekmelerinde yok');d("()=>__t.closeS()")
    # 50. seviye: hepsi alınır
    d("()=>{__t.S.lv=50}");yenile()
    r=d("""()=>{const D=__t.DATA(),S=__t.S,h=[];for(const k in D.BI)if(!S.bl[k]){__t.AX.kur(k);if(!S.bl[k])h.push('bina '+k)}
      for(const g in D.GR)for(let i=0;i<12;i++)__t.AX.an(g);__t.closeS();return[h,Object.fromEntries(Object.keys(D.GR).map(g=>[g,S.an[g]?.length||0]))]}""")
    print(r);tamam(not r[0],'bütün binalar kurulur');tamam(all(v>=6 for g,v in r[1].items() if g!='ari') and r[1]['elma']==8,'bütün ağıllar ve ağaçlar 50. seviyede dolar');yenile()
    ek=d("()=>Object.keys(__t.S.yer||{}).filter(k=>__t.S.yer[k][0]===0&&__t.S.yer[k][1]===0)");tamam(not ek,'yersiz kalan nesne yok '+str(ek))
    for k in('p:tavuk2','p:kaz','p:inek2','p:alpaka','p:koyun2','p:keci2','p:ipekbocegi','b:pastane','b:firin2','b:mutfak2','b:sut2','b:recel2','b:dokuma2'):d("k=>{const P=__t.pos(k);__t.bak(P[0],P[1]);__t.kamDur()}",k);cek(k.replace(':','_'))
    for x,y in((1500,1900),(2700,1500)):d("q=>{__t.bak(...q);__t.kamDur()}",[x,y]);cek('yer%d'%x)
    d("()=>{for(const k in __t.IT)__t.S.store[k]=30}")
    for q in('pastane','firin2','dokuma2'):d("q=>__t.openS('cook',q)",q);bekle(.3);cek('ici_'+q);d("()=>__t.closeS()")
    d("()=>__t.openS('cook','firin2')");bekle(.3);a.locator('#sheet').get_by_role('button',name='Yap',exact=True).first.click();olana(lambda:d("()=>__t.S.bl.firin2.q.length")==1 and d("()=>__t.S.bl.firin.q.length")==0,'ikinci fırın kendi sırasında pişirir');d("()=>__t.closeS()")
    d("()=>__t.openS('barn')");bekle(.4);cek('ambar');d("()=>__t.closeS()")
    d("()=>__t.openS('sevod')");bekle(.3);tamam('Son seviyedesin' in a.locator('#sheet').inner_text(),'50. seviyede ödül penceresi bereketi anlatır');cek('sevod');d("()=>__t.closeS()")
    c=S(a,'coin');d("()=>__t.xp(1e7)");bekle(1);tamam(S(a,'lv')==50 and S(a,'tur')>0 and S(a,'coin')>c,'50. seviyede çubuk dolunca seviye değil armağan gelir');cek('bereket');kapat(a);yenile();tamam(S(a,'lv')==50 and S(a,'tur')>0,'bereket turu saklanır')
    d("()=>{__t.S.dc=[];for(const k of['s_tavus','s_anit'])__t.S.sd&&(__t.S.sd[k]=1)}")
    # 50'yi aşmış eski kayıt
    k=d("()=>{const o=JSON.parse(JSON.stringify(__t.S));delete o.tur;o.lv=53;return o}");g=ac(b,'/?db=yok',k);tamam(S(g,'lv')==50 and S(g,'tur')>=3,"50'yi aşmış eski kayıt puanını kaybetmez")
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
