# Oyundaki bütün pencere, düğme, ürün, bina ve görevleri çalıştırır: python test/tum.py [klasör]
from ortam import *
KUR="""()=>{const S=__t.S,D=__t.DATA();Object.assign(S,{lv:40,coin:9e6,inci:9e4,cap:9000,yeni:0,gub:50});S.ol.n=99;for(const k in D.IT)S.store[k]=40;for(const k in D.AR)S.ar[k]=1;for(const b in D.BI)S.bl[b]??={s:3,q:[]};for(const g in D.GR)S.an[g]=[{e:0}];for(const y in __t.KOY)__t.KOY[y].m.forEach((m,a)=>{if(y!=='okul'||a<2)for(const k in m)S.kt[y+':'+a+':'+k]=m[k]});for(let i=0;i<8;i++)S.do[i]=200;S.sn.n=0;for(const b in __t.ks.KSB)S.ks.b[b]=1;S.ks.pn.o={0:1,1:2,2:3,3:1};S.ks.rs.p=230;for(const c of[...Object.keys(__t.ks.CEVHER),...Object.keys(__t.ks.TAKI)])S.ks.cv[c]=900;__t.flush()}"""
try:
  with sync_playwright() as p:
    b=p.webkit.launch();s=ac(b,'/?db=yok');kapat(s);s.evaluate(KUR);s.reload();s.wait_for_function('window.__t&&__t.S');kapat(s);bekle(.5);D=s.evaluate("()=>{const D=__t.DATA();return Object.fromEntries(Object.entries(D).map(([k,v])=>[k,Array.isArray(v)?v:Object.keys(v)]))}")
    kot=s.evaluate("""()=>{const D=__t.DATA(),kot=[];for(const k in __t.IC)try{__t.icon(k)}catch(e){kot.push('simge '+k+' '+e.message)}
      for(const r in D.RC){const S=__t.S,b=D.RC[r].b,q=S.bl[b].q.length;__t.openS('cook',b);__t.AX.ck(r);if(S.bl[b].q.length!==q+1)kot.push('üretim '+r);S.bl[b].q.forEach(c=>c.e=1);const n=S.store[r]||0,y=S.ol.n;__t.AX.col();if(r==='yem'?S.ol.n<=y:(S.store[r]||0)!==n+1)kot.push('toplama '+r);__t.closeS()}
      for(const g in D.GR){const S=__t.S;while(S.an[g].length<D.GR[g].max){const n=S.an[g].length;__t.AX.an(g);if(S.an[g].length!==n+1){kot.push('alım '+g);break}}}
      for(const c in D.CR)for(let i=0;i<1;i++){const S=__t.S;S.plots[0]=null;if(!__t.plant(0,c))kot.push('ekim '+c);S.plots[0].e=1}
      return kot}""");tamam(not kot,'bütün simge, tarif, hayvan ve ekinler çalışır '+str(kot[:6]))
    # her pencerenin her düğmesi
    n=0
    for v in D['V']:
      args={'shop':[0,1,2,3],'cook':D['BI'],'ach':[0,1],'dolap':['esarp','kiyafet','ayakkabi','canta','gozluk','sapka','yuz'],'arsa':['guney'],'koy':[1],'ekin':[2],'decor':[None],'misafir':[None],'kpano':[0,1,2],'kyer':['okul','cesme','cay','konak'],'kdost':list(range(8)),'kesya':['s_hali','t_fener'],'kkur':['maden','atolye','restoran','buro','pansiyon'],'kalet':[0,1,2],'krd':['masa','lamba','kose','tablo','bar','hali','bahce'],'kmenu':[0,1,2,3],'koda':[0,1,4]}.get(v,[0])
      for a in args:
        ac_=lambda:s.evaluate("""([v,a])=>{const S=__t.S;S.coin=9e6;S.plots[2]={c:'bugday',s:0,e:Date.now()+9e6,w:1};S.te??=null;if(v==='decor'){if(!S.decor.length)S.decor.push({k:'lale',x:548,y:752,i:'d'+Math.random()});a=S.decor[0]}if(v==='misafir')a={f:0,k:'bugday',n:1,c:9,i:2,x:0,y:0,yol:[],go:0,fx:1,b:0,sab:150};__t.closeS();for(let i=0;i<9&&__t.acik();i++)__t.kapa();__t.openS(v,a)}""",[v,a])
        ac_();dug=s.evaluate("()=>[...document.querySelectorAll('#shb [data-a]')].filter(b=>!b.disabled).map(b=>[b.dataset.a,b.dataset.v??null])")
        for d,w in dug:
          if d in('wp','ld','cp','git') and d!='git':continue
          ac_();s.evaluate("""([d,w])=>{const b=[...document.querySelectorAll('#shb [data-a]')].find(b=>b.dataset.a===d&&(b.dataset.v??null)===w);if(b&&!b.disabled)b.click();for(const i of['placex','duzx','fotx','seedx']){const e=document.getElementById(i);if(e&&e.offsetParent)e.click()}if(__t.oyun)__t.oyunKapa();for(let i=0;i<9&&__t.acik();i++)__t.kapa()}""",[d,w]);n+=1
          if hatalar:raise SystemExit(f'✖ {v} {a} {d} {w}: {hatalar[:2]}')
        if v in('gez','yol','kpano','kyer','kkur','kmaden'):bekle(1.2);s.evaluate("()=>{if(__t.sf()!=='ciftlik')__t.sahneye('ciftlik')}");bekle(1.2)
    tamam(n>200,f'{n} düğme hatasız çalışır')
    # her görev için üst çubuk ve yol gösteren el
    kot=s.evaluate("""()=>{const kot=[],D=__t.DATA(),S=__t.S;__t.closeS();for(const g of D.GO){S.gi=g[0];S.gp=0;try{__t.hedef()}catch(e){kot.push(g[0]+' el '+e.message)}for(let i=0;i<9&&__t.acik();i++)__t.kapa()}return kot}""");tamam(not kot,'yol gösteren el bütün görevlerde çalışır '+str(kot[:4]))
    kot=s.evaluate("""()=>{const kot=[],S=__t.S,D=__t.DATA();for(const g of D.GO){S.gi=g[0];S.gd={};S.gp=g[3];const c=S.coin;__t.closeS();for(let i=0;i<9&&__t.acik();i++)__t.kapa();__t.goalTikla();if(S.coin!==c+g[4]||!S.gd[g[0]])kot.push(g[0])}return kot}""");tamam(not kot,'bütün görevlerin ödülü alınır '+str(kot[:4]))
    kapat(s);s.evaluate("()=>{__t.closeS();__t.S.lv=1;__t.S.xp=0;__t.S.gd={};__t.S.gi='e0'}")
    for l in range(2,37):
      s.evaluate("l=>{const S=__t.S;S.lv=l-1;S.xp=0;for(const q of S.gun.g)q.o=1;S.st.hasat=1e9;S.ac.hasat=0}",l)
    s.evaluate("()=>{__t.S.lv=40}");s.evaluate("()=>__t.carsi()");bekle(1.4)
    if CIK:s.set_viewport_size({'width':760,'height':1000});s.evaluate("()=>{__t.bak(530,760);__t.zum(1.05)}");bekle(.5);s.screenshot(path=CIK/'carsi.png')
    s.evaluate("()=>__t.sahneye('ciftlik')");bekle(1);tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));b.close();print(len(gecen),'geçti')
finally:sun.kill()
