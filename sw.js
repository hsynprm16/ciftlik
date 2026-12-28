/* İnternet yokken oyunu açar. Sayfa her açılışta önce internetten istenir; gelmezse ya da 4 saniyeyi aşarsa saklanan son sürüm gelir.
   Resim ve müzik paketlerini oyun kendisi saklar (resim.js, muzik.js); veritabanı istekleri buraya hiç girmez. */
const DEPO='ciftlik-sayfa-1',SAYFA='./',YAZI='https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;600;700;800&display=swap';
const sakla=async(yol,sec)=>{const r=await fetch(yol,sec);if(r.ok)await(await caches.open(DEPO)).put(yol,r.clone());return r};
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(sakla(SAYFA,{cache:'no-cache'}).then(async()=>{await Promise.allSettled([sakla('simge.png'),yaziSakla()])}))});
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('ciftlik-sayfa-')&&k!==DEPO)await caches.delete(k);await self.clients.claim()})()));
/* yazı tipinin Türkçe için gereken iki parçası */
async function yaziSakla(){const m=await(await sakla(YAZI)).text(),L=[...m.matchAll(/\/\* (latin|latin-ext) \*\/[^}]*?url\((https:[^)]+)\)/g)].map(q=>q[2]);await Promise.allSettled([...new Set(L)].map(u=>sakla(u)))}
async function sayfa(e){const d=await caches.open(DEPO),eski=await d.match(SAYFA),ag=fetch(SAYFA,{cache:'no-cache'});
 e.waitUntil(ag.then(r=>r.ok&&d.put(SAYFA,r.clone())).catch(()=>{}));if(!eski)return ag;
 return Promise.race([ag.then(r=>r.ok?r:eski,()=>eski),new Promise(t=>setTimeout(()=>t(eski),4000))])}
const depodan=async(q,yol)=>(await(await caches.open(DEPO)).match(yol))||sakla(yol,{mode:'cors',credentials:'omit'}).catch(()=>fetch(q));
self.addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET')return;const u=new URL(q.url),kok=new URL(SAYFA,self.location).pathname;
 if(q.mode==='navigate'){if(u.pathname===kok||u.pathname===kok+'index.html')e.respondWith(sayfa(e));return}
 if(/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname))e.respondWith(depodan(q,u.href));
 else if(u.origin===self.location.origin&&u.pathname===kok+'simge.png')e.respondWith(depodan(q,'simge.png'))});
