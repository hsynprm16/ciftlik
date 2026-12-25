/* ---------- Hazır resimler: kaynak/3b içinde modellenip çizilir, tek dosyada iner. İnmezse art*.js'teki çizimler kullanılır ---------- */
let RB=null;const RY={},BOS=document.createElement('canvas'),AYNI=k=>/^cr.*0$/.test(k)?'crtohum0':/^cr.*1$/.test(k)?'crfiliz1':/^ag(?!cyuv|_).*0$/.test(k)?(k==='agzeytin0'?k:'agbos0'):k;
const resAd=k=>{k=AYNI(k);return KIS&&RES[k+'+']?k+'+':RES[k]?k:''};
const resBlob=a=>new Blob([RB.subarray(RES[a][0],RES[a][0]+RES[a][1])],{type:'image/webp'});
function resCoz(a){const[,,w,h,ox,oy]=RES[a],o=RY[a]={c:BOS,w,h,ox,oy},b=resBlob(a);
 const eski=()=>new Promise((t,r)=>{const i=new Image(),u=URL.createObjectURL(b);i.onload=()=>t(i);i.onerror=r;i.src=u});
 return o.p=(globalThis.createImageBitmap?createImageBitmap(b).catch(eski):eski()).then(c=>{o.c=c},()=>{o.c=null;RES[a]=0})}
/* hazır resim; henüz açılmadıysa bir an boş görünür, hiç yoksa null */
let RK={},rkKis=0;function hazirResim(k0){if(!RB)return null;if(rkKis!==KIS){RK={};rkKis=KIS}let r=RK[k0];if(r===undefined){const a=resAd(k0);if(a&&!RY[a])resCoz(a);r=RK[k0]=a?RY[a]:null}return r?.c?r:null}
const resUrl=k=>{if(!RB)return'';const a=resAd('ic'+k);return a?URL.createObjectURL(resBlob(a)):''};
/* haritada görünebilecek her şeyi baştan aç ki gezerken beliren resim olmasın */
const dunyaHazir=()=>Promise.all(Object.keys(RES).filter(a=>RES[a]&&!a.startsWith('ic')&&(KIS?a.endsWith('+')||!RES[a+'+']:!a.endsWith('+'))).map(a=>RY[a]?.p||resCoz(a)));
async function resIndir(say){let c=null;try{c=await caches.open('ciftlik-resim');const r=await c.match(RESIM_D);if(r){const b=new Uint8Array(await r.arrayBuffer());if(b.length===RESIM_B)return b}}catch{}
 const r=await fetch(RESIM_D);if(!r.ok)throw Error('resim '+r.status);const b=new Uint8Array(RESIM_B);let n=0;
 if(r.body?.getReader){const o=r.body.getReader();for(;;){const{done,value}=await o.read();if(done)break;if(n+value.length>RESIM_B)throw Error('resim boyu');b.set(value,n);n+=value.length;say(n/RESIM_B)}}else{const d=new Uint8Array(await r.arrayBuffer());n=d.length;if(n===RESIM_B)b.set(d)}
 if(n!==RESIM_B)throw Error('resim boyu');
 try{for(const k of await c.keys())await c.delete(k);await c.put(RESIM_D,new Response(b.slice()))}catch{}return b}
/* açılış: resimleri bekler; 12 saniye hiç ilerlemezse oyun eski çizimlerle açılır, resimler gelince değişir */
function resBekle(kis,basla){const y=$('yuk'),u=$('yukc');let son=performance.now(),oldu=0;const git=()=>{if(oldu)return;oldu=1;clearInterval(z);basla();y?.classList.add('git');setTimeout(()=>y?.remove(),450)};
 const z=setInterval(()=>{if(performance.now()-son>12e3)git()},500);
 resIndir(q=>{son=performance.now();if(u)u.style.width=Math.round(q*100)+'%'}).then(async b=>{if(u)u.style.width='100%';RB=b;KIS=kis()?1:0;son=performance.now();const g=oldu;await dunyaHazir();if(g){for(const k in _u)delete _u[k];mkGround();menuSim();hud();if(sheet)render()}}).catch(()=>{RB=null}).finally(git)}
