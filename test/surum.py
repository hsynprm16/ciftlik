# Yayındaki sürümden bu sürüme geçiş: 26. seviyedeki dolu çiftlikten hiçbir şey eksilmez, ortak kayıt sürer.
# Önce yayındaki index.html ve resim/*.bin bir klasöre konur: OYUN_ESKI=klasör/index.html python test/surum.py
from ortam import *
os.environ.pop('OYUN_ESKI',None) # yalnız sunucu eski sayfayı versin
ALAN=['coin','inci','xp','lv','land','store','ar','an','bl','pet','gar','plots','us','kt','do','ko','mz','cap','sd']
al=lambda s:{k:s.evaluate("k=>JSON.parse(JSON.stringify(__t.S[k]??null))",k) for k in ALAN}
no=lambda s:s.evaluate("()=>__t.surumNo")
def hazir(s):s.wait_for_function('window.__t&&__t.S');kapat(s)
KUR="""()=>{const S=__t.S,D=__t.DATA(),t=Date.now();Object.assign(S,{lv:26,xp:900,coin:54321,inci:77,cap:2500,yeni:0,land:30,sd:3,gi:'son'});for(const k of['guney','dogu','gdogu'])S.ar[k]=1;for(const b in D.BI)if(D.BI[b].lv<=26)S.bl[b]={s:5,q:[]};S.bl.firin.q.push({r:'ekmek',s:t,e:t+9e6,i:'x1'});
for(const g in D.GR)if(D.GR[g].lv<=26)S.an[g]=Array.from({length:D.GR[g].at?5:D.GR[g].max},()=>({e:t+9e6}));S.store={elma:180,kiraz:90,kunefe:3,safran:5};S.plots=Array.from({length:100},(_,i)=>i<8?{c:'safran',s:t,e:t+9e6,w:1}:null);S.us={ekmek:30,peynir:12};S.kt={'cesme:0:bugday':20,'cesme:0:havuc':5};S.do={0:60};S.pet={kopek:1};S.decor.push({k:'lale',x:2000,y:700,i:'dz1'});
S.orders=[];S.te=null;S.tr=null;Object.assign(S.ks,{b:{maden:1,atolye:1,restoran:1,buro:1},cl:{bakici:{b:t+2*864e5,g:3,t},asci:{b:t+864e5,g:3,t}},cv:{bakir:14,altinc:3,kolye:1},al:{kazma:1,sulama:2}});if(S.ks.md)S.ks.md.k=9;else{S.ks.da={k:3,t,s:0};Object.assign(S.ks.rs,{g:{raf:2}})}if(!S.ks.rs.v3)Object.assign(S.ks.rs,{mn:{mn_balik:1},g:{masa:2},ka:500,z:t,zs:t});__t.dirty();__t.flush()}"""
try:
  with sync_playwright() as p:
    b=p.webkit.launch();a=ac(b,f'/#c={KOD}&ben=1',kayitYap(b,26,54321));eski=no(a);olana(lambda:a.locator('#orte').is_visible(),'kurma düğmesi görünür',20);a.locator('#orte').click(timeout=9000);olana(lambda:db()['kayit'],'yayındaki sürümde ortak çiftlik kurulur');kapat(a)
    a.evaluate(KUR);olana(lambda:'dz1' in json.dumps(db()['kayit']),'dolu kayıt ortak çiftliğe yazılır');o=al(a);SUS=a.evaluate("()=>__t.S.decor.length+Object.values(__t.S.env).reduce((x,y)=>x+y,0)");ESKI_RS=a.evaluate("()=>!__t.S.ks.rs.v3");ESKI_FY=a.evaluate("()=>__t.S.fy||0");ESKI_CL=a.evaluate("()=>!!__t.S.ks.cl") # fy: lokanta ve dağ ucuzlamasının farkı verildi mi
    a.context.add_cookies([{'name':'yeni','value':'1','url':U}]);a.reload();hazir(a);tamam(no(a)>=eski,f'sürüm {eski} -> {no(a)}');n=al(a)
    iade=8000 if ESKI_RS else 3000 if not ESKI_FY else 0;BURO=12000+2*(200+26*25)+(150+26*20) if ESKI_CL else 0;o['coin']+=iade+BURO;tamam(a.evaluate("()=>!__t.S.ks.b.buro&&!('cl'in __t.S.ks)"),f'iş bürosu kalktı, {BURO} altını geri verildi');tamam(a.evaluate("()=>__t.S.ks.rs.v3")==1 and S(a,'ks.b.restoran')==1,f'lokanta kurulu, eski restorana ödenen {iade} altın geri verildi')
    # madenli kayıt: usta atölyesi takıcıya, kesedeki takı ambara, inilen kat dağ kademesine döner
    if 'takici' not in o['bl']:
        tamam(bool(n['bl'].pop('takici',None)),'usta atölyesi olan oyuncunun takıcısı kurulu gelir');tamam(n['store'].pop('kolye',0)==1,'kesedeki takı ambara geçer');tamam(S(a,'ks.da.k')==2,'dokuzuncu kattaki maden ikinci kademe dağ olur')
    elif 'kolye' not in o['store']:tamam(n['store'].pop('kolye',0)==1,'kesedeki takı ambara geçer')
    fark=lambda x,y:[(i,p,q) for i,(p,q) in enumerate(zip(x,y)) if p!=q][:4]+[len(x),len(y)] if isinstance(x,list) else f'{str(x)[:200]} -> {str(y)[:200]}'
    for k in ALAN:tamam(n[k]==o[k],k+' aynı kaldı'+('' if n[k]==o[k] else f' {fark(o[k],n[k])}'))
    tamam(a.evaluate("()=>__t.S.decor.length+Object.values(__t.S.env).reduce((x,y)=>x+y,0)")==SUS and 'dz1' in a.evaluate("()=>__t.S.decor.map(d=>d.i)"),'süsler kaybolmaz')
    k=a.evaluate("()=>JSON.parse(JSON.stringify(__t.S.ks))");tamam(k['cv']=={'bakir':14,'altinc':3} and k['al']=={'kazma':1,'sulama':2},'cevher ve aletler aynı kaldı')
    a.evaluate("()=>{__t.S.coin+=11;__t.dirty();__t.flush()}");olana(lambda:(json.loads(db()['kayit']['j']) if isinstance(db()['kayit'],dict) else {}).get('coin')==o['coin']+11,'yeni sürüm ortak kayda yazar')
    CIK and a.screenshot(path=CIK/'surum.png');tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
