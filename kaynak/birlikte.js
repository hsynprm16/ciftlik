/* ---------- Birlikte oynama: hediye, sen yokken, haftalık hedef, yan yana anlar ----------
   Yalnız ortak çiftlikte görünür. Kalıcı olan S.hd, S.kim ve S.hf içindedir, anlık hareket oyuncu mesajıyla gider. */
const diger=()=>BEN===1?2:1,yenile=()=>{if(sheet)render()};

/* ---- not ve hediye ---- */
const HD_MAX=5;let hdK='gul',hdM='',hdSay=-1;
const banaGelen=()=>S.hd.filter(q=>!q.a&&q.b!==BEN),bekleyen=()=>S.hd.filter(q=>!q.a&&q.b===BEN);
function hediyeGonder(k,m){if(!ortakMi()||!Object.hasOwn(HEDIYE,k))return false;if(bekleyen().length>=HD_MAX)return bad(`${KIM[diger()]} önce bekleyen ${HD_MAX} hediyeyi açsın.`);
 S.hd.push({i:yeniKimlik(),k,b:BEN,m:String(m||'').trim().slice(0,140),t:now(),a:0});snd('ok');dirty();return true}
function hediyeAc(){const q=banaGelen().sort((a,b)=>a.t-b.t)[0];if(!q||acik())return;q.a=now();snd('lv');for(let i=0;i<9;i++)heart(kz.x+rnd(-26,30),kz.y-rnd(20,80));
 modal('hd_'+q.k,`${KIM[q.b]} sana ${q.k==='kahve'?HEDIYE.kahve[0]:kc(HEDIYE[q.k][0])} gönderdi`,q.m?`<div class="mek">${esc(q.m)}<b>${KIM[q.b]}</b></div>`:'Seni düşünmüş!','','Ne güzel!');dirty()}
/* açılmamış paketler alıcının karakterinin yanında durur */
function paketler(){if(sahne!=='ciftlik'||!ortakMi())return[];const L=[],b=banaGelen().length,e=kz2Goster(),yan=k=>k===1?-32:32;if(b)L.push([kz.x+yan(BEN),kz.y+4,b]);if(e&&bekleyen().length)L.push([e.x+yan(diger()),e.y+4,0]);return L}
const paketMi=(x,y)=>paketler().some(([a,b,n])=>n&&Math.abs(x-a)<22&&y<b+8&&y>b-66),esMi=(x,y)=>{const e=kz2Goster();return!!e&&ortakMi()&&Math.abs(x-e.x)<18&&y<e.y+6&&y>e.y-80};
const hatiralar=()=>{const L=S.hd.filter(q=>q.a).sort((a,b)=>b.t-a.t);return L.length?L.map(q=>`<small class="tar">${esc(new Date(q.t).toLocaleDateString('tr-TR',{day:'numeric',month:'long'}))}</small><div class="hat">${ic('hd_'+q.k,52)}<div><h3>${HEDIYE[q.k][0]}</h3><small>${KIM[q.b]} gönderdi</small>${q.m?`<p>${esc(q.m)}</p>`:''}</div></div>`).join(''):`<p>Burada henüz hatıra yok. ${KIM[diger()]} karakterine dokunup ilk hediyeyi sen gönder!</p>`};

/* ---- yan yana anlar ---- */
const ANLAR={el:['El salla','hd_el','sana el sallıyor!',3.2],saril:['Sarıl','hd_kalp','sana sarıldı!',4.5],dans:['Dans et','hd_dans','seninle dans ediyor!',7]};
let an=null,benimAn=null,sonAn='',anK=0;
const yanimda=()=>ortakMi()&&!!kz2&&kz2Var()&&kz2.s===sahne;
/* bas: hareketi başlatan. Kayıtlı yerler değişmez, karakterler yalnız çizilirken yan yana gelir. */
function anBasla(k,bas){const h=bas===kz?kz2:kz;an={k,bas,t0:performance.now(),sn:ANLAR[k]?.[3]||1e9,s:sahne,x:h.x,y:h.y};anK=0}
const anKamera=()=>{const o=an.k==='el'?an.bas:an;cam2={x:o.x,y:o.y-36,z:Math.min(ZMAX,Math.max(Z,1.5))};vel=[0,0]};
function anYap(k){closeS();if(!yanimda())return bad(`${KIM[diger()]} şu an yanında değil.`);if(an)return;benimAn={k,i:yeniKimlik(),t:now()};anBasla(k,kz);anKamera();snd(k==='dans'?'lv':'ok')}
const anMesaj=()=>benimAn&&now()-benimAn.t<8e3?{k:benimAn.k,i:benimAn.i}:null;
/* geç gelen ya da tekrar gelen hareket oynatılmaz */
function anGeldi(p){const h=p?.h;if(!h||!Object.hasOwn(ANLAR,h.k)||typeof h.i!=='string'||h.i===sonAn)return;sonAn=h.i;if(Math.abs(now()-(+p.t||0))>10e3||!yanimda()||foto)return;
 anBasla(h.k,kz2);toast(`${KIM[diger()]} ${ANLAR[h.k][2]}`);snd('ok');if(!sheet&&!acik()&&!tut&&!placing&&!duz&&!paint&&!PTR.size&&$('seeds').hidden)anKamera()}
function anYer(k){if(!an)return null;const t=(performance.now()-an.t0)/1e3,e=kz2Goster();if(t>an.sn||an.s!==sahne||!e||tut?.k==='kz'){an=null;return null}
 const q=still.matches?0:1,b=k===an.bas;if(an.k==='el')return b?{x:k.x,y:k.y-Math.abs(Math.sin(t*6))*5*q,f:k.f,e:Math.sin(t*9)*.05*q}:null;
 const y=b?-1:1;if(an.k==='saril')return{x:an.x+y*13,y:an.y+(b?.5:0),f:-y,e:Math.sin(t*2.4)*.035*q};
 if(an.k==='dans')return{x:an.x+y*24+Math.sin(t*3.2)*7*q,y:an.y+(b?.5:0),z:Math.abs(Math.sin(t*6.4+(b?0:1.57)))*8*q,f:(Math.floor(t*1.6)%2?1:-1)*(q?y:-1),e:Math.sin(t*6.4)*.09*q};
 return{x:an.x+y*19,y:an.y+(b?.5:0),f:-y}}
function anUst(t){if(!an||an.k==='foto')return;const o=an.k==='el'?an.bas:an,q=performance.now();if(an.k==='saril'){if(q-anK>260){anK=q;heart(o.x+rnd(-18,18),o.y-76)}}else bubble(ANLAR[an.k][1],o.x,o.y-(an.k==='el'?84:98),t*2)}
function birlikteFoto(){closeS();if(!yanimda())return bad(`${KIM[diger()]} şu an yanında değil.`);anBasla('foto',kz);anKamera();cam2.z=2.3;fotoAc()}

/* ---- sen yokken: diğer oyuncunun sayaçları en son görüldüğü hâliyle karşılaştırılır ---- */
const OZET_ARA=10*DK,OZ={hasat:['bugday',n=>`${n} tarla hasat etti`],topla:['yumurta',n=>`${n} hayvan ve ağaç ürünü topladı`],siparis:['n_ord',n=>`${n} sipariş gönderdi`],pisir:['ekmek',n=>`Atölyelerde ${n} ürün yaptı`],balik:['sazan',n=>`${n} balık tuttu`],misafir:['yz2',n=>`${n} misafir ağırladı`]};
let ozO=null,ozB=null,ozY=0;const mesgulMu=()=>acik()||!!(sheet||placing||duz||tut||foto||paint||PTR.size)||!$('seeds').hidden;
const ozYaz=()=>{if(ozO&&!ozB)try{localStorage.setItem('ciftlik_son',JSON.stringify(ozO))}catch{}};
function ozetTik(){const t=now(),s=S.kim[diger()];if(!ozO){try{ozO=JSON.parse(localStorage.getItem('ciftlik_son'))}catch{}if(!ozO?.s||ozO.b!==BEN||!(ozO.t<=t))ozO={t,b:BEN,s:{...s}}}
 if(!ozB&&t-ozO.t>=OZET_ARA)ozB={s:ozO.s,t0:0};
 if(ozB){if(ortakDurum!=='bagli')return;ozB.t0||=t;const L=KIMS.map(k=>[k,(s[k]||0)-(ozB.s[k]||0)]).filter(q=>q[1]>0);if(L.length){if(t-ozB.t0<1500||mesgulMu())return;ozetGoster(L)}else if(t-ozB.t0<60e3)return;ozB=null}
 ozO={t,b:BEN,s:{...s}};if(t-ozY>1e4){ozY=t;ozYaz()}}
function ozetGoster(L){const a=KIM[diger()];pencere(`<div class="big">${ic('hd_kalp',96)}</div><h2>Sen yokken ${a}</h2><ul class="oz">${L.map(([k,n])=>`<li>${ic(OZ[k][0],38)}<span>${OZ[k][1](nf(n))}</span></li>`).join('')}</ul><button class="go" id="ozk">Kalp gönder</button><button class="kap" id="ozx">Kapat</button>`);$('ozx').onclick=kapa;$('ozk').onclick=()=>{kapa();if(hediyeGonder('kalp',''))toast(`Kalbin ${a} için yola çıktı.`)}}

/* ---- bir kerelik altın: yalnız 2. oyuncunun telefonu alır, ortak çiftliğe eşitlemeyle geçer; alındığı telefonda işaretlenir ---- */
const ARMAGAN=['altin4',100000];
/* ortak olmayan çiftlik güncelleme penceresinde alır */
function ksHediye(){if(ortakKimlik())return;const[k,n]=ARMAGAN;if(localStorage.getItem('ciftlik_armagan')===k)return;localStorage.setItem('ciftlik_armagan',k);if(localStorage.getItem('ciftlik_armagan')===k){S.coin+=n;dirty()}}
/* bir kerelik canlı armağanı: kullanıcının isteğiyle bütün ağaçlar, kovanlar ve hayvanlar en çok sayıya tamamlanır. Altın armağanı gibi ortak çiftlikte yalnız 2. oyuncunun telefonu verir. */
const CANLI='canli5';
function canliVer(s,t){let n=0;const cok=g=>GR[g].es||GR[g].lv>29?0:GR[g].at?5:GR[g].max;for(const g in GR){if(!cok(g))continue;const A=s.an[g]??=[];while(A.length<cok(g)){A.push({e:GR[g].feed?0:t+GR[g].t});n++}}if(n){for(const g in GR)if(GR[g].at)for(let i=0;i<GR[g].max;i++)delete s.yer[`u:${g}:${i}`];if(!bahceDuz(s))ekAgaclar(s)}return n}
function canliAl(){try{if(localStorage.getItem('ciftlik_canli')===CANLI)return 0;localStorage.setItem('ciftlik_canli',CANLI);if(localStorage.getItem('ciftlik_canli')!==CANLI)return 0}catch{return 0}const n=canliVer(S,now());if(n){degisti();dirty()}return n}
function canliHediye(){if(ortakKimlik())return;canliAl()}
function canliTik(){if(BEN!==2||ortakDurum!=='bagli'||mesgulMu())return;const n=canliAl();if(!n)return;snd('lv');modal('a_inek','Çiftliğin doldu taştı!',`${n} yeni ağaç ve hayvan geldi. Artık hepsinden en çok sayıda var.`,['a_tavuk','a_inek','a_koyun','a_manda','a_elma','a_ari'].map(k=>`<li>${ic(k,56)}${GR[k.slice(2)].at?5:GR[k.slice(2)].max} ${kc(GR[k.slice(2)].n)}</li>`).join(''),'Hadi bakalım')}
function armaganTik(){if(BEN!==2||ortakDurum!=='bagli'||mesgulMu())return;const[k,n]=ARMAGAN;try{if(localStorage.getItem('ciftlik_armagan')===k)return;localStorage.setItem('ciftlik_armagan',k);if(localStorage.getItem('ciftlik_armagan')!==k)return}catch{return}
 S.coin+=n;dirty();snd('para');modal('para',`${nf(n)} altın geldi!`,'Yeni şeyler alıp denemen için. Gönlünce harca!',`<li>${ic('para',56)}${nf(n)} altın</li>`,'Teşekkürler')}

/* ---- haftalık ortak hedef ---- */
const hfVar=k=>(S.hf.p[1][k]||0)+(S.hf.p[2][k]||0),hfKalan=k=>Math.max(0,S.hf.w[k]-hfVar(k));
function haftaTik(){const f=gunNo(haftaD())-gunNo(S.hf?.d);if(f>0&&ortakDurum==='bagli'&&!uretBekle()){const A=avs().filter(k=>!takiMi(k));if(A.length){S.hf=haftaUret(haftaD(),S.lv,A);dirty()}}
 if(!S.hf?.o||mesgulMu())return;let g='';try{g=localStorage.getItem('ciftlik_hafta')}catch{}if(g===S.hf.d)return;try{localStorage.setItem('ciftlik_hafta',S.hf.d);if(localStorage.getItem('ciftlik_hafta')!==S.hf.d)return}catch{return}
 const[n,,s]=HAFTA[S.hf.h];snd('lv');modal('d_'+s,`${n} tamam!`,'İkiniz birlikte başardınız. Hatıranız Dükkân, Süsler bölümünde sizi bekliyor.',`<li>${ic('d_'+s,56)}${DE[s][0]}</li><li>${ic('inci',56)}${HAFTA_INCI} inci</li>`)}
/* katkının karşılığı hemen ödenir: bitmeyen hafta kimseye kaybettirmez */
function katki(k,n){const h=S.hf;if(!h||!ortakMi()||!h.w[k])return;n=Math.min(n,have(k),hfKalan(k));if(n<1)return;take(k,n);const v=n*val(k),c=artis(v),p=h.p[BEN];p[k]=(p[k]||0)+n;earn(c);xp(Math.max(1,Math.round(v/9)));snd('para');toast(`${n} ${kc(IT[k][0])} verdin, ${nf(c)} altın kazandın.`);
 if(!h.o&&haftaTamam(h)){h.o=1;S.inci+=HAFTA_INCI;const s=HAFTA[h.h][2];S.env[s]=(S.env[s]||0)+1;closeS()}dirty()}
function haftaSayfa(){const h=S.hf;if(!h)return'<p>Bu haftanın hedefi hazırlanıyor. Bağlantı gelince burada görünür.</p>';const[n,m,s]=HAFTA[h.h];
 return`<div class="orta" style="margin-bottom:10px">${ic('d_'+s,96)}<h3>${n}</h3><p>${m}</p><div class="kim"><span><i class="k1"></i>${KIM[1]}</span><span><i class="k2"></i>${KIM[2]}</span></div></div>`+Object.entries(h.w).map(([k,w])=>{const a=h.p[1][k]||0,b=h.p[2][k]||0,t=a+b,q=Math.max(w,t),v=Math.min(have(k),hfKalan(k));
  return`<div class="ac">${ic(k,46)}<div><h3>${IT[k][0]}</h3><small>${Math.min(t,w)}/${w}, ambarda ${have(k)}</small><div class="bar iki"><i class="k1" style="width:${a/q*100}%"></i><i class="k2" style="width:${b/q*100}%"></i></div></div>${t>=w?'<b>Tamam</b>':`<div class="ver">${v>1?`<button class="go" data-a="kat" data-v="${k}:${v}">${v} ver</button>`:''}<button class="go ${v>1?'t':''}" data-a="kat" data-v="${k}:1" ${v?'':'disabled'}>1 ver</button></div>`}</div>`}).join('')
 +`<p style="margin-top:14px">${h.o?`Bu hafta tamam! ${DE[s][0]} artık sizin.`:`Hepsi tamamlanınca ${HAFTA_INCI} inci ve <b>${DE[s][0]}</b> kazanırsınız. Verdiğinin altını hemen ödenir.`} Pazartesi yeni hedef gelir.</p>`}

/* ---- pencere ve saniyelik iş ---- */
function esSayfa(){const a=KIM[diger()],y=yanimda(),v=!!kz2&&kz2Var(),n=bekleyen().length;
 return(y?`<div class="gez anlar">${Object.entries(ANLAR).map(([k,q])=>`<button data-a="an2" data-v="${k}">${ic(q[1],46)}${q[0]}</button>`).join('')}<button data-a="an2" data-v="foto">${ic('kamera',46)}Birlikte fotoğraf</button></div>`:`<p>${v?`${a} şu an ${YERLER[kz2.s][2]}. Yanına gidersen el sallayabilir, sarılabilirsin.`:`${a} şu an oyunda değil. Hediyen, gelince onu karşılar.`}</p>`)
 +`<h3 class="bas">Hediye gönder</h3><div class="cells hdc">${Object.keys(HEDIYE).map(k=>`<button data-a="hdk" data-v="${k}" class="${k===hdK?'on':''}">${ic('hd_'+k,48)}${HEDIYE[k][0]}</button>`).join('')}</div><div class="fld" style="margin-top:14px"><label for="hdn">Notun (istersen)</label><textarea id="hdn" maxlength="140" placeholder="Kolay gelsin!">${esc(hdM)}</textarea></div><button class="go" style="width:100%" data-a="hdg" ${n>=HD_MAX?'disabled':''}>${n>=HD_MAX?`${HD_MAX} hediyen açılmayı bekliyor`:'Gönder'}</button>`}
function birlikteTik(){if(document.hidden||!S||!ortakMi())return;ozetTik();armaganTik();canliTik();haftaTik();const n=banaGelen().length;if(n>hdSay&&n&&!mesgulMu())toast(`${KIM[diger()]} sana bir hediye bıraktı!`);else if(n>hdSay&&n)return;hdSay=n}
setInterval(birlikteTik,1000);document.addEventListener('visibilitychange',()=>{if(document.hidden)ozYaz()});addEventListener('pagehide',ozYaz);
