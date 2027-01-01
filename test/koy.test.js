// Köyün kayıt, birleştirme ve kural testleri
const test=require('node:test'),assert=require('node:assert/strict'),yukle=require('./yukle');
const O=yukle(['art','art2','art3','erkek','yapilar','data','notlar','birlestir','koy','kasaba','dag','restoran','mantik','yer','dunya'],['birlestir','fresh','clean','KOY','DOST','ESKI','ESYA','TAKIM','asama','ihtiyac','onarF','dostF','kalpSev','dogumMu','trenF','trenVerF','pazarHafta','pazarF','PAZAR_GUN','parcaF','esyaF','senlikTur','senlikF','kazanc','IT','RC','CR','DE','HEDIYE_PUAN','sevAc','KOY_TAM','koyCan','lunaF','lunaOdul','LUNA_INCI','sureR','anSure','GR','yemekMi','asamaOdul']);
const kop=o=>JSON.parse(JSON.stringify(o)),T0=1e12,G='2026-12-26',D='2026-12-27';
const kayit=(d={})=>Object.assign(kop(O.fresh()),{coin:1000,inci:5,yeni:0,lv:30,cap:5000},d);
const uc=(d={})=>{const t=kayit(d);return[kop(t),kop(t),kop(t)]},bir=(t,y,u)=>kop(O.birlestir(t,y,u,T0));
const dolu=()=>{const s=kayit();for(const k in O.IT)s.store[k]=60;return s};
const bitir=(s,y,n=3)=>{for(let a=O.asama(y,s);a<n;a=O.asama(y,s))for(const[k,v]of Object.entries(O.ihtiyac(y,a))){s.store[k]=v;O.onarF(s,y,k,v,1)}};

// ---- içerik ----
test('on bir yer, sekiz köylü, yirmi eski eşya var',()=>{assert.equal(Object.keys(O.KOY).length,11);assert.equal(O.KOY_TAM,33);assert.equal(O.DOST.length,8);assert.equal(Object.keys(O.ESKI).length,20)});
test('onarım malzemesi o seviyede üretilebilir',()=>{for(const y in O.KOY)for(let a=0;a<3;a++)for(const k in O.ihtiyac(y,a)){assert.ok(O.IT[k],k);assert.ok(O.sevAc(k)<=O.KOY[y].lv+a*2,`${y} ${a} ${k} ${O.sevAc(k)}`)}});
test('köylünün sevdiği ürün ve hatırası gerçektir',()=>{for(const d of O.DOST){assert.equal(d.hik.length,5,d.n);for(const k of d.sev)assert.ok(O.IT[k],k);assert.ok(O.DE[d.sus],d.sus);assert.ok(O.RC[d.tarif],d.tarif);assert.match(d.dg,/^\d+-\d+$/)}});

// ---- onarım ----
test('verilen ürün ambardan düşer, değeri ödenir, katkı yazılır',()=>{const s=dolu(),[k,n]=Object.entries(O.ihtiyac('cesme',0))[0],v=O.IT[k][1],r=O.onarF(s,'cesme',k,1,2);assert.equal(s.store[k],59);assert.equal(r.altin,v);assert.equal(s.kk[2].cesme,v);assert.ok(n>=1)});
test('gerekenden fazla ya da olmayan ürün alınmaz',()=>{const s=dolu(),[k,n]=Object.entries(O.ihtiyac('cesme',0))[0];s.store[k]=n+20;const r=O.onarF(s,'cesme',k,n+20,1);assert.equal(r.n,n);assert.equal(s.store[k],20);assert.equal(O.onarF(s,'cesme',k,1,1),null);assert.equal(O.onarF(s,'okul','kunefe_yok',1,1),null)});
test('aşama bitince ödül bir kez gelir',()=>{const s=dolu();const i0=s.inci;bitir(s,'cesme',1);assert.equal(O.asama('cesme',s),1);const i1=s.inci;assert.ok(i1>i0);assert.equal(s.kb['cesme:1'],1);bitir(s,'cesme',1);assert.equal(s.inci,i1)});
test('seviyesi gelmeyen yer onarılmaz',()=>{const s=dolu();s.lv=5;const[k]=Object.keys(O.ihtiyac('konak',0));assert.equal(O.onarF(s,'konak',k,1,1),null)});
test('kalıcı kazanç yalnız canlı aşamada çalışır',()=>{const s=dolu();assert.equal(O.kazanc('okul',s),0);bitir(s,'okul',2);assert.equal(O.kazanc('okul',s),0);bitir(s,'okul',3);assert.equal(O.kazanc('okul',s),1)});

// ---- dostluk ----
test('günde bir hediye, sevdiği ürün daha değerli',()=>{const s=dolu(),d=O.DOST[0],a=O.dostF(s,0,d.sev[0],G);assert.ok(a>0);assert.equal(O.dostF(s,0,d.sev[0],G),0);const k=Object.keys(O.IT).find(k=>!d.sev.includes(k)),b=O.dostF(s,0,k,D);assert.ok(b>0&&b<a)});
test('telefonun günü geri alınınca hediye hakkı yenilenmez',()=>{const s=dolu();O.dostF(s,0,'bugday',D);assert.equal(O.dostF(s,0,'bugday',G),0)});
test('doğum gününde hediye iki kat',()=>{const s=dolu(),d=O.DOST[0],[a,g]=d.dg.split('-');const n=O.dostF(kop(s),0,d.sev[0],`2027-${a}-${+g===28?27:28}`),c=O.dostF(kop(s),0,d.sev[0],`2027-${a}-${g}`);assert.equal(c,n*2)});
test('kalp sıfırdan beşe çıkar, hatıra bir kez gelir',()=>{const s=dolu();assert.equal(O.kalpSev(0,s),0);s.do[0]=1e4;assert.equal(O.kalpSev(0,s),5);const e=O.DOST[0].sus;O.dostF(s,0,'bugday',G);assert.equal(s.env[e],1);O.dostF(s,0,'bugday',D);assert.equal(s.env[e],1)});

// ---- tren ----
test('istasyon canlanmadan tren gelmez',()=>{const s=dolu();assert.equal(O.trenF(s,T0),false);assert.equal(s.tr,null);bitir(s,'istasyon');assert.equal(O.trenF(s,T0),true);assert.equal(s.tr.y.length,4)});
test('yolcular mutlu olunca tren kalkar, süresi dolunca gider',()=>{const s=dolu();bitir(s,'istasyon');O.trenF(s,T0);for(const k in O.IT)s.store[k]=60;for(let i=0;i<4;i++)assert.ok(O.trenVerF(s,i,T0));assert.ok(s.tr.at>T0);assert.equal(O.trenVerF(s,0,T0),null);s.tr=null;O.trenF(s,T0);const son=s.tr.end;O.trenF(s,son+1);assert.ok(s.tr.at>son)});

// ---- pazar ----
test('haftanın ürünleri iki telefonda aynıdır',()=>{const s=dolu(),a=O.pazarHafta('2026-12-21',s),b=O.pazarHafta('2026-12-21',kop(s));assert.deepEqual(kop(a),kop(b));assert.equal(new Set(a).size,3)});
test('pazarın günlük sınırı aşılmaz, ertesi gün yenilenir, geri alınan gün yenilemez',()=>{const s=dolu(),[k]=O.pazarHafta('2026-12-21',s);s.store[k]=500;let n=0;for(let i=0;i<99;i++)n+=O.pazarF(s,k,1,'2026-12-21',D)?1:0;assert.equal(n,O.PAZAR_GUN);assert.equal(O.pazarF(s,k,1,'2026-12-21',G),null);assert.ok(O.pazarF(s,k,1,'2026-12-21','2026-12-28'))});

// ---- müze, konak, şenlik ----
test('takım tamamlanınca süs bir kez gelir, fazlası altın olur',()=>{const s=dolu();bitir(s,'muze');const t=Object.keys(O.TAKIM)[0],L=Object.keys(O.ESKI).filter(k=>O.ESKI[k][1]===t),sus=O.TAKIM[t][1];for(const k of L)O.parcaF(s,k);assert.equal(s.env[sus],1);const c=s.coin;O.parcaF(s,L[0]);assert.ok(s.coin>c);assert.equal(s.env[sus],1);assert.equal(s.mz[L[0]],1)});
test('eşya bir kez alınır, sonra bedava değişir',()=>{const s=dolu();s.coin=1e6;bitir(s,'konak');s.coin=1e6;const[y,L]=Object.entries(O.ESYA)[0],[a,b]=Object.keys(L.s);assert.ok(O.esyaF(s,y,a));const c=s.coin;assert.ok(O.esyaF(s,y,b));assert.ok(s.coin<=c);const d=s.coin;assert.ok(O.esyaF(s,y,a));assert.equal(s.coin,d);assert.equal(s.ko.y[y],a)});
test('her ay bir şenlik vardır, günde üç ödül verilir',()=>{for(let a=1;a<=12;a++)assert.ok(O.senlikTur(`2027-${a}-15`));const s=dolu();let n=0;for(let i=0;i<6;i++)n+=O.senlikF(s,50,1,D).altin>0?1:0;assert.equal(n,3);assert.equal(O.senlikF(s,50,1,G).altin,0)});

// ---- birleştirme ----
test('aynı anda verilenler toplanır, katkılar ayrı kalır',()=>{const[t,y,u]=uc(),[k]=Object.keys(O.ihtiyac('okul',0));for(const s of[y,u])s.store[k]=1;O.onarF(y,'okul',k,1,1);O.onarF(u,'okul',k,1,2);const m=bir(t,y,u);assert.equal(m.kt['okul:0:'+k],2);assert.ok(m.kk[1].okul>0&&m.kk[2].okul>0)});
test('ikisi aynı aşamayı bitirince ödül bir kez kalır',()=>{const[t,y,u]=uc();const[k,n]=Object.entries(O.ihtiyac('cesme',0)).at(-1);for(const[a,v]of Object.entries(O.ihtiyac('cesme',0)))for(const s of[t,y,u])s.kt['cesme:0:'+a]=v-(a===k?1:0);const once=y.inci;for(const s of[y,u]){s.store[k]=1;O.onarF(s,'cesme',k,1,1)}const tek=y.inci-once,m=bir(t,y,u);assert.ok(tek>0);assert.equal(m.inci,once+tek);assert.equal(O.asama('cesme',m),1);assert.ok(n>0)});
test('parçaları iki telefonda biten aşamanın ödülü birleşince verilir',()=>{const[t,y,u]=uc(),L=Object.entries(O.ihtiyac('cesme',0));for(const[a,v]of L)for(const s of[t,y,u])s.kt['cesme:0:'+a]=v-1;L.forEach(([a],i)=>{const s=i?u:y;s.store[a]=1;O.onarF(s,'cesme',a,1,1)});assert.equal(y.kb['cesme:1'],undefined);const m=bir(t,y,u);assert.equal(m.kb['cesme:1'],1);assert.ok(m.inci>5)});
test('aynı gün verilen iki hediyeden biri geçer',()=>{const[t,y,u]=uc();for(const s of[y,u]){s.store.bugday=5;O.dostF(s,0,'bugday',D)}const m=bir(t,y,u);assert.equal(m.do[0],y.do[0]);assert.equal(m.dg[0][0],D)});
test('farklı yolculara verilenler korunur',()=>{const[t,y,u]=uc();for(const s of[t,y,u]){s.tr={end:T0+9e6,y:[0,1,2,3].map(f=>({f,k:'bugday',n:1,c:9,x:1,d:0}))}}y.store.bugday=u.store.bugday=5;O.trenVerF(y,0,T0);O.trenVerF(u,1,T0);assert.deepEqual(bir(t,y,u).tr.y.map(q=>q.d),[1,1,0,0])});
test('iki telefonda alınan eşyanın parası iade edilir',()=>{const[t,y,u]=uc({coin:1e6}),[k,L]=Object.entries(O.ESYA)[0],a=Object.keys(L.s)[1];for(const s of[t,y,u])for(const i of[1,2,3])s.kb['konak:'+i]=1;for(const s of[t,y,u])for(let i=0;i<3;i++)for(const[q,n]of Object.entries(O.ihtiyac('konak',i)))s.kt[`konak:${i}:${q}`]=n;for(const s of[y,u])assert.ok(O.esyaF(s,k,a));assert.equal(bir(t,y,u).coin,y.coin)});
test('alanı olmayan eski kayıt ve taban sorunsuz birleşir',()=>{const[t,y,u]=uc();for(const s of[t,u])for(const k of['kt','kk','do','dg','tr','pz','sn','mz','ko','kb'])delete s[k];y.kt['cesme:0:bugday']=1;const m=bir(t,y,u);assert.equal(m.kt['cesme:0:bugday'],1);const c=kop(O.clean(u));assert.deepEqual(c.kt,{});assert.deepEqual(c.kk,{1:{},2:{}});assert.equal(c.tr,null)});
test('bozuk alanlar temizlenir',()=>{const s=kayit();Object.assign(s,{kt:{'cesme:0:bugday':-4,'yok:0:x':9,'okul:7:un':2},do:{0:'x',99:5},tr:{y:[{k:'yok'}]},mz:{yok:3},ko:{v:{'yok:a':1},y:{yok:'a'}},dg:7,pz:null,sn:'a',kb:[1]});const c=kop(O.clean(s));assert.deepEqual([c.kt,c.do,c.tr,c.mz,c.ko],[{},{},null,{},{v:{},y:{}}])});

// ---- fırın, klinik, lunapark ----
const ile=(s,f)=>{O.kayitKoy(s);return f()};
test('köyün yerleri açıldıkça pahalanır, aşamalar hep ürünün yarısı kadar altın öder',()=>{let o=0;for(const y of Object.keys(O.KOY).sort((a,b)=>O.KOY[a].lv-O.KOY[b].lv)){const t=[0,1,2].map(a=>Object.entries(O.ihtiyac(y,a)).reduce((v,[k,n])=>v+n*O.IT[k][1],0)),T=t[0]+t[1]+t[2];assert.ok(t[0]<t[1]&&t[1]<t[2]||O.KOY[y].lv<10,y+' '+t);assert.ok(T>o*.95,y);if(o>1e4)assert.ok(T<o*1.9,`${y} ${T}/${o}`);o=T}});
test('fırın yemekleri, klinik yem yiyen hayvanları yüzde 10 çabuklaştırır, ötekilere dokunmaz',()=>{const s=dolu();s.coin=1e6;const y0=ile(s,()=>Object.fromEntries(Object.keys(O.RC).map(r=>[r,O.sureR(r)]))),h0=Object.fromEntries(Object.keys(O.GR).map(g=>[g,O.anSure(g,s)]));bitir(s,'firin');bitir(s,'klinik');
 ile(s,()=>{for(const r in O.RC)if(O.yemekMi(r))assert.ok(Math.abs(O.sureR(r)/y0[r]-.9)<1e-4,r);else assert.equal(O.sureR(r),y0[r],r)});for(const g in O.GR)assert.ok(Math.abs(O.anSure(g,s)/h0[g]-(O.GR[g].feed?.9:1))<1e-4,g)});
test('lunapark günde bir tur verir, saat geri alınınca yenilenmez, kayıtta kalır',()=>{const s=dolu();assert.equal(O.lunaF(s,G),null);bitir(s,'lunapark');const c=s.coin,i=s.inci,r=O.lunaF(s,D);assert.equal(r.altin,O.lunaOdul(s));assert.equal(s.coin-c,r.altin);assert.equal(s.inci-i,O.LUNA_INCI);assert.equal(O.lunaF(s,D),null);assert.equal(O.lunaF(s,G),null);assert.ok(O.lunaF(kop(s),'2026-12-28'));assert.deepEqual(kop(O.clean(kop(s)).dg.luna),[D,r.altin])});
test('aynı gün iki telefonda binilen turun ödülü bir kez sayılır',()=>{const a=dolu();bitir(a,'lunapark');const[t,y,u]=[kop(a),kop(a),kop(a)];O.lunaF(y,D);O.lunaF(u,D);const m=bir(t,y,u);assert.equal(m.coin,y.coin);assert.equal(m.inci,y.inci);assert.deepEqual(kop(m.dg.luna),[D,O.lunaOdul(a)]);assert.ok(!('luna'in m.do));
 const[p,q,r]=[kop(a),kop(a),kop(a)];O.lunaF(q,D);const n=bir(p,q,r);assert.equal(n.coin,q.coin);assert.equal(n.dg.luna[0],D)});
test('yeni yerlerin resmi, canlısı ve ödülü eksiksiz; eski tam köy bozulmaz',()=>{const s=dolu();for(const y of['cesme','okul','degirmen','iskele','cay','istasyon','muze','konak'])bitir(s,y);assert.equal(O.koyCan(s),24);const c=kop(O.clean(kop(s)));assert.deepEqual(c.kb,kop(s.kb));assert.equal(c.coin,s.coin);bitir(s,'firin');assert.ok(s.kb['firin:3']);assert.equal(O.koyCan(s),27)});
