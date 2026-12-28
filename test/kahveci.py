# 36-45. seviyelerin içeriği oyunun içinde: python test/kahveci.py [klasör]
from ortam import *
cek=lambda ad:CIK and (bekle(.7),a.screenshot(path=CIK/(ad+'.png')))
try:
  with sync_playwright() as p:
    b=p.webkit.launch();a=ac(b,'/?db=yok');kapat(a);d=a.evaluate
    d("""()=>{const S=__t.S,t=Date.now();Object.assign(S,{lv:35,cap:2000,coin:200000,yeni:0,land:40,ar:{guney:1,dogu:1}});for(const k of['mutfak','firin','sut','recel','dokuma','degirmen','sabun','tatlici','serbetci','kuruyemis'])S.bl[k]={s:4,q:[]};['patlican','kavun','cekirdek','salep'].forEach((c,i)=>{for(let j=0;j<4;j++)S.plots[i*4+j]={c,s:t-9e6,e:j%2?t-1:t+4e6,w:1}});Object.assign(S.store,{cekirdek:6,seker:20,sut:9,salep:4,mandasut:3,lokum:2,baklava:2});__t.dirty();__t.flush()}""");a.reload();a.wait_for_function('window.__t&&__t.S');kapat(a)
    tamam(d("()=>!__t.S.bl.kahveci"),'35. seviyede kahveci yok');d("()=>{__t.S.lv=40;__t.dirty();__t.flush()}");a.reload();a.wait_for_function('window.__t&&__t.S');kapat(a);bekle(.5);cek('tarla')
    d("()=>{const P=__t.pos('b:kahveci');__t.bak(P[0],P[1]);__t.kamDur()}");cek('arsa');c=S(a,'coin');d("()=>__t.AX.kur('kahveci')");tamam(d("()=>!!__t.S.bl.kahveci") and S(a,'coin')==c-45000,'kahveci 45.000 altına kurulur');d("()=>__t.closeS()");cek('bina')
    d("()=>__t.openS('cook','kahveci')");bekle(.4);tamam(a.locator('#sheet').inner_text().count('Türk kahvesi')>0 and 'Sıcak salep' in a.locator('#sheet').inner_text(),'kahvecinin tarifleri görünür');cek('ici')
    a.locator('#sheet').get_by_role('button',name='Yap',exact=True).first.click();olana(lambda:d("()=>__t.S.bl.kahveci.q.length")>0,'kahve pişmeye başlar');d("()=>__t.closeS()")
    d("()=>{const S=__t.S;S.lv=45;for(const k in __t.IT)S.store[k]=3;__t.dirty();__t.openS('barn')}");bekle(.5);d("()=>{const e=document.querySelector('#sheet [data-v=patlican]')||document.querySelector('#sheet .cells button:last-child');e?.scrollIntoView({block:'center'})}");cek('ambar');d("()=>__t.closeS()")
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
