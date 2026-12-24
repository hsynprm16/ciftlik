const test=require('node:test'),assert=require('node:assert/strict'),yukle=require('./yukle'),{sahteDb,Kaynak,KOD}=require('./sahte');
const O=yukle(['art','art2','art3','data','notlar','birlestir','mantik','dunya','esitle'],['esitleyici','kimlikOku','fresh','clean','ortakParca']);
const kop=o=>JSON.parse(JSON.stringify(o)),uyu=ms=>new Promise(r=>setTimeout(r,ms));
const olana=async(f,ad='koşul')=>{for(let i=0;i<300;i++){if(f())return;await uyu(10)}assert.fail(ad+' gerçekleşmedi')};
const yeni=(coin=100)=>Object.assign(kop(O.fresh()),{coin,yeni:0});
function telefon(db,ben,s,d=new Map(),ek={}){
  const t={S:s,d,durum:[],koyma:0,mesgul:false,oy:[],istek:0};
  const depo={getItem:k=>d.get(k)??null,setItem:(k,v)=>{d.set(k,String(v))},removeItem:k=>{d.delete(k)}};
  t.e=O.esitleyici({db:db.adres,kimlik:{k:ek.kod||KOD,ben},depo,al:()=>t.S,koy:x=>{t.S=kop(O.clean(kop(x)));t.koyma++},mesgul:()=>t.mesgul,oyuncuGeldi:p=>t.oy.push(p),durum:x=>t.durum.push(x),
    getir:(...a)=>{t.istek++;return fetch(...a)},Kaynak,gecikme:15,ara:ek.ara??20,tekrar:40,...ek.sec});
  t.yap=f=>{f(t.S);t.e.degisti()};return t}
const uzak=db=>JSON.parse(db.oku().j);
async function ikili(t){const db=await sahteDb(),a=telefon(db,1,yeni()),b=telefon(db,2,yeni(7));t.after(()=>{a.e.dur();b.e.dur();db.bitir()});
  a.e.basla();assert.equal(await a.e.kur(a.S),true);b.e.basla();await olana(()=>b.S.coin===100,'katılma');return{db,a,b}}

test('iki telefon aynı anda kazanır, ikisi de kalır',async t=>{const{a,b,db}=await ikili(t);a.yap(s=>s.coin+=50);b.yap(s=>s.coin-=30);await olana(()=>a.S.coin===120&&b.S.coin===120);assert.equal(uzak(db).coin,120)});
test('412 sonrası yeniden dener',async t=>{const{a,b,db}=await ikili(t);for(let i=0;i<10;i++){a.yap(s=>s.coin++);b.yap(s=>s.coin++);await uyu(7)}await olana(()=>a.S.coin===120&&b.S.coin===120&&uzak(db).coin===120)});
test('yanıt kaybolursa kazanç bir kez eklenir',async t=>{const{a,b,db}=await ikili(t);db.sonrakiYanitiKaybet();a.yap(s=>s.coin+=50);await olana(()=>b.S.coin===150);await uyu(200);a.yap(s=>s.coin+=1);await olana(()=>b.S.coin===151&&a.S.coin===151);assert.equal(uzak(db).coin,151)});
test('çevrimdışı değişiklik yeniden başlatmadan sonra gider',async t=>{const{a,b,db}=await ikili(t);db.kapat();a.yap(s=>s.coin+=50);await uyu(60);a.yap(s=>s.coin+=5);a.e.dur();db.ac();const c=telefon(db,1,kop(a.S),a.d);t.after(()=>c.e.dur());c.e.basla();await olana(()=>b.S.coin===155&&c.S.coin===155)});
test('uzun kopukluktan dönüş iki tarafı da korur',async t=>{const{a,b,db}=await ikili(t);const d=b.d,s=b.S;b.e.dur();for(let i=0;i<50;i++){const n=db.yazma.length;a.yap(x=>x.coin++);await olana(()=>db.yazma.length>n)}s.coin+=1000;s.plots[5]={c:'bugday',s:1,e:2,w:0};const c=telefon(db,2,s,d);t.after(()=>c.e.dur());c.e.basla();await olana(()=>c.S.coin===1150&&a.S.coin===1150);assert.equal(a.S.plots[5].c,'bugday')});
test('mesgul iken koy çağrılmaz, bitince çağrılır',async t=>{const{a,b}=await ikili(t);b.mesgul=true;const n=b.koyma;a.yap(s=>s.coin+=50);await uyu(250);assert.equal(b.koyma,n);b.S.coin+=1;b.mesgul=false;await olana(()=>b.S.coin===151)});
test('boş ya da bozuk uzak kayıt yereli değiştirmez',async t=>{const{a,db}=await ikili(t);a.e.dur();for(const v of[null,{j:'{bozuk'},{j:'{"v":1}'},{j:'null'}]){db.yaz('kayit',v);const s=kop(a.S);s.coin+=9;const c=telefon(db,1,s,new Map(a.d));c.e.basla();c.e.degisti();await uyu(120);c.e.dur();assert.equal(c.S.coin,s.coin);assert.deepEqual(db.oku(),v)}});
test('yazma yanıtı gecikirken gelen değişiklik kaçmaz',async t=>{const{a,b,db}=await ikili(t);await uyu(100);db.sonrakiYanitiGeciktir(300);a.yap(s=>s.coin+=50);await olana(()=>b.S.coin===150);b.yap(s=>s.coin+=5);await olana(()=>b.S.coin===155&&uzak(db).coin===155);await olana(()=>a.S.coin===155,'gecikmeli telefon')});
test('kur dolu kaydın üstüne yazmaz',async t=>{const{db}=await ikili(t);const c=telefon(db,1,yeni(5));t.after(()=>c.e.dur());assert.equal(await c.e.kur(c.S),false);assert.equal(uzak(db).coin,100)});
test('kur yanıtı kaybolsa da kurulmuş sayılır',async t=>{const db=await sahteDb(),a=telefon(db,1,yeni());t.after(()=>{a.e.dur();db.bitir()});db.sonrakiYanitiKaybet();assert.equal(await a.e.kur(a.S),true);assert.equal(uzak(db).coin,100)});
test('katil izin vermezse yerel çiftlik değişmez',async t=>{const{db}=await ikili(t);const c=telefon(db,1,yeni(9999),new Map(),{sec:{katil:()=>false}});t.after(()=>c.e.dur());c.e.basla();await uyu(150);c.yap(s=>s.coin++);await uyu(100);assert.equal(c.S.coin,10000);assert.equal(c.koyma,0);assert.equal(uzak(db).coin,100)});
test('katılan kendi görünüşünü ve ayarını korur',async t=>{const{db}=await ikili(t);const s=yeni(3);s.kr.goz=2;s.set.snd=0;const c=telefon(db,2,s);t.after(()=>c.e.dur());c.e.basla();await olana(()=>c.S.coin===100);assert.equal(c.S.kr.goz,2);assert.equal(c.S.set.snd,0)});
test('401 yereli silmez, durum yetkisiz olur',async t=>{const db=await sahteDb(),a=telefon(db,2,yeni(42),new Map(),{kod:'yanlis_kod_1234567890123'});t.after(()=>{a.e.dur();db.bitir()});a.e.basla();await olana(()=>a.durum.includes('yetkisiz'));assert.equal(a.S.coin,42);const n=a.istek;await uyu(200);assert.equal(a.istek,n)});
test('boş veritabanında durum bos olur',async t=>{const db=await sahteDb(),a=telefon(db,2,yeni(42));t.after(()=>{a.e.dur();db.bitir()});a.e.basla();await olana(()=>a.durum.includes('bos'));assert.equal(a.S.coin,42)});
test('oyuncu aralıktan sık yazmaz ve son yeri gönderir',async t=>{const db=await sahteDb(),a=telefon(db,1,yeni(),new Map(),{ara:100});t.after(()=>{a.e.dur();db.bitir()});for(let i=0;i<20;i++){a.e.oyuncu({x:i,y:1,s:'ciftlik'});await uyu(10)}await uyu(250);assert.ok(db.yazma.length<=5,''+db.yazma.length);assert.equal(db.oku('oyuncu/1').x,19)});
test('oyuncu diğer telefona ulaşır, kendine dönmez',async t=>{const{a,b}=await ikili(t);a.e.oyuncu({x:5,y:6,s:'carsi'});await olana(()=>b.oy.some(p=>p?.x===5));assert.ok(!a.oy.some(p=>p?.x===5))});
test('kimlikOku kısa kodu ve ben=3 değerini reddeder',()=>{assert.deepEqual(kop(O.kimlikOku('https://a.b/c/#c='+KOD+'&ben=2')),{k:KOD,ben:2});for(const m of['','#c=kisa&ben=1','#c='+KOD+'&ben=3','#c='+KOD,'#k='+KOD+'&ben=1'])assert.equal(O.kimlikOku(m),null)});
