# İş bürosunun çalışanları oyunun içinde: python test/isci.py [klasör]
from ortam import *
cek=lambda ad:CIK and (bekle(.5),a.screenshot(path=CIK/(ad+'.png')))
try:
  with sync_playwright() as p:
    b=p.webkit.launch();a=ac(b,'/?db=yok');kapat(a);d=a.evaluate
    d("""()=>{const S=__t.S,t=Date.now();Object.assign(S,{lv:26,cap:2000,coin:90000,yeni:0,land:40});S.ks.md.k=12;for(const b in __t.ks.KSB)S.ks.b[b]=1;for(let i=0;i<40;i++)S.plots[i]={c:'gul',s:t,e:t+4*36e5,w:0};__t.dirty()}""");bekle(3);tamam(d("()=>__t.S.plots.filter(p=>p?.w).length")==0,'çiftçi tutulmadan tarla sulanmaz')
    n0=d("()=>__t.sureR('menemen')");d("()=>__t.openS('kburo')");bekle(.3);tamam(a.locator('[data-a=kis]').count()==15,'beş çalışan için üçer süre var');c=S(a,'coin')
    for k in('ciftci','bakici','asci','madenci','garson'):d("k=>__t.AX.kis(k+':1')",k)
    tamam(d("()=>Object.keys(__t.S.ks.cl).length")==5 and S(a,'coin')<c,'beşi de ücretle işe başlar');tamam(d("()=>__t.sureR('menemen')")<n0*.91,'aşçı pişirmeyi kısaltır');cek('buro')
    # on saat geçmiş gibi: oyun kapalıyken olanlar açılışta işlenir
    d("()=>{const S=__t.S,g=10*36e5;for(const k in S.ks.cl){S.ks.cl[k].t-=g;S.ks.cl[k].b-=g}for(let i=0;i<40;i++)Object.assign(S.plots[i],{s:S.plots[i].s-2*36e5,e:S.plots[i].e-2*36e5,w:0});__t.closeS();__t.flush()}");a.reload();a.wait_for_function('window.__t&&__t.S');kapat(a)
    olana(lambda:d("()=>__t.S.plots.slice(0,40).every(p=>p.w===1)"),'oyun kapalıyken ekilen 40 tarla sulanmış olur');tamam(d("()=>{const p=__t.S.plots[3];return(p.e-p.s)/36e5}")<3.2,'sulama süreyi kısaltır')
    d("()=>__t.openS('kburo')");bekle(.3);tamam(a.locator('[data-a=ksp]').count()==3,'üç sepet dolar');cek('sepet')
    top=lambda:d("()=>Object.values(__t.S.store).reduce((a,b)=>a+b,0)");t0=top();d("()=>{__t.S.cap=Object.values(__t.S.store).reduce((a,b)=>a+b,0)+9;__t.AX.ksp('ciftci')}");tamam(0<top()-t0<=9,'ambara sığan kadarı alınır');tamam('Kalanı ambarda' in a.locator('#toast').inner_text(),'kalanın beklediği yazılır');d("()=>{__t.S.cap=2000;for(const k of['ciftci','bakici','madenci'])__t.AX.ksp(k)}");bekle(.3);tamam(a.locator('[data-a=ksp]').count()==0 and d("()=>Object.keys(__t.S.ks.cv).length")>0,'yer açılınca kalanı da alınır')
    # süresi biten çalışan
    d("()=>{const S=__t.S,t=Date.now();for(const k in S.ks.cl)S.ks.cl[k].b=t-1;for(let i=0;i<40;i++)S.plots[i]={c:'gul',s:t,e:t+4*36e5,w:0};__t.openS('kburo')}");tamam(d("()=>__t.sureR('menemen')")==n0,'süresi biten aşçının etkisi kalkar');d("()=>__t.AX.kis('bakici:3')");tamam(d("()=>__t.S.ks.cl.bakici.b>Date.now()+2.9*864e5"),'yeniden tutulur')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
