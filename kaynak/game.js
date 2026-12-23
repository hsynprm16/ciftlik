/* ---------- Veriler ---------- */
const SN=1e3,DK=60e3,SA=3600e3;
const CR={ // ekinler: seviye, süre, tohum, xp, verim
bugday:{n:'Buğday',lv:1,t:30*SN,c:0,x:1},havuc:{n:'Havuç',lv:2,t:90*SN,c:4,x:2},domates:{n:'Domates',lv:3,t:4*DK,c:7,x:4},misir:{n:'Mısır',lv:4,t:8*DK,c:10,x:6},cilek:{n:'Çilek',lv:5,t:20*DK,c:16,x:10},aycicegi:{n:'Ayçiçeği',lv:7,t:45*DK,c:24,x:16},kabak:{n:'Balkabağı',lv:9,t:2*SA,c:40,x:30},lavanta:{n:'Lavanta',lv:11,t:4*SA,c:60,x:45}};
const IT={ // ad, satış fiyatı
bugday:['Buğday',5],havuc:['Havuç',9],domates:['Domates',15],misir:['Mısır',21],cilek:['Çilek',36],aycicegi:['Ayçiçeği',58],kabak:['Balkabağı',105],lavanta:['Lavanta',170],yumurta:['Yumurta',18],sut:['Süt',60],yun:['Yün',110],bal:['Bal',90],zeytin:['Zeytin',40],seftali:['Şeftali',55],
ekmek:['Ekmek',28],menemen:['Menemen',100],peynir:['Peynir',165],recel:['Çilek reçeli',155],kazak:['Yün kazak',300],zeytinyagi:['Zeytinyağı',270],komposto:['Şeftali kompostosu',300],kahvalti:['Köy kahvaltısı',480],tatli:['Kabak tatlısı',420],sabun:['Lavanta sabunu',980]};
const GR={ // hayvanlar, ağaçlar, kovanlar
tavuk:{n:'Tavuk',lv:2,c:60,max:4,t:3*DK,out:'yumurta',q:1,feed:['bugday',1],x:3,pen:[582,655]},
inek:{n:'İnek',lv:4,c:200,max:3,t:10*DK,out:'sut',q:1,feed:['misir',2],x:8,pen:[824,655]},
zeytin:{n:'Zeytin ağacı',lv:5,c:250,max:3,t:30*DK,out:'zeytin',q:3,x:10,at:[[545,1000],[478,1040],[606,1050]]},
koyun:{n:'Koyun',lv:6,c:350,max:3,t:25*DK,out:'yun',q:1,feed:['havuc',2],x:16,pen:[822,1030]},
seftali:{n:'Şeftali ağacı',lv:7,c:320,max:3,t:45*DK,out:'seftali',q:3,x:13,at:[[530,1112],[592,1140],[462,1150]]},
ari:{n:'Arı kovanı',lv:8,c:420,max:3,t:40*DK,out:'bal',q:1,x:14,at:[[838,1130],[882,1148],[926,1126]]}};
const RC={ // mutfak
ekmek:{lv:2,t:2*DK,x:5,in:{bugday:3}},menemen:{lv:3,t:4*DK,x:12,in:{yumurta:2,domates:2}},peynir:{lv:4,t:10*DK,x:16,in:{sut:2}},recel:{lv:5,t:12*DK,x:16,in:{cilek:3}},zeytinyagi:{lv:6,t:20*DK,x:25,in:{zeytin:5}},kazak:{lv:6,t:30*DK,x:28,in:{yun:2}},komposto:{lv:7,t:15*DK,x:28,in:{seftali:4}},kahvalti:{lv:8,t:10*DK,x:45,in:{ekmek:1,peynir:1,zeytin:2,bal:1}},tatli:{lv:9,t:30*DK,x:40,in:{kabak:2,bal:1}},sabun:{lv:11,t:40*DK,x:90,in:{lavanta:3,zeytinyagi:1}}};
const DE={lale:['Lale tarhı',40,1],bank:['Bahçe bankı',80,2],kardan:['Kardan adam',120,2],fener:['Bahçe feneri',140,3],piknik:['Piknik örtüsü',220,4],kalpcali:['Kalpli çalı',300,5],kuyu:['Köy kuyusu',450,6],gulkemer:['Gül kemeri',700,7],cesme:['Fıskiyeli çeşme',1200,9]};
const FO=[['Ayşe Teyze','Torunlar geliyor, sofrayı kuracağım.'],['Mehmet Amca','Tarladan döndüm, elim boş kalmasın.'],['Zeynep','Arkadaşlarla sahilde piknik var!'],['Muhtar Kemal','Köy odasında misafir ağırlıyoruz.'],['Elif Öğretmen','Okulda yerli malı haftası var.'],['Balıkçı Rıza','Denize açılmadan bir şeyler alayım.'],['Fırıncı Nuri','Dükkânda malzeme bitmiş, imdat!'],['Nermin Hanım','Pazara çıkamadım, sana güveniyorum.']];
const GO=[ // görevler: metin, olay, adet, ödül
['Olgun buğdayların üzerinde parmağını kaydır','hasat',2,15],['Boş tarlaya dokun, 4 tarlaya buğday ek','ek:bugday',4,15],['Büyüyen 2 ekine dokunup sula','sula',2,15],['Bir siparişi teslim et','siparis',1,40],['Dükkândan bir tavuk al','al:tavuk',1,20],['2 yumurta topla','topla:yumurta',2,25],['Mutfakta ekmek pişir','pisir:ekmek',1,30],['Kedi Pamuk’u sev','sev',1,20],['Çiftliğine bir süs koy','sus',1,40],['Yeni bir tarla aç','tarla',1,40],['Menemen pişir','pisir:menemen',1,60],['Dükkândan bir inek al','al:inek',1,60],['5 sipariş teslim et','siparis',5,120],['Peynir yap','pisir:peynir',1,80],['Bir zeytin ağacı dik','al:zeytin',1,80],['Çilek reçeli kaynat','pisir:recel',1,100],['Dükkândan bir koyun al','al:koyun',1,120],['15 sipariş teslim et','siparis',15,300],['Bir arı kovanı kur','al:ari',1,150],['Köy kahvaltısı hazırla','pisir:kahvalti',1,250],['Lavanta sabunu yap','pisir:sabun',1,500]];
const goal=()=>GO[S.goal]||['10 sipariş teslim et','siparis',10,400];
const need=l=>Math.round(18*l**1.7), landC=n=>Math.round((30*(n-5)**1.35)/10)*10, capC=()=>Math.round(100*((S.cap-60)/30+1)**1.3/10)*10;
const FX=721,FY=760,TW=42,TH=22,NP=20; // tarla ızgarası
const pc=i=>{const x=i%4,y=i/4|0;return[FX+(x-y)*TW,FY+(x+y+1)*TH]};
const now=()=>Date.now();

/* ---------- Kayıt ---------- */
const KEY='ciftlik1';let S,okSave=true,_sv;
const fresh=()=>({v:1,ts:0,name:"Ahsen'in Çiftliği",coin:60,xp:0,lv:1,store:{bugday:3},cap:60,land:6,slots:2,
 plots:Array.from({length:NP},(_,i)=>i<3?{c:'bugday',s:0,e:1,w:1}:null),an:{},cook:[],orders:[],decor:[{k:'lale',x:548,y:752},{k:'lale',x:868,y:768},{k:'kalpcali',x:880,y:930},{k:'bank',x:500,y:940}],goal:0,gp:0,gift:{d:'',n:0},cat:0,set:{snd:1,night:1}});
const num=(v,d=0,m=1e12)=>Number.isFinite(+v)?Math.min(m,Math.max(0,+v)):d;
function clean(o){const f=fresh();if(!o||typeof o!=='object'||o.v!==1)return f;
 for(const k of['ts','coin','xp','goal','gp','cat'])f[k]=num(o[k],f[k]);
 f.lv=Math.max(1,num(o.lv,1,99)|0);f.cap=Math.max(60,num(o.cap,60,3000));f.land=Math.max(6,num(o.land,6,NP)|0);f.slots=Math.max(2,num(o.slots,2,3)|0);
 f.name=String(o.name||f.name).slice(0,24);f.store={};for(const k in IT)if(o.store?.[k]>0)f.store[k]=num(o.store[k])|0;
 f.plots=f.plots.map((_,i)=>{const p=o.plots?.[i];return p&&CR[p.c]?{c:p.c,s:num(p.s),e:num(p.e),w:p.w?1:0}:null});
 for(const g in GR)if(Array.isArray(o.an?.[g]))f.an[g]=o.an[g].slice(0,GR[g].max).map(a=>({e:num(a?.e)}));
 f.cook=(Array.isArray(o.cook)?o.cook:[]).filter(c=>RC[c?.r]).slice(0,3).map(c=>({r:c.r,s:num(c.s),e:num(c.e)}));
 f.orders=(Array.isArray(o.orders)?o.orders:[]).slice(0,3).map(q=>q?.at?{at:num(q.at)}:{f:num(q?.f,0,7)|0,w:Object.fromEntries(Object.entries(q?.w||{}).filter(([k])=>IT[k]).map(([k,v])=>[k,Math.max(1,num(v)|0)])),c:num(q?.c),x:num(q?.x)}).filter(q=>q.at||Object.keys(q.w).length);
 f.decor=(Array.isArray(o.decor)?o.decor:[]).filter(d=>DE[d?.k]).slice(0,120).map(d=>({k:d.k,x:num(d.x,700,W),y:num(d.y,1100,H)}));
 f.gift={d:String(o.gift?.d||'').slice(0,12),n:num(o.gift?.n)|0};f.set={snd:o.set?.snd===0?0:1,night:o.set?.night===0?0:1};return f}
function flush(){clearTimeout(_sv);_sv=0;S.ts=now();try{localStorage.setItem(KEY,JSON.stringify(S));okSave=true}catch{okSave=false}}
const save=()=>{_sv||=setTimeout(flush,300)};

/* ---------- Ses ---------- */
let AC;function snd(k){if(!S.set.snd)return;try{AC??=new(window.AudioContext||webkitAudioContext)();if(AC.state==='suspended')AC.resume();const t=AC.currentTime,
 n=(f,d,at=0,v=.12,ty='triangle',f2)=>{const o=AC.createOscillator(),g=AC.createGain();o.type=ty;o.frequency.setValueAtTime(f,t+at);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+at+d);g.gain.setValueAtTime(0,t+at);g.gain.linearRampToValueAtTime(v,t+at+.01);g.gain.exponentialRampToValueAtTime(.001,t+at+d);o.connect(g).connect(AC.destination);o.start(t+at);o.stop(t+at+d+.02)};
 ({pop(){n(420,.12,0,.12,'sine',820)},ek(){n(260,.1,0,.12,'sine',160)},su(){n(900,.12,0,.05,'sine',400);n(1200,.1,.07,.04,'sine',600)},para(){n(988,.1);n(1319,.22,.08)},ok(){[523,659,784].forEach((f,i)=>n(f,.2,i*.08))},lv(){[523,659,784,1047,1319].forEach((f,i)=>n(f,.35,i*.1,.13))},no(){n(200,.14,0,.08)},mir(){for(let i=0;i<9;i++)n(62,.06,i*.06,.13,'sawtooth')}})[k]?.()}catch{}}

/* ---------- Oyun mantığı ---------- */
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`),nf=n=>Math.floor(n).toLocaleString('tr-TR');
const fmt=ms=>{let s=Math.max(0,Math.ceil(ms/1e3));const h=s/3600|0,m=(s%3600)/60|0;s%=60;return h?`${h} sa${m?` ${m} dk`:''}`:m?`${m} dk${s?` ${s} sn`:''}`:`${s} sn`};
const have=k=>S.store[k]||0,total=()=>Object.values(S.store).reduce((a,b)=>a+b,0);
let _tt;function toast(t){const e=$('toast');e.textContent=t;e.classList.add('on');clearTimeout(_tt);_tt=setTimeout(()=>e.classList.remove('on'),2400)}
const bad=t=>{snd('no');toast(t);return false};
function put(k,n){if(total()+n>S.cap)return bad('Ambar dolu. Biraz ürün sat ya da ambarı büyüt.');S.store[k]=have(k)+n;return true}
const take=(k,n)=>{S.store[k]=have(k)-n;if(S.store[k]<=0)delete S.store[k]};
function pay(c){if(S.coin<c)return bad(`${nf(c-S.coin)} altın daha lazım.`);S.coin-=c;return true}
function ev(k,n=1){const g=goal();if(g[1]===k)S.gp=Math.min(g[2],S.gp+n)}
const ups=[];function xp(n){S.xp+=n;while(S.xp>=need(S.lv)){S.xp-=need(S.lv);S.lv++;const c=S.lv*20;S.coin+=c;ups.push([S.lv,c])}if(ups.length&&!$('up').childElementCount)setTimeout(levelUp,350)}
const ripe=p=>p&&now()>=p.e;
const avail=k=>CR[k]?S.lv>=CR[k].lv:RC[k]?S.lv>=RC[k].lv&&Object.keys(RC[k].in).every(avail):Object.keys(GR).some(g=>GR[g].out===k&&S.an[g]?.length);
function newOrder(){const A=Object.keys(IT).filter(avail),n=Math.min(A.length,1+(Math.random()*Math.min(3,1+S.lv/3)|0)),w={};let v=0;
 for(let i=0;i<n;i++){const L2=A.filter(k=>!w[k]),k=Math.random()<.6?L2[Math.max(0,L2.length-1-(Math.random()*5|0))]:L2[Math.random()*L2.length|0];
  const q=RC[k]?1+(Math.random()*(S.lv>6?2:1.3)|0):CR[k]?2+(Math.random()*(3+S.lv/3)|0):1+(Math.random()*2.6|0);w[k]=q;v+=q*IT[k][1]}
 const used=S.orders.map(o=>o.f);let f;do f=Math.random()*8|0;while(used.includes(f));return{f,w,c:Math.round(v*1.5+6),x:Math.round(v/9)+3}}
function refill(){let ch=0;while(S.orders.length<3){S.orders.push(S.orders.length||S.goal>3?newOrder():{f:0,w:{bugday:4},c:36,x:8});ch=1}S.orders=S.orders.map(o=>o.at&&now()>=o.at?(ch=1,newOrder()):o);return ch}
const can=w=>Object.entries(w).every(([k,n])=>have(k)>=n);

function plant(i,k){const c=CR[k];if(S.coin<c.c)return bad('Bu tohum için altının yetmiyor. Buğday bedava!');S.coin-=c.c;const t=now();S.plots[i]={c:k,s:t,e:t+c.t,w:0};snd('ek');ev('ek:'+k);const[x,y]=pc(i);puff(x,y,'#8a5126');dirty();return true}
function harvest(i){const p=S.plots[i];if(!put(p.c,2))return false;S.plots[i]=null;const[x,y]=pc(i);fly(p.c,2,x,y-16);snd('pop');ev('hasat');ev('hasat:'+p.c);xp(CR[p.c].x);dirty();return true}
function water(i){const p=S.plots[i],[x,y]=pc(i);if(p.w)return toast(`${CR[p.c].n}: ${fmt(p.e-now())} kaldı`);p.w=1;p.e-=(p.e-now())*.25;for(let k=0;k<9;k++)PT.push({x:x+rnd(-20,20),y:y-46+rnd(-8,8),vx:0,vy:rnd(60,110),l:.55,m:.55,c:'#5fc4ec',r:2.4});snd('su');ev('sula');toast(`Sulandı! ${CR[p.c].n} ${fmt(p.e-now())} sonra hazır.`);dirty()}
function buyLand(){if(S.land>=NP)return;if(!pay(landC(S.land)))return;const[x,y]=pc(S.land);S.land++;puff(x,y,'#74b445');snd('ok');ev('tarla');toast('Yeni tarlan hazır!');dirty()}
function tend(g){const d=GR[g],A=S.an[g]||[];if(S.lv<d.lv)return bad(`${d.n} ${d.lv}. seviyede açılır.`);if(!A.length)return openS('shop',0);
 let got=0,fed=0,hungry=0;A.forEach((a,i)=>{const[x,y]=unit(g,i);if(a.e&&now()>=a.e){if(total()+d.q>S.cap){if(!got)bad('Ambar dolu. Biraz ürün sat ya da ambarı büyüt.');got=got||-1;return}put(d.out,d.q);fly(d.out,d.q,x,y-30);a.e=d.feed?0:now()+d.t;xp(d.x);ev('topla:'+d.out,d.q);got=1}});
 if(d.feed)A.forEach((a,i)=>{if(a.e)return;const[k,n]=d.feed;if(have(k)>=n){take(k,n);a.e=now()+d.t;fed=1;const[x,y]=unit(g,i);heart(x,y-30)}else hungry=1});
 if(got>0||fed)snd(got>0?'pop':'ek');else if(got<0)return;else if(hungry)bad(`Yem yok: her ${d.n.toLocaleLowerCase('tr')} ${d.feed[1]} ${IT[d.feed[0]][0].toLocaleLowerCase('tr')} yer.`);else{const m=Math.min(...A.map(a=>a.e));toast(`${IT[d.out][0]}: ${fmt(m-now())} kaldı`)}dirty()}
function buyAn(g){const d=GR[g],A=S.an[g]??=[];if(A.length>=d.max||!pay(d.c*(1+A.length)))return;A.push({e:d.feed?0:now()+d.t});snd('ok');ev('al:'+g);toast(d.feed?`Hoş geldin ${d.n.toLocaleLowerCase('tr')}! Yemi için ağıla dokun.`:`${d.n} yerini aldı.`);const[x,y]=unit(g,A.length-1);puff(x,y,'#fff');dirty()}
function collectCook(){let n=0;S.cook=S.cook.filter(c=>{if(now()<c.e)return true;if(!put(c.r,1))return true;xp(RC[c.r].x);ev('pisir:'+c.r);fly(c.r,1,600,470);n++;return false});if(n)snd('ok');dirty();return n}
function startCook(r){if(S.cook.length>=S.slots)return bad('Bütün ocaklar dolu.');const o=RC[r];if(!can(o.in))return;for(const k in o.in)take(k,o.in[k]);const t=now();S.cook.push({r,s:t,e:t+o.t});snd('ek');dirty()}
function deliver(i){const o=S.orders[i];if(!can(o.w))return;for(const k in o.w)take(k,o.w[k]);S.coin+=o.c;S.orders[i]={at:now()+20*SN};xp(o.x);ev('siparis');snd('para');truck=performance.now();fly('para',o.c,640,1180);toast(`${FO[o.f][0]} teşekkür etti: ${nf(o.c)} altın`);dirty()}
const today=()=>{const d=new Date();return`${d.getFullYear()}-${d.getMonth()+1}-${d.getDate()}`};
function gift(){if(S.gift.d===today())return toast('Posta kutusu boş. Yarın yeni hediye gelecek.');const y=new Date();y.setDate(y.getDate()-1);S.gift.n=S.gift.d===`${y.getFullYear()}-${y.getMonth()+1}-${y.getDate()}`?S.gift.n%7+1:1;S.gift.d=today();const c=25+S.gift.n*15+S.lv*5;S.coin+=c;snd('lv');flush();modal('hediye','Günün hediyesi',`${S.gift.n}. gün. Her gün uğrarsan hediye büyür.`,`<li style="width:auto">${ic('para',44)}<b>${nf(c)} altın</b></li>`);dirty()}
function petCat(){heart(cat.x,cat.y-26);heart(cat.x+8,cat.y-20);heart(cat.x-8,cat.y-22);snd('mir');cat.wait=2.5;ev('sev');if(now()-S.cat>10*DK){S.cat=now();S.coin+=5;fly('para',5,cat.x,cat.y-34);toast('Pamuk mırladı ve 5 altın buldu!')}else toast('Pamuk mırlıyor…');dirty()}

/* ---------- Dünya ---------- */
const W=1400,H=1500,cv=$('cv'),X=cv.getContext('2d',{alpha:false});let vw=0,vh=0,dpr=1,Z=1,cx=700,cy=740,zmin=.6;
let ground,PT=[],truck=-1e9,cat={x:668,y:598,tx:668,ty:598,wait:2,f:1},RT={},placing=null,seed=null,paint=null;
const still=matchMedia('(prefers-reduced-motion:reduce)');
function mkGround(){const s=1.5,c=document.createElement('canvas');c.width=W*s;c.height=H*s;G=c.getContext('2d');G.scale(s,s);
 G.fillStyle=LG(0,0,0,120,'#8fd9f0','#dff5f3');G.fillRect(0,0,W,130);E(1010,58,30,30,'#fff3c4');
 for(const[x,y,q]of[[240,50,1],[620,36,.8],[1180,80,.9]]){for(const[a,b,r]of[[-34,4,16],[-12,-6,22],[14,-2,20],[36,5,14]])E(x+a*q,y+b*q,r*q,r*.7*q,'#fff')}
 P('#9cc9c4','M0 118Q120 60 260 96Q380 50 520 100Q640 66 760 104Q900 44 1040 96Q1180 58 1400 112V140H0Z');P('#74b3a4','M0 128Q180 88 330 116Q470 92 600 122Q820 86 980 118Q1200 90 1400 124V142H0Z');
 G.fillStyle=LG(0,130,0,290,'#3fa9c9','#5cc6d3','#9be3d9');G.fillRect(0,130,W,220);
 for(let i=0;i<70;i++){const x=sr()*W,y=140+sr()*105,w=8+(y-130)*.22*sr();L('#ffffff70',1.6,`M${x} ${y}h${w}`)}
 for(const[x,y,q,k]of[[560,176,1,'#e4475c'],[905,196,1.3,'#fff'],[300,205,1.2,'#ffc32e']]){P('#0a616340',`M${x-22*q} ${y+3}H${x+22*q}L${x+10*q} ${y+8*q}H${x-12*q}Z`);P('#fff',`M${x-22*q} ${y-6*q}H${x+22*q}L${x+15*q} ${y+3*q}H${x-15*q}Z`);P(k,`M${x+1*q} ${y-40*q}L${x+18*q} ${y-9*q}H${x+1*q}Z`);P('#e8f4f4',`M${x-2*q} ${y-34*q}L${x-15*q} ${y-9*q}H${x-2*q}Z`)}
 const co=(d,k)=>P(k,`M0 ${268+d}Q150 ${238+d} 300 ${262+d}T620 ${258+d}T920 ${266+d}T1180 ${250+d}T1400 ${268+d}V${H}H0Z`);co(-9,'#ffffffb0');co(0,'#f5e2ae');co(16,'#ead18f');co(30,LG(0,290,0,H,'#8ed05c','#7cc44e','#74bb49'));
 for(let i=0;i<150;i++)E(sr()*W,320+sr()*1160,30+sr()*70,12+sr()*24,i%2?'#ffffff10':'#4f9a3012');
 // yollar
 const yol=(w,k)=>{L(k,w,'M640 540Q690 575 700 620Q712 700 706 735');L(k,w,'M680 975Q690 1060 712 1120Q716 1180 716 1215')};yol(34,'#c79a5e');yol(27,'#e3c088');
 G.fillStyle='#b98d55';G.fillRect(0,1196,W,64);G.fillStyle='#dcb97f';G.fillRect(0,1199,W,55);for(let x=0;x<W;x+=52)RR('#f1dcae',x,1224,26,4,2);
 for(let i=0;i<260;i++){const x=sr()*W,y=310+sr()*1180;if(y>1185&&y<1268)continue;if(sr()<.6)L('#5fa83d',1.5,`M${x} ${y}l-3 -6M${x} ${y}v-8M${x} ${y}l3 -6`);else{const k=['#fff','#ffd84d','#ff9fb6','#c9a6f5'][sr()*4|0];E(x,y,2.4,2,k);E(x+5,y+3,2,1.7,k);E(x,y,.9,.9,'#e79b1b')}}
 // göl
 E(880,1382,112,46,'#4b8f35');E(880,1378,106,42,'#e3c98b');E(880,1379,98,37,'#4fb3cc');E(862,1370,62,18,'#8bdbe6a0');for(const[x,y]of[[935,1390],[915,1400],[830,1396]]){E(x,y,11,5,'#4fa544');E(x+3,y-3,3.4,2.6,'#ff9fb6')}
 for(const[x,y,f]of[[850,1378,1],[892,1368,-1]]){G.save();G.translate(x,y);G.scale(f,1);P('#fff','M-14 -8Q-12 2 0 2Q12 2 11 -5Q6 -9 4 -7Q-6 -10 -14 -8Z');E(8,-12,5,5,'#fff');P('#f5872a','M12 -13L18 -11L12 -10Z');E(9,-13,1,1,'#222');G.restore()}
 // ağaçlar (arkadan öne)
 const T=[];for(let i=0;i<46;i++){T.push([sr()*W,330+sr()*70]);}for(let i=0;i<60;i++){T.push([sr()*290,400+sr()*770]);T.push([1110+sr()*290,400+sr()*770])}for(let i=0;i<34;i++)T.push([sr()*W,1450+sr()*70]);for(let i=0;i<22;i++)T.push([i%2?sr()*420:1020+sr()*380,1300+sr()*160]);
 T.filter(([x,y])=>!(y<420&&x>470&&x<900&&y>352)).sort((a,b)=>a[1]-b[1]).forEach(([x,y])=>{G.save();G.translate(x,y);const s=.85+sr()*.5;sr()<.5?cam(s):yuvarlak(s,sr()<.5?undefined:['#4f9a3c','#73bd4f','#a0d972']);G.restore()});
 ground=c}
function fence(front){const a=100,b=50;const post=(x,y)=>{RR('#d9dee0',x-2.6,y-20,5.2,21,2);RR('#fff',x-2.6,y-20,3.4,21,2)};const seg=(x1,y1,x2,y2)=>{for(const h of[-15,-8])L('#fff',3,`M${x1} ${y1+h}L${x2} ${y2+h}`),L('#cfd8da',1,`M${x1} ${y1+h+2}L${x2} ${y2+h+2}`);for(let i=0;i<=5;i++)post(x1+(x2-x1)*i/5,y1+(y2-y1)*i/5)};if(front){seg(-a,0,0,b);seg(a,0,0,b)}else{seg(-a,0,0,-b);seg(a,0,0,-b)}}
const penFloor=k=>sprite('pf'+k,212,112,106,56,()=>{Q(k?'#b9d978':'#a9c96c',[-100,0],[0,-50],[100,0],[0,50]);for(let i=0;i<26;i++){const x=(sr()-.5)*130,y=(sr()-.5)*54;L('#d9bd6e',1.8,`M${x} ${y}l${sr()*9} ${sr()*4-2}`)}});
const unit=(g,i)=>GR[g].at?GR[g].at[i]:RT[g]?.[i]?[RT[g][i].x,RT[g][i].y]:GR[g].pen;
const inPen=(p,x,y,k=1)=>Math.abs(x-p[0])/(100*k)+Math.abs(y-p[1])/(50*k)<1;
const inPlot=(x,y)=>{const a=(x-FX)/TW,b=(y-FY)/TH,gx=Math.floor((a+b)/2),gy=Math.floor((b-a)/2);return gx>=0&&gx<4&&gy>=0&&gy<5?gy*4+gx:-1};
const BOX=[[525,410,165,125,'ev'],[718,395,165,140,'ambar'],[684,482,44,86,'posta'],[622,1085,76,88,'pano'],[590,1178,100,56,'pano']];
function free(x,y,me){if(x<300||x>1100||y<440||y>1440||(y>1172&&y<1285))return false;const a=(x-FX)/TW,b=(y-FY)/TH,gx=(a+b)/2,gy=(b-a)/2;if(gx>-.7&&gx<4.7&&gy>-.7&&gy<5.7)return false;
 for(const g in GR){const d=GR[g];if(d.pen&&inPen(d.pen,x,y,1.22))return false;if(d.at?.some(p=>Math.hypot(p[0]-x,(p[1]-y)*2)<44))return false}
 for(const[a,b,w,h]of BOX)if(x>a-14&&x<a+w+14&&y>b+h*.45&&y<b+h+14)return false;if(Math.hypot((x-880)/125,(y-1382)/58)<1)return false;if(Math.hypot(x-770,(y-1165)*2)<56)return false;
 return!S.decor.some(d=>d!==me&&Math.hypot(d.x-x,(d.y-y)*1.8)<30)}

/* parçacıklar */
const puff=(x,y,c)=>{for(let i=0;i<8;i++)PT.push({x,y,vx:rnd(-60,60),vy:rnd(-90,-20),g:220,l:.5,m:.5,c,r:rnd(2,4)})};
const heart=(x,y)=>PT.push({x:x+rnd(-6,6),y,vx:rnd(-10,10),vy:-42,l:1.2,m:1.2,h:1});
const fly=(k,n,x,y)=>PT.push({x,y,vx:0,vy:-46,l:1.3,m:1.3,k,t:'+'+nf(n)});

function size(){dpr=Math.min(2.5,devicePixelRatio||1);const o=vw;vw=innerWidth;vh=innerHeight;cv.width=vw*dpr;cv.height=vh*dpr;zmin=Math.max(vw/W,vh/H,.55);if(!o)Z=Math.min(1.35,Math.max(.8,Math.min(vw/425,vh/760)));clampC()}
function clampC(){Z=Math.min(2.4,Math.max(zmin,Z));const a=vw/2/Z,b=vh/2/Z;cx=Math.min(W-a,Math.max(a,cx));cy=Math.min(H-b,Math.max(b,cy))}
const wx=x=>(x-vw/2)/Z+cx,wy=y=>(y-vh/2)/Z+cy;
const D=(s,x,y,o)=>{if(o){X.save();X.translate(x,y);X.transform(o.fx||1,0,o.k||0,o.sy||1,0,0);X.drawImage(s.c,-s.ox,-s.oy,s.w,s.h);X.restore()}else X.drawImage(s.c,x-s.ox,y-s.oy,s.w,s.h)};
const sB=(k,w,h,ox,oy)=>sprite('b'+k,w,h,ox,oy,()=>BL[k]());
function nightF(){if(!S.set.night)return 0;const d=new Date(),h=d.getHours()+d.getMinutes()/60;return h<5.5||h>=19.5?1:h<7.5?(7.5-h)/2:h<17?0:(h-17)/2.5}
const glow=sprite('glow',160,160,80,80,()=>{const g=(G.createRadialGradient(0,0,0,0,0,80));g.addColorStop(0,'rgba(255,214,120,.85)');g.addColorStop(.35,'rgba(255,190,90,.32)');g.addColorStop(1,'rgba(255,170,60,0)');G.fillStyle=g;G.fillRect(-80,-80,160,160)},1);
function bubble(k,x,y,t,small){const b=still.matches?0:Math.sin(t*3+x)*2.5,s=small?.8:1;X.save();X.translate(x,y+b);X.scale(s,s);X.fillStyle='rgba(18,57,61,.28)';X.beginPath();X.arc(0,-19,19,0,TAU);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(0,-22,19,0,TAU);X.moveTo(-6,-6);X.lineTo(0,3);X.lineTo(6,-6);X.fill();const i=icon(k);X.drawImage(i.c,-14,-36,28,28);X.restore()}
function label(t,x,y,sz=13,col='#fff',bg='#12393dd9'){X.font=`700 ${sz}px "Baloo 2",sans-serif`;X.textAlign='center';X.textBaseline='middle';const w=X.measureText(t).width+14;X.fillStyle=bg;X.beginPath();X.roundRect(x-w/2,y-sz*.75,w,sz*1.5,sz*.75);X.fill();X.fillStyle=col;X.fillText(t,x,y+1)}

const SPOT=[[-46,8],[42,2],[2,27],[22,-14]];
function step(dt){for(const g in GR){const p=GR[g].pen,n=S.an[g]?.length||0;if(!p)continue;const A=RT[g]??=[];while(A.length<n){const q=A.length;A.push({x:p[0]+SPOT[q][0],y:p[1]+SPOT[q][1],tx:0,ty:0,wait:rnd(0,3),f:1})}for(const[i,a]of A.entries())walk(a,dt,g==='tavuk'?20:12,()=>{const b=SPOT[i];return[p[0]+b[0]+rnd(-13,13),p[1]+b[1]+rnd(-6,6)]})}
 walk(cat,dt,30,()=>{const s=[[664,600],[752,596],[600,560],[700,730],[655,1000],[690,1080],[740,1130],[780,575]];return s[Math.random()*s.length|0]});
 for(const p of PT){p.l-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;if(p.g)p.vy+=p.g*dt}PT=PT.filter(p=>p.l>0)}
function walk(a,dt,v,pick){if(a.wait>0){a.wait-=dt;a.go=0;if(a.wait<=0)[a.tx,a.ty]=pick();return}const dx=a.tx-a.x,dy=a.ty-a.y,d=Math.hypot(dx,dy);if(d<2){a.wait=rnd(1.5,5);return}a.go=1;a.x+=dx/d*v*dt;a.y+=dy/d*v*dt;if(Math.abs(dx)>2)a.f=dx>0?1:-1}

function draw(ms){const t=ms/1000,q=still.matches?0:1,T=now(),k=dpr*Z;X.setTransform(dpr,0,0,dpr,0,0);X.setTransform(k,0,0,k,dpr*vw/2-cx*k,dpr*vh/2-cy*k);
 X.drawImage(ground,0,0,W,H);
 for(const g of['tavuk','inek','koyun'])D(penFloor(g==='koyun'?1:0),...GR[g].pen);
 const LB=[],N=[],add=(y,f)=>N.push([y,f]);
 for(let i=0;i<NP;i++){const[x,y]=pc(i),p=S.plots[i];if(i>=S.land){D(soil(i===S.land?'sale':'wild'),x,y);continue}D(soil(p?.w&&!ripe(p)?'wet':'dry'),x,y);
  if(p){const f=(T-p.s)/Math.max(1,p.e-p.s),st=f>=1?3:f>.55?2:f>.18?1:0;add(y,()=>{D(crop(p.c,st),x,y-2,st>1&&q?{k:Math.sin(t*1.6+x*.05+y*.03)*.035}:0);if(paint?.done?.has(i))return})}}
 add(530,()=>D(sB('ev',230,190,130,150),620,530));add(531,()=>D(sB('ambar',230,190,110,150),800,530));
 const m=(k2,x,y,w=90,h=90)=>add(y,()=>D(sprite('m'+k2,w,h,w/2,h-14,()=>MISC[k2]()),x,y));m('posta',706,566);m('pano',660,1170,90,96);
 const tt=(ms-truck)/1e3;let tx=640;if(tt<2.4)tx+=tt*tt*170;else if(tt<5)tx=-200+840*(1-(1-(tt-2.4)/2.6)**2);add(1232,()=>D(sprite('kam',110,70,55,58,MISC.kamyon),tx,1232+(tt<5&&q?Math.sin(t*30)*.8:0)));
 add(1165,()=>{X.fillStyle='#8a5a2e';X.fillRect(733,1128,6,38);X.fillRect(801,1128,6,38);X.fillStyle='#b47a41';X.beginPath();X.roundRect(716,1108,108,34,8);X.fill();X.fillStyle='#dd9f60';X.beginPath();X.roundRect(718,1108,104,29,7);X.fill();X.fillStyle='#5a3414';X.font='800 15px "Baloo 2",sans-serif';X.textAlign='center';X.textBaseline='middle';X.fillText(S.name,770,1124,94)});
 for(const g in GR){const d=GR[g],A=S.an[g]||[];if(d.pen){const[x,y]=d.pen;add(y-50,()=>D(sprite('fb',212,100,106,76,()=>fence(0)),x,y));add(y+50,()=>D(sprite('ff',212,100,106,46,()=>fence(1)),x,y));
   if(g==='tavuk')add(y-14,()=>D(sB('kumes',100,80,56,60),x-8,y-14));else add(y-24,()=>D(sprite('yalak',60,30,30,18,()=>{RR('#8a5a2e',-22,-9,44,13,3);RR('#b47a41',-22,-9,44,9,3);E(0,-8,18,4,'#e8c65a')}),x,y-24));
   A.forEach((a,i)=>{const r=RT[g]?.[i];if(r)add(r.y,()=>D(anim(g,r.go&&q?(t*5+i|0)%2:0),r.x,r.y,{fx:r.f}))});if(!A.length)LB.push([g,x,y+14])}
  else d.at.forEach(([x,y],i)=>{const a=A[i];if(a)add(y,()=>D(g==='ari'?sprite('kovan',50,66,25,56,MISC.kovan):sprite('ag'+g+(T>=a.e?1:0),100,116,50,100,()=>agac(g,T>=a.e)),x,y,q&&g!=='ari'?{k:Math.sin(t*1.1+x)*.018}:0));else if(!i&&!A.length)LB.push([g,x+(g==='ari'?40:12),y])})}
 for(const d of S.decor)if(d!==placing?.me)add(d.k==='piknik'?d.y-18:d.y,()=>D(sprite('d'+d.k,92,100,46,82,()=>DC[d.k]()),d.x,d.y));
 add(cat.y,()=>D(anim('kedi',cat.go&&q?(t*7|0)%2:0),cat.x,cat.y,{fx:cat.f}));
 N.sort((a,b)=>a[0]-b[0]);for(const n of N)n[1]();
 if(q){const[a,b]=[570,392];for(let i=0;i<4;i++){const f=(t*.22+i/4)%1;X.fillStyle=`rgba(255,255,255,${.5*(1-f)})`;X.beginPath();X.arc(a+Math.sin(f*5+i)*6+f*16,b-f*58,5+f*10,0,TAU);X.fill()}
  if(S.an.ari?.length)for(let i=0;i<5;i++){const x=880+Math.sin(t*(1+i*.2)+i*2)*52,y=1100+Math.cos(t*(1.3+i*.17)+i)*20;X.fillStyle='#4b2a1c';X.beginPath();X.ellipse(x,y,2.6,1.8,0,0,TAU);X.fill();X.fillStyle='#ffc32e';X.fillRect(x-1,y-1.6,1.6,3.2)}}
 const nF=nightF();if(nF>0){const c=[255-128*nF,255-112*nF,255-48*nF].map(Math.round);X.globalCompositeOperation='multiply';X.fillStyle=`rgb(${c})`;X.fillRect(wx(0),wy(0),vw/Z,vh/Z);X.globalCompositeOperation='lighter';X.globalAlpha=nF;const gl=(x,y,s)=>X.drawImage(glow.c,x-s/2,y-s/2,s,s);gl(562,478,90);gl(654,490,84);gl(758,480,76);for(const d of S.decor)if(d.k==='fener')gl(d.x,d.y-54,200);
   if(q)for(let i=0;i<14;i++){const x=480+(i*97%430)+Math.sin(t*.5+i*3)*26,y=560+(i*173%620)+Math.cos(t*.4+i)*18;X.globalAlpha=nF*(.3+.7*Math.max(0,Math.sin(t*1.7+i*2)));gl(x,y,16)}X.globalAlpha=1;X.globalCompositeOperation='source-over'}
 // baloncuklar
 for(const[g,x,y]of LB){const o=S.lv>=GR[g].lv,n=GR[g].n.split(' ')[0];label(o?n+' al':`${n}: ${GR[g].lv}. seviye`,x,y,13,'#fff',o?'#d8344a':'#2f5f45c8')}
 for(const g in GR){const d=GR[g];(S.an[g]||[]).forEach((a,i)=>{const[x,y]=unit(g,i),r=a.e&&T>=a.e;if(r)bubble(d.out,x,y-(g==='inek'?50:g==='koyun'?38:d.at?(g==='ari'?46:80):34),t,1);else if(!a.e)bubble(d.feed[0],x,y-(g==='inek'?50:g==='koyun'?38:34),t,1)})}
 const cR=S.cook.find(c=>T>=c.e);if(cR)bubble(cR.r,600,430,t);if(S.gift.d!==today())bubble('hediye',706,520,t);if(S.orders.some(o=>o.w&&can(o.w)))bubble('para',660,1096,t);
 if(S.land<NP){const[x,y]=pc(S.land);if(S.coin>=landC(S.land))label(nf(landC(S.land)),x,y+11,12,'#12393d','#ffc32e')}
 if(placing){const o=free(placing.x,placing.y,placing.me);X.fillStyle=o?'rgba(255,255,255,.6)':'rgba(216,52,74,.6)';X.beginPath();X.ellipse(placing.x,placing.y,38,18,0,0,TAU);X.fill();X.globalAlpha=o?1:.6;D(sprite('d'+placing.k,92,100,46,82,()=>DC[placing.k]()),placing.x,placing.y);X.globalAlpha=1}
 for(const p of PT){X.globalAlpha=Math.min(1,p.l/p.m*2);if(p.k){const i=icon(p.k);X.drawImage(i.c,p.x-24,p.y-14,28,28);X.font='800 19px "Baloo 2",sans-serif';X.textAlign='left';X.textBaseline='middle';X.lineWidth=5;X.lineJoin='round';X.strokeStyle='#12393d';X.strokeText(p.t,p.x+6,p.y+1);X.fillStyle='#fff';X.fillText(p.t,p.x+6,p.y+1)}else if(p.h){X.save();X.translate(p.x,p.y);const o=G;G=X;kalp(0,0,.8,'#e4475c');G=o;X.restore()}else{X.fillStyle=p.c;X.beginPath();X.arc(p.x,p.y,p.r,0,TAU);X.fill()}}X.globalAlpha=1}

/* ---------- Dokunma ---------- */
const PTR=new Map();let vel=[0,0],pinch=0,moved=0,last=0,downAt=[0,0];
function act(i){if(i<0||i>=S.land||paint.done.has(i))return;const p=S.plots[i];if(paint.m==='h'&&ripe(p)){if(!harvest(i))return paint=null;paint.done.add(i)}else if(paint.m==='e'&&!p){if(!plant(i,seed))return paint=null;paint.done.add(i)}}
function hit(x,y){if(Math.abs(x-cat.x)<20&&y<cat.y+8&&y>cat.y-32)return['cat'];const i=inPlot(x,y+4);if(i>=0)return['plot',i];
 for(const d of[...S.decor].sort((a,b)=>b.y-a.y))if(Math.abs(x-d.x)<24&&y<d.y+12&&y>d.y-52)return['decor',d];
 for(const[a,b,w,h,k]of BOX)if(x>a&&x<a+w&&y>b&&y<b+h)return[k];
 for(const g in GR){const d=GR[g];if(d.pen&&(inPen(d.pen,x,y,1.05)||inPen(d.pen,x,y+18,.9)))return['an',g];if(d.at?.some(([a,b],i)=>i<=(S.an[g]?.length||1)-1&&Math.abs(x-a-(S.an[g]?.length?0:g==='ari'?40:12))<36&&y<b+14&&y>b-(g==='ari'?46:92)))return['an',g]}}
function tap(x,y){const h=hit(x,y);if(!h)return;const[k,a]=h;if(k==='cat')petCat();else if(k==='ev')S.cook.some(c=>now()>=c.e)?collectCook():openS('cook');else if(k==='ambar')openS('barn');else if(k==='pano')openS('orders');else if(k==='posta')gift();else if(k==='an')tend(a);else if(k==='decor')openS('decor',a);
 else if(k==='plot'){const p=S.plots[a];if(a>=S.land)return a===S.land?openS('shop',2):toast('Önce tabelalı tarlayı aç.');if(!p)seedbar(1);else if(!ripe(p))water(a)}}
cv.addEventListener('pointerdown',e=>{cv.setPointerCapture?.(e.pointerId);PTR.set(e.pointerId,[e.clientX,e.clientY]);moved=0;vel=[0,0];downAt=[e.clientX,e.clientY];last=e.timeStamp;
 if(PTR.size===2){paint=null;const[a,b]=[...PTR.values()];pinch=Math.hypot(a[0]-b[0],a[1]-b[1]);moved=99;return}
 if(placing)return;const x=wx(e.clientX),y=wy(e.clientY);if(Math.abs(x-cat.x)<16&&y<cat.y&&y>cat.y-28)return;const i=inPlot(x,y+4);if(i>=0&&i<S.land){const p=S.plots[i];if(ripe(p))paint={m:'h',done:new Set()};else if(!p&&seed)paint={m:'e',done:new Set()};if(paint)act(i)}});
cv.addEventListener('pointermove',e=>{const o=PTR.get(e.pointerId);if(!o)return;const n=[e.clientX,e.clientY],dx=n[0]-o[0],dy=n[1]-o[1];PTR.set(e.pointerId,n);
 if(PTR.size===2){const[a,b]=[...PTR.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]),mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,px=wx(mx),py=wy(my);if(pinch)Z=Math.min(2.4,Math.max(zmin,Z*d/pinch));pinch=d;cx=px-(mx-vw/2)/Z-dx/2/Z;cy=py-(my-vh/2)/Z-dy/2/Z;clampC();return}
 moved=Math.max(moved,Math.hypot(n[0]-downAt[0],n[1]-downAt[1]));
 if(paint){const s=Math.ceil(Math.hypot(dx,dy)/14)||1;for(let k=1;k<=s&&paint;k++)act(inPlot(wx(o[0]+dx*k/s),wy(o[1]+dy*k/s)+4));return}
 if(placing){placing.x+=dx/Z;placing.y+=dy/Z;placing.x=Math.min(W,Math.max(0,placing.x));placing.y=Math.min(H,Math.max(300,placing.y));const sx=(placing.x-cx)*Z+vw/2,sy=(placing.y-cy)*Z+vh/2;if(sx<50||sx>vw-50)cx+=dx/Z;if(sy<170||sy>vh-170)cy+=dy/Z;clampC();return}
 if(moved<8)return;cx-=dx/Z;cy-=dy/Z;const dt=Math.max(8,e.timeStamp-last);vel=[-dx/dt*1e3/Z,-dy/dt*1e3/Z];last=e.timeStamp;clampC()});
const pup=e=>{if(!PTR.delete(e.pointerId))return;pinch=0;if(e.type==='pointerup'&&moved<8&&!paint&&!placing&&!PTR.size)tap(wx(e.clientX),wy(e.clientY));if(e.timeStamp-last>90)vel=[0,0];if(!PTR.size)paint=null;else moved=99};
cv.addEventListener('pointerup',pup);cv.addEventListener('pointercancel',pup);
cv.addEventListener('wheel',e=>{e.preventDefault();const x=wx(e.clientX),y=wy(e.clientY);Z=Math.min(2.4,Math.max(zmin,Z*Math.exp(-e.deltaY*.0012)));cx=x-(e.clientX-vw/2)/Z;cy=y-(e.clientY-vh/2)/Z;clampC()},{passive:false});
document.addEventListener('gesturestart',e=>e.preventDefault());document.addEventListener('contextmenu',e=>{if(!/INPUT|TEXTAREA/.test(e.target.tagName))e.preventDefault()});

/* ---------- Arayüz ---------- */
function dirty(){save();hud();if(sheet)render();if(!$('seeds').hidden)seedlist()}
function hud(){$('lv').textContent=S.lv;$('fname').textContent=S.name;$('xpb').style.setProperty('--p',Math.min(100,S.xp/need(S.lv)*100)+'%');$('coinb').innerHTML=ic('para',28)+nf(S.coin);
 const g=goal(),ok=S.gp>=g[2],e=$('goal');e.className=ok?'ok':'';e.innerHTML=ok?`${ic('hediye',30)}<span>Görev tamam! Ödülü al</span><em class="coin">${ic('para',22)}${g[3]}</em>`:`<span>${g[0]}</span><em>${S.gp}/${g[2]}</em>`;
 const c=S.cook.filter(c=>now()>=c.e).length,o=S.orders.filter(o=>o.w&&can(o.w)).length;$('bcook').hidden=!c;$('bcook').textContent=c;$('bord').hidden=!o;$('bord').textContent=o}
$('goal').onclick=()=>{const g=goal();if(S.gp<g[2]){const m={siparis:'orders',sus:'shop'}[g[1]]||(/^al/.test(g[1])?'shop':/^pisir/.test(g[1])?'cook':0);if(m)return openS(m,g[1]==='sus'?1:0);if(g[1]==='tarla')return openS('shop',2);return toast(`${g[0]}: ${S.gp}/${g[2]}`)}S.coin+=g[3];S.goal++;S.gp=0;snd('para');xp(5);toast(`${g[3]} altın kazandın!`);dirty()};
$('lvb').onclick=()=>toast(`${S.lv+1}. seviyeye ${nf(need(S.lv)-S.xp)} puan kaldı.`);$('coinb').onclick=()=>openS('barn');$('setb').onclick=()=>openS('set');
function seedbar(on){$('seeds').hidden=!on;$('dock').hidden=on;if(on){if(!seed||S.lv<CR[seed].lv)seed='bugday';seedlist()}else seed=null}
function seedlist(){const l=$('seedl'),s=l.scrollLeft;l.innerHTML=Object.entries(CR).map(([k,c])=>{const o=S.lv>=c.lv;return`<button data-k="${k}" class="${o?k===seed?'on':'':'lock'}">${ic(k,42)}<b>${c.n}</b>${o?`<span>${fmt(c.t)}</span><span class="coin">${c.c?ic('para',16)+c.c:'Bedava'}</span>`:`<span>${c.lv}. seviye</span>`}</button>`}).join('');l.scrollLeft=s}
$('seedl').onclick=e=>{const k=e.target.closest('button')?.dataset.k;if(!k)return;if(S.lv<CR[k].lv)return toast(`${CR[k].n} ${CR[k].lv}. seviyede açılır.`);seed=k;snd('ek');seedlist()};$('seedx').onclick=()=>seedbar(0);
function place(k,me){closeS();seedbar(0);placing={k,me,x:me?me.x:0,y:me?me.y:0};if(!me){let b=1e9;for(let x=320;x<1090;x+=18)for(let y=450;y<1430;y+=14)if(free(x,y)){const d=Math.hypot(x-cx,y-cy);if(d<b){b=d;placing.x=x;placing.y=y}}cx=placing.x;cy=placing.y;clampC()}$('place').hidden=false;$('dock').hidden=true;$('placet').textContent=`${DE[k][0]}: parmağınla sürükle, beğendiğin yere koy.`}
const unplace=()=>{placing=null;$('place').hidden=true;$('dock').hidden=false};
$('placex').onclick=unplace;$('placeok').onclick=()=>{const p=placing;if(!free(p.x,p.y,p.me))return bad('Buraya sığmıyor, biraz kaydır.');if(p.me){p.me.x=p.x;p.me.y=p.y}else{if(!pay(DE[p.k][1]))return;S.decor.push({k:p.k,x:Math.round(p.x),y:Math.round(p.y)});ev('sus');xp(3)}puff(p.x,p.y,'#fff');snd('ok');unplace();dirty()};
let sheet=null,arg=0,selI=null,selN=1,wipe=0;
function openS(k,a=0){seedbar(0);sheet=k;arg=a;selI=null;wipe=0;render();$('shb').scrollTop=0;$('sheet').classList.add('on');$('shade').classList.add('on');snd('ek')}
function closeS(){sheet=null;$('sheet').classList.remove('on');$('shade').classList.remove('on')}
$('shx').onclick=$('shade').onclick=closeS;for(const b of document.querySelectorAll('#dock button'))b.onclick=()=>openS(b.dataset.s);
const price=c=>`<span class="coin">${ic('para',20)}${nf(c)}</span>`,needs=w=>`<div class="need">${Object.entries(w).map(([k,n])=>`<span class="${have(k)<n?'no':''}">${ic(k,24)}${have(k)}/${n}</span>`).join('')}</div>`;
const V={
shop:()=>['Dükkân',()=>{const T=['Canlılar','Süsler','Tarla ve ambar'];let h=`<div class="tabs">${T.map((t,i)=>`<button data-a="tab" data-v="${i}" class="${i==arg?'on':''}">${t}</button>`).join('')}</div>`;
 if(!arg)h+=Object.entries(GR).map(([g,d])=>{const n=S.an[g]?.length||0,c=d.c*(1+n);return`<div class="row">${ic('a_'+g,64)}<div><h3>${d.n} <small style="display:inline">${n}/${d.max}</small></h3><small>${fmt(d.t)} içinde ${d.q} ${IT[d.out][0].toLocaleLowerCase('tr')} verir${d.feed?`, ${d.feed[1]} ${IT[d.feed[0]][0].toLocaleLowerCase('tr')} yer`:''}.</small></div>${S.lv<d.lv?`<button class="go" disabled>${d.lv}. seviye</button>`:n>=d.max?'<button class="go" disabled>Hepsi var</button>':`<button class="go" data-a="an" data-v="${g}">${price(c)}</button>`}</div>`}).join('');
 else if(arg==1)h+=`<p>Koyduğun süse sonradan dokunup taşıyabilir ya da kaldırabilirsin.</p>`+Object.entries(DE).map(([k,[n,c,l]])=>`<div class="row">${ic('d_'+k,64)}<div><h3>${n}</h3><small>${S.decor.filter(d=>d.k===k).length} tane var</small></div>${S.lv<l?`<button class="go" disabled>${l}. seviye</button>`:`<button class="go" data-a="de" data-v="${k}">${price(c)}</button>`}</div>`).join('');
 else h+=`<div class="row">${ic('tarla',64)}<div><h3>Yeni tarla</h3><small>${S.land}/${NP} tarlan var.</small></div>${S.land>=NP?'<button class="go" disabled>Hepsi açık</button>':`<button class="go" data-a="land">${price(landC(S.land))}</button>`}</div><div class="row">${ic('n_barn',64)}<div><h3>Ambarı büyüt</h3><small>${S.cap} yerine ${S.cap+30} ürün saklar.</small></div><button class="go" data-a="cap">${price(capC())}</button></div><div class="row">${ic('n_cook',64)}<div><h3>Üçüncü ocak</h3><small>Mutfakta aynı anda 3 şey pişir.</small></div>${S.slots>2?'<button class="go" disabled>Alındı</button>':`<button class="go" data-a="slot">${price(500)}</button>`}</div>`;return h}],
barn:()=>['Ambar',()=>{const K=Object.keys(IT).filter(have),t=total();if(selI&&!have(selI))selI=null;let h=`<div style="display:flex;justify-content:space-between"><span>${t}/${S.cap} ürün</span><button data-a="gocap" style="color:var(--tqd);text-decoration:underline">Ambarı büyüt</button></div><div class="bar"><i style="width:${t/S.cap*100}%"></i></div>`;
 if(!K.length)return h+'<p>Ambar boş. Tarladan hasat ettiklerin burada birikir.</p>';h+=`<p>Satmak için bir ürüne dokun. Siparişler daha çok kazandırır.</p><div class="cells">${K.map(k=>`<button data-a="sel" data-v="${k}" class="${k===selI?'on':''}">${ic(k,44)}<b>${have(k)}</b>${IT[k][0]}</button>`).join('')}</div>`;
 if(selI){selN=Math.min(Math.max(1,selN),have(selI));h+=`<div class="sell">${ic(selI,40)}<button class="q" data-a="m" aria-label="Azalt">−</button><b>${selN}</b><button class="q" data-a="p" aria-label="Artır">+</button><button class="q" data-a="mx" style="font-size:14px" aria-label="Hepsi">Hepsi</button><button class="go" data-a="sat">Sat ${price(selN*IT[selI][1])}</button></div>`}return h}],
cook:()=>['Mutfak',()=>{let h='<div class="slots">';for(let i=0;i<3;i++){const c=S.cook[i];h+=i>=S.slots?`<button data-a="slot">${ic('n_cook',40)}Üçüncü ocak${price(500)}</button>`:!c?`<div style="color:var(--soft)">Boş ocak</div>`:now()>=c.e?`<button class="ok" data-a="col">${ic(c.r,48)}<b>Topla</b></button>`:`<div>${ic(c.r,48)}${IT[c.r][0]}<b data-e="${c.e}">${fmt(c.e-now())}</b></div>`}
 return h+'</div>'+Object.entries(RC).map(([r,o])=>`<div class="row">${ic(r,60)}<div><h3>${IT[r][0]}</h3>${S.lv<o.lv?`<small>${o.lv}. seviyede açılır</small>`:`<small>${fmt(o.t)}, ambarda ${have(r)} tane</small>${needs(o.in)}`}</div>${S.lv<o.lv?'':`<button class="go" data-a="ck" data-v="${r}" ${can(o.in)&&S.cook.length<S.slots?'':'disabled'}>Pişir</button>`}</div>`).join('')}],
orders:()=>['Siparişler',()=>S.orders.map((o,i)=>o.at?`<div class="ord"><div>${ic('n_ord',44)}<div><h3>Yeni sipariş yolda</h3><small data-e="${o.at}">${fmt(o.at-now())}</small></div></div></div>`:`<div class="ord"><div>${ic('yz'+o.f,56)}<div><h3>${FO[o.f][0]}</h3><small>${FO[o.f][1]}</small></div></div>${needs(o.w)}<div><button class="skip" data-a="sk" data-v="${i}">Başkası gelsin</button><button class="go" data-a="dl" data-v="${i}" ${can(o.w)?'':'disabled'}>Gönder ${price(o.c)}</button></div></div>`).join('')],
decor:()=>[DE[arg.k][0],()=>`<div style="display:grid;justify-items:center;margin-bottom:12px">${ic('d_'+arg.k,120)}</div><div class="two"><button class="go t" data-a="mv">Taşı</button><button class="go" data-a="rm">Kaldır ${price(DE[arg.k][1]/2)}</button></div>`],
set:()=>['Ayarlar',()=>`<div class="fld"><label for="nm">Çiftliğin adı</label><input id="nm" maxlength="24" autocomplete="off" value="${esc(S.name)}"></div><button class="sw ${S.set.snd?'on':''}" data-a="snd" aria-pressed="${!!S.set.snd}">Sesler<i></i></button><button class="sw ${S.set.night?'on':''}" data-a="ngt" aria-pressed="${!!S.set.night}">Hava kararınca çiftlikte de gece olsun<i></i></button><div class="fld" style="margin-top:14px"><label for="bk">Yedek kodu</label><p>${okSave?'Oyun bu cihaza kendiliğinden kaydediliyor.':'Bu tarayıcı kayıt yapmaya izin vermiyor; çıkmadan yedek kodunu sakla.'} Başka telefona geçmek için kodu kopyala, orada buraya yapıştır.</p><textarea id="bk" spellcheck="false" autocomplete="off" placeholder="Yedek kodunu buraya yapıştır"></textarea></div><div class="two"><button class="go t" data-a="cp">Kodu kopyala</button><button class="go t" data-a="ld">Kodu yükle</button></div><button class="go" style="width:100%" data-a="wp">${wipe?'Emin misin? Her şey silinecek':'Baştan başla'}</button>`]};
function render(){const[t,f]=V[sheet]();$('sht').textContent=t;if(sheet==='set'&&document.activeElement?.closest('#shb'))return;$('shb').innerHTML=f()}
const enc=()=>btoa(unescape(encodeURIComponent(JSON.stringify(S)))),dec=s=>JSON.parse(decodeURIComponent(escape(atob(s.trim()))));
const AX={tab(v){arg=+v;render();$('shb').scrollTop=0},an(v){buyAn(v)},de(v){if(S.coin<DE[v][1])return bad(`${nf(DE[v][1]-S.coin)} altın daha lazım.`);place(v)},land(){buyLand()},cap(){if(pay(capC())){S.cap+=30;snd('ok');toast('Ambar büyüdü!');dirty()}},slot(){if(S.slots<3&&pay(500)){S.slots=3;snd('ok');dirty()}},gocap(){openS('shop',2)},
sel(v){selI=v;selN=1;render()},m(){selN--;render()},p(){selN++;render()},mx(){selN=1e9;render()},sat(){const c=selN*IT[selI][1];take(selI,selN);S.coin+=c;snd('para');ev('sat',selN);toast(`${nf(c)} altın kazandın.`);selN=1;dirty()},
ck(v){startCook(v)},col(){collectCook()},dl(v){closeS();cx=700;cy=1080;clampC();deliver(+v)},sk(v){S.orders[v]={at:now()+60*SN};dirty()},mv(){place(arg.k,arg)},rm(){S.decor=S.decor.filter(d=>d!==arg);S.coin+=DE[arg.k][1]/2;closeS();snd('para');dirty()},
snd(){S.set.snd^=1;snd('pop');dirty()},ngt(){S.set.night^=1;dirty()},async cp(){const c=enc();$('bk').value=c;try{await navigator.clipboard.writeText(c);toast('Yedek kodu kopyalandı.')}catch{$('bk').select();toast('Kod kutuda. Basılı tutup kopyala.')}},ld(){let o;try{o=dec($('bk').value)}catch{}if(o?.v!==1)return bad('Bu kod geçerli değil. Tamamını yapıştırdığından emin ol.');S=clean(o);RT={};flush();closeS();toast('Çiftlik geri geldi!');hud()},wp(){if(!wipe){wipe=1;return render()}S=clean(null);refill();RT={};flush();closeS();hud();toast('Yeni bir çiftlik, yeni bir başlangıç.')}};
$('shb').onclick=e=>{const b=e.target.closest('[data-a]');if(b&&!b.disabled)AX[b.dataset.a](b.dataset.v)};
$('shb').addEventListener('input',e=>{if(e.target.id==='nm'){S.name=e.target.value.trim()||fresh().name;save();hud()}});
function modal(i,t,p,li,bt='Harika!'){$('up').innerHTML=`<div role="dialog" aria-label="${t}"><div class="big">${ic(i,96)}</div><h2>${t}</h2><div class="mp">${p}</div><ul>${li}</ul><button class="go">${bt}</button></div>`;$('up').hidden=false;$('up').querySelector('.go').onclick=()=>{$('up').innerHTML='';$('up').hidden=true;if(ups.length)levelUp()}}
function levelUp(){if($('up').childElementCount||!ups.length)return;const[l,c]=ups.shift(),li=[];li.push(['para',`${c} altın`]);for(const k in CR)if(CR[k].lv===l)li.push([k,CR[k].n]);for(const g in GR)if(GR[g].lv===l)li.push(['a_'+g,GR[g].n]);for(const r in RC)if(RC[r].lv===l)li.push([r,IT[r][0]]);for(const d in DE)if(DE[d][2]===l)li.push(['d_'+d,DE[d][0]]);snd('lv');seedbar(0);
 modal('xp',`${l}. seviye!`,li.length>1?'Yeni açılanlar:':'Çiftliğin büyüyor.',li.map(([i,n])=>`<li>${ic(i,56)}${n}</li>`).join(''));for(let i=0;i<24;i++)PT.push({x:cx+rnd(-120,120),y:cy-rnd(0,160),vx:rnd(-40,40),vy:rnd(-120,-20),g:160,l:1.6,m:1.6,c:['#d8344a','#ffc32e','#0f8b8d','#fff'][i%4],r:rnd(3,5)})}

/* ---------- Başlat ---------- */
function start(d){let o;try{o=JSON.parse(localStorage.getItem(KEY))}catch{}if(d?.v===1&&(!o||d.ts>=o.ts))o=d;S=clean(o);refill();mkGround();size();
 for(const i of document.querySelectorAll('img[data-i]'))i.outerHTML=ic(i.dataset.i,50);$('setb').innerHTML=ic('n_set',26);hud();
 addEventListener('resize',size);addEventListener('pagehide',flush);document.addEventListener('visibilitychange',()=>document.hidden&&flush());
 let p=0;const loop=t=>{requestAnimationFrame(loop);const g=t-p;if(g<(PTR.size||Math.abs(vel[0])+Math.abs(vel[1])>9?12:28))return;p=t;const dt=Math.min(.1,g/1e3);if(!PTR.size&&(vel[0]||vel[1])){cx+=vel[0]*dt;cy+=vel[1]*dt;const f=Math.exp(-dt*6);vel=[vel[0]*f,vel[1]*f];if(Math.hypot(...vel)<6)vel=[0,0];clampC()}step(dt);draw(t)};requestAnimationFrame(loop);
 let was='';ipucu();setInterval(()=>{const c=refill();for(const e of document.querySelectorAll('[data-e]'))e.textContent=fmt(e.dataset.e-now());const k=S.cook.map(c=>now()>=c.e).join();if(c||k!==was){was=k;hud();if(sheet&&sheet!=='set')render();if(c)save()}},500)}
// iPhone'da ana ekrana eklenmeden oynanırsa kayıt Safari'de kalır: ilk açılışta bir kez söyle
function ipucu(){if(!/iPhone|iPad/.test(navigator.userAgent)||navigator.standalone||self!==top||S.goal>0)return;modal('ev','Önce ana ekrana ekle','<p>Safari’de Paylaş’a, sonra “Ana Ekrana Ekle”ye dokun. Oyunu oradan aç; çiftliğin o simgede kayıtlı kalır.</p>','','Şimdilik böyle bakayım')}
// Yeni sürüm yayınlanınca uygulamaya dönüldüğünde kendiliğinden gelsin
if(/\.github\.io$/.test(location.hostname)){let et='';const bak=async()=>{try{const e=(await fetch(location.pathname,{method:'HEAD',cache:'no-store'})).headers.get('etag');if(et&&e&&e!==et){flush();location.reload()}et=e||et}catch{}};bak();document.addEventListener('visibilitychange',()=>document.hidden||placing||sheet||bak())}
window.claude?.hot?.snapshot?.(()=>S);
if(window.claude?.hot?.ready)window.claude.hot.ready(start);else start(window.claude?.hot?.data);
