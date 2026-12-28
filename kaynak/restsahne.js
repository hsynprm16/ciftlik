/* ---------- Restoranın çiftlikteki binası ve içi: çizim, dokunma, gelip giden misafirler. Kurallar restoran.js, pencereler restui.js içinde ----------
   İçerideki misafirler yalnız bu telefonda yaşar (RM); kayda yalnız servis edilen tabak yazılır. */

/* ---- çiftlikteki bina ---- */
let rsDisZ=-1e9,rsDisH=null;
/* binanın dışından görünen durum: saniyede bir hesaplanır */
const rsDis=()=>{const t=now();if(!rsDisH||Math.abs(t-rsDisZ)>900){const h=rsHesap(S,t);rsDisZ=t;rsDisH={altin:S.ks.rs.ka+h.altin,n:S.ks.rs.kn+h.n,st:rsStok()-h.n,acik:t<S.ks.rs.zs+rsVal('kasa')*SA}}return rsDisH};
const rsBina=()=>sprite('rstbina',260,176,120,124,()=>{sh(104,26);RR('#fff1d6',-88,-96,176,102,8);P('#d8344a','M-98 -92L-70 -124H70L98 -92Z');for(let i=0;i<8;i++)RR(i%2?'#fff':'#d8344a',-88+i*22,-58,22,20,4);RR('#7a2331',-15,-34,30,40,4)}),rsArsa=()=>sprite('rstarsa',220,90,110,46,()=>{E(0,0,98,34,'#e6d3a4');RR('#17635f',-44,-40,88,26,5)});
function rsCiz(add,ms,t,q){const[x,y]=pos('restoran');if(!ksVar('restoran'))return add(y,()=>D(rsArsa(),x,y,zip('restoran',ms)),x,180);add(y+18,()=>D(rsBina(),x,y,zip('restoran',ms)),x,180);
 /* kapıya yürüyen ve karnı doymuş dönen misafirler: saate bağlıdır, hiçbir şeyi değiştirmez */
 const d=rsDis();if(!q||!d.acik||d.st<1)return;const n=Math.min(6,2+(rsMasa()-4>>1)),yol=S.yer.restoran?[[x-190,y+64],[x-6,y+60],[x,y+34]]:[[x-420,1236],[x-8,1222],[x,y+34]],sag=yol.map(([a,b])=>[2*x-a,b]);
 for(let i=0;i<n;i++){const P=15+i%3*2,f0=(t/P+i/n)%1,tur=Math.floor(t/P+i/n),L=(tur+i)%2?yol:sag,git=f0<.5,f=git?f0*2:2-f0*2,u=[0,1].map(j=>Math.hypot(L[j+1][0]-L[j][0],L[j+1][1]-L[j][1])),e=f*(u[0]+u[1]),j=e<u[0]?0:1,k=(j?e-u[0]:e)/u[j],a=L[j][0]+(L[j+1][0]-L[j][0])*k,b=L[j][1]+(L[j+1][1]-L[j][1])*k,s=Math.min(1,(1-f)*14,f*10),yn=(L[j+1][0]-L[j][0])*(git?1:-1);
  if(s<=0)continue;add(Math.max(b,y+19),()=>{X.globalAlpha=s;D(kisiSp((i*3+tur)%8,(t*6+i|0)%2),a,b,{fx:yn<0?-1:1});X.globalAlpha=1},a)}}
function rsIsik(gl){if(!ksVar('restoran'))return;const[x,y]=pos('restoran');for(const a of[-55,-28,0,28,55])gl(x+a,y-52,62);gl(x-52,y+2,110);gl(x+52,y+2,110);gl(x,y+24,150)}
function rsUst(t){const[x,y]=pos('restoran');if(!ksVar('restoran')){const o=S.lv>=KSB.restoran.lv;label(o?'Restoranı kur':`Restoran: ${KSB.restoran.lv}. seviye`,x,y+22,13,'#fff',o?'#d8344a':'#2f5f45c8');if(o)bubble('para',x,y-44,t,1);return}
 const d=rsDis();if(d.altin>0){bubble('para',x,y-118,t);label(`${nf(d.altin)} altın`,x,y+60,13,'#12393d','#ffc32e')}else if(d.st<1){bubble('yg_dolap',x,y-118,t,1);label('Mutfak boş',x,y+60,13,'#fff','#d8344a')}}
const rsDokun=()=>ksVar('restoran')?sahneye('restoran'):openS('kkur','restoran');

/* ---- içerisi: dördü salonda, kalanı bahçede on altı masa ---- */
const RSX=[[122,520],[478,520],[122,652],[478,652],...[0,1,2,3].flatMap(j=>[300,110,490].map(x=>[x,972+j*106]))],RSV=[300,590],RDY={bar:[300,424],kose:[506,410],tablo:[118,296],lamba:[300,470],hali:[300,660],bahce:[94,868]},RKAPI=[300,1452];let rsG=null,rsGk='';
const rdSp=(y,a)=>ksSp(`${y}_${a}`,150,110,75,80,()=>{const k=['#c98a48','#17635f','#ff9fb6']['abc'.indexOf(a)];if(y==='masa'){for(const s of[-1,1])RR('#8a5a34',s*48-10,-26,20,28,4);E(0,-26,32,18,k);RR(k,-32,-26,64,14,4);return RR('#6b4a2e',-5,-14,10,16,2)}if(y==='hali')return RR(k,-70,-40,140,80,8);if(y==='lamba')return(L('#5b3a22',2,'M0 -90V-60'),E(0,-52,20,12,k));if(y==='tablo')return(RR('#e0a92e',-40,-60,80,46,4),RR(k,-34,-54,68,34,2));RR(k,-54,-50,108,52,8)});
function mkRest(){const s=1.5,c=document.createElement('canvas');c.width=600*s;c.height=2040*s;const o=G;G=c.getContext('2d');G.scale(s,s);G.translate(0,300);_s=77;rsGk=KIS+'';
 G.fillStyle='#8f2f3a';G.fillRect(0,-300,600,620);for(let y=-300;y<230;y+=22)for(let x=-10+y%44/2;x<610;x+=26)RR(['#b83645','#c8424f','#a92f3d'][sr()*3|0],x,y,24,25,5);
 if(zeminVar()){G.fillStyle=doseme('zcim');G.fillRect(0,700,600,1040);for(let i=0;i<130;i++)ser('zot'+i%3,sr()*600,730+sr()*900,.5+sr()*.4);if(!KIS)for(let i=0;i<70;i++)ser('zcic'+i%4,sr()*600,740+sr()*880,.5+sr()*.3);G.fillStyle=doseme('zmeydan')}else{G.fillStyle='#7cc44e';G.fillRect(0,700,600,1040);G.fillStyle='#e6d8bb'}
 const p=new Path2D();p.roundRect(18,772,564,614,46);p.roundRect(236,690,128,1050,10);G.save();G.shadowColor='#3f5a2a80';G.shadowBlur=8;G.fill(p);G.restore();if(KIS)for(let i=0;i<34;i++){const x=sr()*600;if(Math.abs(x-300)>100)E(x,1410+sr()*180,16+sr()*26,6+sr()*8,'#f7fcffd0')}
 {const q=ksSp('odarest',600,560,300,365,()=>{G.translate(-300,-365);RR('#1f6b66',20,20,560,170,0);RR('#8a5236',20,130,560,62,0);for(let i=0;i<14;i++)for(let j=0;j<9;j++)RR((i+j)%2?'#f3e4cb':'#b5544a',20+i*40,190+j*40,40,40,0)});G.drawImage(q.c,300-q.ox,537-q.oy,q.w,q.h);G.fillStyle='#fff1d86b';G.fillRect(21,364,558,352)}
 RR('#6b3a2a',262,724,76,16,4);for(const[x,y]of[[214,1400],[386,1400],[40,1404],[560,1404],[214,790],[386,790]])koyR(sprite('dsaksi',104,116,52,98,()=>DC.saksi()),x,y,.72);G=o;rsG=c}

/* ---- misafirler ----
   d: bos boş masa, gel yolda, iste sipariş bekliyor, ye yiyor, git dönüyor */
let RM=[],rsSon=0,rsSeri=0,rsSeriT=-1e9,rsOto=0,rsGar=null,rsCz=3,rsTabak=[],rsTum=0;
const RHIZ=190,RYE=5.5,rsSabir=()=>42*(1+4*rsVal('konfor'));
/* kapıdan masaya giden yol: masaların arasından geçer */
const rsYol=i=>{const[x,y]=RSX[i],k=x<=300?205:395;return i<4?[[RKAPI[0],1420],[205,1390],[205,800],[300,770],[300,706],[x<300?200:400,y+16]]:[[RKAPI[0],1420],[k,1390],[k,y+16]]};
/* ayrılmamış porsiyonlardan biri; çok olan daha sık istenir */
function rsSec(){const st={...S.ks.rs.st};for(const m of RM)if((m.d==='gel'||m.d==='iste')&&st[m.k])st[m.k]--;const K=Object.keys(st).filter(k=>st[k]>0);if(!K.length)return null;let r=Math.random()*K.reduce((a,k)=>a+Math.sqrt(st[k]),0);for(const k of K)if((r-=Math.sqrt(st[k]))<=0)return k;return K[0]}
const rsYeni=(i,ot)=>{const k=rsSec();if(!k)return false;const f=Math.random()*8|0,m=RM[i]={d:'gel',k,f,f2:Math.random()<.7?(f+1+(Math.random()*7|0))%8:-1,s:1,t:0,x:RKAPI[0],y:RKAPI[1],yol:rsYol(i)};if(ot){m.d='iste';m.s=.45+Math.random()*.55}return true};
const rsBosalt=(i,b)=>{RM[i]={d:'bos',t:b??rnd(.6,2.6)/(1+rsVal('tabela'))}};
function rsGir(){kz.x=300;kz.y=1424;cx=300;cy=0;Z=vw/600;mkRest();RM=[];rsSeri=rsTum=rsOto=0;rsTabak=[];rsGar={x:220,y:470,wait:1,fx:1};
 const o=kasaF(S,now());rsSon=now();rsDisH=null;if(o){if(o.altin)say('kazan',o.altin);save();rsOzet(o)}
 for(let i=0;i<rsMasa();i++)if(Math.random()<.75?!rsYeni(i,1):1)rsBosalt(i,rnd(.2,3))}
/* sen yokken kazanılanlar */
function rsOzet(o){setTimeout(()=>{if(sahne!=='restoran')return;if(!o.n){if(!rsStok()){toast('Mutfak boş. Bir sofra hazırla, misafirler gelsin.');if(!sheet&&!acik())openS('kmenu')}return}snd('kasa');fly('para',o.altin,300,370);
  if(o.n<10||acik()||sheet)return toast(`Sen yokken ${o.n} tabak servis edildi: ${nf(o.altin)} altın.`);modal('yg_kasa','Sen yokken',`Ekibin ${o.n} tabak servis etti.${rsStok()?'':'<br>Mutfakta hazır yemek kalmadı.'}`,`<li>${ic('para',56)}${nf(o.altin)} altın</li>`,rsStok()?'Eline sağlık':'Mutfağa geç');if(!rsStok()){const b=$('up').querySelector('.go'),f=b?.onclick;if(b)b.onclick=()=>{f();if(!acik())openS('kmenu')}}},still.matches?0:380)}
/* çıkarken: bu andan sonrasını ekip yürütür */
function rsCik(){const r=S.ks.rs;r.z=r.zs=Math.max(r.z,now());rsDisH=null;RM=[];$('servb').hidden=true;save()}
/* içerideyken ekibin saati oyunla birlikte ilerler; pencerelerden önce çağrılır */
const rsSimdi=()=>{if(sahne==='restoran')S.ks.rs.z=Math.max(S.ks.rs.z,now())};
const rsYuru=(m,dt)=>{let v=RHIZ*dt;while(v>0&&m.yol.length){const[a,b]=m.yol[0],dx=a-m.x,dy=b-m.y,d=Math.hypot(dx,dy);if(Math.abs(dx)>2)m.fx=dx>0?1:-1;if(d<=v){m.x=a;m.y=b;m.yol.shift();v-=d}else{m.x+=dx/d*v;m.y+=dy/d*v;v=0}}return!m.yol.length};
function rsAdim(dt){const T=now();if(T-rsSon>5e3){const h=rsIsle(S,T);if(h.n){const o=kasaF(S,T);say('kazan',o.altin);dirty();rsOzet(o)}}rsSon=T;const n=rsMasa();while(RM.length<n)rsBosalt(RM.length);
 for(let i=0;i<n;i++){const m=RM[i];m.t+=m.d==='bos'?-dt:dt;
  if(m.d==='bos'){if(m.t<=0&&!rsYeni(i))m.t=1.5}
  else if(m.d==='gel'){if(rsYuru(m,dt)){m.d='iste';m.t=0}}
  else if(m.d==='iste'){if(!S.ks.rs.st[m.k]){const k=rsSec();if(k)m.k=k;else m.s-=dt/6}if(!sheet&&!acik())m.s-=dt/rsSabir();if(m.s<=0)rsKalk(i)}
  else if(m.d==='ye'){if(m.t>RYE){rsKalk(i);if(Math.random()<.35)heart(m.x,m.y-60)}}
  else if(rsYuru(m,dt))rsBosalt(i)}
 for(const b of rsTabak)b.t+=dt;rsTabak=rsTabak.filter(b=>b.t<.42);
 /* garson: ekibin hızıyla en çok bekleyen masaya kendiliğinden götürür */
 rsOto=Math.min(3,rsOto+dt*rsHiz()/3600);if(!rsGar.i&&rsOto>=1&&!sheet&&!acik()){let b=-1;for(let i=0;i<n;i++)if(RM[i].d==='iste'&&RM[i].s<.8&&S.ks.rs.st[RM[i].k]&&(b<0||RM[i].s<RM[b].s))b=i;if(b>=0){rsGar.i=b+1;const[x,y]=RSX[b];rsGar.yol=b<4?[[x<300?200:400,y+16]]:[[rsGar.x<300?205:395,Math.max(706,rsGar.y)],...(rsGar.y<720?[[300,706],[300,790]]:[]),[x<=300?205:395,Math.max(820,Math.min(y,rsGar.y))],[x<=300?205:395,y+16]]}}
 if(rsGar.i){rsGar.go=1;if(rsYuru(rsGar,dt*1.1)){const i=rsGar.i-1;rsGar.i=0;rsGar.wait=1;rsGar.go=0;if(RM[i]?.d==='iste'&&rsVer(i,1))rsOto--}}else walk(rsGar,dt,60,()=>rsGar.y<720?pick([[210,470],[390,470],[300,700],[220,600]]):pick([[205,900],[395,900],[205,1130],[395,1240]])),rsGar.fx??=1;
 if((rsCz-=dt)<0){rsCz=rnd(7,12);if(rsStok()&&!document.hidden)snd('cizir')}
 if(performance.now()-rsSeriT>2600)rsSeri=0;if(rsTum&&!sheet&&!acik()&&(rsTum-=dt)<=0){const i=RM.findIndex(m=>m.d==='iste'&&S.ks.rs.st[m.k]);rsTum=i>=0&&rsVer(i,1)?.13:0}
 {const b=$('servb'),k=foto||sheet||acik()?0:RM.filter(m=>m.d==='iste'&&S.ks.rs.st[m.k]).length,h=k<3;if(b.hidden!==h)b.hidden=h;if(!h&&b.dataset.n!=k){b.dataset.n=k;b.innerHTML=ic('restoran',34)+`<b>Hepsine servis</b><s>${k}</s>`}}}
const rsKalk=i=>{const m=RM[i];m.d='git';m.t=0;m.yol=rsYol(i).reverse();[m.x,m.y]=m.yol.shift();m.yol.push([RKAPI[0]+(i%2?120:-120),1560])};
/* tabağı götürür. oto: garson ya da toplu servis, seri saymaz */
function rsVer(i,oto){const m=RM[i];if(m?.d!=='iste')return false;if(!S.ks.rs.st[m.k]){const k=rsSec();if(!k){if(!oto)rsBosUyar();return false}m.k=k}const T=performance.now();if(!oto){rsSeri=T-rsSeriT<2600?rsSeri+1:1;rsSeriT=T}
 rsSimdi();const r=servisF(S,m.k,now(),oto?0:rsSeri),[x,y]=RSX[i];if(!r)return false;m.d='ye';m.t=0;m.x=x;m.y=y;TAPT['ms'+i]=T;rsTabak.push({k:m.k,x,y,t:0});say('kazan',r.fiyat);if(m.f<8&&Math.random()<.16)dostArt(S,m.f,1);ev('servis');xp(r.x);snd('tabak');setTimeout(()=>snd('para'),150);fly('para',r.fiyat,x,y-80);heart(x-40,y-70);if(m.f2>=0)heart(x+40,y-70);
 if(!oto&&rsSeri>=5&&rsSeri%5===0){snd('seri');PT.push({x:x-30,y:y-116,vx:0,vy:-30,l:1.4,m:1.4,k:'yildiz',t:`${rsSeri} seri!`})}if(r.yeni)ksYildiz(r.yeni);if(!rsStok()&&!oto)rsBosUyar();dirty();return true}
let rsBuT=-1e9;const rsBosUyar=()=>{const t=performance.now();if(t-rsBuT<6e3)return;rsBuT=t;snd('no');toast('Mutfakta hazır yemek bitti. Tezgâha dokun, yeni sofra hazırla.')};
$('servb').onclick=()=>{if(sahne==='restoran'&&!rsTum)rsTum=.001};

function cizRest(ms){const t=ms/1e3,q=still.matches?0:1,N=[],add=(y,f)=>N.push([y,f]),n=rsMasa(),M=rdNe('masa'),st=rsYildiz(),hazir=hazirResim('ks_odarest'),stk=rsStok();if(rsGk!==KIS+''||!rsG||hazir&&hazir.c!==BOS&&!rsG.h){mkRest();if(hazir&&hazir.c!==BOS)rsG.h=1}X.drawImage(rsG,0,-300,600,2040);
 {const a=rdNe('hali');if(a)D(rdSp('hali',a),300,626,zip('rdhali',ms))}for(const y of['tablo','kose','bar']){const a=rdNe(y),[x,b]=RDY[y];if(a)y==='tablo'?D(rdSp(y,a),x,b):add(b,()=>D(rdSp(y,a),x,b,zip('rd'+y,ms)))}
 {const a=rdNe('bahce'),[x,b]=RDY.bahce;if(a)for(const s of[1,-1])add(b,()=>D(rdSp('bahce',a),s>0?x:600-x,b,{fx:s,sy:zip('rdbahce',ms).sy||1}))}
 const mis=(f,x,y,g)=>otur(f,x,y,g,t),yuru=(f,x,y,fx,j)=>D(kisiSp(f,q?(t*7+j|0)%2:0),x,y,{fx:fx<0?-1:1});
 /* aşçı tezgâhın arkasında, garson masaların arasında */
 add(400,()=>{D(kisiSp(10,0),262+Math.sin(t*.7)*34*q,404,{fx:Math.cos(t*.7)<0?-1:1,sy:1+Math.sin(t*(stk?9:2))*.012*q})});if(stk&&q)add(425,()=>{for(let i=0;i<4;i++){const f=(t*.5+i/4)%1;X.fillStyle=`rgba(255,255,255,${.42*(1-f)})`;X.beginPath();X.arc(330+Math.sin(f*5+i)*5+i*7,372-f*46,4+f*9,0,TAU);X.fill()}});
 add(rsGar.y,()=>{D(kisiSp(12,rsGar.go&&q?(t*7|0)%2:0),rsGar.x,rsGar.y,{fx:rsGar.fx<0?-1:1});if(rsGar.i&&RM[rsGar.i-1]?.k){const c=icon(RM[rsGar.i-1].k);X.drawImage(c.c,rsGar.x+(rsGar.fx<0?-30:4),rsGar.y-54,26,26)}});
 for(let i=0;i<RSX.length;i++){const[x,y]=RSX[i];if(i>=n){if(i===n)add(y,()=>{X.globalAlpha=.4;D(rdSp('masa',M),x,y);X.globalAlpha=1});continue}const m=RM[i]||{d:'bos'};add(y,()=>{D(rdSp('masa',M),x,y,zip('ms'+i,ms));if(m.d!=='iste'&&m.d!=='ye')return;mis(m.f,x-45,y+3,1);if(m.f2>=0)mis(m.f2,x+45,y+3,-1);
   if(m.d==='ye'&&m.t>.4){const c=icon(m.k),z=34*(1-.35*Math.min(1,m.t/RYE));X.drawImage(c.c,x-z/2,y-38-z/2,z,z);if(q)for(let j=0;j<2;j++){const f=(t*.5+j/2+i*.2)%1;X.strokeStyle=`rgba(255,255,255,${.6*(1-f)})`;X.lineWidth=2;X.beginPath();X.moveTo(x-5+j*10,y-50-f*16);X.quadraticCurveTo(x+j*10,y-56-f*16,x-5+j*10,y-62-f*16);X.stroke()}}});
  if(m.d==='gel'||m.d==='git')add(m.y,()=>{X.globalAlpha=Math.max(0,Math.min(1,(1556-m.y)/60));if(m.f2>=0)yuru(m.f2,m.x+20,m.y-7,m.fx,1);yuru(m.f,m.x,m.y,m.fx,0);X.globalAlpha=1})}
 const u=rsUnlu(S,today());if(st>=3)add(RSV[1],()=>{D(rdSp('masa','b'),...RSV,zip('msv',ms));if(u)mis(u.f,RSV[0]-45,RSV[1]+3,1)});
 for(const k of[kz,kz2Goster()])if(k){const a=anYer(k);add(a?a.y+24:k.y,()=>kzCiz(t,k,a))}N.sort((a,b)=>a[0]-b[0]);for(const a of N)a[1]();
 if(rdNe('lamba'))for(const x of[190,410])D(rdSp('lamba',rdNe('lamba')),x,RDY.lamba[1]-40,q?{k:Math.sin(t+x)*.02}:0);
 for(const b of rsTabak){const f=Math.min(1,b.t/.4),c=icon(b.k),x=300+(b.x-300)*f,y=370+(b.y-40-370)*f-Math.sin(f*3.14)*70;X.drawImage(c.c,x-20,y-20,40,40)}
 const nF=nightF();{X.globalCompositeOperation='lighter';X.globalAlpha=.16+.4*nF;if(rdNe('lamba'))for(const x of[190,410])X.drawImage(glow.c,x-150,RDY.lamba[1]-230,300,300);X.globalAlpha=1;X.globalCompositeOperation='source-over'}
 if(nF>0){X.fillStyle=`rgba(24,26,70,${.4*nF})`;X.fillRect(0,722,600,1020);X.fillStyle=`rgba(60,30,40,${.12*nF})`;X.fillRect(0,-300,600,1022)}
 /* bahçenin ışık dizileri */
 for(let k=0;k<4;k++){const Y=796+k*166;X.strokeStyle='#5b3a22';X.lineWidth=2;X.beginPath();for(let i=0;i<=20;i++){const f=i/20*3%1,x=20+i*28,y=Y+Math.sin(f*3.14)*18;i?X.lineTo(x,y):X.moveTo(x,y)}X.stroke();for(let i=1;i<20;i++){const f=i/20*3%1,x=20+i*28,y=Y+Math.sin(f*3.14)*18+6;X.fillStyle=['#ffd24a','#ff9fb6','#8fdcec','#fff3c4'][i%4];X.beginPath();X.arc(x,y,4.5,0,TAU);X.fill();if(nF>.2){X.globalCompositeOperation='lighter';X.globalAlpha=nF*.5;X.drawImage(glow.c,x-26,y-26,52,52);X.globalAlpha=1;X.globalCompositeOperation='source-over'}}}
 if(foto)return;anUst(t);for(let i=0;i<n;i++){const m=RM[i],[x,y]=RSX[i];if(m?.d!=='iste')continue;rsBalon(m.k,x,y-70,t,m.s,S.ks.rs.st[m.k])}
 if(n<RSX.length)label('+ Masa',RSX[n][0],RSX[n][1]-16,14,'#fff','#d8344a');
 if(u){bubble(u.k||'yg_dolap',RSV[0],RSV[1]-76,t,1);label(UNLU[u.f],RSV[0],RSV[1]+20,13,'#5a3a00','#ffd24aee')}for(const y of['kose','bar','tablo','lamba','hali','bahce'])if(!rdNe(y)){const[a,b]=RDY[y];label('+ '+RSD[y].n,a,b-(y==='lamba'?6:y==='hali'?-20:20),14,'#fff','#d8344a')}
 label(stk?`Mutfak: ${stk} porsiyon`:'Mutfak boş, sofra hazırla',300,344,15,'#fff',stk?'#0f8b8d':'#d8344a');label('Çiftliğe dön',300,1476,14,'#fff','#d8344a');
 {const f=(performance.now()-rsSeriT)/2600;if(rsSeri>1&&f<1){const s=1/Z,x=wx(vw/2),y=wy(252);X.font=`800 ${24*s}px "Baloo 2",sans-serif`;X.textAlign='center';X.textBaseline='middle';X.lineWidth=6*s;X.lineJoin='round';X.strokeStyle='#12393d';const z=`${rsSeri} seri, +%${Math.round((seriKat(rsSeri)-1)*100)}`;X.strokeText(z,x,y);X.fillStyle='#ffc32e';X.fillText(z,x,y);X.fillStyle='#ffc32e';X.fillRect(x-60*s,y+18*s,120*s*(1-f),4*s)}}
 const p=rsPuan(),h=RSY[st]||0;ksSerit(`${'★'.repeat(st)}${'☆'.repeat(5-st)}   ${n} masa`,st>=5?1:(p-RSY[st-1])/(h-RSY[st-1]),'#ffc32e')}
/* sipariş balonu: çevresindeki halka misafirin sabrı */
function rsBalon(k,x,y,t,s,var2){const r=21,b=s<.25&&!still.matches?Math.sin(t*22)*1.6:0;X.save();X.translate(x+b,y);X.fillStyle='rgba(18,57,61,.28)';X.beginPath();X.arc(0,-19,r+1,0,TAU);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(0,-22,r,0,TAU);X.moveTo(-6,-4);X.lineTo(0,5);X.lineTo(6,-4);X.fill();X.lineWidth=4;X.strokeStyle='#e6ecec';X.beginPath();X.arc(0,-22,r-2,0,TAU);X.stroke();X.strokeStyle=s>.5?'#35a24a':s>.25?'#f5a623':'#d8344a';X.beginPath();X.arc(0,-22,r-2,-1.571,-1.571+TAU*Math.max(0,s));X.stroke();const c=icon(k);X.globalAlpha=var2?1:.4;X.drawImage(c.c,-14,-36,28,28);X.restore()}
function tapRest(x,y){if(seritMi(x,y))return openS('kyldz');
 /* önce sipariş bekleyenler: hızlı servis için karakterin yürümesi beklenmez */
 let en=-1,m=1e9;for(let i=0;i<rsMasa();i++){if(RM[i]?.d!=='iste')continue;const[a,b]=RSX[i],d=Math.hypot(x-a,(y-b+44)*.85);if(d<m){m=d;en=i}}if(m<74){const[a,b]=RSX[en];kzGit(en<4?(a<300?204:396):a<=300?205:395,b+14);return rsVer(en)}
 if(kzMi(x,y))return openS('dolap','esarp');if(esMi(x,y))return openS('es');if(y>1440&&Math.abs(x-300)<96)return sahneye('ciftlik');const u=rsUnlu(S,today());
 if(rsYildiz()>=3&&Math.abs(x-RSV[0])<70&&y<RSV[1]+30&&y>RSV[1]-116)return u?ksUnluVer():toast('Bugünün ünlüsü geldi, gitti. Yarın yenisi gelir.');
 {const n=rsMasa(),q=RSX[n];if(q&&Math.abs(x-q[0])<70&&y<q[1]+22&&y>q[1]-60)return openS('kmenu',2)}
 if(y<366&&Math.abs(x-300)<110||Math.abs(x-300)<100&&y>366&&y<440&&rdNe('bar'))return openS('kmenu');
 for(const k of['bar','kose','tablo','lamba','hali','bahce']){const[a,b]=RDY[k];if(rdNe(k)&&(k==='hali'||k==='bar'))continue;const Y=k==='hali'?b+20:b;if(k==='lamba'?!rdNe('lamba')&&Math.abs(x-a)<50&&Math.abs(y-b)<22||rdNe('lamba')&&y<b-20&&y>b-130&&(Math.abs(x-190)<36||Math.abs(x-410)<36):k==='hali'?Math.abs(x-a)<50&&Math.abs(y-Y)<18:(Math.abs(x-a)<72||k==='bahce'&&Math.abs(x-600+a)<72)&&y<Y+16&&y>Y-86){TAPT['rd'+k]=performance.now();return openS('krd',k)}}
 for(let i=0;i<rsMasa();i++){const[a,b]=RSX[i];if(Math.abs(x-a)<70&&y<b+18&&y>b-90){TAPT['ms'+i]=performance.now();if(RM[i]?.d==='ye')heart(a,b-60);return}}
 if(y>440)kzGit(x,Math.min(1440,y))}
function ksYildiz(n){snd('afiyet');konfeti(30);modal('restoran',`${n}. yıldız!`,n===3?'Artık her gün bir ünlü de uğrayacak.':'Restoranın adı dilden dile dolaşıyor.',`<li>${ic('yildiz',56)}${n} yıldız</li><li>${ic('para',56)}Bahşiş yüzde ${2*n}</li>`)}
function ksUnluVer(){const e=rsYildiz(),q=rsUnlu(S,today());if(!q)return;if(!q.k)return rsBosUyar();rsSimdi();const r=unluF(S,today());say('kazan',r.fiyat);ev('servis');xp(20+Math.round(r.fiyat/60));snd('afiyet');konfeti(26);modal('yz'+r.f,`${UNLU[r.f]} bayıldı!`,`“${pick(['Hayatımda böylesini yemedim!','Bu tarifi herkese anlatacağım!','Buraya yine geleceğim, söz!'])}”`,`<li>${ic('para',56)}${nf(r.fiyat)} altın</li><li>${ic('inci',56)}1 inci</li>`,'Yine bekleriz');if(rsYildiz()>e)ksYildiz(rsYildiz());dirty()}
KSIC.restoran={gir:rsGir,ciz:cizRest,tap:tapRest};
