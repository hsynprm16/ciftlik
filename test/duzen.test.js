const test=require('node:test'),assert=require('node:assert/strict'),yukle=require('./yukle');
const O=yukle(['art','art2','art3','erkek','yapilar','data','notlar','birlestir','koy','kasaba','dag','restoran','mantik','yer','dunya','su','duzen'],['fresh','clean','nesne','bos','tertiple','kafes','yakinKare','yerHali','GR','BI','AR','DE','CR','RC','FISH','birlestir','pc0','YENI_LV','P0','iz','aralik','kareyeTasi','YER0','AR']);
const kop=o=>JSON.parse(JSON.stringify(o));
let s=5;const r=()=>(s=s*16807%2147483647)/2147483647;
function ciftlik(lv,land,ar,karisik,sus){const f=kop(O.fresh());Object.assign(f,{lv,land,dz:0});for(const k of ar)f.ar[k]=1;for(const g in O.GR)if(O.GR[g].lv<=lv)f.an[g]=[{e:0},{e:0},{e:0}];for(const b in O.BI)if(O.BI[b].lv<=lv)f.bl[b]??={s:3,q:[]};
  let c=O.clean(f);
  for(let n=0;n<karisik;n++){const L=O.nesne(c).filter(o=>!o.d),o=L[r()*L.length|0],[x,y,ok]=O.yakinKare(o.k,0,240+r()*2700,450+r()*1650,O.nesne(c).filter(z=>z.k!==o.k),c);if(ok)c.yer[o.k]=[x,y]}
  const D=Object.keys(O.DE).filter(k=>!O.DE[k][3]);for(let n=0;n<sus;n++){const k=D[r()*D.length|0],[x,y,ok]=O.yakinKare('d',k,240+r()*2700,450+r()*1650,O.nesne(c),c);if(ok)c.decor.push({k,x,y,i:'r'+n})}
  return c}
const kesisen=c=>{const L=O.nesne(c),K=[];for(const o of L)if(!O.bos(o.d?'d':o.k,o.x,o.y,o.d||o.k,c,o.d?.k,L))K.push(o.k+(o.d?.k||''));return K};
const DUR=[];for(const[lv,land,ar]of[[5,12,[]],[10,20,['guney']],[17,30,['guney','dogu']],[24,45,['guney','dogu','gdogu','dogu2']],[26,60,['guney','dogu','gdogu','dogu2']],[36,60,['guney','dogu','gdogu','dogu2','gdogu2']]])for(const[k,d]of[[0,4],[25,20],[80,60]])DUR.push([lv,land,ar,k,d]);
for(const D of DUR)test(`derleme: seviye ${D[0]}, ${D[1]} tarla, ${D[3]} taşınmış, ${D[4]} süs`,()=>{
  const c=ciftlik(...D),once=kop(c),eskiK=new Set(kesisen(c)),t=Date.now(),ok=O.tertiple(c),ms=Date.now()-t;assert.ok(ok,'yer bulunur');assert.ok(ms<2500,'hızlı: '+ms);
  const a=new Map(O.nesne(once).filter(o=>!o.d).map(o=>[o.k,[o.x,o.y]]));for(const o of O.nesne(c))if(!o.d&&!/^[pu]:/.test(o.k))assert.deepEqual([o.x,o.y],a.get(o.k),o.k+' yerinde');
  for(const k of kesisen(c))assert.ok(eskiK.has(k),'çakışma: '+k);
  const say=q=>q.decor.length+Object.values(q.env).reduce((x,y)=>x+y,0);assert.equal(say(c),say(once),'süs kaybolmaz');
  const Y=new Map(O.nesne(c).filter(o=>!o.d).map(o=>[o.k,[o.x,o.y]]));for(const g in O.GR)if(O.GR[g].at&&Y.has(`u:${g}:0`)){const P=[0,1,2].map(i=>Y.get(`u:${g}:${i}`));const v=[0,1].map(q=>[P[1][q]-P[0][q],P[2][q]-P[1][q]]);assert.ok(v.some(([a,b],q)=>a===b&&a>0&&!v[1-q][0]&&!v[1-q][1]),g+' sıralı: yan yana ya da alt alta')}
  const b=kop(once);O.tertiple(b);assert.deepEqual(kop(c.yer),kop(b.yer),'her telefonda aynı');
  const e=O.clean(kop(c));assert.deepEqual(kop(e.yer),kop(c.yer),'kayıttan aynı döner')});
test('hazır yerler karelere oturur, çakışmaz',()=>{const f=kop(O.fresh());Object.assign(f,{lv:40,land:60,decor:f.decor});for(const k in O.AR)f.ar[k]=1;assert.deepEqual(kesisen(f),[]);for(const o of O.nesne(f))assert.deepEqual([...O.kafes(o.k,o.d?.k,o.x,o.y)],[o.x,o.y],o.k);const y=O.clean(kop(O.fresh()));assert.deepEqual(kesisen(y),[]);assert.deepEqual(kop(y.yer),{})});
/* eski eğik yerleşim: aynı formüllerle kurulur */
const eskiT=n=>{const b=n>=20,j=b?n-20:n,x=j%4,y=j/4|0;return b?[511+(x-y)*42,1310+(x+y+1)*22]:[721+(x-y)*42,760+(x+y+1)*22]};
for(const[lv,land,ar,dz,sus]of[[1,6,[],0,0],[12,16,[],1,12],[18,28,['guney'],1,40],[26,44,['guney','dogu'],1,60],[36,60,['guney','dogu','gdogu','dogu2','gdogu2'],1,120],[30,60,['guney'],0,150]])test(`eğikten kareye: seviye ${lv}, ${land} tarla, ${sus} süs`,()=>{
  const f=kop(O.fresh());delete f.kg;Object.assign(f,{lv,land,dz});for(const k of ar)f.ar[k]=1;
  if(lv>10){let n=0;for(const g in O.GR){if(O.GR[g].pen)f.yer['p:'+g]=[1000+n%3*210,900+(n/3|0)*110];n++}n=0;for(const g in O.GR)if(O.GR[g].at)for(let i=0;i<3;i++,n++)f.yer[`u:${g}:${i}`]=[300+n%6*84,1700+(n/6|0)*66];
   for(const t of[3,7,8])f.yer['t:'+t]=[721+(6+t-t)*42*1+(t===3?0:t===7?-42:42),760+(t===3?7:t===7?8:8)*22];f.yer['b:sut']=[1400,700];f.yer.kuyu=[364,709]}
  const D=Object.keys(O.DE).filter(k=>!O.DE[k][3]);for(let i=0;i<sus;i++)f.decor.push({k:D[i%D.length],x:250+r()*1500|0,y:450+r()*(ar.length?1600:700)|0,i:'q'+i});
  const t=Date.now(),c=O.clean(kop(f)),ms=Date.now()-t;assert.ok(ms<4000,'hızlı '+ms);assert.deepEqual(kesisen(c),[]);for(const o of O.nesne(c))assert.deepEqual([...O.kafes(o.k,o.d?.k,o.x,o.y)],[o.x,o.y],o.k+' karede');
  assert.equal(c.decor.length+Object.values(c.env).reduce((a,b)=>a+b,0),f.decor.length,'süs kaybolmaz');assert.equal(c.land,land);assert.equal(c.kg,1);
  assert.deepEqual(kop(O.clean(kop(f))),kop(c),'her telefonda aynı');assert.deepEqual(kop(O.clean(kop(c))),kop(c),'ikinci kez değişmez')});
test('4. ve 5. ağaçlar boş yere gelir, başka hiçbir şey kıpırdamaz',()=>{for(const D of DUR){const c=ciftlik(...D),once=new Map(O.nesne(c).map(o=>[o.d?.i||o.k,o.x+','+o.y])),eski=new Set(kesisen(c));for(const g in O.GR)if(O.GR[g].at&&O.GR[g].lv<=D[0])c.an[g]=Array.from({length:5},()=>({e:0}));const t=Date.now(),e=O.clean(kop(c)),ms=Date.now()-t,L=O.nesne(e);assert.ok(ms<2500,'hızlı '+ms);
  for(const o of L)if(once.has(o.d?.i||o.k))assert.equal(o.x+','+o.y,once.get(o.d?.i||o.k),o.k);assert.ok(L.some(o=>o.k==='u:elma:4')||D[0]<4);for(const k of kesisen(e))assert.ok(eski.has(k),D+' çakışma '+k);assert.deepEqual(kop(O.clean(kop(e))),kop(e));
  const d=kop(e),u=Date.now();if(O.tertiple(d)){assert.ok(Date.now()-u<3500,'derleme '+(Date.now()-u));for(const k of kesisen(d))assert.ok(eski.has(k),D+' derleme çakışma '+k)}}});
test('iki telefon aynı ağacın dördüncüsünü alınca ikisi de yer bulur',()=>{const t=O.clean(Object.assign(kop(O.fresh()),{lv:20,coin:9e4,ar:{guney:1},an:{elma:[{e:1},{e:1},{e:1}]}})),y=kop(t),u=kop(t);y.an.elma.push({e:2});u.an.elma.push({e:3});const m=O.clean(O.birlestir(t,y,u,1e12));assert.equal(m.an.elma.length,5);assert.deepEqual(kesisen(m),[])});
test('100 tarlanın hepsine yer vardır',()=>{const f=kop(O.fresh());Object.assign(f,{lv:30,land:100,ar:{guney:1}});const c=O.clean(f);assert.equal(c.land,100);assert.equal(c.plots.length,100);assert.deepEqual(kesisen(c),[]);assert.equal(c.cap,2000)});
test('ağaçlar gölün sağındaki bahçeye, restoran çiftliğe bir kez taşınır',()=>{for(const D of DUR){const c=ciftlik(...D);delete c.ag;for(const k in c.yer)if(k[0]==='u'||k==='restoran')delete c.yer[k];let j=0;for(const g in O.GR)if(O.GR[g].at)for(let i=0;i<3;i++){const[x,y,ok]=O.yakinKare(`u:${g}:${i}`,0,300+j%6*72,900+(j++/6|0)*48,O.nesne(c).filter(z=>z.k!==`u:${g}:${i}`),c);if(ok)c.yer[`u:${g}:${i}`]=[x,y]}
  const once=new Map(O.nesne(c).filter(o=>!o.d&&!/^[pu]:|restoran/.test(o.k)).map(o=>[o.k,[o.x,o.y]])),say=q=>q.decor.length+Object.values(q.env).reduce((x,y)=>x+y,0),t=Date.now(),e=O.clean(kop(c)),ms=Date.now()-t,L=O.nesne(e);assert.ok(ms<2500,'hızlı '+ms);
  assert.deepEqual(kesisen(e),[],D.join());assert.equal(say(e),say(c),'süs kaybolmaz');for(const o of L)if(once.has(o.k))assert.deepEqual([o.x,o.y],once.get(o.k),o.k+' yerinde');assert.ok(L.some(o=>o.k==='restoran'));
  const A=L.filter(o=>o.k[0]==='u'&&o.k[1]===':'),sag=A.filter(o=>o.x>1190);assert.ok(sag.length>=A.length*(D[3]>30?.6:.9),`${D} ${sag.length}/${A.length}`);if(!D[3])for(const o of A)assert.ok(o.x>1190&&o.y>1290&&o.y<(D[2].length?1800:1560),o.k);
  assert.deepEqual(kop(O.clean(kop(c))),kop(e),'her telefonda aynı');assert.deepEqual(kop(O.clean(kop(e))),kop(e),'ikinci kez taşınmaz')}});
test('derlendi işareti birleşmede korunur',()=>{const t=kop(O.fresh());t.dz=0;const y=kop(t),u=kop(t);y.dz=1;assert.equal(O.birlestir(t,y,u,1e12).dz,1);assert.equal(O.birlestir(t,u,y,1e12).dz,1);assert.equal(O.clean(t).dz,0);delete t.dz;assert.equal(O.clean(t).dz,0)});
