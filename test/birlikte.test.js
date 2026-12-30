// Hediye, sayaç ve haftalık hedefin kaydı ve birleştirilmesi
const test=require('node:test'),assert=require('node:assert/strict'),yukle=require('./yukle');
const O=yukle(['art','art2','art3','erkek','yapilar','data','notlar','birlestir','koy','kasaba','dag','restoran','mantik','yer','dunya'],['birlestir','ortakParca','fresh','clean','HEDIYE','HAFTA','KIM','KIMS','DE','IT','RC','CR','GR','BI','FISH','haftaD','haftaUret','haftaTamam']);
const kop=o=>JSON.parse(JSON.stringify(o)),T0=1e12;
const uc=(d={})=>{const t=Object.assign(kop(O.fresh()),{coin:1000,inci:5,yeni:0},d);return[kop(t),kop(t),kop(t)]};
const bir=(t,y,u)=>kop(O.birlestir(t,y,u,T0));
const hed=(i,b=1,a=0,m='')=>({i,k:'gul',b,m,t:T0+ +i.replace(/\D/g,''),a});
const haf=(d='2026-12-21',ek={})=>({d,h:0,w:{bugday:10,havuc:5},p:{1:{},2:{}},o:0,...ek});

test('eski kayıt boş alanlarla açılır',()=>{const o=kop(O.fresh());delete o.hd;delete o.kim;delete o.hf;const c=kop(O.clean(o));assert.deepEqual(c.hd,[]);assert.deepEqual(c.kim,{1:{},2:{}});assert.equal(c.hf,null)});
test('dolu alanlar temizlikten aynen geçer',()=>{const o=kop(O.fresh());o.hd=[hed('a1',2,0,'Selam <b>')];o.kim={1:{hasat:4},2:{balik:2}};o.hf=haf('2026-12-21',{p:{1:{bugday:3},2:{havuc:1}}});const c=kop(O.clean(kop(o)));for(const k of['hd','kim','hf'])assert.deepEqual(c[k],o[k],k)});
test('bozuk hediye, sayaç ve hafta zararsız',()=>{const o=kop(O.fresh());o.hd=[null,{k:'yok',b:1},{k:'gul',b:3},{k:'gul',b:1,m:'x'.repeat(500),t:'a',i:'z'}];o.kim={1:{hasat:'x',bilinmez:4},2:null};o.hf={d:'x',w:{yok:3}};const c=kop(O.clean(o));assert.equal(c.hd.length,1);assert.equal(c.hd[0].m.length,140);assert.deepEqual(c.kim,{1:{},2:{}});assert.equal(c.hf,null)});
test('en yeni 200 hatıra kalır, açılmamış paket silinmez',()=>{const o=kop(O.fresh());o.hd=[hed('p1'),...Array.from({length:230},(_,n)=>hed('h'+(n+2),1,T0))];const c=kop(O.clean(o));assert.equal(c.hd.length,201);assert.ok(c.hd.some(q=>q.i==='p1'));assert.ok(c.hd.some(q=>q.i==='h231'));assert.ok(!c.hd.some(q=>q.i==='h2'))});
test('aynı anda gönderilen iki hediye de kalır',()=>{const[t,y,u]=uc();y.hd.push(hed('a1',1));u.hd.push(hed('b1',2));assert.deepEqual(bir(t,y,u).hd.map(q=>q.i).sort(),['a1','b1'])});
test('açılan hediye açık kalır, yeni hediye onu etkilemez',()=>{const[t,y,u]=uc({hd:[hed('a1',1)]});y.hd[0].a=T0;u.hd.push(hed('a2',1));const m=bir(t,y,u);assert.equal(m.hd.find(q=>q.i==='a1').a,T0);assert.equal(m.hd.length,2)});
test('sayaçlar oyuncu başına toplanır',()=>{const[t,y,u]=uc({kim:{1:{hasat:5},2:{}}});y.kim[1].hasat=8;u.kim[1].hasat=6;u.kim[2].balik=2;assert.deepEqual(bir(t,y,u).kim,{1:{hasat:9},2:{balik:2}})});
test('aynı haftada katkılar toplanır',()=>{const[t,y,u]=uc({hf:haf()});y.hf.p[1]={bugday:4};u.hf.p[2]={bugday:3,havuc:1};const m=bir(t,y,u);assert.deepEqual(m.hf.p,{1:{bugday:4},2:{bugday:3,havuc:1}});assert.equal(m.hf.o,0);assert.equal(m.inci,5)});
const sus=O.HAFTA[0][2];
test('yalnız birleşince tamamlanan hafta bir kez ödüllenir',()=>{const[t,y,u]=uc({hf:haf()});y.hf.p[1]={bugday:10};u.hf.p[2]={havuc:5};const m=bir(t,y,u);assert.equal(m.hf.o,1);assert.equal(m.inci,10);assert.equal(m.env[sus],1);
  // sonucu alan telefon yeniden gönderirse ödül çoğalmaz
  const n=bir(u,m,u);assert.equal(n.inci,10);assert.equal(n.env[sus],1);const z=bir(m,m,m);assert.equal(z.inci,10);assert.equal(z.env[sus],1)});
test('iki taraf da ödül aldıysa ikincisi geri alınır',()=>{const[t,y,u]=uc({hf:haf('2026-12-21',{p:{1:{bugday:10,havuc:4},2:{}}})});for(const[s,b]of[[y,1],[u,2]]){s.hf.p[b]={...s.hf.p[b],havuc:(s.hf.p[b].havuc||0)+1};s.hf.o=1;s.inci+=5;s.env[sus]=1}const m=bir(t,y,u);assert.equal(m.inci,10);assert.equal(m.env[sus],1)});
test('yeni hafta eskisinin yerine geçer, eski hafta geri gelmez',()=>{const[t,y,u]=uc({hf:haf()});u.hf=haf('2026-12-28',{h:1});y.hf.p[1]={bugday:2};assert.equal(bir(t,y,u).hf.d,'2026-12-28');assert.equal(bir(t,u,y).hf.d,'2026-12-28')});
test('haftayı iki telefon farklı kurduysa ilk ulaşan geçerli',()=>{const[t,y,u]=uc();y.hf=haf('2026-12-21',{w:{sut:3},p:{1:{sut:3},2:{}},o:1});y.inci+=5;y.env[sus]=1;u.hf=haf();const m=bir(t,y,u);assert.deepEqual(m.hf.w,u.hf.w);assert.deepEqual(m.hf.p,{1:{},2:{}});assert.equal(m.hf.o,0)});
test('taban ve karşı kayıt eski sürümdense hiçbir şey kaybolmaz',()=>{const[t,y,u]=uc();for(const s of[t,u])for(const k of['hd','kim','hf'])delete s[k];y.hd.push(hed('a1'));y.kim[1].hasat=2;y.hf=haf();y.coin=1300;u.coin=900;const m=bir(t,y,u);assert.equal(m.hd.length,1);assert.equal(m.kim[1].hasat,2);assert.equal(m.hf.d,'2026-12-21');assert.equal(m.coin,1200)});
test('değişiklik yoksa birleştirme yeni alanları aynen bırakır',()=>{const[t,y,u]=uc({hd:[hed('a1')],kim:{1:{hasat:2},2:{}},hf:haf()}),m=bir(t,y,u);for(const k of['hd','kim','hf'])assert.deepEqual(m[k],t[k],k)});
test('hafta pazartesi başlar',()=>{assert.equal(O.haftaD(new Date(2026,11,25,10)),'2026-12-21');assert.equal(O.haftaD(new Date(2026,11,27,23,59)),'2026-12-21');assert.equal(O.haftaD(new Date(2026,11,28,0,1)),'2026-12-28');assert.equal(O.haftaD(new Date(2027,0,1)),'2026-12-28')});
test('haftalık hedef belirlenimci ve bir haftada yapılabilir',()=>{const lv=k=>O.CR[k]?.lv??(O.RC[k]?Math.max(O.RC[k].lv,O.BI[O.RC[k].b].lv):O.FISH[k]??Object.values(O.GR).find(g=>g.out===k).lv),hik=new Set,once={};
  for(let l=1;l<=40;l++){const A=Object.keys(O.IT).filter(k=>O.RC[k]?.b!=='takici'&&lv(k)<=l);for(let h=0;h<8;h++){const d=O.haftaD(new Date(2026,11,21+h*7)),a=kop(O.haftaUret(d,l,A));assert.deepEqual(a,kop(O.haftaUret(d,l,[...A].reverse())));hik.add(a.h);const W=Object.entries(a.w);assert.equal(W.length,Math.min(3,A.filter(k=>!O.FISH[k]).length));let top=0;
    for(const[k,n]of W){assert.ok(A.includes(k)&&!O.FISH[k]);assert.ok(Number.isInteger(n)&&n>=3&&n<=60,k+n);if(O.RC[k])assert.ok(n*O.RC[k].t<=10*3600e3,`${k} ${n}`);top+=n*O.IT[k][1]}once[l]=Math.max(once[l]||0,top)}}
  assert.equal(hik.size,8);assert.ok(once[26]>once[5]*3)});
test('her haftanın ayrı hatıra süsü var ve seviyeyle açılmaz',()=>{assert.equal(O.HAFTA.length,8);assert.equal(new Set(O.HAFTA.map(h=>h[2])).size,8);for(const h of O.HAFTA){assert.equal(O.DE[h[2]][3],1);assert.ok(O.DE[h[2]][2]>99)}assert.equal(Object.keys(O.HEDIYE).length,6)});
