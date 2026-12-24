/* ---------- Ortak çiftliğin oyuna bağlanması ----------
   Gizli kod buraya yazılmaz, bağlantıyla gelir ve yalnız telefonda durur. */
const ORTAK_DB=/^(localhost|127\.0\.0\.1)$/.test(location.hostname)?window.CIFTLIK_DB||'':'https://takvim-2bcd3-default-rtdb.europe-west1.firebasedatabase.app';
let ORT=null,BEN=1,ES_VAR=null,ortakDurum='',ortakIzin=false,ortakSoruldu=false;
const ortakMi=()=>!!ORT?.bagliMi(),yaziyorMu=()=>/^(INPUT|TEXTAREA)$/.test(document.activeElement?.tagName||'');
/* Adresteki bağlantı ilk görüldüğünde alınır; sonradan ayarlara yapıştırılan bağlantı simgedeki eski adrese yenilmez */
function ortakKimlik(){let d=null;try{d=JSON.parse(localStorage.getItem('ciftlik_kimlik'))}catch{}const a=kimlikOku(location.hash);
 if(a&&d?.h!==location.hash){d={...a,h:location.hash};try{localStorage.setItem('ciftlik_kimlik',JSON.stringify(d))}catch{}}return d?.k?d:null}
/* Yedek geri okunup doğrulanmadan hiçbir çiftlik değişmez; var olan yedeğin üstüne yazılmaz */
function ortakYedek(){try{diskeYaz();const v=JSON.stringify(S),ayni=x=>{try{const{ts,...a}=JSON.parse(x),{ts:_,...b}=S;return ayniMi(a,b)}catch{return false}};
 for(let i=1;i<30;i++){const k=KEY+'_tek'+(i>1?i:''),e=localStorage.getItem(k);if(e===null){localStorage.setItem(k,v);return localStorage.getItem(k)===v}if(ayni(e))return true}}catch{}return false}
const YEDEK_YOK='Bu telefonda yedek alınamadı, bu yüzden bağlanmadım. Çiftliğin olduğu gibi duruyor.';
function ortakSor(baslik,metin,evet,hayir,f){if(acik()||sheet||placing||duz||tut)return void setTimeout(()=>ortakSor(baslik,metin,evet,hayir,f),500);
 pencere(`<div class="big">${ic('ev',96)}</div><h2>${baslik}</h2><p>${metin}</p><button class="go" id="orte">${evet}</button><button class="kap" id="orth">${hayir}</button>`);$('orth').onclick=kapa;$('orte').onclick=()=>{kapa();f()}}
const ozet=o=>`${o.lv}. seviye, ${nf(o.coin)} altın`;
function ortakKatil(u){if(BEN===2||yepyeni||ortakIzin){if(ortakYedek()){if((S.kr.tip==='e')!==(BEN===2)){S.kr=BEN===2?KR0E():KR0();krDegis()}return true}if(!ortakSoruldu){ortakSoruldu=true;toast(YEDEK_YOK)}return false}
 if(!ortakSoruldu){ortakSoruldu=true;ortakSor('Ortak çiftlik bulundu',`Bu telefondaki çiftlik: ${ozet(S)}.<br>Ortak çiftlik: ${ozet(u)}.<br>Geçersen buradaki çiftliğin yedeği telefonda kalır.`,'Ortak çiftliğe geç','Şimdilik kalsın',()=>{ortakIzin=true;ORT.baglan()})}return false}
function ortakDurumu(x){ortakDurum=x;if(x!=='kopuk')bekleT=0;
 if(x==='bos'&&!ortakMi()&&!ortakSoruldu){ortakSoruldu=true;
  if(BEN===1)ortakSor('Ortak çiftlik bu olsun mu?',`${esc(S.name)}: ${ozet(S)}.<br>Eşin de bu çiftlikte oynayacak. Hiçbir şey silinmez, bir yedeği telefonda kalır.`,'Evet, ortak olsun','Şimdi değil',async()=>{if(!ortakYedek())return toast(YEDEK_YOK);const e=ORT;toast(await e.kur(S)?'Ortak çiftlik hazır!':'Bağlanamadım. Oyunu kapatıp açınca yeniden denerim.')});
  else toast('Önce eşin kendi bağlantısını açmalı.')}
 if(sheet==='set'&&!yaziyorMu())render()}
/* Diğer telefondan gelen hâli, oyuncunun yaptığı işi bölmeden ekrana getirir */
function uzakUygula(o){const ar=JSON.stringify(S.ar);S=clean(o);if(S.gd[S.gi]){S.gi=sonraki(S);S.gp=0}
 diskeYaz();gsync();degisti();if(ar!==JSON.stringify(S.ar))mkGround();
 if(arg&&typeof arg==='object'&&arg.i)arg=S.decor.find(d=>d.i===arg.i)||null;
 if(sheet&&(arg===null||sheet==='ekin'&&!S.plots[arg]))closeS();
 hud();if(sheet)try{render()}catch{closeS()}if(!$('seeds').hidden)seedlist()}
function ortakBagla(k){ORT?.dur();BEN=k.ben;ES_VAR=null;ortakIzin=ortakSoruldu=false;bekleT=now()+5e3;
 ORT=esitleyici({db:ORTAK_DB,kimlik:k,depo:localStorage,al(){diskeYaz();return S},koy:uzakUygula,mesgul:()=>!!(tut||placing||duz||yaziyorMu()),katil:ortakKatil,durum:ortakDurumu,oyuncuGeldi:p=>{ES_VAR=p}});ORT.basla()}
function ortakBasla(){const k=ORTAK_DB&&ortakKimlik();if(!k)return;ortakBagla(k)}
addEventListener('online',()=>ORT?.baglan());document.addEventListener('visibilitychange',()=>document.hidden?ORT?.hemen():ORT?.baglan());
function ortakYapistir(m){const k=kimlikOku(m);if(!k)return bad('Bu bağlantı geçerli değil. Tamamını yapıştırdığından emin ol.');try{localStorage.setItem('ciftlik_kimlik',JSON.stringify({...k,h:location.hash}))}catch{return bad(YEDEK_YOK)}document.activeElement?.blur?.();closeS();toast('Ortak çiftliğe bağlanıyor...');ortakBagla(k)}
const ortakAyar=()=>!ORTAK_DB?'':`<div class="fld" style="margin-top:14px"><label for="obk">Ortak çiftlik${ortakMi()?': '+(ortakDurum==='bagli'?'bağlı':ortakDurum==='yetkisiz'?'bağlantının kodu artık geçerli değil':'internet yok, değişiklikler bekliyor'):' bağlantısı'}</label>${ortakMi()&&ortakDurum!=='yetkisiz'?'<p>Eşinle aynı çiftlikte oynuyorsunuz.</p>':'<p>Eşinle aynı çiftlikte oynamak için sana özel bağlantıyı buraya yapıştır.</p><textarea id="obk" spellcheck="false" autocomplete="off" placeholder="Bağlantıyı buraya yapıştır"></textarea></div><div class="two"><button class="go t" data-a="obag">Bağlan</button>'}</div>`;
