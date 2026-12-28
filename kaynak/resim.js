/* ---------- Hazır resimler: kaynak/3b içinde modellenip çizilir, tek dosyada iner. İnmezse art*.js'teki çizimler kullanılır ---------- */
let RB=null,RB2=null;const RY={},BOS=document.createElement('canvas'),AYNI=k=>/^cr.*0$/.test(k)?'crtohum0':/^cr.*1$/.test(k)?'crfiliz1':/^ag(?!cyuv|_).*0$/.test(k)?(k==='agzeytin0'?k:'agbos0'):k;
const resAd=k=>{k=AYNI(k);return KIS&&resVar(k+'+')?k+'+':resVar(k)?k:''},resVar=k=>RES[k]&&(!RES[k][6]||RB2);
const resBlob=a=>new Blob([(RES[a][6]?RB2:RB).subarray(RES[a][0],RES[a][0]+RES[a][1])],{type:'image/webp'});
function resCoz(a){const[,,w,h,ox,oy]=RES[a],o=RY[a]={c:BOS,w,h,ox,oy},b=resBlob(a);
 const eski=()=>new Promise((t,r)=>{const i=new Image(),u=URL.createObjectURL(b);i.onload=()=>t(i);i.onerror=r;i.src=u});
 return o.p=(globalThis.createImageBitmap?createImageBitmap(b).catch(eski):eski()).then(c=>{o.c=c},()=>{o.c=null;RES[a]=0})}
/* hazır resim; henüz açılmadıysa bir an boş görünür, hiç yoksa null */
let RK={},rkKis=0;function hazirResim(k0){if(!RB)return null;if(rkKis!==KIS){RK={};rkKis=KIS}let r=RK[k0];if(r===undefined){const a=resAd(k0);if(a&&!RY[a])resCoz(a);r=RK[k0]=a?RY[a]:null}return r?.c?r:null}
const resUrl=k=>{if(!RB)return'';const a=resAd('ic'+k);return a?URL.createObjectURL(resBlob(a)):''};
/* haritada görünebilecek her şeyi baştan aç ki gezerken beliren resim olmasın */
const dunyaHazir=()=>Promise.all(Object.keys(RES).filter(a=>RES[a]&&!RES[a][6]&&!a.startsWith('ic')&&(KIS?a.endsWith('+')||!RES[a+'+']:!a.endsWith('+'))).map(a=>RY[a]?.p||resCoz(a)));
/* köyün resimleri köye ilk gidişte iner */
const koyIndir=async say=>{if(RB2||!RB||typeof KOY_D==='undefined')return;RB2=await resIndir(say,KOY_D,KOY_B);RK={}};
const resAc=L=>Promise.all(L.map(k=>resAd(k)).filter(Boolean).map(a=>RY[a]?.p||resCoz(a))),resBirak=B=>{for(const a in RY)if(RES[a]?.[6]&&B.some(b=>a.startsWith(b))){RY[a].c?.close?.();delete RY[a]}RK={}};
async function resIndir(say,yol=RESIM_D,boy=RESIM_B){let c=null;try{c=await caches.open('ciftlik-resim');const r=await c.match(yol);if(r){const b=new Uint8Array(await r.arrayBuffer());if(b.length===boy)return b}}catch{}
 const r=await fetch(yol);if(!r.ok)throw Error('resim '+r.status);const b=new Uint8Array(boy);let n=0;
 if(r.body?.getReader){const o=r.body.getReader();for(;;){const{done,value}=await o.read();if(done)break;if(n+value.length>boy)throw Error('resim boyu');b.set(value,n);n+=value.length;say(n/boy)}}else{const d=new Uint8Array(await r.arrayBuffer());n=d.length;if(n===boy)b.set(d)}
 if(n!==boy)throw Error('resim boyu');
 try{for(const k of await c.keys())if(![RESIM_D,KOY_D].some(y=>k.url.endsWith(y)))await c.delete(k);await c.put(yol,new Response(b.slice()))}catch{}return b}
/* internetsiz oyun: sayfayı ve yazı tipini kökteki sw.js saklar. Köyün resimleri de oyun açıldıktan sonra sessizce iner ki köye internetsiz gidilebilsin. */
function cevrimdisi(){if(!navigator.serviceWorker||!(/\.github\.io$/.test(location.hostname)||window.CIFTLIK_SW))return;navigator.serviceWorker.register('sw.js').catch(()=>{});
 if(typeof KOY_D!=='undefined'&&!navigator.connection?.saveData)setTimeout(()=>{if(RB&&!RB2&&navigator.onLine)resIndir(()=>{},KOY_D,KOY_B).catch(()=>{})},window.CIFTLIK_SW?1500:2e4)}
/* açılış: resimleri bekler; 12 saniye hiç ilerlemezse oyun eski çizimlerle açılır, resimler gelince değişir */
function resBekle(kis,basla){const y=$('yuk'),u=$('yukc');let son=performance.now(),oldu=0;const git=()=>{if(oldu)return;oldu=1;clearInterval(z);basla();y?.classList.add('git');setTimeout(()=>y?.remove(),450)};
 const z=setInterval(()=>{if(performance.now()-son>12e3)git()},500);
 resIndir(q=>{son=performance.now();if(u)u.style.width=Math.round(q*100)+'%'}).then(async b=>{if(u)u.style.width='100%';RB=b;KIS=kis()?1:0;son=performance.now();const g=oldu;await dunyaHazir();if(g){for(const k in _u)delete _u[k];mkGround();menuSim();hud();if(sheet)render()}}).catch(e=>{console.error('resimler açılamadı',e);RB=null}).finally(git)}
