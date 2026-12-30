const test=require('node:test'),assert=require('node:assert/strict'),yukle=require('./yukle'),{sahteDb,Kaynak,KOD}=require('./sahte');
const O=yukle(['art','art2','art3','data','notlar','birlestir','koy','kasaba','dag','restoran','mantik','yer','dunya','esitle'],['esitleyici','kimlikOku','fresh','clean','ortakParca','PET']);
const kop=o=>JSON.parse(JSON.stringify(o)),uyu=ms=>new Promise(r=>setTimeout(r,ms));
const olana=async(f,ad='koşul')=>{for(let i=0;i<300;i++){if(f())return;await uyu(10)}assert.fail(ad+' gerçekleşmedi')};
const yeni=(coin=100)=>Object.assign(kop(O.fresh()),{coin,yeni:0});
function telefon(db,ben,s,d=new Map(),ek={}){
  const t={S:s,d,durum:[],koyma:0,mesgul:false,oy:[],istek:0};
  // disk: çiftlik ve eşitleme durumu tek yazmada saklanır
  const disk=JSON.parse(d.get('kayit')||'null');if(disk&&ek.diskten!==false)t.S=disk.S;t.dolu=false;
  if(!d.has('cihaz'))d.set('cihaz','cihaz'+ben+Math.random());
  t.sakla=()=>{if(t.dolu)return false;d.set('kayit',JSON.stringify({S:t.S,ort:t.e.durumu()}));return true};
  t.e=O.esitleyici({db:db.adres,kimlik:{k:ek.kod||KOD,ben},cihaz:d.get('cihaz'),ilk:disk?.ort,sakla:t.sakla,temiz:o=>O.clean(kop(o)),sure:300,al:()=>t.S,koy:x=>{t.S=kop(O.clean(kop(x)));t.koyma++},mesgul:()=>t.mesgul,oyuncuGeldi:p=>t.oy.push(p),durum:x=>t.durum.push(x),
    getir:(...a)=>{t.istek++;return fetch(...a)},Kaynak,gecikme:15,ara:ek.ara??20,tekrar:40,...ek.sec});
  t.yap=f=>{f(t.S);t.sakla();t.e.degisti()};return t}
const uzak=db=>JSON.parse(db.oku().j);
async function ikili(t){const db=await sahteDb(),a=telefon(db,1,yeni()),b=telefon(db,2,yeni(7));t.after(()=>{a.e.dur();b.e.dur();db.bitir()});
  a.e.basla();assert.equal(await a.e.kur(a.S),true);b.e.basla();await olana(()=>b.S.coin===100,'katılma');return{db,a,b}}

test('iki telefon aynı anda kazanır, ikisi de kalır',async t=>{const{a,b,db}=await ikili(t);a.yap(s=>s.coin+=50);b.yap(s=>s.coin-=30);await olana(()=>a.S.coin===120&&b.S.coin===120);assert.equal(uzak(db).coin,120)});
test('412 sonrası yeniden dener',async t=>{const{a,b,db}=await ikili(t);for(let i=0;i<10;i++){a.yap(s=>s.coin++);b.yap(s=>s.coin++);await uyu(7)}await olana(()=>a.S.coin===120&&b.S.coin===120&&uzak(db).coin===120)});
test('yanıt kaybolursa kazanç bir kez eklenir',async t=>{const{a,b,db}=await ikili(t);db.sonrakiYanitiKaybet();a.yap(s=>s.coin+=50);await olana(()=>b.S.coin===150);await uyu(200);a.yap(s=>s.coin+=1);await olana(()=>b.S.coin===151&&a.S.coin===151);assert.equal(uzak(db).coin,151)});
test('çevrimdışı değişiklik yeniden başlatmadan sonra gider',async t=>{const{a,b,db}=await ikili(t);db.kapat();a.yap(s=>s.coin+=50);await uyu(60);a.yap(s=>s.coin+=5);a.e.dur();db.ac();const c=telefon(db,1,kop(a.S),a.d);t.after(()=>c.e.dur());c.e.basla();await olana(()=>b.S.coin===155&&c.S.coin===155)});
test('uzun kopukluktan dönüş iki tarafı da korur',async t=>{const{a,b,db}=await ikili(t);const d=b.d,s=b.S;b.e.dur();for(let i=0;i<50;i++){const n=db.yazma.length;a.yap(x=>x.coin++);await olana(()=>db.yazma.length>n)}s.coin+=1000;s.plots[5]={c:'bugday',s:1,e:2,w:0};b.sakla();const c=telefon(db,2,s,d);t.after(()=>c.e.dur());c.e.basla();await olana(()=>c.S.coin===1150&&a.S.coin===1150);assert.equal(a.S.plots[5].c,'bugday')});
test('mesgul iken koy çağrılmaz, bitince çağrılır',async t=>{const{a,b}=await ikili(t);b.mesgul=true;const n=b.koyma;a.yap(s=>s.coin+=50);await uyu(250);assert.equal(b.koyma,n);b.S.coin+=1;b.mesgul=false;await olana(()=>b.S.coin===151)});
test('boş ya da bozuk uzak kayıt yereli değiştirmez',async t=>{const{a,db}=await ikili(t);a.e.dur();for(const v of[null,{j:'{bozuk'},{j:'{"v":1}'},{j:'null'}]){db.yaz('kayit',v);const s=kop(a.S);s.coin+=9;const c=telefon(db,1,s,new Map(a.d),{diskten:false});c.e.basla();c.e.degisti();await uyu(120);c.e.dur();assert.equal(c.S.coin,s.coin);assert.deepEqual(db.oku(),v)}});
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

// ---- incelemede bulunanlar ----
test('eski sekmenin yazdığı kayıt ortak çiftliği geri almaz',async t=>{const{a,b,db}=await ikili(t);const eski=a.d.get('kayit');b.yap(s=>s.coin+=5000);await olana(()=>a.S.coin===5100);a.e.dur();a.d.set('kayit',eski);const c=telefon(db,1,null,a.d);t.after(()=>c.e.dur());c.e.basla();await olana(()=>c.S.coin===5100);await uyu(200);assert.equal(uzak(db).coin,5100);assert.equal(b.S.coin,5100)});
test('çiftlik tabandan gerideyse fark gönderilmez, yedeklenip ortak kayıt alınır',async t=>{const{a,b,db}=await ikili(t);a.yap(s=>{s.lv=6;s.coin=9000});await olana(()=>b.S.lv===6&&a.S.lv===6);await uyu(80);a.e.dur();const k=JSON.parse(a.d.get('kayit'));k.S.lv=2;k.S.coin=10;a.d.set('kayit',JSON.stringify(k));let y=0;const once=uzak(db).coin,c=telefon(db,1,null,a.d,{sec:{yedek:()=>(y++,true)}});t.after(()=>c.e.dur());c.e.basla();c.e.degisti();await olana(()=>c.S.lv===6);await uyu(150);assert.equal(y,1);assert.equal(uzak(db).lv,6);assert.equal(uzak(db).coin,once)});
test('yer dolunca gönderim durur, açılınca sürer',async t=>{const{a,b,db}=await ikili(t);await uyu(60);a.dolu=true;const n=db.yazma.length;a.S.coin+=5;a.e.degisti();await uyu(200);assert.equal(db.yazma.length,n);b.yap(s=>s.coin+=50);await olana(()=>a.S.coin===155);a.dolu=false;await olana(()=>uzak(db).coin===155&&b.S.coin===155)});
test('geç gelen eski olay ikinci ödemeyi iade ettirmez',async t=>{const{a,b,db}=await ikili(t);a.yap(s=>s.coin=10000);await olana(()=>b.S.coin===10000);await uyu(80);db.akisGecikmesi(150);b.yap(s=>s.coin+=1);await uyu(60);a.yap(s=>{s.coin-=O.PET.kopek.c;s.pet.kopek=1});const h=10001-O.PET.kopek.c;await uyu(900);assert.equal(uzak(db).coin,h);assert.equal(a.S.coin,h);assert.equal(b.S.coin,h)});
test('askıda kalan istek eşitlemeyi durdurmaz',async t=>{const{a,b,db}=await ikili(t);await uyu(60);db.sonrakiOkumayiAskidaBirak();a.yap(s=>s.coin+=1);await uyu(50);b.yap(s=>s.coin+=50);await olana(()=>a.S.coin===151&&b.S.coin===151&&uzak(db).coin===151)});
test('daha yeni sürümün kaydına yazılmaz, uygulanmaz',async t=>{const{a,db}=await ikili(t);a.e.dur();const k=db.oku();const o=JSON.parse(k.j);o.store.yeniurun=3;o.coin=777;const v={...k,j:JSON.stringify(o),s:99,n:50};db.yaz('kayit',v);const c=telefon(db,1,null,a.d);t.after(()=>c.e.dur());c.e.basla();c.yap(s=>s.coin+=1);await olana(()=>c.durum.includes('eski'));await uyu(200);assert.deepEqual(db.oku(),v);assert.equal(c.S.coin,101)});
test('tanınmayan içerik sonsuz yazma yaratmaz',async t=>{const{a,b,db}=await ikili(t);a.yap(s=>s.store.bilinmez=3);await uyu(300);const n=db.yazma.length;await uyu(500);assert.ok(db.yazma.length-n<=1,'yazma '+(db.yazma.length-n));assert.ok(b)});
test('kurulum yanıtı gelmeden kapanan oyun kendi çiftliğini tanır',async t=>{const db=await sahteDb();t.after(()=>db.bitir());let sorulan=0;const a=telefon(db,1,yeni());a.e.basla();db.sonrakiYanitiGeciktir(200);a.e.kur(a.S);await olana(()=>db.oku());a.e.dur();const c=telefon(db,1,null,a.d,{sec:{katil:()=>(sorulan++,false)}});t.after(()=>c.e.dur());c.S.coin+=20;c.e.basla();await olana(()=>uzak(db).coin===120);assert.equal(sorulan,0)});
test('sessiz kalan akış yeniden kurulur',async t=>{const db=await sahteDb();let n=0;class Sessiz extends Kaynak{constructor(u){super(u);n++}}const a=telefon(db,1,yeni(),new Map(),{sec:{Kaynak:Sessiz,sessiz:60}});t.after(()=>{a.e.dur();db.bitir()});a.e.basla();await olana(()=>n>=3)});

// Rastgele arıza: kopma, kayıp yanıt, gecikme, askıda istek, yeniden başlatma. Hesap altını altınına tutmalı.
for(let tohum=1;tohum<=(+process.env.TUR||3);tohum++)test('rastgele arızalarda hiçbir kazanç kaybolmaz ya da çoğalmaz #'+tohum,async t=>{
  let r=tohum*7919+(+process.env.TOHUM||0);const z=n=>(r=(r*16807)%2147483647)%n;const{a,b,db}=await ikili(t);const tel=[a,b];t.after(()=>tel.forEach(x=>x.e.dur()));let toplam=100,ekin=0;const dolu=[];
  tel.forEach(x=>x.sakla());
  for(let i=0;i<120;i++){const k=z(2),x=tel[k],n=z(40)-12;
    x.yap(s=>{if(s.coin+n<0)return;s.coin+=n;toplam+=n;if(z(4)===0){s.store.bugday=(s.store.bugday||0)+1;ekin++}if(z(6)===0){const i='s'+tohum+'_'+dolu.length;s.decor.push({k:'lale',x:500,y:800,i});dolu.push(i)}});
    const o=z(14);if(o===0)db.sonrakiYanitiKaybet();else if(o===1)db.sonrakiYanitiGeciktir(60);else if(o===2)db.akisGecikmesi(z(3)*30);else if(o===3){db.kapat();setTimeout(()=>db.ac(),40)}else if(o===4)db.sonrakiOkumayiAskidaBirak();
    else if(o===5){x.e.dur();const y=telefon(db,k+1,null,x.d);tel[k]=y;y.e.basla()}else if(o===6){x.mesgul=true;setTimeout(()=>{x.mesgul=false},50)}
    await uyu(z(25))}
  db.ac();db.akisGecikmesi(0);const hal=()=>[...tel.map(x=>x.S),uzak(db)].map(s=>[s.coin,s.store.bugday,s.decor.filter(d=>d.i.startsWith('s'+tohum)).length].join()).join('|'),bek=Array(3).fill([toplam,3+ekin,dolu.length].join()).join('|');
  for(let i=0;i<400&&hal()!==bek;i++)await uyu(10);await uyu(150);assert.equal(hal(),bek);
  for(const s of[...tel.map(x=>x.S),uzak(db)]){assert.equal(s.store.bugday,3+ekin);assert.deepEqual(s.decor.map(d=>d.i).filter(i=>i.startsWith('s'+tohum)).sort(),[...dolu].sort())}});
