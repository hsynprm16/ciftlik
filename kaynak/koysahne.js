/* ---------- Köy ve konağın içi: çizim ve dokunma. Köy, çiftlik haritasının sağ alt köşesindedir; cizAna, arazi() ve tap() buradan çağırır.
   Kurallar koy.js, pencereler koyui.js içinde. Yerler çiftlik ölçüsüyledir, resimler KO kadar küçük çizilir ---------- */
const KO=.8,KOB=[3096,1286],koyde=(x,y)=>x>KOB[0]&&y>KOB[1];let koyGk='',trG=null,odaSec='salon';
const KYOL=[[[3405,1276],[3405,1360],[3430,1500],[3560,1690],[3620,1740]],[[3415,1470],[3340,1492],[3262,1484]],[[3735,1424],[3735,1560],[3715,1670]],[[3560,1700],[3505,1655],[3490,1626]],[[3580,1775],[3420,1752],[3290,1732]],[[3610,1815],[3450,1935],[3300,1992]],[[3700,1810],[3705,1915],[3770,1985],[3838,1992]],[[3815,1745],[3925,1660],[4000,1618]],[[3990,1640],[4130,1650],[4245,1602]],[[3800,1795],[3960,1856],[4110,1905],[4245,1968]]];
const KMEY=[3700,1762,152,80],KPAZAR=[3700,1892],KPANO=[3552,1752],KSEN=[3872,1762],KRAY=1402,KRX=3490,KTR=[3735,1372],KGOL=[3935,2078,240,96];
const KLAM=[[3362,1336],[3462,1556],[3575,1838],[3838,1846],[3792,1950],[3960,1690],[3405,1910],[4075,1868]],KAGAC=[[3135,1575],[3150,1838],[3580,1500],[3890,1510],[4110,1470],[4340,1740],[4140,1755],[3420,1850],[3130,2110],[3440,2100],[3590,2080],[3560,1975],[4345,2090],[3140,1345],[3640,1600],[4230,2120],[3330,2120]];
const KGEZ=[[3620,1800],[3790,1800],[3470,1816],[3770,1822],[3455,1600],[3425,1450],[3745,1560],[3900,1690],[4050,1660],[3390,1760],[3530,1890],[3760,1968],[3980,1880],[4140,1930]];
const NPK=DOST.map((_,i)=>({id:i,x:KGEZ[i][0],y:KGEZ[i][1],wait:i*.7,fx:1})),COK=[0,1,2].map(i=>({i,x:3350+i*34,y:1500+i*10,wait:i*.3,fx:1}));
const kyG=y=>{const a=asama(y);return a>=3?2:a>0?1:0};
/* resimler inmezse görülecek basit binalar */
const KRENK={cesme:'#5cc2d8',okul:'#d8543f',degirmen:'#2b8f96',iskele:'#c18745',cay:'#3f9a63',istasyon:'#3b6f8f',muze:'#8a5bb0',konak:'#c9573d'},basitBina=(y,h)=>{const k=h?KRENK[y]:'#8d8373',w=y==='cesme'?34:y==='degirmen'?40:86,b=h===2?'#fff4dc':'#b9ab95';sh(w+14,20);RR(b,-w,-70,2*w,76,6);P(k,`M${-w-12} -66L${-w+22} -112H${w-22}L${w+12} -66Z`);RR(h?'#8a5a2e':'#4b453c',-12,-32,24,38,4);if(w>60)for(const x of[-58,42])RR(h===2?'#ffe39a':'#5d6a6e',x,-46,18,20,3);if(h===1)L('#dba768',4,`M${-w} 4V-84M${w} 4V-84M${-w} -50H${w}`)};
const kySp=(y,h=kyG(y))=>sprite('koy_'+y+h,300,220,150,150,()=>basitBina(y,h));
const kpSp=(k,w,h,ox,oy,f)=>sprite('koy_'+k,w,h,ox,oy,f);
const agacSp=()=>kpSp('agac',90,140,45,122,()=>yuvarlak(1.2)),lambaSp=()=>kpSp('lamba',50,100,20,90,()=>MISC.sokak()),pazarSp=()=>kpSp('pazar',130,110,65,90,()=>MISC.tezgah()),panoSp=()=>kpSp('pano',90,100,45,86,()=>MISC.pano()),senlikSp=()=>kpSp('senlik',130,130,65,110,()=>{sh(50,14);P('#e4475c','M-50 0L-54 -54L0 -100L54 -54L50 0Z');P('#fff6ea','M-16 0L-18 -54L0 -100L18 -54L16 0Z')}),isaretSp=()=>kpSp('isaret',70,90,35,80,()=>MISC.tabela?.()||(L('#8a5a2e',6,'M0 0V-60'),RR('#17938f',-24,-62,48,18,4)));
const lokoSp=()=>kpSp('loko',190,100,95,80,()=>{RR('#17735c',-20,-50,90,34,14);RR('#d8344a',-80,-70,64,54,6);for(const x of[-62,-34,10,40])E(x,-8,11,11,'#2b3338')}),vagonSp=i=>kpSp('vagon'+i,180,90,90,72,()=>{RR(i?'#e0982e':'#2c86a8',-78,-62,156,46,7);for(const x of[-56,-20,16,50])RR('#ffe39a',x-9,-52,20,18,3);for(const x of[-56,56])E(x,-8,10,10,'#2b3338')});
const cocukSp=(i,f)=>kpSp('cocuk'+i+f,40,60,20,50,()=>{G.save();G.scale(.68,.68);kisi([2,4,2][i],f);G.restore()});
/* köy resmi: KO ölçüsünde */
const KD=(s,x,y,o)=>D(s,x,y,{fx:KO*((o&&o.fx)||1),k:(o&&o.k)||0,sy:KO*((o&&o.sy)||1)});

/* ---- hazırlık: köyün resimleri oyun açıldıktan sonra arka planda iner, inene kadar basit çizimler görünür ---- */
const kyAdlar=()=>[...Object.keys(KOY).map(y=>'koy_'+y+kyG(y)),'koy_agac','koy_lamba','koy_pazar','koy_pano','koy_isaret','koy_senlik','koy_kanat','koy_ray',...KSK.map(b=>'ks_'+(ksVar(b)?b:'arsa')),'koy_loko','koy_vagon0','koy_vagon1',...[0,1,2].flatMap(i=>[0,1].map(f=>`koy_cocuk${i}${f}`))],konakAdlar=()=>[...Object.keys(ODA).map(o=>'oda_'+o),...Object.entries(S.ko.y).map(([y,a])=>`es_${y}_${a}`)];
let _kyI=0;async function koyResim(){if(_kyI||!RB)return;_kyI=1;try{const ilk=!RB2;await koyIndir(()=>{});await resAc(kyAdlar());if(ilk&&RB2){for(const k in _u)if(/^k[ys]_/.test(k))delete _u[k];if(evde()&&!tut)mkGround();if(/^(k|gez)/.test(sheet||''))render()}}catch{setTimeout(()=>{_kyI=0},3e4)}}
setTimeout(()=>{if(!navigator.connection?.saveData)koyResim()},2500);
/* iç mekân resimleri kapıda beklenir; ilerleme 15 saniye durursa basit çizimlerle girilir */
function koyHazirla(s,say){return new Promise(t=>{let son=performance.now(),b=0;const bit=()=>{if(b)return;b=1;clearInterval(z);t()},z=setInterval(()=>{if(performance.now()-son>15e3)bit()},400);
 koyIndir(q=>{son=performance.now();if(!b)say(q)}).then(()=>{son=performance.now();return resAc(s==='konak'?konakAdlar():ksAdlar(s))}).then(bit,bit)})}
function koyCik(){resBirak(['oda_','es_','sn_','ks_oda','ks_pn','ks_lobi','ks_catip'])}
function konakGir(){resBirak(['sn_']);kz.x=300;kz.y=odaY('salon')+392;cx=300;cy=odaY('salon')+230;Z=Math.max(vw/600,Math.min(1.5,vw/600))}
/* köyün zemini: arazi çizilirken bir kez. hz: hazır resimler var mı */
function koyZemin(hz){const can=koyCan(),ol=1-can/24;koyGk=can+'_'+KIS;const[X0,Y0]=KOB,W0=W-X0,H0=H-Y0,B=(f,p)=>{G.fillStyle=f;G.fill(p)},el=(q,d=0)=>{const p=new Path2D();p.ellipse(q[0],q[1],q[2]+d,q[3]+d*.55,0,0,TAU);return p};
 /* bakımsız köy kuru ve soluktur, onarıldıkça yeşerir */
 if(ol>0&&!KIS)for(let i=0;i<70*ol;i++){const x=X0+60+sr()*(W0-120),y=Y0+60+sr()*(H0-190),r=60+sr()*90,g=G.createRadialGradient(0,0,0,0,0,r);g.addColorStop(0,'rgba(178,146,80,.42)');g.addColorStop(1,'rgba(178,146,80,0)');G.save();G.translate(x,y);G.scale(1,.42);G.fillStyle=g;G.fillRect(-r,-r,2*r,2*r);G.restore()}
 {const[x,y,a,b]=KGOL;B('#4f8f3a60',el(KGOL,22));B(hz?doseme('zkum'):'#e3c98b',el(KGOL,15));B('#00000014',el(KGOL,4));const g=G.createRadialGradient(x,y,16,x,y,a);g.addColorStop(0,'#7bd4e3');g.addColorStop(.55,'#46aecb');g.addColorStop(1,'#2f8cb0');B(g,el(KGOL));G.save();G.clip(el(KGOL));for(let i=0;i<46;i++){const u=x+(sr()-.5)*a*2,v=y+(sr()-.5)*b*2;L('#ffffff40',1.5,`M${u} ${v}h${7+sr()*16}`)}G.restore();
  if(hz)for(let i=0;i<90;i++){const q=sr()*TAU,u=x+Math.cos(q)*(a+10+sr()*12),v=y+Math.sin(q)*(b+6+sr()*8);i%3?ser('ztas'+i%3,u,v,.22+sr()*.26):ser('zot'+i%3,u,v,.5+sr()*.35)}for(const[u,v]of[[4040,2104],[4012,2122],[4076,2086],[3812,2126]]){E(u,v,11,4.8,'#4fa544');E(u+3,v-3,3.6,2.8,'#ff9fb6')}}
 if(hz){const Y=KYOL.map(patika);for(let i=0;i<4;i++)for(const c of Y)c[i]()}else for(const[w,k]of[[32,'#b98a50'],[27,'#dcbc80']])for(const l of KYOL)L(k,w,'M'+l.map(p=>p.join(' ')).join('L'));
 {const M=KMEY;B('#3f7a2a50',el(M,11));B('#a4906a',el(M,6));B(hz?doseme('zmeydan'):'#e6d8bb',el(M));if(hz)for(let i=0;i<62;i++){const q=i/62*TAU,u=M[0]+Math.cos(q)*(M[2]+5),v=M[1]+Math.sin(q)*(M[3]+3);if(KYOL.some(l=>l.some(p=>Math.hypot(p[0]-u,p[1]-v)<28)))continue;ser('ztas'+(i%2?2:0),u,v+2,.5+sr()*.1)}}
 {const r=kpSp('ray',96,44,48,22,()=>{for(let i=-40;i<48;i+=16)RR('#6b4a2e',i-5,-8,9,17,1);RR('#9fadb4',-48,-7,96,3,0);RR('#9fadb4',-48,5,96,3,0)}),q=KO;RR('#8f84725c',KRX,KRAY-11,W-KRX,22,5);RR('#a89d8a80',KRX+2,KRAY-9,W-KRX,18,4);for(let x=KRX+42;x<W+40;x+=96*q)koyR(r,x,KRAY,q);RR('#7a4a28',KRX-8,KRAY-20,10,32,3);RR('#d8344a',KRX-10,KRAY-18,14,8,3)}
 const yk=(x,y,q=26)=>KYOL.some(l=>l.some((b,i)=>{if(!i)return 0;const a=l[i-1],dx=b[0]-a[0],dy=b[1]-a[1],t=Math.min(1,Math.max(0,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy)));return Math.hypot(x-a[0]-t*dx,y-a[1]-t*dy)<q})),bina=(p,w)=>Math.abs(x_-p[0])<w&&y_<p[1]+44&&y_>p[1]-76;let x_,y_;
 const dolu=(x,y)=>{x_=x;y_=y;return yk(x,y)||x>KRX-20&&Math.abs(y-KRAY)<20||Math.hypot((x-KMEY[0])/(KMEY[2]+12),(y-KMEY[1])/(KMEY[3]+10))<1||Math.hypot((x-KGOL[0])/(KGOL[2]+24),(y-KGOL[1])/(KGOL[3]+16))<1||Object.keys(KOY).some(k=>bina(KOY[k].at,120))||KSK.some(k=>bina(KSB[k].at,132))};
 if(hz)for(let i=0;i<520;i++){const x=X0+sr()*W0,y=Y0+16+sr()*(H0-40),q=sr(),c=sr();if(dolu(x,y))continue;q<.55?ser('zot'+(sr()*3|0),x,y,.5+sr()*.35):q<.62?ser('ztas'+i%3,x,y,.35+sr()*.35):KIS?q<.76&&ser('zkar'+i%3,x,y,.35+sr()*.4):c<.12+can/24&&ser('zcic'+(sr()*4|0),x,y,.5+sr()*.28)}}

/* ---- tren: sağdan gelir, istasyonda durur, geri geri sağa gider ---- */
const trK=()=>S.tr?.y?'v'+S.tr.end:S.tr?'y':'';
function trenX(ms){const k=trK();trG??={k,t:-1e9,yon:0};if(k!==trG.k){const v=k[0]==='v';if(v!==(trG.k[0]==='v')){trG={k,t:ms,yon:v?1:2};if(sheet==='ktren'||koydeMi())snd('tren')}else trG={...trG,k}}const f=(ms-trG.t)/1e3,var_=k[0]==='v';if(trG.yon===1&&f<5)return KTR[0]-128+(1-f/5)**2*1000;if(trG.yon===2&&f<5)return KTR[0]-128+(f/5)**2*1100;return var_?KTR[0]-128:null}
/* kamera köye bakıyor mu: müzik, tren sesi ve “köye git” görevi için */
const koydeMi=()=>evde()&&koyde(cx,cy);
/* ---- canlılar ---- */
const kyKisi=()=>Math.min(8,3+Math.floor(koyCan()/3));
function koyAdim(dt){if(S.lv>=KOY_LV&&goal()[2]==='koy'&&koydeMi())ev('koy');NPK.slice(0,kyKisi()).forEach(n=>walk(n,dt,38,()=>pick(KGEZ)));if(kazanc('okul'))for(const c of COK)walk(c,dt,70,()=>[rnd(3320,3470),rnd(1486,1545)])}
/* çiftlik çizimine köydekileri ekler */
function koyCiz(add,ms,t,q,gor){const T=(x,y,f,r=170)=>{if(gor(x,y+(r>100?40:0),r))add(y,f)},can=koyCan();if(!RB2)koyResim();
 for(const y in KOY){const[a,b]=KOY[y].at;T(a,b,()=>{KD(kySp(y),a,b,zip('ky'+y,ms));if(y==='degirmen'&&kyG(y)===2){const k=kpSp('kanat',130,130,65,65,()=>BL.kanat());X.save();X.translate(a,b-78*KO);X.scale(KO,.866*KO);X.rotate(t*.5*q+.4);X.drawImage(k.c,-k.ox,-k.oy,k.w,k.h);X.restore()}})}
 ksCizKoy(T,ms,t);KAGAC.slice(0,4+Math.round(can*13/24)).forEach(([x,y])=>T(x,y,()=>D(agacSp(),x,y,q?{k:Math.sin(t+x)*.014}:0),70));KLAM.slice(0,Math.ceil(can/3)).forEach(([x,y])=>T(x,y,()=>D(lambaSp(),x,y),60));
 T(...KPAZAR,()=>KD(pazarSp(),...KPAZAR,zip('kypazar',ms)));T(...KPANO,()=>KD(panoSp(),...KPANO,zip('kypano',ms)));T(...KSEN,()=>KD(senlikSp(),...KSEN,zip('kysenlik',ms)));T(3450,1322,()=>D(isaretSp(),3450,1322),60);
 {const x=trenX(ms),y=KRAY+6;if(x!==null&&gor(x+140,y,330))add(y,()=>{const w=trG.yon&&ms-trG.t<5e3&&q?Math.sin(t*34)*.6:0;KD(vagonSp(1),x+274,y+w,{fx:-1});KD(vagonSp(0),x+138,y-w,{fx:-1});KD(lokoSp(),x,y+w,{fx:-1});if(q)for(let i=0;i<4;i++){const f=(t*.5+i/4)%1;X.fillStyle=`rgba(255,255,255,${.6*(1-f)})`;X.beginPath();X.arc(x-39+f*24,y-54-f*40,5+f*11,0,TAU);X.fill()}})}
 for(const n of NPK.slice(0,kyKisi()))T(n.x,n.y,()=>D(sprite('kisi'+n.id+(n.go&&q?(t*6|0)%2:0),40,72,20,64,()=>kisi(n.id,n.go&&q?(t*6|0)%2:0)),n.x,n.y,{fx:n.fx*.9,sy:.9}),50);if(kazanc('okul'))for(const c of COK)T(c.x,c.y,()=>D(cocukSp(c.i,c.go&&q?(t*8|0)%2:0),c.x,c.y-(c.go?Math.abs(Math.sin(t*9+c.i))*3*q:0),{fx:c.fx*.9,sy:.9}),50);
 if(q&&kazanc('iskele'))[0,2.4,4.2].forEach(o=>{const a=t*.2+o,x=3990+Math.cos(a)*48,y=2094+Math.sin(a*1.3)*18;T(x,y,()=>D(anim('ordek',0),x,y,{fx:Math.sin(a)<0?1:-1}),40)})}
function koyIsik(gl){const al=X.globalAlpha,g=(x,y,s,a=.5)=>{X.globalAlpha=al*a;gl(x,y,s)};KLAM.slice(0,Math.ceil(koyCan()/3)).forEach(([x,y])=>g(x+8,y-54,180,.9));for(const y in KOY)if(kyG(y)===2){const[a,b]=KOY[y].at;g(a-38,b-24,110);g(a+38,b-24,110)}for(const b of KSK)if(ksVar(b)){const[x,y]=KSB[b].at;g(x-42,y-24,120);g(x+42,y-24,120);g(x,y-66,130,.4)}g(KSEN[0],KSEN[1]-26,140);g(KPAZAR[0],KPAZAR[1]-34,110);X.globalAlpha=al}
/* adlar, onarım çubukları ve balonlar */
function koyUst(t,gor){if(S.lv<KOY_LV)return label(`Köy, ${KOY_LV}. seviye`,KMEY[0],KMEY[1]+44,15,'#fff','#2f5f45e0');const lb=(m,x,y,k='#12393de0')=>gor(x,y,120)&&label(m,x,y,12,'#fff',k),bb=(...a)=>gor(a[1],a[2],60)&&bubble(...a);
 for(const y in KOY){const d=KOY[y],[a,b]=d.at,s=asama(y),L_=b+(y==='istasyon'?-10:y==='cesme'?26:36);if(!gor(a,b,170))continue;if(s>=3){lb(d.n,a,L_);continue}if(S.lv<d.lv){lb(`${d.n}, ${d.lv}. seviye`,a,L_,'#2f5f45c8');continue}const I=Object.entries(ihtiyac(y,s)),o=I.reduce((t,[k,n])=>t+Math.min(1,verilen(y,s,k)/n),0)/I.length;lb(d.n,a,L_,'#d8344a');X.fillStyle='#12393dd9';X.beginPath();X.roundRect(a-36,L_+11,72,10,5);X.fill();for(let i=0;i<3;i++){X.fillStyle='#ffffff30';X.fillRect(a-33+i*22.5,L_+13.5,21,5);X.fillStyle='#ffc32e';X.fillRect(a-33+i*22.5,L_+13.5,21*(i<s?1:i===s?o:0),5)}if(I.some(([k,n])=>have(k)&&verilen(y,s,k)<n))bb('onar',a,b-(y==='cesme'?76:y==='iskele'?48:92),t,1)}
 ksEtiket(t,lb,bb);lb('Köy pazarı',KPAZAR[0],KPAZAR[1]+22);lb('Köy panosu',KPANO[0],KPANO[1]+13);lb('Şenlik',KSEN[0],KSEN[1]+28);
 if(senlikKalan(today()))bb('senlik',KSEN[0],KSEN[1]-88,t,1);if(pazarHafta(haftaD()).some(have)&&pazarKalan(today()))bb('para',KPAZAR[0],KPAZAR[1]-60,t,1);if(S.tr?.y&&trG&&trG.t<performance.now()-5e3)bb(S.tr.y.some(c=>!c.d&&have(c.k)>=c.n)?'para':'tren',KTR[0],KTR[1]-92,t,1);if(kazanc('cay')&&yeniGun(S.dg.cay,today()))bb('demlicay',KOY.cay.at[0],KOY.cay.at[1]-96,t,1);
 for(const n of NPK.slice(0,kyKisi()))if(kalpBekler(n.id))bb('dost',n.x,n.y-56,t,1)}
/* bugün hediye almamış, sevdiği bir şey elde olan köylü */
const kalpBekler=f=>kalpSev(f)<5&&yeniGun(S.dg[f]?.[0],today())&&DOST[f].sev.some(have);
/* dokunulan yapı: [yeri, ne olacağı] */
function koyYapi(x,y){const git=(k,f)=>()=>{TAPT['ky'+k]=performance.now();f()},ic_=(p,w,h,alt=12)=>x>p[0]-w&&x<p[0]+w&&y<p[1]+alt&&y>p[1]-h;
 if(ic_(KSEN,52,90,34))return[KSEN,git('senlik',()=>openS('ksenlik'))];if(ic_(KPAZAR,52,62,28))return[KPAZAR,git('pazar',()=>openS('kpazar'))];if(ic_(KPANO,32,54,18))return[KPANO,git('pano',()=>openS('kpano',0))];
 if(S.tr?.y&&Math.abs(y-KRAY+18)<30&&x>KTR[0]-200&&x<KTR[0]+230)return[[x,KRAY],()=>openS('ktren')];
 {const b=ksDokun(x,y);if(b)return[KSB[b].at,git('ks'+b,()=>ksAc(b))]}
 const k=Object.keys(KOY).filter(k=>ic_(KOY[k].at,k==='cesme'?44:k==='degirmen'?54:k==='iskele'?80:98,k==='konak'?140:k==='degirmen'?124:k==='cesme'?70:k==='iskele'?48:98,k==='istasyon'?8:46)).sort((a,b)=>KOY[b].at[1]-KOY[a].at[1])[0];return k?[KOY[k].at,git(k,()=>openS('kyer',k))]:null}
/* önde duran köylü dokunuşu alır, yapının arkasında kalan almaz */
function tapKoy(x,y){if(!kyAc())return;const h=koyYapi(x,y),on=n=>!h||n.y>=h[0][1],n=NPK.slice(0,kyKisi()).find(n=>Math.abs(x-n.x)<19&&y<n.y+6&&y>n.y-58&&on(n));if(n){n.wait=4;return openS('kdost',n.id)}
 if(kazanc('okul')){const c=COK.find(c=>Math.abs(x-c.x)<17&&y<c.y+6&&y>c.y-46&&on(c));if(c){c.wait=1;heart(c.x,c.y-46);snd('pop');return toast(pick(['Yakalayamazsın!','Bize kurabiye getirdin mi?','Büyüyünce çiftçi olacağım!']))}}
 if(h)return h[1]();
 PT.push({x,y,vx:0,vy:0,l:.3,m:.7,c:'#ffffff80',r:5})}

/* ---- konağın içi: dört oda alt alta ---- */
const ODAL=Object.keys(ODA),odaY=o=>20+ODAL.indexOf(o)*455,odaMi=y=>ODAL[Math.min(3,Math.max(0,Math.floor((y-20)/455)))];
const oraRenk={salon:['#f6dcc0','#c98d52'],yatak:['#d8e3f4','#d9b58a'],mutfak:['#fdf0cf','#9fd0cc'],teras:['#bfe6f5','#e0b48c']};
const esSp=(y,a)=>sprite(`es_${y}_${a}`,130,120,65,100,()=>{const k=['#c9553d','#1f9a9f','#ef8fa9']['abc'.indexOf(a)];if(y.endsWith('hali'))return E(0,0,60,26,k);sh(40,10);RR(k,-38,-56,76,56,10);RR('#ffffff50',-30,-48,60,18,6)});
function cizKonak(ms){const t=ms/1000,q=still.matches?0:1,x0=wx(0),y0=wy(0);X.fillStyle='#5b3a24';X.fillRect(0,0,600,1850);X.fillStyle='#6d472d';for(let y=0;y<1850;y+=26)X.fillRect(0,y,600,12);
 for(const o of ODAL){const Y=odaY(o);if(Y>wy(vh)||Y+455<y0)continue;if(o==='teras'){const n=nightF(),g=X.createLinearGradient(0,Y+30,0,Y+210);g.addColorStop(0,n>.5?'#27376b':KIS?'#a9cfe4':'#74c8ee');g.addColorStop(1,n>.5?'#5a5f97':'#e6f6ee');X.fillStyle=g;X.fillRect(30,Y+34,540,180);X.fillStyle=KIS?'#dfeaf0':'#7cbf5a';X.beginPath();X.ellipse(170,Y+214,190,52,0,Math.PI,TAU);X.ellipse(450,Y+214,220,40,0,Math.PI,TAU);X.fill()}
  const s=sprite('oda_'+o,600,450,300,320,()=>{G.translate(-300,-320);const[a,b]=oraRenk[o];if(o!=='teras')RR(a,28,34,544,176,4);RR(b,28,204,544,232,4)});X.drawImage(s.c,300-s.ox,Y+320-s.oy,s.w,s.h);
  const N=[],add=(y,f)=>N.push([y,f]);for(const y in ESYA){const e=ESYA[y];if(e.o!==o)continue;const[a,b]=e.p,v=S.ko.y[y];if(v)add(y.endsWith('hali')||y==='m_raf'||y==='m_saksi'?-1:Y+b,()=>D(esSp(y,v),a,Y+b,zip('es'+y,ms)));else if(!foto)add(1e5,()=>{X.setLineDash([7,6]);X.lineWidth=2.5;X.strokeStyle='#fff';X.fillStyle='#12393d38';X.beginPath();X.ellipse(a,Y+b-6,46,24,0,0,TAU);X.fill();X.stroke();X.setLineDash([]);label('+ '+e.n,a,Y+b-6,14,'#fff','#d8344a')})}
  for(const k of[kz,kz2Goster()])if(k&&odaMi(k.y)===o){const a=anYer(k);add(a?a.y+24:k.y,()=>kzCiz(t,k,a))}N.sort((a,b)=>a[0]-b[0]);for(const n of N)n[1]()}
 const nF=nightF();if(nF>0){X.fillStyle=`rgba(40,30,80,${.2*nF})`;X.fillRect(x0,y0,vw/Z,vh/Z);X.globalCompositeOperation='lighter';X.globalAlpha=nF*.6;for(const[y,dy]of[['s_lamba',100],['y_ayna',74],['t_fener',-10]])if(S.ko.y[y]){const e=ESYA[y];X.drawImage(glow.c,e.p[0]-150,odaY(e.o)+e.p[1]-dy-150,300,300)}X.globalAlpha=1;X.globalCompositeOperation='source-over'}
 gunes(nF);if(foto)return;anUst(t);for(const o of ODAL)label(ODA[o],300,odaY(o)+18,15,'#fff','#12393de0')}
function tapKonak(x,y){if(kzMi(x,y))return openS('dolap','esarp');if(esMi(x,y))return openS('es');const o=odaMi(y),Y=odaY(o),L=Object.keys(ESYA).filter(k=>ESYA[k].o===o).map(k=>{const[a,b]=ESYA[k].p,hal=k.endsWith('hali'),v=S.ko.y[k],h=!v?26:hal?30:k==='m_raf'?60:k==='m_saksi'?40:k==='t_fener'?-34:k==='y_yatak'||k==='y_dolap'||k==='s_lamba'?125:80,w=!v?50:hal?100:k==='t_fener'?190:k==='s_koltuk'||k==='t_salincak'||k==='m_masa'||k==='y_yatak'?76:46;return{k,z:hal?-1:b,i:Math.abs(x-a)<w&&(k==='t_fener'&&v?y>Y+b-14&&y<Y+b+34:y<Y+b+24&&y>Y+b-h)}}).filter(q=>q.i).sort((a,b)=>b.z-a.z);
 if(L.length){TAPT['es'+L[0].k]=performance.now();return openS('kesya',L[0].k)}if(y>Y+225&&y<Y+440&&x>40&&x<560){if(odaMi(kz.y)===o)kzGit(x,y);else{kz.x=kz.tx=x;kz.y=kz.ty=y;kz.go=0;snd('kapi')}}}
