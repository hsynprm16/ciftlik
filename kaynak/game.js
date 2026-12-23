/* ---------- Kayıt ---------- */
const KEY='ciftlik1',NP=36,NP1=20;let S,okSave=true,_sv;
const need=l=>Math.round(18*l**1.7*(l>6?1+(l-6)*.3:1)),landC=n=>Math.round((30*(n-5)**1.35)/10)*10,capC=()=>Math.round(100*(Math.max(0,S.cap-80)/30+1)**1.3/10)*10,slotC=b=>[300,600,1000,1600][S.bl[b].s-3]||0,tzC=()=>[250,500,900,1500][S.tz.length-4]||0;
const pc=i=>{const b=i>=NP1,j=b?i-NP1:i,x=j%4,y=j/4|0;return b?[FX2+(x-y)*TW,FY2+(x+y+1)*TH]:[FX+(x-y)*TW,FY+(x+y+1)*TH]};
const FX=721,FY=760,FX2=520,FY2=1300,TW=42,TH=22,W=2000,H=1660;
const now=()=>Date.now();
const fresh=()=>({v:1,u:2,ts:0,name:"Ahsen'in Çiftliği",coin:60,inci:3,xp:0,lv:1,store:{bugday:3},cap:80,land:6,
 plots:Array.from({length:NP},(_,i)=>i<3?{c:'bugday',s:0,e:1,w:1}:null),an:{},bl:{mutfak:{s:3,q:[]},firin:{s:3,q:[]}},orders:[],tz:[null,null,null,null],te:null,ol:{n:5,t:0},ca:'',pet:{},env:{},st:{},ac:{},
 decor:[{k:'lale',x:548,y:752},{k:'lale',x:868,y:768},{k:'kalpcali',x:880,y:930},{k:'bank',x:500,y:940}],gd:{},gi:'e0',gp:0,nord:0,gift:{d:'',n:0},sev:{},yeni:0,set:{snd:1,night:1,kar:1}});
const num=(v,d=0,m=1e15)=>Number.isFinite(+v)?Math.min(m,Math.max(0,+v)):d,arr=a=>Array.isArray(a)?a:[],obj=o=>o&&typeof o==='object'&&!Array.isArray(o)?o:{};
/* Kayıt temizliği ve eski sürümden geçiş: hiçbir ürün, hayvan, altın kaybolmaz */
function clean(o){const f=fresh();if(!o||typeof o!=='object'||o.v!==1)return f;const old=!(o.u>=2);
 for(const k of['ts','coin','xp','gp','inci','nord'])f[k]=num(o[k],f[k]);
 f.lv=Math.max(1,num(o.lv,1,99)|0);f.cap=Math.max(80,num(o.cap,80,9000)+(old?20:0));f.land=Math.max(6,num(o.land,6,NP)|0);f.name=String(o.name||f.name).slice(0,24);
 f.store={};for(const k in IT)if(o.store?.[k]>0)f.store[k]=num(o.store[k])|0;
 f.plots=f.plots.map((_,i)=>{const p=o.plots?.[i];return p&&CR[p.c]&&i<f.land?{c:p.c,s:num(p.s),e:num(p.e),w:p.w?1:0}:null});
 for(const g in GR)if(Array.isArray(o.an?.[g]))f.an[g]=o.an[g].slice(0,GR[g].max).map(a=>({e:num(a?.e)}));
 for(const b in BI){const q=o.bl?.[b];if(q)f.bl[b]={s:Math.min(7,Math.max(3,num(q.s,3)|0)),q:arr(q.q).filter(c=>RC[c?.r]?.b===b).slice(0,16).map(c=>({r:c.r,s:num(c.s),e:num(c.e)}))};else if(old&&f.lv>=BI[b].lv)f.bl[b]={s:3,q:[]}}
 if(old){if(num(o.slots)>2){f.bl.mutfak.s=4;f.bl.firin.s=4}for(const c of arr(o.cook))if(RC[c?.r]){const b=RC[c.r].b;(f.bl[b]??={s:3,q:[]}).q.push({r:c.r,s:num(c.s),e:num(c.e)})}for(const b in f.bl)f.bl[b].q.sort((a,b)=>a.e-b.e)}
 f.orders=arr(o.orders).slice(0,6).map(q=>q?.at?{at:num(q.at)}:{f:num(q?.f,0,7)|0,w:want(q?.w),c:num(q?.c),x:num(q?.x)}).filter(q=>q.at||Object.keys(q.w).length);
 if(!old){f.tz=arr(o.tz).slice(0,8).map(z=>z&&IT[z.k]?{k:z.k,n:Math.max(1,num(z.n)|0),c:num(z.c),e:num(z.e),f:num(z.f,0,7)|0}:null);while(f.tz.length<4)f.tz.push(null);
  const t=o.te;if(t?.at)f.te={at:num(t.at)};else if(t&&Array.isArray(t.cr)){const cr=t.cr.filter(c=>IT[c?.k]).slice(0,9).map(c=>({k:c.k,n:Math.max(1,num(c.n)|0),d:c.d?1:0,c:num(c.c),x:num(c.x)}));if(cr.length)f.te={cr,end:num(t.end)}}
  f.ol={n:num(o.ol?.n,5,5)|0,t:num(o.ol?.t)};f.ca=String(o.ca||'').slice(0,12);for(const k in PET)if(o.pet?.[k])f.pet[k]=1;for(const k in DE)if(o.env?.[k]>0)f.env[k]=num(o.env[k],0,99)|0;
  for(const[k]of AC){f.st[k]=num(o.st?.[k]);f.ac[k]=num(o.ac?.[k],0,3)|0}for(const g of GO)if(o.gd?.[g[0]])f.gd[g[0]]=1;f.gi=GO.some(g=>g[0]===o.gi)||o.gi==='son'?o.gi:'';f.yeni=o.yeni?1:0;for(const k in obj(o.sev))if(k==='kedi'||PET[k])f.sev[k]=num(o.sev[k])}
 else{const g=num(o.goal)|0;for(let i=0;i<Math.min(21,g);i++)f.gd['e'+i]=1;f.gi=g<21?'e'+g:'';f.nord=g;f.sev={kedi:num(o.cat)};f.inci=5;f.yeni=1}
 f.decor=arr(o.decor).filter(d=>DE[d?.k]).slice(0,160).map(d=>({k:d.k,x:num(d.x,700,W),y:num(d.y,1100,H)}));
 f.gift={d:String(o.gift?.d||'').slice(0,12),n:num(o.gift?.n)|0};f.set={snd:o.set?.snd===0?0:1,night:o.set?.night===0?0:1,kar:o.set?.kar===0?0:1};
 if(old)yerles(f);if(!f.gi)f.gi=sonraki(f);return f}
const want=w=>Object.fromEntries(Object.entries(obj(w)).filter(([k])=>IT[k]).map(([k,v])=>[k,Math.max(1,num(v)|0)]));
/* Yeni binaların altında kalan süsleri en yakın boş yere taşı, yer yoksa depoya koy */
function yerles(f){const D0=f.decor;f.decor=[];for(const d of D0){let b=null;if(free(d.x,d.y,null,f.decor))b=d;else{let m=1e9;for(let x=260;x<1540;x+=20)for(let y=450;y<1540;y+=16){const q=Math.hypot(x-d.x,y-d.y);if(q<m&&q<420&&free(x,y,null,f.decor)){m=q;b={k:d.k,x,y}}}}if(b)f.decor.push(b);else f.env[d.k]=(f.env[d.k]||0)+1}}
function sonraki(f){const g=GO.find(g=>!f.gd[g[0]]&&g[5]<=f.lv)||GO.find(g=>!f.gd[g[0]]&&g[5]<=f.lv+1);return g?g[0]:'son'}
let _yt=0;function flush(){clearTimeout(_sv);_sv=0;S.ts=now();try{const j=JSON.stringify(S);localStorage.setItem(KEY,j);if(now()-_yt>60e3){_yt=now();localStorage.setItem(KEY+'_yedek',j)}okSave=true}catch{okSave=false}}
const save=()=>{_sv||=setTimeout(flush,300)};

/* ---------- Ses ---------- */
let AU;function snd(k){if(!S.set.snd)return;try{AU??=new(window.AudioContext||webkitAudioContext)();if(AU.state==='suspended')AU.resume();const t=AU.currentTime,
 n=(f,d,at=0,v=.12,ty='triangle',f2)=>{const o=AU.createOscillator(),g=AU.createGain();o.type=ty;o.frequency.setValueAtTime(f,t+at);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+at+d);g.gain.setValueAtTime(0,t+at);g.gain.linearRampToValueAtTime(v,t+at+.01);g.gain.exponentialRampToValueAtTime(.001,t+at+d);o.connect(g).connect(AU.destination);o.start(t+at);o.stop(t+at+d+.02)};
 ({pop(){n(420,.12,0,.12,'sine',820)},ek(){n(260,.1,0,.12,'sine',160)},su(){n(900,.12,0,.05,'sine',400);n(1200,.1,.07,.04,'sine',600)},para(){n(988,.1);n(1319,.22,.08)},ok(){[523,659,784].forEach((f,i)=>n(f,.2,i*.08))},lv(){[523,659,784,1047,1319].forEach((f,i)=>n(f,.35,i*.1,.13))},no(){n(200,.14,0,.08)},mir(){for(let i=0;i<9;i++)n(62,.06,i*.06,.13,'sawtooth')},hav(){n(300,.09,0,.12,'square',180);n(320,.09,.16,.12,'square',190)},cip(){n(1800,.05,0,.05,'sine',2400);n(2000,.05,.09,.05,'sine',2600)},tik(){n(1500,.03,0,.05,'square')},duduk(){n(196,.7,0,.09,'sawtooth');n(247,.7,0,.06,'sawtooth')},cup(){n(500,.18,0,.12,'sine',120)},moo(){n(170,.5,0,.1,'sawtooth',120)},mee(){for(let i=0;i<4;i++)n(420,.09,i*.09,.07,'sawtooth',390)},gid(){n(700,.08,0,.08,'square',500);n(720,.12,.1,.08,'square',480)}})[k]?.()}catch{}}

/* ---------- Oyun mantığı ---------- */
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`),nf=n=>Math.floor(n).toLocaleString('tr-TR'),kc=s=>s.toLocaleLowerCase('tr'),rint=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pick=a=>a[Math.random()*a.length|0];
const fmt=ms=>{let s=Math.max(0,Math.ceil(ms/1e3));const h=s/3600|0,m=(s%3600)/60|0;s%=60;return h?`${h} sa${m?` ${m} dk`:''}`:m?`${m} dk${s?` ${s} sn`:''}`:`${s} sn`};
const have=k=>S.store[k]||0,total=()=>Object.values(S.store).reduce((a,b)=>a+b,0),val=k=>IT[k][1];
let _tt;function toast(t){const e=$('toast');e.textContent=t;e.classList.add('on');clearTimeout(_tt);_tt=setTimeout(()=>e.classList.remove('on'),2400)}
const bad=t=>{snd('no');toast(t);return false},DOLU='Ambar dolu. Biraz ürün sat ya da ambarı büyüt.';
function put(k,n){if(total()+n>S.cap)return bad(DOLU);S.store[k]=have(k)+n;return true}
const take=(k,n)=>{S.store[k]=have(k)-n;if(S.store[k]<=0)delete S.store[k]};
const earn=c=>{S.coin+=c;say('kazan',c)},say=(k,n)=>{S.st[k]=(S.st[k]||0)+n};
function pay(c){if(S.coin<c)return bad(`${nf(c-S.coin)} altın daha lazım.`);S.coin-=c;return true}
function payI(c){if(S.inci<c)return bad(`${c-S.inci} inci daha lazım. Seviye, tekne ve başarımlardan inci kazanırsın.`);S.inci-=c;return true}
const goal=()=>GO.find(g=>g[0]===S.gi)||['son','10 sipariş teslim et','siparis',10,500];
function ev(k,n=1){const b=k.split(':')[0];if(AC.some(a=>a[0]===b)&&b!=='tezgah'&&b!=='kazan')say(b,n);const g=goal();if(g[2]===k||g[2]===b)S.gp=Math.min(g[3],S.gp+n)}
/* satın alma görevleri: zaten sahipse tamam say */
function gsync(){const g=goal(),[a,k]=g[2].split(':');if(a==='al'&&(S.an[k]?.length||S.pet[k])||a==='kur'&&S.bl[k]||a==='cark'&&S.ca===today())S.gp=g[3]}
const ups=[];function xp(n){S.xp+=n;while(S.xp>=need(S.lv)){S.xp-=need(S.lv);S.lv++;const c=S.lv*20,i=S.lv%5?1:3;S.coin+=c;S.inci+=i;ups.push([S.lv,c,i])}if(ups.length)setTimeout(levelUp,350)}
const ripe=p=>p&&now()>=p.e;
function avail(k){if(CR[k])return S.lv>=CR[k].lv;const r=RC[k];if(r)return S.lv>=r.lv&&!!S.bl[r.b]&&Object.keys(r.in).every(avail);if(FISH[k])return S.lv>=FISH[k]&&(S.st.balik||0)>0;return Object.keys(GR).some(g=>GR[g].out===k&&S.an[g]?.length)}
const avs=()=>Object.keys(IT).filter(avail);
function newOrder(){const A=avs(),n=Math.min(A.length,1+(Math.random()*Math.min(3,1+S.lv/3)|0)),w={};let v=0;
 for(let i=0;i<n;i++){const B=A.filter(k=>!w[k]).sort((a,b)=>val(a)-val(b)),k=Math.random()<.45?B[Math.max(0,B.length-1-(Math.random()*7|0))]:pick(B),q=RC[k]?1+(Math.random()*(S.lv>6?2:1.3)|0):CR[k]?2+(Math.random()*(3+S.lv/3)|0):rint(1,3);w[k]=q;v+=q*val(k)}
 const used=S.orders.map(o=>o.f);let f;do f=Math.random()*8|0;while(used.includes(f));return{f,w,c:Math.round(v*1.5+6),x:Math.round(v/9)+3}}
const nOrd=()=>S.lv>=8?5:S.lv>=4?4:3;
function refill(){let ch=0;while(S.orders.length<nOrd()){S.orders.push(S.orders.length||S.nord>3?newOrder():{f:0,w:{bugday:4},c:36,x:8});ch=1}S.orders=S.orders.map(o=>o.at&&now()>=o.at?(ch=1,newOrder()):o);
 if(S.lv>=5){const t=S.te;if(!t||t.at&&now()>=t.at){newBoat();ch=1}else if(t.cr&&now()>=t.end){S.te={at:now()+20*DK};ch=1}}
 const l=S.ol;if(l.n<5){if(!l.t)l.t=now();while(l.n<5&&now()-l.t>=12*DK){l.n++;l.t+=12*DK;ch=1}}else l.t=0;return ch}
const can=w=>Object.entries(w).every(([k,n])=>have(k)>=n);
const crate=c=>have(c.k)>=c.n;
function newBoat(){const A=avs().sort((a,b)=>val(a)-val(b)),K=[];while(K.length<Math.min(3,A.length)){const k=Math.random()<.5?A[Math.max(0,A.length-1-(Math.random()*9|0))]:pick(A);if(!K.includes(k))K.push(k)}
 const cr=[];for(const k of K){const n=RC[k]?rint(1,2):CR[k]?rint(4,6+(S.lv/3|0)):rint(2,4);for(let i=0;i<(S.lv>=9?3:2);i++)cr.push({k,n,d:0,c:Math.round(n*val(k)*1.6+8),x:Math.round(n*val(k)/8)+3})}S.te={cr,end:now()+14*SA};boatT=performance.now()}
function plant(i,k){const c=CR[k];if(S.coin<c.c)return bad('Bu tohum için altının yetmiyor. Buğday bedava!');S.coin-=c.c;const t=now();S.plots[i]={c:k,s:t,e:t+c.t,w:0};snd('ek');ev('ek:'+k);const[x,y]=pc(i);puff(x,y,'#8a5126');dirty();return true}
function harvest(i){const p=S.plots[i];if(!put(p.c,2))return false;S.plots[i]=null;const[x,y]=pc(i);fly(p.c,2,x,y-16);arc(p.c,x,y-16);snd('pop');ev('hasat');xp(CR[p.c].x);if(Math.random()<.012){S.inci++;fly('inci',1,x,y-40);toast('Toprağın altından bir inci çıktı!')}dirty();return true}
const drops=(x,y)=>{for(let k=0;k<9;k++)PT.push({x:x+rnd(-20,20),y:y-46+rnd(-8,8),vx:0,vy:rnd(60,110),l:.55,m:.55,c:'#5fc4ec',r:2.4})};
function water(i){const p=S.plots[i],[x,y]=pc(i);if(p.w)return openS('ekin',i);p.w=1;p.e-=(p.e-now())*.25;drops(x,y);snd('su');ev('sula');toast(`Sulandı! ${CR[p.c].n} ${fmt(p.e-now())} sonra hazır.`);dirty()}
const incC=(ms,b)=>Math.max(1,Math.ceil(ms/b));
function buyLand(){if(S.land>=NP)return;if(!pay(landC(S.land)))return;const[x,y]=pc(S.land);S.land++;puff(x,y,'#74b445');snd('ok');ev('tarla');toast(S.land===NP1+1?'Yolun altındaki yeni tarlalar açıldı!':'Yeni tarlan hazır!');dirty()}
const SES={tavuk:'gid',inek:'moo',koyun:'mee',keci:'mee'};
function tend(g){const d=GR[g],A=S.an[g]||[];if(S.lv<d.lv)return bad(`${d.n} ${d.lv}. seviyede açılır.`);if(!A.length)return openS('shop',0);
 let got=0,fed=0,hungry=0,full=0;A.forEach((a,i)=>{const[x,y]=unit(g,i);if(a.e&&now()>=a.e){if(total()+d.q>S.cap){full=1;return}put(d.out,d.q);fly(d.out,d.q,x,y-30);arc(d.out,x,y-30);a.e=d.feed?0:now()+d.t;xp(d.x);ev('topla:'+d.out,d.q);got=1}});
 if(d.feed)A.forEach((a,i)=>{if(a.e)return;const[k,n]=d.feed;if(have(k)>=n){take(k,n);a.e=now()+d.t;fed=1;const[x,y]=unit(g,i);heart(x,y-30)}else hungry=1});
 A.forEach((a,i)=>{const r=RT[g]?.[i];if(r&&(got||fed))r.b=.35});
 if(full)bad(DOLU);else if(got||fed)snd(got?'pop':SES[g]||'ek');else if(hungry)bad(`Yem yok: her ${kc(d.n)} ${d.feed[1]} ${kc(IT[d.feed[0]][0])} yer.`);else{const m=Math.min(...A.map(a=>a.e));if(SES[g])snd(SES[g]);toast(`${IT[d.out][0]}: ${fmt(m-now())} kaldı`)}dirty()}
function buyAn(g){const d=GR[g],A=S.an[g]??=[];if(A.length>=d.max||S.lv<d.lv||!pay(d.c*(1+A.length)))return;A.push({e:d.feed?0:now()+d.t});snd('ok');ev('al:'+g);toast(d.feed?`Hoş geldin ${kc(d.n)}! Yemi için ağıla dokun.`:`${d.n} yerini aldı.`);const[x,y]=unit(g,A.length-1);puff(x,y,'#fff');dirty()}
function buyPet(k){const p=PET[k];if(S.pet[k]||S.lv<p.lv||!pay(p.c))return;S.pet[k]=1;snd('ok');ev('al:'+k);toast(`${p.s} çiftliğe geldi! Dokunup sevebilirsin.`);dirty()}
function build(b){const d=BI[b];if(S.bl[b]||S.lv<d.lv||!pay(d.c))return;S.bl[b]={s:3,q:[]};const[x,y]=d.at;closeS();go(x,y-20,1);for(let i=0;i<4;i++)puff(x-50+i*30,y-10,'#e6cb98');snd('lv');ev('kur:'+b);xp(10);toast(`${d.n} kuruldu! Dokunup üretime başla.`);dirty()}
const doneQ=b=>S.bl[b]?S.bl[b].q.filter(c=>now()>=c.e):[],waitQ=b=>S.bl[b]?S.bl[b].q.filter(c=>now()<c.e):[];
function collect(b){const B=S.bl[b],[x,y]=BI[b].at;let n=0,full=0;B.q=B.q.filter(c=>{if(now()<c.e)return true;if(total()>=S.cap){full=1;return true}put(c.r,1);xp(RC[c.r].x);ev('pisir:'+c.r);fly(c.r,1,x-20+n*16,y-70-n*14);arc(c.r,x-10,y-60);n++;return false});if(n)snd('ok');if(full)bad(DOLU);dirty();return n}
function produce(r){const o=RC[r],b=o.b,B=S.bl[b];if(!B||S.lv<o.lv)return;if(waitQ(b).length>=B.s)return bad('Sıra dolu. Biraz bekle ya da yeni yer aç.');if(B.q.length>=16)return bad('Önce hazır olanları topla.');if(!can(o.in))return bad('Malzeme eksik.');for(const k in o.in)take(k,o.in[k]);const s=Math.max(now(),...B.q.map(c=>c.e));B.q.push({r,s,e:s+o.t});snd('ek');dirty()}
function rush(b){const q=waitQ(b);if(!q.length)return;const c=q[0],d=c.e-now(),k=incC(d,10*DK);if(!payI(k))return;c.e=now();for(const z of q.slice(1)){z.s-=d;z.e-=d}snd('para');dirty()}
function deliver(i){const o=S.orders[i];if(!o||o.at||!can(o.w))return;for(const k in o.w)take(k,o.w[k]);earn(o.c);S.orders[i]={at:now()+20*SN};S.nord++;xp(o.x);ev('siparis');snd('para');truck=performance.now();fly('para',o.c,640,1180);toast(`${FO[o.f][0]} teşekkür etti: ${nf(o.c)} altın`);dirty()}
function fill(i){const t=S.te,c=t?.cr?.[i];if(!c||c.d||!crate(c))return;take(c.k,c.n);c.d=1;earn(c.c);xp(c.x);ev('sandik');snd('para');fly('para',c.c,1085,180);if(t.cr.every(c=>c.d)){const b=Math.round(t.cr.reduce((a,c)=>a+c.c,0)*.25);earn(b);S.inci+=2;S.te={at:now()+25*DK};boatT=performance.now();ev('tekne');snd('duduk');closeS();go(1040,260);modal('tekne','Tekne doldu!','Kaptan çok memnun, limana doğru yola çıktı.',`<li>${ic('para',56)}${nf(b)} altın</li><li>${ic('inci',56)}2 inci</li>`)}dirty()}
/* tezgâh: fiyat arttıkça müşteri daha geç gelir, satış oyun kapalıyken de sürer */
const sellT=(k,n,c)=>{const r=c/(n*val(k));return(1.5+3*Math.random())*DK*(r<=1?r:r**4)};
function putStall(i,k,n,c){if(S.tz[i]||have(k)<n||n<1)return;take(k,n);S.tz[i]={k,n,c,e:now()+sellT(k,n,c),f:Math.random()*8|0};snd('ok');ev('tezgah');toast(`${n} ${kc(IT[k][0])} tezgâhta. Müşteri bekleniyor.`);dirty()}
function grab(i){const z=S.tz[i];if(!z||now()<z.e)return;S.tz[i]=null;earn(z.c);say('tezgah',1);xp(2+Math.round(z.c/40));snd('para');fly('para',z.c,1020,1110);toast(`${FO[z.f][0]} aldı: ${nf(z.c)} altın`);dirty()}
function unstall(i){const z=S.tz[i];if(!z||now()>=z.e)return;if(!put(z.k,z.n))return;S.tz[i]=null;snd('ek');dirty()}
const today=()=>{const d=new Date();return`${d.getFullYear()}-${d.getMonth()+1}-${d.getDate()}`};
function gift(){if(S.gift.d===today())return toast('Posta kutusu boş. Yarın yeni hediye gelecek.');const y=new Date();y.setDate(y.getDate()-1);S.gift.n=S.gift.d===`${y.getFullYear()}-${y.getMonth()+1}-${y.getDate()}`?S.gift.n%7+1:1;S.gift.d=today();const c=25+S.gift.n*15+S.lv*5,i=S.gift.n===7?3:S.gift.n>=3?1:0;S.coin+=c;S.inci+=i;snd('lv');flush();modal('hediye','Günün hediyesi',`${S.gift.n}. gün. Her gün uğrarsan hediye büyür.`,`<li>${ic('para',56)}<b>${nf(c)} altın</b></li>${i?`<li>${ic('inci',56)}<b>${i} inci</b></li>`:''}`);dirty()}
function love(k){const p=RT.pet[k],ad=k==='kedi'?'Pamuk':PET[k].s;for(const d of[[0,-26],[8,-20],[-8,-22]])heart(p.x+d[0],p.y+d[1]);snd({kedi:'mir',kopek:'hav',tavsan:'cip'}[k]);p.wait=2.5;p.b=.35;ev('sev');if(now()-(S.sev[k]||0)>10*DK){S.sev[k]=now();const c=5+S.lv;S.coin+=c;fly('para',c,p.x,p.y-34);toast(`${ad} çok sevindi ve ${c} altın buldu!`)}else toast({kedi:'Pamuk mırlıyor…',kopek:'Karabaş kuyruk sallıyor!',tavsan:'Ponçik zıplıyor!'}[k]);dirty()}
/* misafirler */
let GU=[],guT=12;const DUR=[[748,592],[668,604],[596,586]];
function newGuest(){const bos=DUR.map((_,i)=>i).filter(i=>!GU.some(g=>g.i===i));if(!bos.length||S.lv<3)return;const L1=avs().filter(have),A=L1.length&&Math.random()<.75?L1:avs(),k=pick(A);if(!k)return;const m=have(k),n=RC[k]?1:rint(1,Math.max(1,Math.min(4,m||3))),used=GU.map(g=>g.f);let f;do f=Math.random()*8|0;while(used.includes(f));
 GU.push({f,k,n,c:Math.max(3,Math.round(n*val(k)*rnd(1.15,1.7))),i:pick(bos),x:716,y:1210,yol:[[716,1186],[960,1180],[958,740],[960,566]],go:1,fx:1,b:0,sab:150})}
function sellGuest(g){if(have(g.k)<g.n)return bad(`Ambarda ${g.n} ${kc(IT[g.k][0])} yok.`);take(g.k,g.n);earn(g.c);xp(3+Math.round(g.c/25));ev('misafir');snd('para');fly('para',g.c,g.x,g.y-60);heart(g.x,g.y-60);leave(g);toast(`${FO[g.f][0]}: Eline sağlık!`);dirty()}
const leave=g=>{g.git=1;g.yol=[[960,566],[958,740],[960,1180],[1240,1210]]};
/* ---------- Dünya ---------- */
const cv=$('cv'),X=cv.getContext('2d',{alpha:false});let vw=0,vh=0,dpr=1,Z=1,cx=700,cy=740,zmin=.6,cam2=null;
let ground,PT=[],truck=-1e9,boatT=-1e9,RT={pet:{kedi:{x:668,y:598,tx:668,ty:598,wait:2,f:1}}},placing=null,seed=null,paint=null,TAPT={};
const still=matchMedia('(prefers-reduced-motion:reduce)');
const ay=()=>new Date().getMonth()+1,kisMi=()=>S.set.kar&&[12,1,2].includes(ay()),yilb=()=>{const d=new Date(),g=d.getDate();return S.set.kar&&(d.getMonth()===11&&g>=15||d.getMonth()===0&&g<=7)};
/* hava: saate göre sabit, herkes aynı saatte aynı havayı görür */
function hava(){const d=new Date(),t=d.getDate()*24+d.getHours()+d.getMonth()*744,r=(Math.sin(t*127.1)*43758.5)%1,q=Math.abs(r);if(kisMi())return q<.6?'kar':'';if(!S.set.kar)return'';return q<.13&&d.getMinutes()<25?'yagmur':''}
function mkGround(){_s=7;KIS=kisMi()?1:0;for(const k in SP)delete SP[k];for(const k in _u)if(/^(b_|n_barn|d_|a_|ev|tezgah|tekne)/.test(k))delete _u[k];mkGlow();
 const s=1.5,c=document.createElement('canvas');c.width=W*s;c.height=H*s;G=c.getContext('2d');G.scale(s,s);
 G.fillStyle=LG(0,0,0,120,'#8fd9f0','#dff5f3');G.fillRect(0,0,W,130);E(1010,58,30,30,'#fff3c4');
 for(const[x,y,q]of[[240,50,1],[620,36,.8],[1180,80,.9],[1560,44,1],[1820,72,.8]]){for(const[a,b,r]of[[-34,4,16],[-12,-6,22],[14,-2,20],[36,5,14]])E(x+a*q,y+b*q,r*q,r*.7*q,'#fff')}
 P(KIS?'#c9dde6':'#9cc9c4','M0 118Q120 60 260 96Q380 50 520 100Q640 66 760 104Q900 44 1040 96Q1180 58 1400 104Q1560 50 1700 98Q1860 60 2000 110V140H0Z');P(KIS?'#a9c6d2':'#74b3a4','M0 128Q180 88 330 116Q470 92 600 122Q820 86 980 118Q1200 90 1400 120Q1640 88 2000 124V142H0Z');
 G.fillStyle=LG(0,130,0,290,'#3fa9c9','#5cc6d3','#9be3d9');G.fillRect(0,130,W,220);
 for(let i=0;i<90;i++){const x=sr()*W,y=140+sr()*105,w=8+(y-130)*.22*sr();L('#ffffff55',1.6,`M${x} ${y}h${w}`)}
 for(const[x,y,q,k]of[[560,176,1,'#e4475c'],[300,205,1.2,'#ffc32e'],[1420,184,1.1,'#fff'],[1760,200,1.2,'#e4475c']]){P('#0a616340',`M${x-22*q} ${y+3}H${x+22*q}L${x+10*q} ${y+8*q}H${x-12*q}Z`);P('#fff',`M${x-22*q} ${y-6*q}H${x+22*q}L${x+15*q} ${y+3*q}H${x-15*q}Z`);P(k,`M${x+1*q} ${y-40*q}L${x+18*q} ${y-9*q}H${x+1*q}Z`);P('#e8f4f4',`M${x-2*q} ${y-34*q}L${x-15*q} ${y-9*q}H${x-2*q}Z`)}
 const co=(d,k)=>P(k,`M0 ${268+d}Q150 ${238+d} 300 ${262+d}T620 ${258+d}T920 ${266+d}T1180 ${250+d}T1400 ${268+d}T1700 ${256+d}T2000 ${264+d}V${H}H0Z`);co(-9,'#ffffffb0');co(0,'#f5e2ae');co(16,'#ead18f');co(30,LG(0,290,0,H,'#93d35f','#7fc850','#75bd4a'));
 // çim dokusu: hafif biçilmiş çim deseni
 G.save();G.beginPath();G.rect(0,320,W,H);G.clip();for(let i=-20;i<44;i++)for(let j=-20;j<44;j++)if((i+j)%2===0){const x=900+(i-j)*63,y=(i+j)*33+300;if(x<-70||x>W+70||y<290||y>H+40)continue;Q('#ffffff0e',[x,y-33],[x+63,y],[x,y+33],[x-63,y])}G.restore();
 for(let i=0;i<190;i++)E(sr()*W,330+sr()*1320,30+sr()*70,12+sr()*24,i%2?'#ffffff12':'#4f9a3014');
 // yollar
 const ana='M640 540Q690 575 700 620Q712 700 706 735',yol=(w,k)=>{L(k,w,ana);L(k,w,'M680 975Q690 1060 712 1120Q716 1180 716 1215');L(k,w,'M690 580Q800 556 930 566Q962 572 960 640L958 1215');L(k,w,'M960 566Q985 470 1000 345');L(k,w,'M960 745Q1200 735 1520 745');L(k,w,'M716 1240Q700 1275 620 1290M716 1240Q780 1330 862 1398')};yol(33,'#c79a5e');yol(26,'#e3c088');
 for(let i=0;i<150;i++){const t=sr(),[x,y]=[[958+(sr()-.5)*20,600+t*580],[980+t*520,742+(sr()-.5)*18],[700+(sr()-.5)*18,620+t*110]][i%3];E(x,y,2+sr()*2.4,1.3+sr(),'#cfa76c')}
 G.fillStyle='#b98d55';G.fillRect(0,1196,W,64);G.fillStyle='#dcb97f';G.fillRect(0,1199,W,55);for(let x=0;x<W;x+=52)RR('#f1dcae',x,1224,26,4,2);
 const YP=[[[640,540],[688,582],[702,640],[706,735]],[[680,975],[694,1060],[714,1130],[716,1215]],[[690,580],[800,562],[930,566],[960,600],[958,1200]],[[960,566],[985,470],[1000,345]],[[960,745],[1520,745]],[[716,1240],[660,1285],[620,1290]],[[716,1240],[790,1335],[862,1398]]],yolda=(x,y,q=27)=>y>1182&&y<1272||YP.some(l=>l.some((b,i)=>{if(!i)return 0;const a=l[i-1],dx=b[0]-a[0],dy=b[1]-a[1],t=Math.min(1,Math.max(0,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy)));return Math.hypot(x-a[0]-t*dx,y-a[1]-t*dy)<q}));
 for(let i=0;i<430;i++){const x=sr()*W,y=320+sr()*1320;if(yolda(x,y))continue;if(sr()<.55)L('#5fa83d',1.5,`M${x} ${y}l-3 -6M${x} ${y}v-8M${x} ${y}l3 -6`);else{const k=['#fff','#ffd84d','#ff9fb6','#c9a6f5'][sr()*4|0];for(const[a,b,z]of[[0,0,2.5],[6,3,2],[-5,4,2]]){E(x+a,y+b,z,z*.85,k);E(x+a,y+b,.9,.8,'#e79b1b')}}}
 // göl
 E(1010,1408,186,84,'#4b8f35');E(1010,1404,178,79,'#e3c98b');E(1010,1406,168,72,'#3f9fc0');E(1010,1408,150,60,'#57bdd4');E(980,1390,96,24,'#8bdbe690');for(const[x,y]of[[1110,1420],[1086,1436],[930,1438],[1130,1396]]){E(x,y,12,5.4,'#4fa544');E(x+3,y-3,3.6,2.8,'#ff9fb6')}for(const[x,y]of[[1176,1372],[1184,1384],[846,1440]])for(let i=0;i<4;i++){L('#4b8f35',2,`M${x+i*5} ${y}V${y-22-i%2*7}`);RR('#8a5a2e',x+i*5-2,y-30-i%2*7,4,10,2)}
 if(KIS)for(let i=0;i<120;i++){const x=sr()*W,y=330+sr()*1300;if(yolda(x,y)||Math.hypot((x-1010)/190,(y-1406)/88)<1)continue;const a=12+sr()*26,B=[];if([[0,0],[-a*1.6,0],[a*1.6,0]].some(([u,v])=>yolda(x+u,y+v,22+a*.5)))continue;for(let j=0;j<5;j++)B.push([x+(j-2)*a*.52,y+(sr()-.5)*a*.34,a*(.62+sr()*.5)]);for(const[u,v,w]of B)E(u,v+1.4,w+1.5,w*.27+1,'#cfe6d8');for(const[u,v,w]of B)E(u,v,w,w*.26,'#f7fcff')}
 // ağaçlar, çalılar, taşlar
 const T=[],orm=(n,x,y,w,h)=>{for(let i=0;i<n;i++)T.push([x+sr()*w,y+sr()*h])};orm(26,0,335,460,70);orm(8,1120,335,240,50);orm(24,1400,335,600,80);orm(56,0,410,205,780);orm(76,1610,410,390,780);orm(24,0,1290,230,300);orm(60,1290,1290,710,300);orm(46,0,1590,W,70);
 for(let i=0;i<110;i++){const x=240+sr()*1340,y=440+sr()*1100,q=sr();T.push([x,y,q<.36?'cali':q<.5?'tas':q<.58?'saman':q<.92?'cicek':'kutuk'])}
 T.filter(([x,y,k])=>!k||(free(x,y,null,[],1)&&!yolda(x,y,40)&&!DUR.some(d=>Math.hypot(d[0]-x,d[1]-y)<44))).sort((a,b)=>a[1]-b[1]).forEach(([x,y,k])=>{G.save();G.translate(x,y);if(k)MISC[k]();else{const s=.9+sr()*.5;sr()<.5?cam(s):yuvarlak(s,sr()<.5?undefined:['#4f9a3c','#73bd4f','#a0d972'])}G.restore()});
 ground=c}
function fence(front){const a=100,b=50;const post=(x,y)=>{RR('#d9dee0',x-2.6,y-20,5.2,21,2);RR('#fff',x-2.6,y-20,3.4,21,2)};const seg=(x1,y1,x2,y2)=>{for(const h of[-15,-8])L('#fff',3,`M${x1} ${y1+h}L${x2} ${y2+h}`),L('#cfd8da',1,`M${x1} ${y1+h+2}L${x2} ${y2+h+2}`);for(let i=0;i<=5;i++)post(x1+(x2-x1)*i/5,y1+(y2-y1)*i/5)};if(front){seg(-a,0,0,b);seg(a,0,0,b)}else{seg(-a,0,0,-b);seg(a,0,0,-b)}}
const penFloor=k=>sprite('pf'+k,212,112,106,56,()=>{Q(k?'#b9d978':'#a9c96c',[-100,0],[0,-50],[100,0],[0,50]);for(let i=0;i<26;i++){const x=(sr()-.5)*130,y=(sr()-.5)*54;L('#d9bd6e',1.8,`M${x} ${y}l${sr()*9} ${sr()*4-2}`)}});
const unit=(g,i)=>GR[g].at?GR[g].at[i]:RT[g]?.[i]?[RT[g][i].x,RT[g][i].y]:GR[g].pen;
const inPen=(p,x,y,k=1)=>Math.abs(x-p[0])/(100*k)+Math.abs(y-p[1])/(50*k)<1;
const cell=(x,y,fx,fy,r)=>{const a=(x-fx)/TW,b=(y-fy)/TH,gx=Math.floor((a+b)/2),gy=Math.floor((b-a)/2);return gx>=0&&gx<4&&gy>=0&&gy<r?gy*4+gx:-1};
const inPlot=(x,y)=>{const i=cell(x,y,FX,FY,5);if(i>=0)return i;const j=cell(x,y,FX2,FY2,4);return j>=0&&S.land>=NP1?NP1+j:-1};
const BOX=[[525,410,165,125,'b:mutfak'],[718,395,165,140,'ambar'],[684,482,44,86,'posta'],[622,1085,76,88,'pano'],[590,1178,100,56,'pano'],[965,1095,110,82,'tezgah'],[1125,1060,80,115,'cark'],[968,205,64,140,'iskele'],[1030,130,135,115,'iskele'],[838,1375,120,60,'gol'],...Object.keys(BI).filter(b=>b!=='mutfak').map(b=>{const[x,y]=BI[b].at;return[x-78,y-(b==='degirmen'?130:112),150,b==='degirmen'?135:118,'b:'+b]})];
function free(x,y,me,D1=S.decor,bake){if(x<235||x>1590||y<440||y>1560||(y>1172&&y<1285))return false;
 const al=(fx,fy,r)=>{const a=(x-fx)/TW,b=(y-fy)/TH,gx=(a+b)/2,gy=(b-a)/2;return gx>-.7&&gx<4.7&&gy>-.7&&gy<r+.7};if(al(FX,FY,5)||al(FX2,FY2,4))return false;
 for(const g in GR){const d=GR[g];if(d.pen&&inPen(d.pen,x,y,1.22))return false;if(d.at?.some(p=>Math.hypot(p[0]-x,(p[1]-y)*2)<44))return false}
 for(const b in BI)if(b!=='mutfak'){const[bx,by]=BI[b].at;if(Math.hypot((x-bx+2)/102,(y-by+28)/56)<1)return false}
 for(const[a,b,w,h]of BOX)if(x>a-14&&x<a+w+14&&y>b+h*.45&&y<b+h+14)return false;if(Math.hypot((x-1010)/200,(y-1408)/96)<1)return false;if(Math.hypot(x-770,(y-1165)*2)<62||Math.hypot(x-955,(y-520)*2)<46)return false;
 if(bake)return true;return!D1.some(d=>d!==me&&Math.hypot(d.x-x,(d.y-y)*1.8)<(d.k==='cit'?16:28))}

/* parçacıklar */
const puff=(x,y,c)=>{for(let i=0;i<8;i++)PT.push({x,y,vx:rnd(-60,60),vy:rnd(-90,-20),g:220,l:.5,m:.5,c,r:rnd(2,4)})};
const heart=(x,y)=>PT.push({x:x+rnd(-6,6),y,vx:rnd(-10,10),vy:-42,l:1.2,m:1.2,h:1});
const fly=(k,n,x,y)=>PT.push({x,y,vx:0,vy:-46,l:1.3,m:1.3,k,t:'+'+nf(n)});
const arc=(k,x,y)=>{const n=PT.filter(p=>p.a).length;if(n<14)PT.push({x,y,x0:x,y0:y,vx:0,vy:0,l:.75,m:.75,k,a:1})};

let kalite=1;function size(){dpr=Math.max(1,Math.min(2.5,devicePixelRatio||1)*kalite);const o=vw;vw=innerWidth;vh=innerHeight;cv.width=vw*dpr;cv.height=vh*dpr;zmin=Math.max(vw/W,vh/H,.5);if(!o)Z=Math.min(1.35,Math.max(.8,Math.min(vw/425,vh/760)));clampC()}
function clampC(){Z=Math.min(2.4,Math.max(zmin,Z));const a=vw/2/Z,b=vh/2/Z;cx=Math.min(W-a,Math.max(a,cx));cy=Math.min(H-b,Math.max(b,cy))}
const go=(x,y,z)=>{cam2={x,y,z:z||Z};vel=[0,0]};
const wx=x=>(x-vw/2)/Z+cx,wy=y=>(y-vh/2)/Z+cy;
const D=(s,x,y,o)=>{if(o){X.save();X.translate(x,y);X.transform(o.fx||1,0,o.k||0,o.sy||1,0,0);X.drawImage(s.c,-s.ox,-s.oy,s.w,s.h);X.restore()}else X.drawImage(s.c,x-s.ox,y-s.oy,s.w,s.h)};
const zip=(k,ms)=>{const t=(ms-(TAPT[k]||-1e9))/1e3;return t<.4?{sy:1+Math.sin(t*22)*.06*(1-t/.4)}:0};
const sB=(k,w,h,ox,oy)=>sprite('b'+k,w,h,ox,oy,()=>BL[k]());
function nightF(){if(!S.set.night)return 0;const d=new Date(),h=d.getHours()+d.getMinutes()/60;return h<5.5||h>=19.5?1:h<7.5?(7.5-h)/2:h<17?0:(h-17)/2.5}
let glow;const mkGlow=()=>glow=sprite('glow',160,160,80,80,()=>{const g=G.createRadialGradient(0,0,0,0,0,80);g.addColorStop(0,'rgba(255,214,120,.85)');g.addColorStop(.35,'rgba(255,190,90,.32)');g.addColorStop(1,'rgba(255,170,60,0)');G.fillStyle=g;G.fillRect(-80,-80,160,160)},1);
function bubble(k,x,y,t,small,pr){const b=still.matches||pr!=null?0:Math.sin(t*3+x)*2.5,s=small?.8:1;X.save();X.translate(x,y+b);X.scale(s,s);X.fillStyle='rgba(18,57,61,.28)';X.beginPath();X.arc(0,-19,19,0,TAU);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(0,-22,19,0,TAU);X.moveTo(-6,-6);X.lineTo(0,3);X.lineTo(6,-6);X.fill();if(pr!=null){X.strokeStyle='#d5e4e4';X.lineWidth=4;X.beginPath();X.arc(0,-22,16.5,0,TAU);X.stroke();X.strokeStyle='#0f8b8d';X.beginPath();X.arc(0,-22,16.5,-1.571,-1.571+TAU*pr);X.stroke()}const i=icon(k),z=pr!=null?23:28;X.drawImage(i.c,-z/2,-22-z/2,z,z);X.restore()}
function label(t,x,y,sz=13,col='#fff',bg='#12393dd9'){X.font=`700 ${sz}px "Baloo 2",sans-serif`;X.textAlign='center';X.textBaseline='middle';const w=X.measureText(t).width+14;X.fillStyle=bg;X.beginPath();X.roundRect(x-w/2,y-sz*.75,w,sz*1.5,sz*.75);X.fill();X.fillStyle=col;X.fillText(t,x,y+1)}

const SPOT=[[-46,8],[42,2],[2,27],[22,-14]],GEZ={kedi:[[664,600],[752,602],[600,570],[700,730],[655,1000],[690,1080],[740,1130]],kopek:[[930,600],[940,760],[930,900],[880,820],[960,1000],[780,1165],[1010,740]],tavsan:[[470,820],[430,760],[400,860],[470,700],[380,930],[440,620]]};
function step(dt){for(const g in GR){const p=GR[g].pen,n=S.an[g]?.length||0;if(!p)continue;const A=RT[g]??=[];while(A.length<n){const q=A.length;A.push({x:p[0]+SPOT[q][0],y:p[1]+SPOT[q][1],tx:0,ty:0,wait:rnd(0,3),f:1})}A.length=n;for(const[i,a]of A.entries())walk(a,dt,g==='tavuk'?20:12,()=>{const b=SPOT[i];return[p[0]+b[0]+rnd(-13,13),p[1]+b[1]+rnd(-6,6)]})}
 for(const k in GEZ){if(k!=='kedi'&&!S.pet[k])continue;const a=RT.pet[k]??={x:GEZ[k][0][0],y:GEZ[k][0][1],wait:1,f:1};walk(a,dt,k==='kedi'?30:44,()=>pick(GEZ[k]))}
 for(const g of GU){g.b=Math.max(0,g.b-dt);if(g.yol.length||!g.git&&!g.var){const h=g.yol[0]||DUR[g.i],dx=h[0]-g.x,dy=h[1]-g.y,d=Math.hypot(dx,dy),v=95*dt;g.go=1;if(Math.abs(dx)>2)g.fx=dx>0?1:-1;if(d<=v){[g.x,g.y]=h;if(g.yol.length)g.yol.shift();else{g.var=1;g.go=0}}else{g.x+=dx/d*v;g.y+=dy/d*v}}else if(!g.git){g.go=0;g.sab-=dt;if(g.sab<0)leave(g)}}
 GU=GU.filter(g=>!(g.git&&!g.yol.length));guT-=dt;if(guT<0){guT=rnd(50,120);newGuest()}
 for(const p of PT){p.l-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;if(p.g)p.vy+=p.g*dt}PT=PT.filter(p=>p.l>0);
 if(cam2){const f=1-Math.exp(-dt*7);cx+=(cam2.x-cx)*f;cy+=(cam2.y-cy)*f;Z+=(cam2.z-Z)*f;const ox=cx,oy=cy;clampC();if(Math.hypot(cam2.x-cx,cam2.y-cy)<2||Math.abs(ox-cx)>.5&&Math.abs(oy-cy)>.5)cam2=null}}
function walk(a,dt,v,pk){a.b=Math.max(0,(a.b||0)-dt);if(a.wait>0){a.wait-=dt;a.go=0;if(a.wait<=0)[a.tx,a.ty]=pk();return}const dx=a.tx-a.x,dy=a.ty-a.y,d=Math.hypot(dx,dy);if(!(d>=2)){a.wait=rnd(1.5,5);return}a.go=1;a.x+=dx/d*v*dt;a.y+=dy/d*v*dt;if(Math.abs(dx)>2)a.f=dx>0?1:-1}
const hop=a=>a.b>0?{sy:1+Math.sin(a.b*30)*.12}:{};

function draw(ms){const t=ms/1000,q=still.matches?0:1,T=now(),k=dpr*Z,x0=wx(0),y0=wy(0),x1=wx(vw),y1=wy(vh);X.setTransform(k,0,0,k,dpr*vw/2-cx*k,dpr*vh/2-cy*k);
 X.drawImage(ground,0,0,W,H);
 if(q&&y0<290){X.strokeStyle='rgba(255,255,255,.55)';X.lineWidth=1.8;X.lineCap='round';X.beginPath();for(let i=0;i<34;i++){const x=(i*211+t*(5+i%4)*2)%W,y=142+(i*37)%104,w=(10+(i%5)*5)*(.55+.45*Math.sin(t*1.3+i));if(x>x0-40&&x<x1){X.moveTo(x,y);X.lineTo(x+Math.max(2,w),y)}}X.stroke();X.strokeStyle='rgba(255,255,255,.75)';X.lineWidth=3;X.beginPath();for(let x=Math.max(0,x0-20);x<Math.min(W,x1+20);x+=14){const y=256+Math.sin(x*.021)*7+Math.sin(t*1.1+x*.01)*4;x<=x0-6?X.moveTo(x,y):X.lineTo(x,y)}X.stroke()}
 if(q&&y1>1320){X.strokeStyle='rgba(255,255,255,.5)';X.lineWidth=1.6;for(let i=0;i<4;i++){const f=(t*.35+i/4)%1;X.globalAlpha=1-f;X.beginPath();X.ellipse([960,1060,1120,1000][i],[1420,1396,1412,1442][i],4+f*20,(4+f*20)*.38,0,0,TAU);X.stroke()}X.globalAlpha=1}
 for(const g in GR)if(GR[g].pen)D(penFloor(g==='koyun'||g==='keci'?1:0),...GR[g].pen);
 const LB=[],N=[],add=(y,f,x,r=120)=>{if(x!==undefined&&(x<x0-r||x>x1+r||y<y0-20||y>y1+r+20))return;N.push([y,f])};
 for(let i=0;i<NP;i++){if(i>=NP1&&S.land<NP1)break;const[x,y]=pc(i),p=S.plots[i];if(x<x0-50||x>x1+50||y<y0-30||y>y1+60)continue;if(i>=S.land){D(soil(i===S.land?'sale':'wild'),x,y);continue}D(soil(p?.w&&!ripe(p)?'wet':'dry'),x,y);
  if(p){const f=(T-p.s)/Math.max(1,p.e-p.s),st=f>=1?3:f>.55?2:f>.18?1:0;add(y,()=>D(crop(p.c,st),x,y-2,st>1&&q?{k:Math.sin(t*1.6+x*.05+y*.03)*.035}:0))}}
 add(530,()=>D(sB('ev',230,190,130,150),620,530,zip('b:mutfak',ms)),620);add(531,()=>D(sB('ambar',230,190,110,150),800,530,zip('ambar',ms)),800);
 for(const b in BI){if(b==='mutfak')continue;const[x,y]=BI[b].at,on=S.bl[b];if(on)add(y,()=>{const z=zip('b:'+b,ms);D(sB(b,210,170,108,128),x,y,z);if(b==='degirmen'){const s=sprite('kanat',110,110,55,55,BL.kanat);X.save();X.translate(x-4,y-84);X.rotate(waitQ(b).length?t*1.4*q:t*.25*q);X.drawImage(s.c,-55,-55,110,110);X.restore()}},x,130);else add(y,()=>{D(sprite('arsa',200,110,100,72,()=>{YER();L('#8a5a2e',4,'M-52 -22V-46M44 -22V-46');RR('#b47a41',-62,-62,116,30,5);RR('#d79a5a',-62,-62,116,26,5);MISC.tas();G.translate(26,-6);MISC.tas()}),x,y);X.font='700 14px "Baloo 2",sans-serif';X.textAlign='center';X.textBaseline='middle';X.fillStyle='#5a3414';X.fillText(BI[b].n,x-4,y-48,104);const o=S.lv>=BI[b].lv;label(o?'Kur':`${BI[b].lv}. seviye`,x-4,y-18,13,'#fff',o?'#d8344a':'#2f5f45c8')},x,120)}
 const m=(k2,x,y,w=90,h=90,z)=>add(y,()=>D(sprite('m'+k2,w,h,w/2,h-14,()=>MISC[k2]()),x,y,zip(z||k2,ms)),x);m('posta',706,566);m('pano',660,1170,90,96);m('tezgah',1020,1172,126,104);if(yilb())m('yilbasi',955,528,90,134);
 S.tz.forEach((z,i)=>{if(z&&i<4)add(1173,()=>{const s=icon(T>=z.e?'para':z.k);X.drawImage(s.c,980+i*21,1120,19,19)},1020)});
 add(1174,()=>{D(sprite('mcark',90,70,45,56,MISC.cark),1165,1174);const s=sprite('mcy',76,76,38,38,MISC.carkyuz);X.save();X.translate(1165,1124);X.rotate(S.ca!==today()&&S.lv>1?t*.8*q:0);X.drawImage(s.c,-38,-38,76,76);X.restore();Qx('#d8344a',[1159,1086],[1171,1086],[1165,1098])},1165);
 add(338,()=>D(sprite('misk',80,170,40,150,MISC.iskele),1000,338),1000,170);
 const bt=(ms-boatT)/1e3,bv=S.te?.cr;let bx=bv?(bt<3?1085+(1-bt/3)**2*900:1085):bt<4?1085+(bt/4)**2*1000:0;if(bx)add(236,()=>D(sprite('mtek',150,116,72,94,MISC.tekne),bx,232+(q?Math.sin(t*1.4)*2.4:0)),bx,150);
 add(1426,()=>D(sprite('mgol',116,80,46,56,MISC.golisk),872,1418,zip('gol',ms)),872);
 if(q)[[1040,1392,0],[1078,1408,2],[960,1412,4]].forEach(([x,y,o])=>{const a=t*.22+o;add(y+Math.sin(a*1.3)*10,()=>D(anim('ordek',0),x+Math.cos(a)*26,y+Math.sin(a*1.3)*10,{fx:Math.sin(a)<0?1:-1}),x)});
 const tt=(ms-truck)/1e3;let tx=640;if(tt<2.4)tx+=tt*tt*170;else if(tt<5)tx=-200+840*(1-(1-(tt-2.4)/2.6)**2);add(1232,()=>D(sprite('kam',110,70,55,58,MISC.kamyon),tx,1232+(tt<5&&q?Math.sin(t*30)*.8:0)));
 add(1165,()=>{X.fillStyle='#8a5a2e';X.fillRect(733,1128,6,38);X.fillRect(801,1128,6,38);X.fillStyle='#b47a41';X.beginPath();X.roundRect(716,1108,108,34,8);X.fill();X.fillStyle='#dd9f60';X.beginPath();X.roundRect(718,1108,104,29,7);X.fill();X.fillStyle='#5a3414';X.font='800 15px "Baloo 2",sans-serif';X.textAlign='center';X.textBaseline='middle';X.fillText(S.name,770,1124,94)},770);
 for(const g in GR){const d=GR[g],A=S.an[g]||[];if(d.pen){const[x,y]=d.pen;add(y-50,()=>D(sprite('fb',212,100,106,76,()=>fence(0)),x,y),x,130);add(y+50,()=>D(sprite('ff',212,100,106,46,()=>fence(1)),x,y),x,130);
   if(g==='tavuk')add(y-14,()=>D(sB('kumes',100,80,56,60),x-8,y-14),x);else add(y-24,()=>D(sprite('yalak',60,30,30,18,()=>{RR('#8a5a2e',-22,-9,44,13,3);RR('#b47a41',-22,-9,44,9,3);E(0,-8,18,4,'#e8c65a')}),x,y-24),x);
   A.forEach((a,i)=>{const r=RT[g]?.[i];if(r)add(r.y,()=>D(anim(g,r.go&&q?(t*5+i|0)%2:0),r.x,r.y,{fx:r.f,...hop(r)}),r.x)});if(!A.length)LB.push([g,x,y+14])}
  else d.at.forEach(([x,y],i)=>{const a=A[i];if(a)add(y,()=>D(g==='ari'?sprite('kovan',50,66,25,56,MISC.kovan):sprite('ag'+g+(T>=a.e?1:0),100,116,50,100,()=>agac(g,T>=a.e)),x,y,q&&g!=='ari'?{k:Math.sin(t*1.1+x)*.018}:0),x);else if(!A.length){if(g!=='ari')add(y,()=>D(sprite('fidan',44,48,22,40,MISC.fidan),x,y),x);if(!i)LB.push([g,x+(g==='ari'?40:12),y+(g==='ari'?0:16)])}})}
 for(const d of S.decor)if(d!==placing?.me)add(d.k==='piknik'?d.y-18:d.y,()=>D(sprite('d'+d.k,104,116,52,98,()=>DC[d.k]()),d.x,d.y,d.k==='ruzgar'||d.k==='salincak'?{k:q*Math.sin(t*1.3+d.x)*.03}:0),d.x);
 for(const n in RT.pet){const a=RT.pet[n];if(n==='kedi'||S.pet[n])add(a.y,()=>D(anim(n,a.go&&q?(t*7|0)%2:0),a.x,a.y,{fx:a.f,...hop(a)}),a.x)}
 for(const g of GU)add(g.y,()=>D(sprite('kisi'+g.f+(g.go&&q?(t*6|0)%2:0),40,72,20,64,()=>kisi(g.f,g.go&&q?(t*6|0)%2:0)),g.x,g.y,{fx:g.fx,sy:g.go?1:1+Math.sin(t*2.4+g.f)*.012*q}),g.x);
 N.sort((a,b)=>a[0]-b[0]);for(const n of N)n[1]();
 if(q){const du=(a,b,o)=>{for(let i=0;i<4;i++){const f=(t*.22+i/4+o)%1;X.fillStyle=`rgba(255,255,255,${.5*(1-f)})`;X.beginPath();X.arc(a+Math.sin(f*5+i)*6+f*16,b-f*58,5+f*10,0,TAU);X.fill()}};if(waitQ('mutfak').length||!S.lv)du(570,392,0);for(const[b,a,c]of[['firin',-6,-134],['recel',28,-124],['sabun',12,-126]])if(waitQ(b).length)du(BI[b].at[0]+a,BI[b].at[1]+c,.3);
  if(S.an.ari?.length)for(let i=0;i<5;i++){const x=880+Math.sin(t*(1+i*.2)+i*2)*52,y=1100+Math.cos(t*(1.3+i*.17)+i)*20;X.fillStyle='#4b2a1c';X.beginPath();X.ellipse(x,y,2.6,1.8,0,0,TAU);X.fill();X.fillStyle='#ffc32e';X.fillRect(x-1,y-1.6,1.6,3.2)}}
 const nF=nightF(),hv=hava();
 if(q&&nF<.5&&!KIS&&!hv)for(let i=0;i<7;i++){const x=440+(i*171%1100)+Math.sin(t*.4+i*2)*50,y=700+(i*139%560)+Math.cos(t*.5+i)*30,w=Math.abs(Math.sin(t*9+i))*4+1;X.fillStyle=['#ff9fb6','#fff','#ffd84d'][i%3];X.beginPath();X.ellipse(x-w*.7,y,w,3.6,-.4,0,TAU);X.ellipse(x+w*.7,y,w,3.6,.4,0,TAU);X.fill()}
 if(q){X.fillStyle='rgba(20,60,40,.055)';for(let i=0;i<3;i++){const x=(i*760+t*14)%(W+500)-250,y=560+i*380;X.beginPath();X.ellipse(x,y,190,70,0,0,TAU);X.ellipse(x+110,y+26,140,56,0,0,TAU);X.fill()}}
 if(nF>0){const c=[255-128*nF,255-112*nF,255-48*nF].map(Math.round);X.globalCompositeOperation='multiply';X.fillStyle=`rgb(${c})`;X.fillRect(x0,y0,vw/Z,vh/Z);X.globalCompositeOperation='lighter';X.globalAlpha=nF;const gl=(x,y,s)=>{if(x>x0-s&&x<x1+s&&y>y0-s&&y<y1+s)X.drawImage(glow.c,x-s/2,y-s/2,s,s)};gl(562,478,90);gl(654,490,84);gl(758,480,76);gl(1020,1110,120);for(const b in S.bl)if(b!=='mutfak'){const[x,y]=BI[b].at;gl(x-34,y-46,70);gl(x+30,y-34,74)}for(const d of S.decor)if(d.k==='fener'||d.k==='ates')gl(d.x,d.y-(d.k==='ates'?14:54),d.k==='ates'?190+Math.sin(t*9)*12*q:200);
   if(yilb()||S.decor.some(d=>d.k==='yilagac')){for(const[x,y]of[...(yilb()?[[955,528]]:[]),...S.decor.filter(d=>d.k==='yilagac').map(d=>[d.x,d.y])])for(let i=0;i<8;i++){X.globalAlpha=nF*(.45+.55*Math.sin(t*3+i*2)**2);gl(x+[-20,10,22,-14,15,-9,7,0][i],y+[-13,-10,-14,-31,-32,-49,-48,-102][i],30)}}
   if(q&&!KIS)for(let i=0;i<16;i++){const x=480+(i*197%900)+Math.sin(t*.5+i*3)*26,y=560+(i*173%720)+Math.cos(t*.4+i)*18;X.globalAlpha=nF*(.3+.7*Math.max(0,Math.sin(t*1.7+i*2)));gl(x,y,16)}X.globalAlpha=1;X.globalCompositeOperation='source-over'}
 if(q&&hv){const sw=vw/Z,shh=vh/Z;X.fillStyle='#fff';X.strokeStyle='rgba(190,225,245,.65)';X.lineWidth=1.6;X.beginPath();for(let i=0;i<(hv==='kar'?70:90);i++){const v=hv==='kar'?26+i%5*9:420,x=x0+((i*83.7+(hv==='kar'?Math.sin(t*.7+i)*22+t*8:-t*60))%sw+sw)%sw,y=y0+((i*57.3+t*v)%shh+shh)%shh;if(hv==='kar'){const r=1.4+i%4*.7;X.moveTo(x+r,y);X.arc(x,y,r,0,TAU)}else{X.moveTo(x,y);X.lineTo(x-3,y+13)}}hv==='kar'?X.fill():X.stroke()}
 // etiketler ve baloncuklar
 for(const[g,x,y]of LB){const o=S.lv>=GR[g].lv,n=GR[g].n.split(' ')[0];label(o?n+' al':`${n}: ${GR[g].lv}. seviye`,x,y,13,'#fff',o?'#d8344a':'#2f5f45c8')}
 if(S.land<NP1)label('Üst tarla bitince burası da açılır',520,1350,13,'#fff','#2f5f45c8');if(S.lv<3)label('3. seviye',1020,1090);if(S.lv<2)label('2. seviye',1165,1076);if(S.lv<5)label('Tekne: 5. seviye',1040,206);if(S.lv<4)label('Balık: 4. seviye',900,1360);
 for(const g in GR){const d=GR[g];(S.an[g]||[]).forEach((a,i)=>{const[x,y]=unit(g,i),r=a.e&&T>=a.e,h=g==='inek'?50:g==='keci'?48:g==='koyun'?38:d.at?(g==='ari'?46:80):34;if(r)bubble(d.out,x,y-h,t,1);else if(!a.e&&d.feed)bubble(d.feed[0],x,y-h,t,1)})}
 for(const b in S.bl){const[x,y]=BI[b].at,d=S.bl[b].q.find(c=>T>=c.e),w=S.bl[b].q.find(c=>T<c.e),h=b==='mutfak'?100:b==='degirmen'?122:100;if(d)bubble(d.r,x-20,y-h,t);else if(w)bubble(w.r,x-20,y-h,t,1,Math.min(1,Math.max(0,(T-w.s)/(w.e-w.s))))}
 if(S.gift.d!==today())bubble('hediye',706,520,t);if(S.orders.some(o=>o.w&&can(o.w)))bubble('para',660,1096,t);if(S.lv>1&&S.ca!==today())bubble('hediye',1165,1082,t,1);if(S.tz.some(z=>z&&T>=z.e))bubble('para',1020,1088,t);if(S.lv>=5&&bv&&bt>3)bubble(S.te.cr.some(c=>!c.d&&crate(c))?'para':'sandik',1085,150,t,1);if(S.lv>=4&&S.ol.n>=5)bubble('olta',872,1366,t,1);
 for(const g of GU)if(g.var&&!g.git)bubble(g.k,g.x,g.y-62,t,1);
 if(S.land<NP){const[x,y]=pc(S.land);if(S.coin>=landC(S.land))label(nf(landC(S.land)),x,y+11,12,'#12393d','#ffc32e')}
 if(placing){const o=free(placing.x,placing.y,placing.me);X.fillStyle=o?'rgba(255,255,255,.6)':'rgba(216,52,74,.6)';X.beginPath();X.ellipse(placing.x,placing.y,38,18,0,0,TAU);X.fill();X.globalAlpha=o?1:.6;D(sprite('d'+placing.k,104,116,52,98,()=>DC[placing.k]()),placing.x,placing.y);X.globalAlpha=1}
 const bb=$('dock').hidden?null:[wx(vw/2-Math.min(vw,560)*.125),wy(vh-46)];
 for(const p of PT){X.globalAlpha=Math.min(1,p.l/p.m*2);if(p.a){if(!bb)continue;const f=1-p.l/p.m,e=f*f,i=icon(p.k),s=26*(1-f*.4);X.globalAlpha=1;X.drawImage(i.c,p.x0+(bb[0]-p.x0)*e-s/2,p.y0+(bb[1]-p.y0)*e-Math.sin(f*3.14)*46-s/2,s,s)}else if(p.k){const i=icon(p.k);X.drawImage(i.c,p.x-24,p.y-14,28,28);X.font='800 19px "Baloo 2",sans-serif';X.textAlign='left';X.textBaseline='middle';X.lineWidth=5;X.lineJoin='round';X.strokeStyle='#12393d';X.strokeText(p.t,p.x+6,p.y+1);X.fillStyle='#fff';X.fillText(p.t,p.x+6,p.y+1)}else if(p.h){X.save();X.translate(p.x,p.y);const o=G;G=X;kalp(0,0,.8,'#e4475c');G=o;X.restore()}else{X.fillStyle=p.c;X.beginPath();X.arc(p.x,p.y,p.r,0,TAU);X.fill()}}X.globalAlpha=1}
const Qx=(c,...p)=>{X.fillStyle=c;X.beginPath();p.forEach((a,i)=>i?X.lineTo(...a):X.moveTo(...a));X.fill()};

/* ---------- Dokunma ---------- */
const PTR=new Map();let vel=[0,0],pinch=0,moved=0,last=0,downAt=[0,0];
function act(i){if(i<0||i>=S.land||paint.done.has(i))return;const p=S.plots[i];if(paint.m==='h'&&ripe(p)){if(!harvest(i))return paint=null;paint.done.add(i)}else if(paint.m==='e'&&!p){if(!plant(i,seed))return paint=null;paint.done.add(i)}}
const petAt=(x,y)=>Object.keys(RT.pet).find(k=>{const a=RT.pet[k];return(k==='kedi'||S.pet[k])&&Math.abs(x-a.x)<20&&y<a.y+8&&y>a.y-34});
function hit(x,y){const g=GU.find(g=>g.var&&!g.git&&Math.abs(x-g.x)<20&&y<g.y+6&&y>g.y-98);if(g)return['misafir',g];const pt=petAt(x,y);if(pt)return['pet',pt];const i=inPlot(x,y+4);if(i>=0)return['plot',i];
 for(const d of[...S.decor].sort((a,b)=>b.y-a.y))if(Math.abs(x-d.x)<24&&y<d.y+12&&y>d.y-52)return['decor',d];
 for(const[a,b,w,h,k]of BOX)if(x>a&&x<a+w&&y>b&&y<b+h)return[k];if(Math.hypot((x-1010)/170,(y-1406)/74)<1)return['gol'];
 for(const g in GR){const d=GR[g];if(d.pen&&(inPen(d.pen,x,y,1.05)||inPen(d.pen,x,y+18,.9)))return['an',g];if(d.at?.some(([a,b],i)=>i<=(S.an[g]?.length||1)-1&&Math.abs(x-a-(S.an[g]?.length?0:g==='ari'?40:12))<34&&y<b+14&&y>b-(g==='ari'?46:92)))return['an',g]}}
const kilit=(l,n)=>S.lv<l&&(bad(`${n} ${l}. seviyede açılır.`),true);
function tap(x,y){const h=hit(x,y);if(!h)return;const[k,a]=h;TAPT[k]=performance.now();if(k==='pet')love(a);else if(k==='misafir')openS('misafir',a);else if(k.startsWith('b:')){const b=k.slice(2);if(!S.bl[b])return S.lv<BI[b].lv?bad(`${BI[b].n} ${BI[b].lv}. seviyede açılır.`):openS('shop',1);doneQ(b).length?collect(b):openS('cook',b)}
 else if(k==='ambar')openS('barn');else if(k==='pano')openS('orders');else if(k==='posta')gift();else if(k==='tezgah')kilit(3,'Tezgâh')||openS('tezgah');else if(k==='cark')kilit(2,'Şans çarkı')||wheel();else if(k==='iskele')kilit(5,'Tekne')||openS('tekne');else if(k==='gol')kilit(4,'Balık tutma')||fishing();else if(k==='an')tend(a);else if(k==='decor')openS('decor',a);
 else if(k==='plot'){const p=S.plots[a];if(a>=S.land)return a===S.land?openS('shop',3):toast('Önce tabelalı tarlayı aç.');if(!p)seedbar(1);else if(!ripe(p))water(a)}}
cv.addEventListener('pointerdown',e=>{try{cv.setPointerCapture(e.pointerId)}catch{}PTR.set(e.pointerId,[e.clientX,e.clientY]);moved=0;vel=[0,0];cam2=null;downAt=[e.clientX,e.clientY];last=e.timeStamp;
 if(PTR.size===2){paint=null;const[a,b]=[...PTR.values()];pinch=Math.hypot(a[0]-b[0],a[1]-b[1]);moved=99;return}
 if(placing)return;const x=wx(e.clientX),y=wy(e.clientY);if(petAt(x,y))return;const i=inPlot(x,y+4);if(i>=0&&i<S.land){const p=S.plots[i];if(ripe(p))paint={m:'h',done:new Set()};else if(!p&&seed)paint={m:'e',done:new Set()};if(paint)act(i)}});
cv.addEventListener('pointermove',e=>{const o=PTR.get(e.pointerId);if(!o)return;const n=[e.clientX,e.clientY],dx=n[0]-o[0],dy=n[1]-o[1];PTR.set(e.pointerId,n);
 if(PTR.size===2){const[a,b]=[...PTR.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]),mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,px=wx(mx),py=wy(my);if(pinch)Z=Math.min(2.4,Math.max(zmin,Z*d/pinch));pinch=d;cx=px-(mx-vw/2)/Z-dx/2/Z;cy=py-(my-vh/2)/Z-dy/2/Z;clampC();return}
 moved=Math.max(moved,Math.hypot(n[0]-downAt[0],n[1]-downAt[1]));
 if(paint){const s=Math.ceil(Math.hypot(dx,dy)/14)||1;for(let k=1;k<=s&&paint;k++)act(inPlot(wx(o[0]+dx*k/s),wy(o[1]+dy*k/s)+4));return}
 if(placing){placing.x+=dx/Z;placing.y+=dy/Z;placing.x=Math.min(W,Math.max(0,placing.x));placing.y=Math.min(H,Math.max(300,placing.y));const sx=(placing.x-cx)*Z+vw/2,sy=(placing.y-cy)*Z+vh/2;if(sx<50||sx>vw-50)cx+=dx/Z;if(sy<170||sy>vh-170)cy+=dy/Z;clampC();return}
 if(moved<8)return;cx-=dx/Z;cy-=dy/Z;const dt=Math.max(8,e.timeStamp-last);vel=[-dx/dt*1e3/Z,-dy/dt*1e3/Z];last=e.timeStamp;clampC()});
const pup=e=>{if(!PTR.delete(e.pointerId))return;pinch=0;if(e.type==='pointerup'&&moved<8&&!paint&&!placing&&!PTR.size)tap(wx(e.clientX),wy(e.clientY));if(e.timeStamp-last>90)vel=[0,0];if(!PTR.size)paint=null;else moved=99};
cv.addEventListener('pointerup',pup);cv.addEventListener('pointercancel',pup);
cv.addEventListener('wheel',e=>{e.preventDefault();cam2=null;const x=wx(e.clientX),y=wy(e.clientY);Z=Math.min(2.4,Math.max(zmin,Z*Math.exp(-e.deltaY*.0012)));cx=x-(e.clientX-vw/2)/Z;cy=y-(e.clientY-vh/2)/Z;clampC()},{passive:false});
document.addEventListener('gesturestart',e=>e.preventDefault());document.addEventListener('contextmenu',e=>{if(!/INPUT|TEXTAREA/.test(e.target.tagName))e.preventDefault()});
