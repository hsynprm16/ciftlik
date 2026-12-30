/* ---------- Ortak çiftliğin oyuna bağlanması ----------
   Gizli kod buraya yazılmaz, bağlantıyla gelir ve yalnız telefonda durur. */
const ORTAK_DB=/^(localhost|127\.0\.0\.1)$/.test(location.hostname)?window.CIFTLIK_DB||'':'https://takvim-2bcd3-default-rtdb.europe-west1.firebasedatabase.app';
let ORT=null,BEN=1,ortakDurum='',ortakIzin=false,ortakSoruldu=false;
const ortakMi=()=>!!ORT?.bagliMi(),yaziyorMu=()=>/^(INPUT|TEXTAREA)$/.test(document.activeElement?.tagName||'');
/* Adresteki bağlantı ilk görüldüğünde alınır; sonradan ayarlara yapıştırılan bağlantı simgedeki eski adrese yenilmez */
function ortakKimlik(){let d=null;try{d=JSON.parse(localStorage.getItem('ciftlik_kimlik'))}catch{}const a=kimlikOku(location.hash);
 if(a&&d?.h!==location.hash){d={...a,h:location.hash};try{localStorage.setItem('ciftlik_kimlik',JSON.stringify(d))}catch{}}return d?.k?d:null}
/* Yedek geri okunup doğrulanmadan hiçbir çiftlik değişmez; var olan yedeğin üstüne yazılmaz. Yedeğin anahtarını döndürür. */
function ortakYedek(){try{const v=JSON.stringify(S),sade=x=>{const{ts,_ort,...a}=x;return a};
 for(let i=1;i<30;i++){const k=KEY+'_tek'+(i>1?i:''),e=localStorage.getItem(k);if(e===null){localStorage.setItem(k,v);return localStorage.getItem(k)===v?k:''}try{if(ayniMi(sade(JSON.parse(e)),sade(S)))return k}catch{}}}catch{}return''}
const YEDEK_YOK='Bu telefonda yedek alınamadı, bu yüzden bağlanmadım. Çiftliğin olduğu gibi duruyor.';
function ortakSor(baslik,metin,evet,hayir,f){if(acik()||sheet||placing||duz||tut)return void setTimeout(()=>ortakSor(baslik,metin,evet,hayir,f),500);
 pencere(`<div class="big">${ic('ev',96)}</div><h2>${baslik}</h2><p>${metin}</p><button class="go" id="orte">${evet}</button><button class="kap" id="orth">${hayir}</button>`);$('orth').onclick=kapa;$('orte').onclick=()=>{kapa();f()}}
const ozet=o=>`${o.lv}. seviye, ${nf(o.coin)} altın`;
function ortakKatil(u){const ileri=toplamPuan(derece(S),S.xp)>toplamPuan(derece(u),u.xp);
 // Eşin telefonunda her zaman, diğerinde buradaki çiftlik daha ilerideyse sorulur: bağlantılar karışmış olabilir
 if(yepyeni||ortakIzin||BEN===2&&!ileri){const y=ortakYedek();if(y){try{localStorage.setItem('ciftlik_onceki',y)}catch{}if((S.kr.tip==='e')!==(BEN===2)){S.kr=BEN===2?KR0E():KR0();if(BEN===2){S.kz=[752,732];kzKoy()}krDegis()}return true}if(!ortakSoruldu){ortakSoruldu=true;toast(YEDEK_YOK)}return false}
 if(!ortakSoruldu){ortakSoruldu=true;ortakSor('Ortak çiftlik bulundu',`Bu telefondaki çiftlik: ${ozet(S)}.<br>Ortak çiftlik: ${ozet(u)}.<br>${ileri?'<b>Buradaki çiftlik daha ileride.</b> Bağlantılar karışmış olabilir, emin değilsen geçme.<br>':''}Geçersen buradaki çiftliğin yedeği telefonda kalır.`,'Ortak çiftliğe geç','Şimdilik kalsın',()=>{ortakIzin=true;ORT.baglan()})}return false}
/* Eş ortak çiftlikle devam eder, diğer telefona ortaklıktan önceki çiftliği döner */
function ortakAyril(){let o=null;if(BEN===2)try{o=JSON.parse(localStorage.getItem(localStorage.getItem('ciftlik_onceki')))}catch{}
 if(BEN===2&&o?.v!==1)return bad('Önceki çiftliğin yedeği bulunamadı.');closeS();
 ortakSor('Ortak çiftlikten ayrıl?',o?`Bu telefona önceki çiftliğin döner: ${ozet(o)}. Ortak çiftlik eşinde kalır.`:'Çiftlik bu telefonda aynen kalır, ama artık eşinle birlikte ilerlemez.','Ayrıl','Vazgeç',()=>{
  if(!ortakYedek())return toast(YEDEK_YOK);ORT?.dur();ORT=null;ortIlk=null;kz2=null;BEN=1;ortakDurum='';try{localStorage.setItem('ciftlik_kimlik',JSON.stringify({h:location.hash}))}catch{}
  if(o){S=clean(o);yenidenKur();kzKoy();mkGround()}flush();gsync();hud();toast('Ortak çiftlikten ayrıldın.')})}
/* Diğer telefonda daha yeni oyun varsa bu telefon da yenilenir; yenilenene kadar ortak kayda dokunmaz */
function yeniSurum(){let t=0;try{t=+sessionStorage.getItem('ciftlik_yenile')||0}catch{}/* bildirim göstermeden, birazdan kendiliğinden yeniden dener */const kalan=300e3-(now()-t);if(kalan>0)return void setTimeout(()=>{if(ortakDurum==='eski')yeniSurum()},kalan);
 if(tut||placing||duz||sheet||acik()||yaziyorMu())return void setTimeout(yeniSurum,1000);try{sessionStorage.setItem('ciftlik_yenile',now())}catch{}flush();location.reload()}
function ortakDurumu(x){ortakDurum=x;if(x==='eski')yeniSurum();if(x!=='kopuk')bekleT=0;
 if(x==='bos'&&!ortakMi()&&!ortakSoruldu){ortakSoruldu=true;
  if(BEN===1&&yepyeni)modal('ev','Bu çiftlik boş','Ortak çiftlik ancak ilerlemiş çiftlikten başlatılır. Bağlantıyı, ana ekrandaki oyunun ayarlarına yapıştır.','','Tamam');
  else if(BEN===1)ortakSor('Ortak çiftlik bu olsun mu?',`${esc(S.name)}: ${ozet(S)}.<br>Eşin de bu çiftlikte oynayacak. Hiçbir şey silinmez, bir yedeği telefonda kalır.`,'Evet, ortak olsun','Şimdi değil',async()=>{if(!ortakYedek())return toast(YEDEK_YOK);const e=ORT;if(await e.kur(S))return toast('Ortak çiftlik hazır!');toast('Bağlanamadım, birazdan yeniden soracağım. Çiftliğin olduğu gibi duruyor.');setTimeout(()=>{if(e!==ORT||ortakMi())return;ortakSoruldu=false;ortakDurumu(ortakDurum)},4000)});
  else toast('Önce eşin kendi bağlantısını açmalı.')}
 if(sheet==='set'&&!yaziyorMu())render()}
/* Diğer telefondan gelen hâli, oyuncunun yaptığı işi bölmeden ekrana getirir */
function uzakUygula(o){const ar=JSON.stringify(S.ar);S=clean(o);if(S.gd[S.gi]){S.gi=sonraki(S);S.gp=0}
 gsync();degisti();if(ar!==JSON.stringify(S.ar))mkGround();
 if(sheet==='decor')arg=S.decor.find(d=>d.i===arg.i)||null;
 if(sheet&&(arg===null||sheet==='ekin'&&!S.plots[arg]))closeS();
 hud();if(sheet)try{render()}catch{closeS()}if(!$('seeds').hidden)seedlist()}
function ortakBagla(k){const ilk=ortDurum();ORT?.dur();BEN=k.ben;let cihaz='';try{cihaz=localStorage.getItem('ciftlik_cihaz')||'';if(!cihaz)localStorage.setItem('ciftlik_cihaz',cihaz=yeniKimlik()+yeniKimlik())}catch{return toast(YEDEK_YOK)}
 kz2=null;ortakIzin=ortakSoruldu=false;bekleT=now()+5e3;
 ORT=esitleyici({db:ORTAK_DB,kimlik:k,cihaz,ilk,al:()=>S,sakla:diskeYaz,temiz:clean,yedek:ortakYedek,koy:uzakUygula,mesgul:()=>!!(tut||placing||duz||yaziyorMu()||_bas&&now()-_bas<4e3),katil:ortakKatil,durum:ortakDurumu,oyuncuGeldi});ORT.basla()}
function ortakBasla(){const k=ORTAK_DB&&ortakKimlik();if(k)ortakBagla(k)}
/* ---- iki karakter ---- */
/* gelen görünüş denetlenir: bilinmeyen parça ve değer çizilmez */
function gorunus(kr){const f=kr?.tip==='e'?KR0E():KR0(),A={ten:TEN,goz:GOZ,kas:KAS,dudak:DUDAK};for(const k in f){if(k==='tip')continue;const v=kr?.[k];if(A[k]?Number.isInteger(v)&&A[k][v]:DOLAP[k]&&Object.hasOwn(DOLAP[k],v))f[k]=v}return f}
function oyuncuGeldi(p){if(!p||!Number.isFinite(p.x)||!Number.isFinite(p.y))return;/* eski sürümdeki köy ve maden artık ayrı yer değil: karakteri evinin önünde dursun */if(!Object.hasOwn(YERLER,p.s)&&Array.isArray(p.e)&&p.e.every(Number.isFinite)&&p.e.length===2)p={...p,x:p.e[0],y:p.e[1]};const s=Object.hasOwn(YERLER,p.s)?p.s:'ciftlik',e=Array.isArray(p.e)&&p.e.every(Number.isFinite)&&p.e.length===2?p.e:[p.x,p.y],kr=gorunus(p.kr),ilk=!kz2;
 kz2??={x:p.x,y:p.y,tx:p.x,ty:p.y,go:0,f:1,arka:0,son:null,t:1};if(!ayniMi(kr,kz2.kr)){kz2.kr=kr;krDegis()}
 const atla=ilk||kz2.s!==s||Math.hypot(p.x-kz2.x,p.y-kz2.y)>420;kz2.s=s;kz2.e=e;kz2.t0=+p.t||0;kz2.tx=p.x;kz2.ty=p.y;if(atla){kz2.x=p.x;kz2.y=p.y;kz2.go=0}else kz2.go=1;
 if(ilk&&BEN===2&&!tut&&Math.hypot(S.kz[0]-e[0],S.kz[1]-e[1])<34){const x=S.kz[0]+56;if(acikMi(x,S.kz[1])){S.kz=[x,S.kz[1]];if(sahne==='ciftlik')kzKoy();save()}}anGeldi(p)}
/* yer ya da görünüş değişince, yoksa 20 saniyede bir haber verir */
let _oy='',_oyT=0;setInterval(()=>{if(!ortakMi()||tut||document.hidden)return;const h=anMesaj(),p={x:Math.round(kz.tx),y:Math.round(kz.ty),s:sahne,e:S.kz,kr:S.kr,...(h?{h}:{})},j=JSON.stringify(p);if(j===_oy&&now()-_oyT<20e3)return;_oy=j;_oyT=now();ORT.oyuncu(p)},500);
let _bas=0;addEventListener('pointerdown',()=>{if(eskiSekme())return location.reload();_bas=now()},true);for(const e of['pointerup','pointercancel'])addEventListener(e,()=>{_bas=0},true);
addEventListener('storage',e=>{if(e.key==='ciftlik_sahip'&&eskiSekme()){ORT?.dur();toast('Oyun başka bir sekmede açıldı.')}});
addEventListener('online',()=>ORT?.baglan());document.addEventListener('visibilitychange',()=>{if(document.hidden)ORT?.hemen();else if(eskiSekme())location.reload();else ORT?.baglan()});
function ortakYapistir(m){const k=kimlikOku(m);if(!k)return bad('Bu bağlantı geçerli değil. Tamamını yapıştırdığından emin ol.');try{localStorage.setItem('ciftlik_kimlik',JSON.stringify({...k,h:location.hash}))}catch{return bad(YEDEK_YOK)}document.activeElement?.blur?.();closeS();toast('Ortak çiftliğe bağlanıyor...');ortakBagla(k)}
const ortakAyar=()=>!ORTAK_DB?'':`<div class="fld" style="margin-top:14px"><label for="obk">Ortak çiftlik${ortakMi()?': '+(ortakDurum==='bagli'?'bağlı':ortakDurum==='yetkisiz'?'bağlantının kodu artık geçerli değil':ortakDurum==='eski'?'oyunu kapatıp yeniden aç':ortakDurum==='dolu'?'telefonda yer kalmadı':'internet yok, değişiklikler bekliyor'):' bağlantısı'}</label>${ortakMi()&&ortakDurum!=='yetkisiz'?'<p>Eşinle aynı çiftlikte oynuyorsunuz.</p><button class="kap" data-a="oayr">Ortak çiftlikten ayrıl</button>':'<p>Eşinle aynı çiftlikte oynamak için sana özel bağlantıyı buraya yapıştır.</p><textarea id="obk" spellcheck="false" autocomplete="off" placeholder="Bağlantıyı buraya yapıştır"></textarea></div><div class="two"><button class="go t" data-a="obag">Bağlan</button>'}</div>`;
