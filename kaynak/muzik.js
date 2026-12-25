/* ---------- Fon müziği: kaynak/ses/uret.py besteler, muzik/ içinden iner. İnmezse oyun müziksiz sürer ---------- */
const MZV={ciftlik:.42,gece:.42,koy:.38,konak:.42,senlik:.42,maden:.4,restoran:.34};let MZ=null,mzAd='',mzB={},mzYok=0;
async function mzIndir(ad){const u=MUZ[ad][0];let c=null,r=null;try{c=await caches.open('ciftlik-muzik');r=await c.match(u)}catch{}
 if(!r){r=await fetch(u);if(!r.ok)throw Error('müzik '+r.status);try{if(c){const Y=Object.values(MUZ).map(m=>new URL(m[0],location.href).href);for(const k of await c.keys())if(!Y.includes(k.url))await c.delete(k);await c.put(u,r.clone())}}catch{}}
 const b=await r.arrayBuffer();return new Promise((t,h)=>AU.decodeAudioData(b,t,h))}
const mzKis=(m,sn=1.6)=>{if(!m)return;const t=AU.currentTime;m.q.gain.cancelScheduledValues(t);m.q.gain.setValueAtTime(m.q.gain.value,t);m.q.gain.linearRampToValueAtTime(0,t+sn);try{m.s.stop(t+sn+.05)}catch{}};
/* hangi müzik çalmalı: ekran kapalıysa ya da ayar kapalıysa hiçbiri */
const mzSec=()=>!S.set.muz||document.hidden?'':typeof oyunVar==='function'&&oyunVar()?'senlik':sahne==='konak'||sahne==='pansiyon'?'konak':sahne==='maden'||sahne==='restoran'?sahne:sahne==='koy'||sahne==='carsi'?'koy':nightF()>.5?'gece':'ciftlik';
/* ilk dokunuştan sonra yarım saniyede bir çağrılır */
function mzAdim(){if(!_yuk||!AU)return;const ad=mzSec();if(ad===mzAd)return;if(ad&&now()<mzYok)return;mzAd=ad;mzKis(MZ,ad?1.6:.4);MZ=null;if(!ad)return;
 const cal=b=>{if(mzAd!==ad)return;for(const k in mzB)if(k!==ad)delete mzB[k];mzB[ad]=b;const s=AU.createBufferSource(),q=AU.createGain(),t=AU.currentTime;s.buffer=b;s.loop=true;s.loopStart=.1;s.loopEnd=Math.min(b.duration,.1+MUZ[ad][1]);q.gain.setValueAtTime(0,t);q.gain.linearRampToValueAtTime(MZV[ad],t+2.5);s.connect(q).connect(AU.destination);s.start(0,.1);MZ={s,q}};
 mzB[ad]?cal(mzB[ad]):mzIndir(ad).then(cal).catch(()=>{if(mzAd===ad){mzAd='';mzYok=now()+60e3}})}
