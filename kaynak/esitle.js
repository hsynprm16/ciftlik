/* ---------- Ortak çiftlik: eşitleme ----------
   Kayıt metin olarak durur: veritabanı boş dizileri ve null alanları siler.
   st = {k kod, t taban, n tabanın sıra numarası, b gönderilmekte olan yazma}. Taban, S'nin türediği hâldir.
   st her zaman S ile AYNI yazmada saklanır (sakla); ikisi ayrı düşerse fark yanlış hesaplanır ve emek silinir.
   Oyun S'yi yerinde değiştirir; gönderilen hâl bu yüzden gerçek kopyadır. */
const ORTAK_SURUM=21; // ürün, hayvan, kıyafet, tarif gibi içerik ya da kayıt biçimi değişince artır: eski sürümlü telefon yazmayı bırakır
function kimlikOku(m){const q=new URLSearchParams((/#(\S+)/.exec(String(m||''))||[])[1]||''),k=q.get('c')||'',b=q.get('ben');return/^[\w-]{20,80}$/.test(k)&&/^[12]$/.test(b||'')?{k,ben:+b}:null}
function esitleyici({db,kimlik,cihaz,ilk,al,sakla,koy,temiz=o=>o,yedek=()=>true,mesgul=()=>false,katil=()=>true,oyuncuGeldi=()=>{},durum=()=>{},getir=(...a)=>fetch(...a),Kaynak=globalThis.EventSource,gecikme=1000,ara=1000,tekrar=4000,sure=15000,sessiz=75000}){
 const YOL=db+'/c/'+kimlik.k,BOS={k:kimlik.k,t:null,n:0,b:null},kopya=o=>JSON.parse(JSON.stringify(o)),yid=()=>yeniKimlik()+yeniKimlik(),puan=o=>toplamPuan(derece(o),o.xp);
 // Önceki sürümden kalan taban ile bekleyen yazma da yeni biçime çevrilir; yoksa geçişte taşınanlar iki kez sayılır
 const cevir=o=>o&&ortakParca(temiz(kopya(o)));
 let st=ilk?.k===kimlik.k?{...BOS,...ilk,t:cevir(ilk.t)??null,b:ilk.b?{...ilk.b,g:cevir(ilk.b.g)}:null}:BOS,gelen=null,yaziyor=false,kuruyor=false,kacan=false,yasak=false,bitti=false,es=null,zYaz=0,zUyg=0,zBag=0,zSes=0,sonDurum='';
 const kapali=()=>bitti||yasak,de=x=>{if(x!==sonDurum){sonDurum=x;durum(x)}},farkli=()=>!ayniMi(ortakParca(al()),st.t);
 // Eksik ya da bozuk kayıt hiçbir zaman uygulanmaz ve üstüne yazılmaz
 const coz=v=>{try{if((v.s||0)>ORTAK_SURUM)return{yeniSurum:true};const o=JSON.parse(v.j);
   return o.v===1&&['coin','inci','xp','cap','land','gub','nord'].every(k=>Number.isFinite(o[k]))&&o.lv>=1&&['plots','orders','tz','decor','notes'].every(k=>Array.isArray(o[k]))&&['store','env','an','bl','gd','gun','st','ac','sev','bo','ol','pet','ar','gar','yer'].every(k=>o[k]&&typeof o[k]==='object')?{o:ortakParca(temiz(o)),n:+v.n||0}:null}catch{return null}};
 const YETKI=new Error('yetkisiz');
 // Yanıtı hiç gelmeyen istek eşitlemeyi kilitlemesin
 const iste=async(yol,sec)=>{const c=new AbortController(),z=setTimeout(()=>c.abort(),sure);try{const r=await getir(YOL+yol+'.json',{cache:'no-store',...sec,signal:c.signal});if(r.status===401||r.status===403)throw YETKI;return{status:r.status,ok:r.ok,e:r.headers.get('ETag'),m:await r.text()}}finally{clearTimeout(z)}};
 const hata=e=>{if(bitti)return;if(e===YETKI){yasak=true;es?.close();clearTimeout(zSes);de('yetkisiz');clearTimeout(zBag);zBag=setTimeout(()=>{yasak=false;baglan()},tekrar*15)}else de('kopuk')};
 async function kayitOku(){const r=await iste('/kayit',{headers:{'X-Firebase-ETag':'true'}});if(!r.ok)throw new Error('okuma '+r.status);if(!r.e)throw new Error('ETag okunamadı');const v=JSON.parse(r.m);return{e:r.e,v,c:v&&coz(v)}}
 async function kayitYaz(e,o,son,id,n){const r=await iste('/kayit',{method:'PUT',headers:{'if-match':e},body:JSON.stringify({j:JSON.stringify(ortakParca(o)),n,s:ORTAK_SURUM,son:{...son,[cihaz]:id}})});if(r.status===412)return false;if(!r.ok)throw new Error('yazma '+r.status);return true}
 const kabul=c=>{if(!gelen||c.n>gelen.n)gelen=c};
 const uymaz=v=>de(!v?'bos':coz(v)?.yeniSurum?'eski':'kopuk');
 function uygula(){clearTimeout(zUyg);if(st.b||yaziyor||kapali())return;
  // Geç gelen eski olay yeni hâlin yerine geçmez
  if(gelen&&st.t&&gelen.n<=st.n)gelen=null;
  // Yazma sürerken yapılan değişiklik sırada unutulmaz
  if(!gelen){if(st.t&&farkli())degisti();return}
  if(mesgul()){zUyg=setTimeout(uygula,Math.min(300,gecikme));return}
  const u=gelen.o,n=gelen.n,yerine=()=>{const s=al();gelen=null;st={...BOS,t:u,n};koy({...kopya(u),kr:s.kr,kz:s.kz,set:s.set});sakla()};
  if(!st.t){if(!katil(u))return;yerine();return degisti()}
  // Puan hiç azalmaz: azaldıysa kayıt tabandan geridir, fark başkasının emeğini silerdi
  if(puan(al())<puan(st.t)){if(!yedek())return de('kopuk');return yerine()}
  if(puan(u)<puan(st.t)){gelen=null;return de('kopuk')}
  const m=birlestir(st.t,al(),u,Date.now());gelen=null;st={...st,t:u,n};koy(m);sakla();
  if(farkli())degisti()}
 async function gonder(){if(yaziyor||kapali()||gelen||(!st.t&&!st.b)||st.b?.kur)return;
  if(!st.b){if(!farkli())return;const g=kopya(al());
   if(puan(g)<puan(st.t)){st={...st,n:-1};return baglan()}
   // Diske yazılamayan gönderim yapılmaz: kapanınca iki kez sayılırdı
   st={...st,b:{id:yid(),g}};if(!sakla()){st={...st,b:null};de('dolu');return tekrarla()}}
  yaziyor=true;let yeni=null;
  try{for(let i=0;i<20&&!kapali();i++){
    const u=await kayitOku();if(kapali())break;if(!u.c?.o){uymaz(u.v);break}
    if(u.v.son?.[cihaz]===st.b.id)yeni=u.c;
    else{const m=ortakParca(birlestir(st.t,st.b.g,u.c.o,Date.now())),n=u.c.n+1;if(!await kayitYaz(u.e,m,u.v.son,st.b.id,n)){await new Promise(r=>setTimeout(r,Math.random()*gecikme));continue}yeni={o:ortakParca(temiz(kopya(m))),n}}
    st={...st,t:ortakParca(st.b.g),b:null};kabul(yeni);de('bagli');break}
  }catch(e){hata(e)}
  yaziyor=false;if(kapali())return;
  if(st.b)tekrarla();else if(kacan)tazele();else uygula()}
 function tekrarla(){clearTimeout(zYaz);zYaz=setTimeout(gonder,tekrar)}
 // Yazma sürerken başka bir değişiklik geldiyse en yeni hâl yeniden okunur
 async function tazele(){kacan=false;try{const u=await kayitOku();if(u.c?.o&&!yaziyor&&!st.b)kabul(u.c)}catch(e){hata(e);if(!kapali())baglan()}uygula()}
 function degisti(){if(!st.t||kapali())return;clearTimeout(zYaz);zYaz=setTimeout(gonder,gecikme)}
 // İlk kurulum: yalnız boş yere yazar. Kimliği önce saklanır; yanıt gelmeden kapanırsa oyun kendi çiftliğini tanır.
 async function kur(s){if(kuruyor||st.t)return false;kuruyor=true;const id=yid(),o=ortakParca(kopya(s));let tamam=false;st={...BOS,b:{id,g:o,kur:1}};
  if(!sakla()){st=BOS;kuruyor=false;de('dolu');return false}
  try{for(let i=0;i<5&&!kapali();i++){try{const u=await kayitOku();if(kapali())break;if(u.v?.son?.[cihaz]===id||!u.v&&await kayitYaz(u.e,o,{},id,1)){tamam=true;break}if(u.v){st=BOS;break}}catch(e){if(e===YETKI)throw e;await new Promise(r=>setTimeout(r,gecikme))}}}catch(e){hata(e)}
  kuruyor=false;if(tamam){st={...BOS,t:o,n:1};de('bagli')}
  if(!bitti){sakla();baglan();if(tamam)degisti()}return tamam}
 // ---- diğer oyuncunun yeri ve görünüşü ----
 let oy=null,oySon=0,zOy=0;const DIGER=kimlik.ben===1?2:1;
 function oyuncu(p){oy=p;if(!zOy&&!bitti)zOy=setTimeout(async()=>{zOy=0;oySon=Date.now();if(!kapali())try{await iste('/oyuncu/'+kimlik.ben,{method:'PUT',body:JSON.stringify({...oy,t:{'.sv':'timestamp'}})})}catch{}},Math.max(0,oySon+ara-Date.now()))}
 // ---- dinleme ----
 function kayitGeldi(v){if(st.b?.kur){if(kuruyor)return;const b=st.b;st=v?.son?.[cihaz]===b.id?{...BOS,t:b.g}:BOS;sakla()}
  if(yaziyor||st.b){kacan=true;return}const c=v&&coz(v);if(!c?.o)return uymaz(v);de('bagli');kabul(c);uygula()}
 function olay(e){let m;try{m=JSON.parse(e.data)}catch{return}if(!m)return;const p=m.path.split('/').filter(Boolean),d=m.data;
  if(!p.length){kayitGeldi(d?.kayit);if(d?.oyuncu?.[DIGER])oyuncuGeldi(d.oyuncu[DIGER])}
  else if(p[0]==='kayit'&&p.length===1)kayitGeldi(d);
  else if(p[0]==='kayit')baglan();
  else if(p[0]==='oyuncu'&&p.length===2&&+p[1]===DIGER)oyuncuGeldi(d)}
 function baglan(){if(kapali())return;clearTimeout(zBag);es?.close();const k=es=new Kaynak(YOL+'.json');
  // Veritabanı 30 saniyede bir ses verir; uzun sessizlik kopuk bağlantıdır
  const ses=()=>{clearTimeout(zSes);zSes=setTimeout(baglan,sessiz)};ses();
  k.addEventListener('put',e=>{if(k===es){ses();olay(e)}});k.addEventListener('patch',()=>{if(k===es)baglan()});k.addEventListener('keep-alive',()=>{if(k===es)ses()});
  const kop=async()=>{if(k!==es||kapali())return;k.close();clearTimeout(zSes);de('kopuk');clearTimeout(zBag);zBag=setTimeout(baglan,tekrar);try{await iste('/oyuncu/'+kimlik.ben)}catch(e){if(e===YETKI)hata(e)}};
  k.addEventListener('cancel',kop);k.addEventListener('auth_revoked',kop);k.onerror=kop;k.onopen=()=>{if(st.b)gonder()}}
 return{basla(){baglan();if(st.b)gonder()},hemen(){gonder()},kur,degisti,oyuncu,baglan,durumu:()=>st,bagliMi:()=>!!st.t,dur(){bitti=true;es?.close();for(const z of[zYaz,zUyg,zBag,zOy,zSes])clearTimeout(z)}}}
