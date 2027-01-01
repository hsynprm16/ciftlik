/* ---------- Kayıt ---------- */
const KEY='ciftlik1',NP=100,NP1=20;let S,okSave=true,_sv;
/* tarla parasını 1-7 günde çıkarır */const landC=n=>Math.round((30*(n-5)**1.55)/10)*10,/* ambar 2000 üründen başlar, her büyütmede CAP_A artar */CAP0=2000,CAP_A=100,CAP_M=9000,capC=()=>S.cap>=CAP_M?0:10500+750*Math.round(Math.max(0,S.cap-CAP0)/CAP_A),slotC=b=>SIRA_F[S.bl[b].s-3]||0,tzC=()=>RAF_F[S.tz.length-4]||0;
const W=4400,H=2240;
const now=()=>Date.now();
const fresh=()=>({v:1,u:4,ts:0,name:"Ahsen'in Çiftliği",coin:5000,inci:3,xp:0,lv:1,tur:0,store:{bugday:3},cap:80,land:6,
 plots:Array.from({length:NP},(_,i)=>i<3?{c:'bugday',s:0,e:1,w:1}:null),an:{},bl:{mutfak:{s:3,q:[]},firin:{s:3,q:[]}},orders:[],tz:[null,null,null,null],te:null,ol:{n:6},ca:'',pet:{},env:{},yer:{},ar:{},kr:KR0(),gar:{},gub:1,tg:0,yp:{},us:{},mk:{d:'',s:{}},bo:{x:0,a:0},notes:[],dz:1,kg:1,ag:3,bd:1,so:1,sd:0,su:SU_K[0],kz:[700,700],gun:{d:'',g:[],b:0},st:{},ac:{},
 decor:[{k:'lale',x:456,y:750,i:'ilk0'},{k:'lale',x:888,y:750,i:'ilk1'},{k:'kalpcali',x:900,y:894,i:'ilk2'},{k:'bank',x:456,y:846,i:'ilk3'}],gd:{},gi:'e0',gp:0,nord:0,gift:{d:'',n:0},hd:[],kim:{1:{},2:{}},hf:null,sev:{},yeni:0,fy:1,...koyBos(),...ksBos(),set:{snd:1,amb:1,night:1,kar:1,yol:1,el:1,muz:1,sessiz:1}});
const num=(v,d=0,m=1e15)=>Number.isFinite(+v)?Math.min(m,Math.max(0,+v)):d,arr=a=>Array.isArray(a)?a:[],obj=o=>o&&typeof o==='object'&&!Array.isArray(o)?o:{};
/* Kayıt temizliği ve eski sürümden geçiş: hiçbir ürün, hayvan, altın kaybolmaz */
function clean(o){const f=fresh();if(!o||typeof o!=='object'||o.v!==1)return f;const old=!(o.u>=2),old3=!(o.u>=3);
 f.dz=o.dz?1:0;f.sd=num(o.sd,0,SU_F.length)|0;f.su=num(o.su,SU_K[f.sd],SU_K[f.sd])|0;for(const k of['ts','coin','xp','gp','inci','nord'])f[k]=num(o[k],f[k]);
 f.lv=Math.max(1,num(o.lv,1,99)|0);f.tur=num(o.tur,0,9999)|0;
 // son seviyeden önceki kayıt 50'yi geçmişse fazla puanı tura, turu ödüle döner
 if(f.lv>SON_LV){const d=f.lv;let p=f.xp;for(let l=SON_LV;l<d;l++)p+=Math.round(18*l**1.7*(1+(l-6)*.3));f.lv=SON_LV;f.tur=Math.floor(p/need(SON_LV));f.xp=p%need(SON_LV);if(f.tur>d-SON_LV){const q=sevOdul(d,derece(f));f.coin+=q.altin;f.inci+=q.inci}}
 f.cap=Math.max(CAP0,num(o.cap,CAP0,CAP_M)+(old?20:0));f.land=Math.max(6,num(o.land,6,NP)|0);f.name=String(o.name||f.name).slice(0,24);
 f.store={};for(const k in IT)if(o.store?.[k]>0)f.store[k]=num(o.store[k])|0;
 f.plots=f.plots.map((_,i)=>{const p=o.plots?.[i];return p&&CR[p.c]&&i<f.land?{c:p.c,s:num(p.s),e:num(p.e),w:p.w?1:0,...(p.g?{g:1}:{})}:null});
 for(const g in GR)if(Array.isArray(o.an?.[g]))f.an[g]=o.an[g].slice(0,GR[g].max).map(a=>({e:num(a?.e)}));
 for(const b in BI){const q=o.bl?.[b];if(q)f.bl[b]={s:Math.min(3+SIRA_F.length,Math.max(3,num(q.s,3)|0)),q:arr(q.q).filter(c=>TRF(c?.r)?.b===binaC(b)).slice(0,32).map(c=>({r:c.r,s:num(c.s),e:num(c.e),i:c.i}))};else if(old&&f.lv>=BI[b].lv)f.bl[b]={s:3,q:[]}}
 if(old){if(num(o.slots)>2){f.bl.mutfak.s=4;f.bl.firin.s=4}for(const c of arr(o.cook))if(RC[c?.r]){const b=RC[c.r].b;(f.bl[b]??={s:3,q:[]}).q.push({r:c.r,s:num(c.s),e:num(c.e)})}for(const b in f.bl)f.bl[b].q.sort((a,b)=>a.e-b.e)}
 f.orders=arr(o.orders).slice(0,6).map(q=>q?.at?{at:num(q.at)}:{f:num(q?.f,0,7)|0,w:want(q?.w),c:num(q?.c),x:num(q?.x)}).filter(q=>q.at||Object.keys(q.w).length);
 if(!old){f.tz=arr(o.tz).slice(0,8).map(z=>z&&IT[z.k]?{k:z.k,n:Math.max(1,num(z.n)|0),c:num(z.c),e:num(z.e),f:num(z.f,0,7)|0}:null);while(f.tz.length<4)f.tz.push(null);
  const t=o.te;if(t?.at)f.te={at:num(t.at)};else if(t&&Array.isArray(t.cr)){const cr=t.cr.filter(c=>IT[c?.k]).slice(0,9).map(c=>({k:c.k,n:Math.max(1,num(c.n)|0),d:c.d?1:0,c:num(c.c),x:num(c.x)}));if(cr.length)f.te={cr,end:num(t.end)}}
  f.ol={n:Math.min(999,num(o.ol?.n,6)|0)};f.ca=String(o.ca||'').slice(0,12);for(const k in PET)if(o.pet?.[k])f.pet[k]=1;for(const k in DE)if(o.env?.[k]>0)f.env[k]=num(o.env[k],0,99)|0;
  for(const[k]of AC){f.st[k]=num(o.st?.[k]);f.ac[k]=num(o.ac?.[k],0,3)|0}for(const g of GO)if(o.gd?.[g[0]])f.gd[g[0]]=1;f.gi=GO.some(g=>g[0]===o.gi)||o.gi==='son'?o.gi:'';if(!f.gi)f.gp=0;f.yeni=o.yeni?1:0;for(const k in obj(o.sev))if(k==='kedi'||PET[k])f.sev[k]=num(o.sev[k])}
 else{const g=num(o.goal)|0;for(let i=0;i<Math.min(21,g);i++)f.gd['e'+i]=1;f.gi=g<21?'e'+g:'';f.nord=g;f.sev={kedi:num(o.cat)};f.inci=5;f.yeni=1}
 f.decor=arr(o.decor).filter(d=>DE[d?.k]).slice(0,1000).map(d=>({k:d.k,x:num(d.x,700,W),y:num(d.y,1100,H),i:d.i}));
 f.gift={d:String(o.gift?.d||'').slice(0,12),n:num(o.gift?.n)|0};f.set={};for(const k of['snd','amb','night','kar','yol','el','muz','sessiz'])f.set[k]=o.set?.[k]===0?0:1;
 for(const k in obj(o.yer))if(P0(k)&&!BI[k.slice(2)]?.sabit&&Array.isArray(o.yer[k]))f.yer[k]=[num(o.yer[k][0],700,W),num(o.yer[k][1],1100,H)];for(const k in AR)if(o.ar?.[k])f.ar[k]=1;
 const kr=obj(o.kr);if(kr.tip==='e')f.kr=KR0E();for(const[k,A]of[['ten',TEN],['goz',GOZ],['kas',KAS],['dudak',DUDAK]])if(A[kr[k]|0])f.kr[k]=kr[k]|0;for(const t in DOLAP){for(const k in DOLAP[t])if(o.gar?.[t+':'+k])f.gar[t+':'+k]=1;if(t in f.kr&&Object.hasOwn(DOLAP[t],kr[t])&&(f.gar[t+':'+kr[t]]||!DOLAP[t][kr[t]][FI[t]]))f.kr[t]=kr[t]}
 f.gub=num(o.gub,1,999)|0;f.tg=num(o.tg,0,TG_M)|0;f.mk={d:String(o.mk?.d||'').slice(0,12),s:{}};for(const k in obj(o.mk?.s))if(IT[k])f.mk.s[k]=num(o.mk.s[k],0,99)|0;f.bo={x:num(o.bo?.x),a:num(o.bo?.a)};
 f.notes=arr(o.notes).slice(-400).filter(q=>Array.isArray(q)&&notT(q[1])).map(q=>[String(q[0]).slice(0,12),typeof q[1]==='number'?q[1]:String(q[1])]);
 if(Array.isArray(o.kz))f.kz=[num(o.kz[0],700,W),num(o.kz[1],700,H)];
 const gn=obj(o.gun);f.gun={d:String(gn.d||'').slice(0,12),g:arr(gn.g).slice(0,3).filter(q=>GUNP[q?.k]).map(q=>({k:q.k,n:Math.max(1,num(q.n,1,999)|0),p:num(q.p,0,999)|0,o:q.o?1:0})),b:gn.b?1:0};
 if(!(o.u>=4))f.yeni=1;if(old3)f.ol.n+=10;
 {const H=arr(o.hd).filter(q=>Object.hasOwn(HEDIYE,q?.k)&&(q.b===1||q.b===2)).map(q=>({i:q.i,k:q.k,b:q.b,m:String(q.m||'').slice(0,140),t:num(q.t),a:num(q.a)}));kimlikVer(H,q=>q.k+':'+q.t);const eski=new Set(H.filter(q=>q.a).sort((a,b)=>b.t-a.t||(a.i<b.i?1:-1)).slice(200));f.hd=H.filter(q=>!eski.has(q))}
 for(const b of[1,2])for(const k of KIMS){const n=num(o.kim?.[b]?.[k]);if(n)f.kim[b][k]=n}
 {const h=o.hf,w=want(h?.w);if(gunNo(h?.d)&&HAFTA[h.h]&&Object.keys(w).length){f.hf={d:h.d,h:h.h,w,p:{1:{},2:{}},o:h.o?1:0};for(const b of[1,2])for(const k in w){const n=num(h.p?.[b]?.[k])|0;if(n)f.hf.p[b][k]=n}}}
 Object.assign(f,koyTemiz(o),ksTemiz(o));f.coin+=rsGeri(o)+clIade(o)+fiyatFark(o);takiciGecis(o,f);if(o.yp&&typeof o.yp==='object')for(const k of GK){const n=num(o.yp[k])|0;if(n)f.yp[k]=n}else gecmis(f);if(o.us&&typeof o.us==='object')for(const k in RC){const n=num(o.us[k])|0;if(n)f.us[k]=n}else gecmisUs(f);
 for(const b in f.bl)kimlikVer(f.bl[b].q,c=>c.r+':'+c.s);kimlikVer(f.decor,d=>d.k+':'+d.x+':'+d.y);
 f.so=o.so?1:0;eskiHatira(f);if(!(o.kg>=1))kareyeTasi(f);if(!(o.ag>=1))bahceTasi(f);suYer(f);if(f.lv>=YENI_LV)yeniYer(f);/* 3: her ağaca 8'lik sütun */if(!(o.ag>=3))bahceDuz(f);f.ag=3;if(!(o.bd>=1))binaDiz(f);f.bd=1;ekAgaclar(f);if(f.gi==='son'&&!f.gp||!f.gi)f.gi=sonraki(f);return f}
/* eski kayıttaki kimliksiz öğeler her telefonda aynı kimliği alır */
function kimlikVer(L,ad){const v=new Set();L.forEach((q,n)=>{let i=q.i?String(q.i).slice(0,60):ad(q)+':'+n;while(v.has(i))i+='+';v.add(i);q.i=i})}
const want=w=>Object.fromEntries(Object.entries(obj(w)).filter(([k])=>IT[k]).map(([k,v])=>[k,Math.max(1,num(v)|0)]));
/* sayacı S.yp'de tutulan görev işleri; STG: başarım sayacı olanlar (tezgâhın sayacı satışı sayar, görev ürün koymayı ister) */
const STG=new Set(AC.map(a=>a[0]).filter(k=>k!=='tezgah'&&k!=='kazan')),GK=[...new Set(GO.map(g=>g[2]))].filter(k=>!STG.has(k)&&!/^(al|kur|insa|arsa)(:|$)/.test(k));
/* S.yp'den önceki kayıt: ne yapıldığı kayıttaki izlerden okunur. İzi hiç tutulmamış tek seferlik işler, oyuncu o seviyeyi geçtiyse yapılmış sayılır. */
function gecmis(f){const say=o=>Object.keys(o||{}).length,al=f.ks.al,iz={tekne:Math.floor((f.st.sandik||0)/9),kat:f.ks.da.k-1,alet:Object.keys(ALET).reduce((a,k)=>a+(+al[k]||0),0),taki:Object.keys(RC).reduce((a,k)=>a+(takiMi(k)?+f.store[k]||0:0),0),parca:say(f.mz),esya:Object.values(f.ko.v).reduce((a,v)=>a+(v&&typeof v==='object'?say(v):1),0),tarla:f.land-6,giysi:say(f.gar)},kesin=['tekne','kat','alet','taki','parca','esya'];
 for(const g of GO){const q=g[2];if(!GK.includes(q))continue;const b=q.split(':')[0];let n=Math.max(iz[q]||0,f.gd[g[0]]||!kesin.includes(q)&&f.lv>g[5]&&(b!=='pisir'||f.bl[RC[q.slice(6)].b])?g[3]:0,f.gi===g[0]?f.gp|0:0);if(b==='pisir'&&(f.store[q.slice(6)]||0)>0)n=Math.max(n,f.store[q.slice(6)]);if(n>(f.yp[q]||0))f.yp[q]=n}}
/* S.us'tan önceki kayıt: bugüne dek yapılan toplam ürün, açık tariflere paylaştırılır (çabuk biten ve eski tarif çok pay alır). Tahmin olduğundan 3. yıldızı vermez. */
function gecmisUs(f){const R=Object.keys(RC).filter(r=>r!=='yem'&&RC[r].d===undefined&&f.bl[RC[r].b]&&RC[r].lv<=f.lv),pay=r=>(f.lv-RC[r].lv+1)/(10+RC[r].t/DK),W=R.reduce((a,r)=>a+pay(r),0),n=num(f.st.pisir);
 for(const r in RC){if(r==='yem')continue;const v=Math.min(uEsik(r)[2]-1,Math.max(R.includes(r)?Math.floor(n*pay(r)/W):0,f.yp['pisir:'+r]||0,f.store[r]||0));if(v>0)f.us[r]=v}}
function sonraki(f){const g=GO.find(g=>!f.gd[g[0]]&&g[5]<=f.lv)||GO.find(g=>!f.gd[g[0]]&&g[5]<=f.lv+1);return g?g[0]:'son'}
let _yt=0;let bekleT=0;const uretBekle=()=>now()<bekleT; // ortak kayıt gelmeden rastgele sipariş ve iş üretme
function flush(){diskeYaz();if(typeof ORT!=='undefined')ORT?.degisti()}
/* Eşitleme durumu kaydın içinde (_ort) durur. Aynı oyun ikinci bir sekmede açılınca eskisi kayda yazamaz. */
let ortIlk=null,sahip='';const sahiplen=()=>{sahip=yeniKimlik()+yeniKimlik();try{localStorage.setItem('ciftlik_sahip',sahip)}catch{}},eskiSekme=()=>{try{const s=localStorage.getItem('ciftlik_sahip');return!!sahip&&s!==null&&s!==sahip}catch{return false}};
const ortDurum=()=>typeof ORT!=='undefined'&&ORT?ORT.durumu():ortIlk;
function diskeYaz(){clearTimeout(_sv);_sv=0;if(eskiSekme())return false;S.ts=now();try{const o=ortDurum(),j=JSON.stringify(o?{...S,_ort:o}:S);localStorage.setItem(KEY,j);okSave=true;if(now()-_yt>60e3){_yt=now();try{localStorage.setItem(KEY+'_yedek',j)}catch{}}}catch{okSave=false}return okSave}
const save=()=>{_sv||=setTimeout(flush,300)};

/* ---------- Ses ---------- */
let AU,BUF={},_yuk=0;
/* iPhone'un sessiz düğmesi 'ambient' sesi keser, 'playback' sesi kesmez. Sesler ve müzik kapalıyken 'ambient' kalır ki başka uygulamanın müziği durmasın. */
const sesKanal=()=>{try{const a=navigator.audioSession,t=S.set.sessiz&&(S.set.snd||S.set.muz)?'playback':'ambient';if(a&&a.type!==t)a.type=t}catch{}};
const acSes=()=>{sesKanal();AU??=new(window.AudioContext||webkitAudioContext)();if(AU.state!=='running'&&!document.hidden)AU.resume?.();return AU};
/* gerçek kayıtlar ilk dokunuşta çözülür */
function sesYukle(){if(_yuk)return;_yuk=1;try{acSes();for(const[k,v]of[...Object.entries(SESD),...Object.entries(SESE).map(([k,v])=>['*'+k,v])]){const b=atob(v),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);AU.decodeAudioData(a.buffer,q=>BUF[k]=q,()=>{})}}catch{_yuk=0}}
let _ls=0;function kayit(k,hiz=1,v=.75){if(!S.set.snd)return false;try{const L=Object.keys(BUF).filter(x=>x.replace(/\d/,'')===k);if(!L.length){sesYukle();return false}acSes();const t=AU.currentTime;if(t-_ls<.12)return true;_ls=t;const s=AU.createBufferSource(),q=AU.createGain();s.buffer=BUF[L[Math.random()*L.length|0]];s.playbackRate.value=hiz*(.95+Math.random()*.1);q.gain.value=v;s.connect(q).connect(AU.destination);s.start();return true}catch{return false}}
const HS={tavuk:['tavuk',1,.6],inek:['inek',1,.7],koyun:['koyun',1,.65],keci:['koyun',1.24,.6],manda:['inek',.8,.75],kedi:['kedi',1,.55],kopek:['kopek',1,.7],kuzu:['koyun',1.38,.5],alpaka:['koyun',.86,.5],kaz:['tavuk',.66,.55]};
const hayvan=(k,m=1)=>{const h=HS[cins(k)];return h?kayit(h[0],h[1],h[2]*m):snd('ek')};
/* kısa sesler: efekt.js (kaynak/ses/uret.py üretir); henüz çözülmediyse aşağıdaki basit sesler çalar */
const EFV={para:.5,ok:.5,lv:.55,toren:.65,pop:.55,su:.5,cup:.6,ek:.6,no:.45,duduk:.45,tren:.5,kapi:.4,zil:.4,kazma:.5,kir:.5,kristal:.5,ors:.5,coz:.4,tabak:.55,afiyet:.5,zilr:.45,merdiven:.5,yarasa:.4,kasa:.55,cizir:.28,seri:.5};let _se={};
function efekt(k){const L=['*'+k,'*'+k+1,'*'+k+2,'*'+k+3].filter(x=>BUF[x]);if(!L.length)return false;const t=AU.currentTime;if(t-(_se[k]??-1)<.05)return true;_se[k]=t;const s=AU.createBufferSource(),q=AU.createGain();s.buffer=BUF[L[Math.random()*L.length|0]];if(L.length>1)s.playbackRate.value=.96+Math.random()*.08;q.gain.value=EFV[k]??.5;s.connect(q).connect(AU.destination);s.start();return true}
function snd(k){if(!S.set.snd)return;try{acSes();sesYukle();if(efekt(k))return;const t=AU.currentTime,
 n=(f,d,at=0,v=.12,ty='triangle',f2)=>{const o=AU.createOscillator(),q=AU.createGain();o.type=ty;o.frequency.setValueAtTime(f,t+at);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+at+d);q.gain.setValueAtTime(0,t+at);q.gain.linearRampToValueAtTime(v,t+at+.01);q.gain.exponentialRampToValueAtTime(.001,t+at+d);o.connect(q).connect(AU.destination);o.start(t+at);o.stop(t+at+d+.02)};
 ({pop(){n(420,.12,0,.12,'sine',820)},ek(){n(260,.1,0,.12,'sine',160)},su(){n(900,.12,0,.05,'sine',400);n(1200,.1,.07,.04,'sine',600)},para(){n(988,.1);n(1319,.22,.08)},ok(){[523,659,784].forEach((f,i)=>n(f,.2,i*.08))},lv(){[523,659,784,1047,1319].forEach((f,i)=>n(f,.35,i*.1,.13))},no(){n(200,.14,0,.08)},tik(){n(1500,.03,0,.05,'square')},duduk(){n(196,.7,0,.09,'sawtooth');n(247,.7,0,.06,'sawtooth')},cup(){n(500,.18,0,.12,'sine',120)},kapi(){n(1175,.3,0,.07,'sine');n(1568,.4,.12,.06,'sine')}})[k]?.()}catch{}}

/* ---------- Oyun mantığı ---------- */
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`),nf=n=>Math.floor(n).toLocaleString('tr-TR'),kc=s=>s.toLocaleLowerCase('tr'),rint=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pick=a=>a[Math.random()*a.length|0];
const fmt=ms=>{let s=Math.max(0,Math.ceil(ms/1e3));const h=s/3600|0,m=(s%3600)/60|0;s%=60;return h?`${h} sa${m?` ${m} dk`:''}`:m?`${m} dk${s?` ${s} sn`:''}`:`${s} sn`};
const malz=k=>IT[k]||CEVHER[k],have=k=>elde(S,k),total=()=>Object.values(S.store).reduce((a,b)=>a+b,0),val=k=>malz(k)[1];
let _tt;function toast(t){const e=$('toast');e.textContent=t;e.classList.add('on');clearTimeout(_tt);_tt=setTimeout(()=>e.classList.remove('on'),2400)}
const bad=t=>{snd('no');toast(t);return false},DOLU='Ambar dolu. Biraz ürün sat ya da ambarı büyüt.';
function put(k,n){if(total()+n>S.cap)return bad(DOLU);S.store[k]=have(k)+n;return true}
const take=(k,n)=>cik(S,k,n);
const earn=c=>{S.coin+=c;say('kazan',c)},artis=c=>S.bo.a>now()?Math.round(c*1.25):c,say=(k,n)=>{S.st[k]=(S.st[k]||0)+n};
function pay(c){if(S.coin<c)return bad(`${nf(c-S.coin)} altın daha lazım.`);S.coin-=c;return true}
function payI(c){if(S.inci<c)return bad(`${c-S.inci} inci daha lazım. Seviye, tekne ve başarımlardan inci kazanırsın.`);S.inci-=c;return true}
const goal=()=>GO.find(g=>g[0]===S.gi)||['son','10 sipariş teslim et','siparis',10,500];
function ev(k,n=1){const b=k.split(':')[0];if(AC.some(a=>a[0]===b)&&b!=='tezgah'&&b!=='kazan')say(b,n);if(KIMS.includes(b)){const m=S.kim[typeof BEN==='undefined'?1:BEN];m[b]=(m[b]||0)+n}for(const q of S.gun.g)if(q.k===b)q.p=Math.min(q.n,q.p+n);for(const q of GK)if(q===k||q===b)S.yp[q]=(S.yp[q]||0)+n;const g=goal();if(S.gi==='son'){if(g[2]===k||g[2]===b)S.gp=Math.min(g[3],S.gp+n)}else gsync()}
/* Görevler baştan beri yapılanı sayar: önceden yapılmış iş yeniden istenmez, görev gelince yalnız ödülü alınır.
   Başarım sayacı olan işler S.st'den, ötekiler S.yp'den okunur. */
const gorSay=(q,s=S)=>q==='siparis'?Math.max(s.nord||0,s.st.siparis||0):STG.has(q)?s.st[q]||0:s.yp[q]||0;
/* satın alma görevleri: zaten sahipse tamam say */
function gsync(){if(S.gi==='son')return;const g=goal(),[a,k]=g[2].split(':');S.gp=Math.min(g[3],gorSay(g[2]));if(a==='al'&&(S.an[k]?.length||S.pet[k])||a==='arsa'&&Object.keys(S.ar).length||a==='giysi'&&Object.keys(S.gar).length||a==='kur'&&S.bl[k]||a==='insa'&&(k==='maden'?dagVar():k==='atolye'?S.bl.takici:S.ks.b[k])||a==='cark'&&S.ca===today())S.gp=g[3]}
/* seviye ödülü: altın, inci, hediye ve dolu bir su deposu */
function seviyeVer(l){const h=seviyeHediye(l);S.coin+=seviyeAltin(l);S.inci+=seviyeInci(l);S.gub+=h.gub;S.ol.n+=h.yem;if(h.sus)S.env[h.sus]=(S.env[h.sus]||0)+1;if(h.mola)for(const k of['x','a'])S.bo[k]=Math.max(now(),S.bo[k])+h.mola*DK;S.su=suCap();ups.push(l)}
const ups=[];function xp(n){if(S.bo.x>now())n=Math.round(n*1.5);if(kazanc('okul'))n=Math.floor(n*1.05+Math.random());S.xp+=n;while(S.xp>=need(S.lv)){S.xp-=need(S.lv);if(S.lv<SON_LV){S.lv++;if(S.lv>=YENI_LV&&yeniYer(S,S.lv))degisti()}else S.tur=(S.tur||0)+1;seviyeVer(derece(S))}if(ups.length)setTimeout(levelUp,350)}
const ripe=p=>p&&now()>=p.e;
function avail(k){if(k==='yem')return false;if(CEVHER[k])return cevherAcik(k);if(CR[k])return S.lv>=CR[k].lv;const r=RC[k];if(r)return S.lv>=r.lv&&dostTarif(k)&&!!S.bl[r.b]&&Object.keys(r.in).every(avail);if(FISH[k])return S.lv>=FISH[k]&&(S.st.balik||0)>0;return Object.keys(GR).some(g=>GR[g].out===k&&S.an[g]?.length)}
const avs=()=>Object.keys(IT).filter(avail);
/* başkalarının isteyebileceği ürünler: takı ancak elde varsa ya da cevheri yetiyorsa, bir seferde bir çeşit istenir */
const takiMi=k=>RC[k]?.b==='takici',istenir=()=>{const A=avs(),T=A.filter(k=>takiMi(k)&&(have(k)||can(RC[k].in))),t=T.length&&Math.random()<.5?pick(T):'';return A.filter(k=>!takiMi(k)||k===t)};
/* ambarda en çok birikenlerden biri; birikmiş bir şey yoksa null. Sipariş ve tekne bunları daha sık ister ki elde kalmasın */
const bolSec=A=>{const B=A.filter(k=>have(k)>=12).sort((a,b)=>have(b)-have(a)).slice(0,6);return B.length?pick(B):null},hamAdet=(az=1)=>rint(az,Math.max(az,Math.min(6,2+(S.lv/6|0))));
function newOrder(){const A=istenir(),n=Math.min(A.length,1+(Math.random()*Math.min(3,1+S.lv/3)|0)),w={};let v=0,vy=0;
 for(let i=0;i<n;i++){const B=A.filter(k=>!w[k]).sort((a,b)=>val(a)-val(b)),bk=Math.random()<.35?bolSec(B):null,k=bk||(Math.random()<.45?B[Math.max(0,B.length-1-(Math.random()*7|0))]:pick(B)),q=RC[k]?1+(Math.random()*(S.lv>6?2:1.3)|0):CR[k]?2+(Math.random()*(3+S.lv/3)|0):hamAdet(bk?3:1);w[k]=q;v+=q*val(k);vy+=q*sFiy(k)}
 const used=S.orders.map(o=>o.f);let f;do f=Math.random()*8|0;while(used.includes(f));return{f,w,c:Math.round(vy*1.5+6),x:Math.round(v/9)+3}}
const nOrd=()=>S.lv>=8?5:S.lv>=4?4:3;
function refill(){let ch=0;if(uretBekle())return ch;while(S.orders.length<nOrd()){S.orders.push(S.orders.length||S.nord>3?newOrder():{f:0,w:{bugday:4},c:36,x:8});ch=1}S.orders=S.orders.map(o=>o.at&&now()>=o.at?(ch=1,newOrder()):o);
 if(S.lv>=5){const t=S.te;if(!t||t.at&&now()>=t.at){newBoat();ch=1}else if(t.cr&&now()>=t.end){S.te={at:now()+20*DK};ch=1}}return ch}
const can=w=>Object.entries(w).every(([k,n])=>have(k)>=n);
const crate=c=>have(c.k)>=c.n;
function newBoat(){const A=istenir().sort((a,b)=>val(a)-val(b)),K=[];while(K.length<Math.min(3,A.length)){const k=Math.random()<.3&&bolSec(A)||(Math.random()<.5?A[Math.max(0,A.length-1-(Math.random()*9|0))]:pick(A));if(!K.includes(k))K.push(k)}
 const cr=[];for(const k of K){const n=RC[k]?rint(1,2):CR[k]?rint(4,6+(S.lv/3|0)):hamAdet(2);for(let i=0;i<(S.lv>=9?3:2);i++)cr.push({k,n,d:0,c:Math.round(n*sFiy(k)*1.6+8),x:Math.round(n*val(k)/8)+3})}S.te={cr,end:now()+14*SA};boatT=performance.now()}
function plant(i,k){const c=CR[k];if(S.coin<c.c)return bad('Bu tohum için altının yetmiyor. Buğday bedava!');S.coin-=c.c;const t=now();S.plots[i]={c:k,s:t,e:t+c.t,w:0};snd('ek');ev('ek:'+k);const[x,y]=pc(i);puff(x,y,'#8a5126');dirty();return true}
/* gübreli tarla üçte iki fazla verir: 2 yerine 3, her üç tarladan birinde 4 ürün */
const verim=p=>p.g?p.s%3?3:4:2;
function harvest(i){const p=S.plots[i],vr=verim(p);if(!put(p.c,vr))return false;S.plots[i]=null;const[x,y]=pc(i);fly(p.c,vr,x,y-16);arc(p.c,x,y-16);snd('pop');ev('hasat');xp(CR[p.c].x);if(S.lv>=4&&Math.random()<.1){S.ol.n++;fly('yem',1,x,y-40)}if(Math.random()<.012){S.inci++;fly('inci',1,x,y-40);toast('Toprağın altından bir inci çıktı!')}parcaBul(.015,x,y);dirty();return true}
const drops=(x,y)=>{for(let k=0;k<9;k++)PT.push({x:x+rnd(-20,20),y:y-46+rnd(-8,8),vx:0,vy:rnd(60,110),l:.55,m:.55,c:'#5fc4ec',r:2.4})};
const islat=i=>{const p=S.plots[i],[x,y]=pc(i);p.w=1;p.e-=(p.e-now())*(kazanc('cesme')?.35:.25);drops(x,y);ev('sula')};
function water(i){const p=S.plots[i],[x,y]=pc(i);kzGit(x+34,y+12);if(p.w)return openS('ekin',i);if(!suHarca(1))return suYok();islat(i);snd('su');const n=kapSula(i);toast((n?`${n+1} tarla birden sulandı!`:`Sulandı! ${CR[p.c].n} ${fmt(p.e-now())} sonra hazır.`)+` Depoda ${S.su} su kaldı.`);dirty()}
/* sulama kabı ve orak: dokunulan tarlanın en yakınındakiler de işlenir */
const yakinTarla=(i,n,f)=>{if(!n)return[];const[x,y]=pc(i);return S.plots.map((p,j)=>[p,j]).filter(([p,j])=>j<S.land&&j!==i&&p&&f(p)).map(([,j])=>{const[a,b]=pc(j);return[Math.hypot(a-x,(b-y)*2),j]}).sort((a,b)=>a[0]-b[0]).slice(0,n).map(q=>q[1])};
function kapSula(i){const L=yakinTarla(i,Math.min(S.su,ALN.sulama[aletSev('sulama')]),p=>!p.w&&!ripe(p));suHarca(L.length);L.forEach(islat);if(L.length)snd('coz');return L.length}
function orakBic(i,ok){for(const j of yakinTarla(i,ALN.orak[aletSev('orak')],ripe)){if(!harvest(j))return;ok?.add(j)}}
const incC=(ms,b)=>Math.max(1,Math.ceil(ms/b));
function buyLand(){if(S.land>=NP)return;const s=satilik();if(!s)return bad('Çiftlikte boş yer kalmadı. Yeni bir arazi aç ya da eşyaları taşı.');if(!pay(landC(S.land)))return;const i=S.land,[a,b]=pc0(i);if(s[0]!==a||s[1]!==b)S.yer['t:'+i]=s;else delete S.yer['t:'+i];S.land++;degisti();puff(s[0],s[1],'#74b445');snd('ok');ev('tarla');toast('Yeni tarlan hazır!');dirty()}
/* hayvan kliniği onarılınca yemle beslenen hayvanlar daha çabuk ürün verir */
const anSure=(g,s=S)=>Math.round(GR[g].t*(GR[g].feed&&kazanc('klinik',s)?.9:1));
function tend(g){const d=GR[g],A=S.an[g]||[];if(S.lv<d.lv&&!A.length)return bad(`${d.n} ${d.lv}. seviyede açılır.`);if(!A.length)return openS('shop',0);{const[x,y]=d.pen?pos('p:'+g):unit(g,0);kzGit(x-(d.pen?70:30),y+(d.pen?46:12))}
 let got=0,fed=0,hungry=0,full=0;A.forEach((a,i)=>{const[x,y]=unit(g,i);if(a.e&&now()>=a.e){if(total()+d.q>S.cap){full=1;return}put(d.out,d.q);fly(d.out,d.q,x,y-30);arc(d.out,x,y-30);a.e=d.feed?0:now()+anSure(g);if(d.pen&&S.bl.gubrelik)S.tg=Math.min(TG_M,S.tg+TGB[cins(g)]);xp(d.x);ev('topla:'+d.out,d.q);got=1}});
 if(d.feed)A.forEach((a,i)=>{if(a.e)return;const[k,n]=d.feed;if(have(k)>=n){take(k,n);a.e=now()+anSure(g);fed=1;const[x,y]=unit(g,i);heart(x,y-30)}else hungry=1});
 A.forEach((a,i)=>{const r=RT[g]?.[i];if(r&&(got||fed))r.b=.35});
 if(full)bad(DOLU);else if(got||fed)(snd(got?'pop':'ek'),HS[cins(g)]&&setTimeout(()=>hayvan(g),got?90:0));else if(hungry)bad(`Yem yok: her ${kc(d.n)} ${d.feed[1]} ${kc(IT[d.feed[0]][0])} yer.`);else{const m=Math.min(...A.map(a=>a.e));if(HS[cins(g)])hayvan(g);toast(`${IT[d.out][0]}: ${fmt(m-now())} kaldı`)}dirty()}
function buyAn(g){const d=GR[g],A=S.an[g]??=[];if(A.length>=hakki(g,S.lv)||S.lv<d.lv)return;const ilk=d.pen&&!A.length&&_yeniK.has('p:'+g);if(ilk){if(S.coin>=d.c&&!agilYer(S,g))return bad(YER_YOK)}else{const k=d.pen?'p:'+g:`u:${g}:0`;if(yerYok(k)&&!(yeniYer(S)&&!yerYok(k)))return bad(YER_YOK)}let ek=0;if(d.at&&A.length>=3&&!(ek=yanYer(S,g,A.length)))return bad(YER_YOK);if(!pay(d.c*(1+A.length)))return;if(ek)yerYaz(S,yap(`u:${g}:${A.length}`,...ek));A.push({e:d.feed?0:now()+anSure(g)});snd('ok');if(HS[cins(g)])setTimeout(()=>hayvan(g),250);degisti();ev('al:'+g);toast(d.feed?`Hoş geldin ${kc(d.n)}! Yemi için ağıla dokun.`:`${d.n} yerini aldı.`);const[x,y]=unit(g,A.length-1);puff(x,y,'#fff');if(ilk&&evde())go(x,y-30);dirty()}
function buyPet(k){const p=PET[k];if(S.pet[k]||S.lv<p.lv||!pay(p.c))return;S.pet[k]=1;snd('ok');setTimeout(()=>hayvan(k),250);ev('al:'+k);toast(`${p.s} çiftliğe geldi! Dokunup sevebilirsin.`);dirty()}
const YER_YOK='Çiftlikte boş yer kalmadı. Yeni bir arazi aç ya da eşyaları taşı.';
function build(b){const d=BI[b];if(S.bl[b]||S.lv<d.lv)return;if(d.es&&!S.bl[d.es])return bad(`Önce ${kc(BI[d.es].n)} kurulmalı.`);if(yerYok('b:'+b)&&!(yeniYer(S)&&!yerYok('b:'+b)))return bad(YER_YOK);if(!pay(d.c))return;S.bl[b]={s:3,q:[]};degisti();const[x,y]=pos(BK(b));closeS();go(x,y-20,1);for(let i=0;i<4;i++)puff(x-50+i*30,y-10,'#e6cb98');snd('lv');ev('kur:'+b);if(b==='takici')ev('insa:atolye');xp(10);toast(`${d.n} kuruldu! Dokunup üretime başla.`);dirty()}
/* atölye ya da gübrelik işi, simgesi ve adı */
const TRF=r=>RC[r]||GBT[r],isIk=r=>GBT[r]?'gubre':r;
const doneQ=b=>S.bl[b]?S.bl[b].q.filter(c=>now()>=c.e):[],waitQ=b=>S.bl[b]?S.bl[b].q.filter(c=>now()<c.e):[];
/* ustalık: toplanan her ürün sayılır, yeni yıldızlar tek pencerede kutlanır */
let usYeni=[];const usEkle=r=>{const e=uYil(r);S.us[r]=(S.us[r]||0)+1;if(uYil(r)>e)usYeni.push(r)};
const usNe=n=>n>2?'%20 daha çabuk, %20 daha pahalı':n>1?'%10 daha çabuk, %10 daha pahalı':'%10 daha çabuk';
function usKutla(){if(!usYeni.length)return;const L=[...new Set(usYeni)];usYeni=[];snd('lv');modal('yildiz','Ustalık yıldızı!',L.length>1?'Bu ürünlerde ustalaştın.':'Bu üründe ustalaştın.',L.map(r=>`<li>${ic(r,56)}<span>${IT[r][0]}<br><b>${'★'.repeat(uYil(r))}</b> ${usNe(uYil(r))}</span></li>`).join(''))}
/* bir binanın hazırları ambara: [toplanan, ambar doldu mu] */
function binaTopla(b){const B=S.bl[b],[x,y]=pos(BK(b));let n=0,full=0;B.q=B.q.filter(c=>{if(now()<c.e)return true;if(GBT[c.r]){const q=GBT[c.r];S.gub+=q.g;xp(q.x);ev('pisir:gubre');fly('gubre',q.g,x-20+n*16,y-70-n*14);n++;return false}if(c.r==='yem'){S.ol.n+=4;xp(RC.yem.x);ev('pisir:yem');fly('yem',4,x-20+n*16,y-70-n*14);n++;return false}if(total()>=S.cap){full=1;return true}put(c.r,1);usEkle(c.r);xp(RC[c.r].x);ev('pisir:'+c.r);if(takiMi(c.r))ev('taki');fly(c.r,1,x-20+n*16,y-70-n*14);arc(c.r,x-10,y-60);n++;return false});return[n,full]}
function collect(b){const[x,y]=pos(BK(b));kzGit(x+20,y+22);const[n,full]=binaTopla(b);if(n)snd('ok');if(full)bad(DOLU);dirty();usKutla();return n}
/* "Hepsini topla": açık binadan başlayıp hazır ürünü olan bütün binaları toplar */
function hepsiTopla(b){const[x,y]=pos(BK(b));kzGit(x+20,y+22);let n=0,bn=0,full=0;for(const k of[b,...Object.keys(S.bl).filter(k=>k!==b)]){if(!doneQ(k).length)continue;const[m,f]=binaTopla(k);n+=m;bn+=m?1:0;full||=f}if(n)snd('ok');if(full)bad(DOLU);else if(bn>1)toast(`${bn} binadan ${n} ürün toplandı.`);dirty();usKutla();return n}
/* yel değirmeni onarılınca un, şeker ve yağ daha çabuk olur */
/* tencere ve köy fırını yemeklerin süresini kısaltır */
const sureR=r=>Math.round(TRF(r).t*(TRF(r).b==='degirmen'&&kazanc('degirmen')?2/3:1)*(yemekMi(r)?aletKat('tencere')*(kazanc('firin')?.9:1):1)*US_H[uYil(r)]);
function produce(r,b=TRF(r).b){const o=TRF(r),B=S.bl[b];if(!B||S.lv<o.lv||!dostTarif(r))return;/* biten ürün toplanana kadar yerini tutar */if(B.q.length>=B.s)return bad(doneQ(b).length?'Yer kalmadı. Önce hazır olanları topla.':'Sıra dolu. Biraz bekle ya da yeni yer aç.');if(!can(o.in))return bad('Malzeme eksik.');if(o.tg>S.tg)return bad('Taze gübre eksik. Hayvanların ürününü topladıkça birikir.');sirayaKoy(r,b);snd('ek');dirty()}
function sirayaKoy(r,b=TRF(r).b){const o=TRF(r),B=S.bl[b];if(o.tg)S.tg-=o.tg;for(const k in o.in)take(k,o.in[k]);const s=Math.max(now(),...B.q.map(c=>c.e));B.q.push({r,s,e:s+sureR(r),i:yeniKimlik()})}
/* "Doldur": boş yerleri malzeme yettiğince aynı işle doldurur */
const doldurN=(r,b=TRF(r).b)=>{const o=TRF(r),B=S.bl[b];return!B||S.lv<o.lv||!dostTarif(r)?0:Math.max(0,Math.min(B.s-B.q.length,o.tg?Math.floor(S.tg/o.tg):99,...Object.entries(o.in).map(([k,n])=>Math.floor(have(k)/n))))};
function doldurSira(r,b){const n=doldurN(r,b);if(!n)return produce(r,b);for(let i=0;i<n;i++)sirayaKoy(r,b);snd('ek');toast(`${n} ${kc(TRF(r).n||IT[r][0])} sıraya girdi.`);dirty()}
function rush(b){const q=waitQ(b);if(!q.length)return;const c=q[0],d=c.e-now(),k=incC(d,10*DK);if(!payI(k))return;c.e=now();for(const z of q.slice(1)){z.s-=d;z.e-=d}snd('para');dirty()}
function deliver(i){const o=S.orders[i];if(!o||o.at||!can(o.w))return;for(const k in o.w)take(k,o.w[k]);const kz=artis(Math.round(o.c*aletKat('terazi')));earn(kz);S.orders[i]={at:now()+20*SN};S.nord++;dostArt(S,o.f,2);xp(o.x);ev('siparis');snd('para');truck=performance.now();fly('para',kz,640,1180);toast(`${FO[o.f][0]} teşekkür etti: ${nf(kz)} altın`);dirty()}
function fill(i){const t=S.te,c=t?.cr?.[i];if(!c||c.d||!crate(c))return;take(c.k,c.n);c.d=1;c.c=artis(c.c);earn(c.c);xp(c.x);ev('sandik');snd('para');fly('para',c.c,1085,180);if(t.cr.every(c=>c.d)){const b=Math.round(t.cr.reduce((a,c)=>a+c.c,0)*.25);earn(b);S.inci+=2;S.te={at:now()+25*DK};boatT=performance.now();ev('tekne');snd('duduk');closeS();go(1040,260);modal('tekne','Tekne doldu!','Kaptan çok memnun, limana doğru yola çıktı.',`<li>${ic('para',56)}${nf(b)} altın</li><li>${ic('inci',56)}2 inci</li>`)}dirty()}
/* tezgâh: fiyat arttıkça müşteri daha geç gelir, satış oyun kapalıyken de sürer. 1,5 kat yaklaşık bir saat, 2 kat yarım gün bekletir: sipariş (1,5) ve tekne (1,6) boşa çıkmasın */
const sellT=(k,n,c)=>{const r=c/(n*sFiy(k));return(1.5+3*Math.random())*DK*(r<=1?r:r**7)};
function putStall(i,k,n,c){if(S.tz[i]||have(k)<n||n<1)return;take(k,n);S.tz[i]={k,n,c,e:now()+sellT(k,n,c),f:Math.random()*8|0};snd('ok');ev('tezgah');toast(`${n} ${kc(IT[k][0])} tezgâhta. Müşteri bekleniyor.`);dirty()}
function grab(i){const z=S.tz[i];if(!z||now()<z.e)return;S.tz[i]=null;earn(z.c);say('tezgah',1);xp(2+Math.round(z.c/40));snd('para');{const[x,y]=pos('tezgah');fly('para',z.c,x,y-60)}toast(`${FO[z.f][0]} aldı: ${nf(z.c)} altın`);dirty()}
function unstall(i){const z=S.tz[i];if(!z||now()>=z.e)return;if(!put(z.k,z.n))return;S.tz[i]=null;snd('ek');dirty()}
const today=()=>{const d=new Date();return`${d.getFullYear()}-${d.getMonth()+1}-${d.getDate()}`};
const notT=k=>typeof k==='number'?NOT[k]:Object.hasOwn(OZEL,k)?OZEL[k]:'';
function nextNote(){const d=new Date(),k=`${d.getMonth()+1}-${d.getDate()}`;if(OZEL[k])return k;return S.notes.filter(q=>typeof q[1]==='number').length%NOT.length}
const letter=k=>`<div class="mek">${notT(k)}<b>Hüseyin</b></div>`;
function gift(){if(S.gift.d===today())return openS('mail');const y=new Date();y.setDate(y.getDate()-1);S.gift.n=S.gift.d===`${y.getFullYear()}-${y.getMonth()+1}-${y.getDate()}`?S.gift.n%7+1:1;S.gift.d=today();const k=nextNote();S.notes.push([today(),k]);const c=25+S.gift.n*15+S.lv*5+S.lv*S.lv,i=S.gift.n===7?3:S.gift.n>=3?1:0;S.coin+=c;S.inci+=i;snd('lv');flush();modal('mektup','Sana bir not var',letter(k),`<li>${ic('para',50)}<b>${nf(c)} altın</b></li>${i?`<li>${ic('inci',50)}<b>${i} inci</b></li>`:''}`,'Kalbime koydum');dirty()}
function love(k){const p=RT.pet[k],ad=k==='kedi'?'Pamuk':PET[k].s;for(const d of[[0,-26],[8,-20],[-8,-22]])heart(p.x+d[0],p.y+d[1]);hayvan(k);p.wait=2.5;p.b=.35;ev('sev');if(now()-(S.sev[k]||0)>10*DK){S.sev[k]=now();const c=5+S.lv;S.coin+=c;fly('para',c,p.x,p.y-34);toast(`${ad} çok sevindi ve ${c} altın buldu!`)}else toast({kedi:'Pamuk sevildiğine bayıldı.',kopek:'Karabaş kuyruk sallıyor!',tavsan:'Ponçik zıplıyor!',kuzu:'Pamukçuk sana sokuldu.',tospik:'Tospik ağır ağır gülümsedi.'}[k]);dirty()}
/* misafirler */
let GU=[],guT=12;const DURF=[[128,62],[48,74],[-24,56]],dur=i=>{const[x,y]=pos('ev');return[x+DURF[i][0],y+DURF[i][1]]},gyol=()=>[[984,1188],[984,pos('ev')[1]+59]];
function newGuest(){const yer=DURF.map((_,i)=>i).filter(i=>!GU.some(g=>g.i===i));if(!yer.length||S.lv<3)return;const L1=avs().filter(have),A=L1.length&&Math.random()<.75?L1:istenir(),k=pick(A);if(!k)return;const m=have(k),n=RC[k]?1:rint(1,Math.max(1,Math.min(4,m||3))),used=GU.map(g=>g.f);let f;do f=Math.random()*8|0;while(used.includes(f));
 GU.push({f,k,n,c:Math.max(3,Math.round(n*sFiy(k)*rnd(1.15,1.7))),i:pick(yer),x:725,y:1210,yol:gyol(),go:1,fx:1,b:0,sab:150})}
function sellGuest(g){if(have(g.k)<g.n)return bad(`Ambarda ${g.n} ${kc(IT[g.k][0])} yok.`);take(g.k,g.n);g.c=artis(g.c);earn(g.c);xp(3+Math.round(g.c/25));dostArt(S,g.f,1);ev('misafir');snd('para');fly('para',g.c,g.x,g.y-60);heart(g.x,g.y-60);leave(g);toast(`${FO[g.f][0]}: Eline sağlık!`);dirty()}
const leave=g=>{g.git=1;g.yol=[...gyol().reverse(),[1249,1212]]};
/* ---------- Karakter, çarşı, arazi ---------- */
const fiyat=(t,k)=>DOLAP[t][k][FI[t]],sev=(t,k)=>DOLAP[t][k][FI[t]+1],benim=(t,k)=>!fiyat(t,k)||!!S.gar[t+':'+k];
const krDegis=()=>{for(const k in SP)if(k.startsWith('kz')||/^ic(karakter)§?$/.test(k))delete SP[k];delete _u.karakter};
function giy(t,k){S.kr[t]=k;krDegis();snd('ok');heart(kz.x,kz.y-70);dirty()}
function giysiAl(t,k){if(benim(t,k))return giy(t,k);if(S.lv<sev(t,k)||!pay(fiyat(t,k)))return;S.gar[t+':'+k]=1;ev('giysi');xp(8);giy(t,k);toast(`${DOLAP[t][k][0]} artık senin, çok yakıştı!`)}
/* market: her gün başka ürünler */
function market(){if(S.mk.d===today())return;S.mk={d:today(),s:{}};const A=avs().filter(k=>!RC[k]&&!FISH[k]).sort(()=>Math.random()-.5).slice(0,6),B=avs().filter(k=>RC[k]&&val(k)<500&&!takiMi(k)).sort(()=>Math.random()-.5).slice(0,2);for(const k of[...A,...B])S.mk.s[k]=RC[k]?2:rint(4,9);save()}
const mkF=k=>Math.ceil(val(k)*1.6);
function mkAl(k){if(!(S.mk.s[k]>0)||total()+1>S.cap&&!bad(DOLU))return;if(!pay(mkF(k)))return;put(k,1);S.mk.s[k]--;snd('para');dirty()}
const YEMF=[[1,20],[5,85]],/* gübrenin getirisi en değerli ekinin 1,33 katıdır; çarşıda 1,2 katına satılır ki gübrelik işe yarasın */GUBF=()=>Math.max(60,Math.round(Math.max(...Object.keys(CR).filter(k=>CR[k].lv<=S.lv).map(val))*.12)*10);
function yemAl(n,c){if(!pay(c))return;S.ol.n+=n;snd('para');toast(`${n} olta yemi aldın.`);dirty()}
function gubAl(){if(!pay(GUBF()))return;S.gub++;snd('para');dirty()}
/* gübre süreye dokunmaz, tarlanın verimini artırır; her ekime bir kez */
function gubrele(i){const p=S.plots[i];if(!p||p.g||ripe(p)||S.gub<1)return;S.gub--;p.g=1;const[x,y]=pc(i);puff(x,y-10,'#a5dd5e');puff(x,y-10,'#7fd05a');snd('ok');dirty()}
/* gübreyi en değerli ekinlerden başlayarak her tarlaya bir tane serper */
const serpT=()=>{const L=[];for(let i=0;i<S.land;i++){const p=S.plots[i];if(p&&!p.g&&!ripe(p))L.push(i)}return L.sort((a,b)=>val(S.plots[b].c)-val(S.plots[a].c)||a-b).slice(0,S.gub)};
function gubreSerp(){const L=serpT();if(!L.length)return;for(const i of L){const p=S.plots[i],[x,y]=pc(i);S.gub--;p.g=1;puff(x,y-10,'#a5dd5e');puff(x,y-10,'#7fd05a')}snd('ok');toast(`${L.length} tarla gübrelendi, daha çok ürün verecek.`);dirty()}
/* mola fiyatı satışlarla birlikte büyür */
const molaF=i=>{const f=Math.max(0,S.lv-KAFE[i][4]);return Math.round(KAFE[i][3]*(1+f/2+f*f/40)/10)*10};
function mola(i){const[ik,n,a,,l,t,dk]=KAFE[i];if(S.lv<l||!pay(molaF(i)))return;S.bo[t]=Math.max(now(),S.bo[t])+dk*DK;ev('mola');snd('ok');heart(kz.x,kz.y-70);toast(`${n} iyi geldi! ${a}.`);dirty()}
function arsaAl(k){const a=AR[k];if(S.ar[k]||S.lv<a[1]||!pay(a[2]))return;S.ar[k]=1;if(k==='guney'&&!Object.keys(S.yer).some(q=>/^u:.*[012]$/.test(q)))bahceDuz(S);yeniYer(S);ev('arsa');snd('lv');closeS();mkGround();degisti();const[x,y,w,h]=a[3];for(let i=0;i<24;i++)puff(x+Math.random()*w,y+Math.random()*h,'#7cc44e');xp(40);dirty();modal('arazi',`${a[0]} açıldı!`,'Tarla, atölye, ağıl ya da süslerini buraya taşıyabilirsin.','')}
/* ---------- Günlük işler, sürpriz sandık ---------- */
const GUNP={ek:['tarlaya tohum ek','tarla',1,l=>8+(l>>1)],hasat:['tarla hasat et','bugday',1,l=>10+l],siparis:['sipariş teslim et','n_ord',1,()=>3],sula:['ekin sula','su',1,l=>6+(l>>1)],topla:['hayvan ya da ağaç ürünü topla','yumurta',2,l=>5+(l>>1)],pisir:['atölyede ürün yap','ekmek',2,l=>Math.min(8,3+(l>>2))],sev:['hayvan sev','a_kedi',1,()=>3],misafir:['misafire satış yap','yz2',3,()=>2],tezgah:['tezgâha ürün koy','tezgah',3,()=>2],balik:['balık tut','sazan',4,()=>2],sandik:['tekne sandığı doldur','sandik',5,()=>2]};
/* iki telefonun günü gece yarısı ya da saat farkıyla ayrılırsa günün işleri gidip gelmesin */
const gunNo=d=>{const[y,a,g]=String(d).split('-').map(Number);return g?Date.UTC(y,a-1,g)/864e5:0};
function gunluk(){const fark=gunNo(today())-gunNo(S.gun.d);if(fark===0||fark===-1||uretBekle())return;const K=Object.keys(GUNP).filter(k=>S.lv>=GUNP[k][2]).sort(()=>Math.random()-.5).slice(0,3);S.gun={d:today(),g:K.map(k=>({k,n:GUNP[k][3](S.lv),p:0,o:0})),b:0};save()}
const gunO=()=>80+S.lv*30+S.lv*S.lv*3;
function gunAl(i){const q=S.gun.g[i];if(!q||q.o||q.p<q.n)return;q.o=1;S.coin+=gunO();xp(8+S.lv);snd('para');toast(`${nf(gunO())} altın kazandın!`);dirty()}
function gunBonus(){if(S.gun.b||S.gun.g.length<3||S.gun.g.some(q=>!q.o))return;S.gun.b=1;S.inci+=3;S.gub+=2;snd('lv');modal('hazine','Bugünün işleri bitti!','Harikasın, dinlenmeyi hak ettin.',`<li>${ic('inci',56)}3 inci</li><li>${ic('gubre',56)}2 gübre</li>`);dirty()}
/* ---------- Haftalık ortak hedef ---------- */
const haftaD=(d=new Date())=>{const p=new Date(d.getFullYear(),d.getMonth(),d.getDate()-(d.getDay()+6)%7);return`${p.getFullYear()}-${p.getMonth()+1}-${p.getDate()}`};
/* aynı hafta, seviye ve ürünlerle her telefonda aynı hedef çıkar */
function haftaUret(d,lv,urunler){const no=Math.round((gunNo(d)-4)/7);let s=no*7919+lv*31+7;const r=()=>(s=s*16807%2147483647)/2147483647;for(let i=0;i<5;i++)r();
 const A=urunler.filter(k=>!FISH[k]).sort((a,b)=>val(b)-val(a)||(a<b?-1:1)),ust=Math.max(1,Math.ceil(A.length*.4)),w={},pay1=(900+lv*lv*66)/3;
 while(Object.keys(w).length<Math.min(3,A.length)){const n=Object.keys(w).length,k=A[Math.floor(r()*(n<2?ust:A.length))];if(w[k]&&n<2&&n>=ust){const z=A.find(q=>!w[q]);w[z]=1;continue}w[k]=1}
 for(const k in w)w[k]=RC[k]?Math.max(3,Math.min(20,Math.floor(10*SA/RC[k].t),Math.round(pay1/val(k)))):Math.max(6,Math.min(60,Math.round(pay1/val(k))));
 return{d,h:(no%HAFTA.length+HAFTA.length)%HAFTA.length,w,p:{1:{},2:{}},o:0}}
let hz=null,hzT=45;
function hazineKoy(){hzT=60;if(duz||placing||sheet||acik())return;const L=nesne();for(let i=0;i<40;i++){const x=Math.round(cx+rnd(-150,150)),y=Math.round(cy+rnd(-120,180));if([[0,0],[-46,0],[46,0],[0,-30],[0,30]].every(([a,b])=>bos('d',x+a,y+b,null,S,'bank',L))&&!petAt(x,y)&&Math.hypot(x-kz.x,y-kz.y)>50){hz={x,y};puff(x,y-10,'#ffd65e');return}}hzT=12}
function hazineAc(){const{x,y}=hz;hz=null;hzT=rnd(420,840);const l=S.lv,q=Math.random();let i,n,t;if(q<.5){n=Math.round(40+l*18+l*l*1.5)+rint(0,40);S.coin+=n;i='para';t=`${nf(n)} altın`}else if(q<.68){n=q<.62?1:2;S.inci+=n;i='inci';t=`${n} inci`}else if(q<.8){n=2;S.gub+=2;i='gubre';t='2 gübre'}else if(q<.9&&l>=4){n=4;S.ol.n+=4;i='yem';t='4 olta yemi'}else{const K=avs().filter(k=>val(k)<200),k=pick(K);n=Math.min(3,Math.max(1,S.cap-total()));S.store[k]=have(k)+n;i=k;t=`${n} ${kc(IT[k][0])}`}for(let j=0;j<4;j++)puff(x,y-16,['#ffd65e','#fff','#ff9fb6','#8fdcec'][j]);fly(i,n,x,y-40);snd('ok');toast(`Sürpriz sandıktan ${t} çıktı!`);dirty()}
