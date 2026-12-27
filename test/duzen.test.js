const test=require('node:test'),assert=require('node:assert/strict'),yukle=require('./yukle');
const O=yukle(['art','art2','art3','erkek','yapilar','data','notlar','birlestir','koy','kasaba','mantik','dunya','su','duzen'],['fresh','clean','nesne','bos','tertiple','kafes','yakinKare','yerHali','GR','BI','AR','DE','CR','RC','FISH','birlestir','pc0','izgara','YENI_LV']);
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
  for(const g in O.GR)if(O.GR[g].at){const P=[0,1,2].map(i=>c.yer[`u:${g}:${i}`]);assert.ok(P[0][1]===P[1][1]&&P[1][1]===P[2][1]&&P[1][0]-P[0][0]===P[2][0]-P[1][0],g+' sıralı')}
  const b=kop(once);O.tertiple(b);assert.deepEqual(kop(c.yer),kop(b.yer),'her telefonda aynı');
  const e=O.clean(kop(c));assert.deepEqual(kop(e.yer),kop(c.yer),'kayıttan aynı döner')});
test('kaymış tarla çizgisi yok: bütün tarlalar aynı karelerde',()=>{for(let i=0;i<60;i++)assert.deepEqual([...O.izgara(...O.pc0(i))],[...O.pc0(i)])});
test('derlendi işareti birleşmede korunur',()=>{const t=kop(O.fresh());t.dz=0;const y=kop(t),u=kop(t);y.dz=1;assert.equal(O.birlestir(t,y,u,1e12).dz,1);assert.equal(O.birlestir(t,u,y,1e12).dz,1);assert.equal(O.clean(t).dz,0);delete t.dz;assert.equal(O.clean(t).dz,0)});
