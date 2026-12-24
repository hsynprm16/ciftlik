/* ---------- Ortak çiftlik: eşitleme ----------
   Kayıt metin olarak durur: veritabanı boş dizileri ve null alanları siler.
   Oyun S'yi yerinde değiştirir; gönderilen hâl bu yüzden gerçek kopyadır.
   Saklanan taban, telefondaki S'nin türediği hâldir; farklar hep ona göre hesaplanır. */
function kimlikOku(m){const q=new URLSearchParams((/#(\S+)/.exec(String(m||''))||[])[1]||''),k=q.get('c')||'',b=q.get('ben');return/^[\w-]{20,80}$/.test(k)&&/^[12]$/.test(b||'')?{k,ben:+b}:null}
function esitleyici({db,kimlik,depo,al,koy,mesgul=()=>false,katil=()=>true,oyuncuGeldi=()=>{},durum=()=>{},getir=(...a)=>fetch(...a),Kaynak=globalThis.EventSource,gecikme=1000,ara=1000,tekrar=4000}){
 const YOL=db+'/c/'+kimlik.k,oku=k=>{try{return JSON.parse(depo.getItem(k))}catch{return null}},yaz=(k,v)=>depo.setItem(k,JSON.stringify(v));
 let cihaz=oku('ciftlik_cihaz');if(!cihaz)yaz('ciftlik_cihaz',cihaz=yeniKimlik()+yeniKimlik());
 // Başka bir çiftliğin tabanı bu çiftlikte kullanılmaz
 const ayni=o=>o?.k===kimlik.k?o:null;
 let taban=ayni(oku('ciftlik_taban'))?.o||null,bekleyen=ayni(oku('ciftlik_bekleyen')),gelen=null,yaziyor=false,kacan=false,bitti=false,es=null,zYaz=0,zUyg=0,zBag=0,sonDurum='';
 const tabanYaz=o=>{taban=o;yaz('ciftlik_taban',{k:kimlik.k,o})};
 const de=x=>{if(x!==sonDurum){sonDurum=x;durum(x)}};
 // Eksik ya da bozuk kayıt hiçbir zaman uygulanmaz ve üstüne yazılmaz
 const coz=v=>{try{const o=JSON.parse(v.j);return o.v===1&&Number.isFinite(o.coin)&&o.lv>=1&&['plots','orders','tz','decor','notes'].every(k=>Array.isArray(o[k]))&&['store','an','bl','gd','gun'].every(k=>o[k]&&typeof o[k]==='object')?o:null}catch{return null}};
 const YETKI=new Error('yetkisiz');
 const iste=async(yol,sec)=>{const r=await getir(YOL+yol+'.json',{cache:'no-store',...sec});if(r.status===401||r.status===403)throw YETKI;return r};
 const hata=e=>{if(e===YETKI){bitti=true;es?.close();de('yetkisiz')}else de('kopuk')};
 async function kayitOku(){const r=await iste('/kayit',{headers:{'X-Firebase-ETag':'true'}});if(!r.ok)throw new Error('okuma '+r.status);const e=r.headers.get('ETag'),v=await r.json();if(!e)throw new Error('ETag okunamadı');return{e,v,o:v&&coz(v)}}
 async function kayitYaz(e,o,son,id){const r=await iste('/kayit',{method:'PUT',headers:{'if-match':e},body:JSON.stringify({j:JSON.stringify(ortakParca(o)),son:{...son,[cihaz]:id}})});if(r.status===412)return false;if(!r.ok)throw new Error('yazma '+r.status);return true}
 function uygula(){clearTimeout(zUyg);if(bekleyen||yaziyor||bitti)return;
  // Yazma sürerken yapılan değişiklik sırada unutulmaz
  if(!gelen){if(taban&&!ayniMi(ortakParca(al()),taban))degisti();return}
  if(mesgul()){zUyg=setTimeout(uygula,Math.min(300,gecikme));return}
  const s=al();
  if(!taban){if(!katil(gelen))return;koy({...JSON.parse(JSON.stringify(gelen)),kr:s.kr,kz:s.kz,set:s.set});tabanYaz(gelen);gelen=null;return degisti()}
  const y=gelen;gelen=null;if(!ayniMi(y,taban)){koy(birlestir(taban,s,y,Date.now()));tabanYaz(y)}
  if(!ayniMi(ortakParca(al()),taban))degisti()}
 async function gonder(){if(yaziyor||bitti||!taban||gelen)return;yaziyor=true;let yeni=null;
  try{for(let n=0;n<20&&!bitti;n++){
    if(!bekleyen){const g=JSON.parse(JSON.stringify(al()));if(ayniMi(ortakParca(g),taban))break;bekleyen={k:kimlik.k,id:yeniKimlik()+yeniKimlik(),g};yaz('ciftlik_bekleyen',bekleyen)}
    const u=await kayitOku();if(bitti)break;if(!u.o){de(u.v?'kopuk':'bos');break}
    if(u.v.son?.[cihaz]===bekleyen.id)yeni=u.o;
    else{const m=ortakParca(birlestir(taban,bekleyen.g,u.o,Date.now()));if(!await kayitYaz(u.e,m,u.v.son,bekleyen.id)){await new Promise(r=>setTimeout(r,Math.random()*gecikme));continue}yeni=JSON.parse(JSON.stringify(m))}
    tabanYaz(ortakParca(bekleyen.g));bekleyen=null;depo.removeItem('ciftlik_bekleyen');de('bagli');break}
  }catch(e){hata(e)}
  yaziyor=false;if(bitti)return;if(yeni)gelen=yeni;
  if(bekleyen){clearTimeout(zYaz);zYaz=setTimeout(gonder,tekrar)}else if(kacan)tazele();else uygula()}
 // Yazma sürerken başka bir değişiklik geldiyse en yeni hâl yeniden okunur
 async function tazele(){kacan=false;try{const u=await kayitOku();if(u.o&&!yaziyor&&!bekleyen)gelen=u.o}catch(e){hata(e);if(!bitti)baglan()}uygula()}
 function degisti(){if(!taban||bitti)return;clearTimeout(zYaz);zYaz=setTimeout(gonder,gecikme)}
 // İlk kurulum: yalnız boş yere yazar
 async function kur(s){try{const id=yeniKimlik()+yeniKimlik(),o=JSON.parse(JSON.stringify(ortakParca(s)));
   for(let n=0;n<5;n++){try{const u=await kayitOku();if(u.v?.son?.[cihaz]===id||!u.v&&await kayitYaz(u.e,o,{},id)){tabanYaz(o);gelen=null;de('bagli');degisti();return true}if(u.v)return false}catch(e){if(e===YETKI)throw e;await new Promise(r=>setTimeout(r,gecikme))}}
  }catch(e){hata(e)}return false}
 // ---- diğer oyuncunun yeri ve görünüşü ----
 let oy=null,oySon=0,zOy=0;const DIGER=kimlik.ben===1?2:1;
 function oyuncu(p){oy=p;if(!zOy&&!bitti)zOy=setTimeout(async()=>{zOy=0;oySon=Date.now();try{await iste('/oyuncu/'+kimlik.ben,{method:'PUT',body:JSON.stringify({...oy,t:{'.sv':'timestamp'}})})}catch{}},Math.max(0,oySon+ara-Date.now()))}
 // ---- dinleme ----
 function kayitGeldi(v){if(yaziyor||bekleyen){kacan=true;return}const o=v&&coz(v);if(!o)return de(v?'kopuk':'bos');de('bagli');gelen=o;uygula()}
 function olay(e){let m;try{m=JSON.parse(e.data)}catch{return}if(!m)return;const p=m.path.split('/').filter(Boolean),d=m.data;
  if(!p.length){kayitGeldi(d?.kayit);if(d?.oyuncu?.[DIGER])oyuncuGeldi(d.oyuncu[DIGER])}
  else if(p[0]==='kayit'&&p.length===1)kayitGeldi(d);
  else if(p[0]==='kayit')baglan();
  else if(p[0]==='oyuncu'&&p.length===2&&+p[1]===DIGER)oyuncuGeldi(d)}
 function baglan(){if(bitti)return;clearTimeout(zBag);es?.close();const k=es=new Kaynak(YOL+'.json');
  k.addEventListener('put',e=>{if(k===es)olay(e)});k.addEventListener('patch',()=>{if(k===es)baglan()});
  const kop=async()=>{if(k!==es||bitti)return;k.close();de('kopuk');clearTimeout(zBag);zBag=setTimeout(baglan,tekrar);try{await iste('/oyuncu/'+kimlik.ben)}catch(e){hata(e)}};
  k.addEventListener('cancel',kop);k.addEventListener('auth_revoked',kop);k.onerror=kop;k.onopen=()=>{if(bekleyen)gonder()}}
 return{hemen(){if(taban&&!bitti)gonder()},basla(){baglan();if(bekleyen)gonder()},kur,degisti,oyuncu,baglan,bagliMi:()=>!!taban,dur(){bitti=true;es?.close();for(const z of[zYaz,zUyg,zBag,zOy])clearTimeout(z)}}}
