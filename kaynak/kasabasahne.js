/* ---------- İş kasabası: köyün doğusundaki binalar ve iç mekânlar (maden, pansiyon). Kurallar kasaba.js, pencereler kasabaui.js içinde. Restoran çiftliktedir: restsahne.js ---------- */
const ksSp=(k,w,h,ox,oy,f)=>sprite('ks_'+k,w,h,ox,oy,f||(()=>{sh(w*.3,h*.08);RR('#b98d5a',-w*.32,-h*.45,w*.64,h*.47,8)}));
const KSRENK={maden:'#8b867f',atolye:'#4a6376',buro:'#4f9a5b',pansiyon:'#6f7fb0'};
const ksBina=b=>{const v=ksVar(b),k=b==='maden'?'maden'+(v?1:0):v?b:'arsa';return ksSp(k,300,240,150,170,()=>{if(!v&&b!=='maden')return E(0,0,96,34,'#cbbd9f');sh(110,24);RR(b==='maden'?'#77716a':'#fff4dc',-90,-84,180,90,8);P(KSRENK[b],'M-104 -80L-70 -130H70L104 -80Z');RR('#5b3a22',-16,-44,32,50,6)})};
const KAGAC2=[[1500,640],[1800,640],[1870,700],[1480,1000],[1860,1010],[2190,960],[1490,1340],[1660,1380],[2150,1330],[2170,650],[1560,1500],[1790,1290],[1590,1160],[1668,1196],[1640,1090]],KLAM2=[[1330,745],[1540,905],[1770,960],[1930,930],[1790,1130],[1880,1250],[1700,1330],[2010,1235]];
/* iç mekâna girince karakterin çıkışta duracağı yer */
const kapiOnu=e=>e==='konak'?[430,1362]:KSB[e]?.at?[KSB[e].at[0]-10,KSB[e].at[1]+66]:null;
const ksOzet=(b,t)=>b==='maden'?enKac(S,BEN,t)>=12?'at_kazma':'':b==='atolye'?Object.keys(ALET).some(k=>aletSev(k)<3&&S.coin>=ALC[aletSev(k)]&&cvYeter(S,ALET[k].m[aletSev(k)]))?'atolye':'':b==='pansiyon'?[0,1,2,3,4,5].some(i=>konukOlur(i,t))?'pansiyon':'':SEPETLI.some(k=>S.ks.cl[k]&&Math.min(t,S.ks.cl[k].b)-S.ks.cl[k].t>=2*SA)?'hediye':'';
const konukOlur=(i,t)=>{const q=pnMisafir(S,i,t);return!!q&&!q.mutlu&&Object.entries(q.w).every(([k,n])=>have(k)>=n)};
/* köy haritasındaki bölüm: cizKoy çağırır */
function ksCizKoy(add,ms,t,x0,x1){for(const b of KSK){const[x,y]=KSB[b].at;if(x<x0-200||x>x1+200)continue;add(y,()=>D(ksBina(b),x,y,zip('kyks'+b,ms)));if(b==='maden'||!ksVar(b))continue;
  if(b==='atolye'&&!still.matches)add(y+1,()=>{for(let i=0;i<4;i++){const f=(t*.35+i/4)%1;X.fillStyle=`rgba(110,110,120,${.45*(1-f)})`;X.beginPath();X.arc(x-61+Math.sin(f*5+i)*6,y-150-f*60,5+f*14,0,TAU);X.fill()}})}
 for(const[x,y]of KAGAC2)if(x>x0-80&&x<x1+80)add(y,()=>D(agacSp(),x,y,still.matches?0:{k:Math.sin(t+x)*.014}));for(const[x,y]of KLAM2)add(y,()=>D(lambaSp(),x,y));
 /* işe alınanlar yerinde, iş arayanlar büronun önünde durur */
 const T=now();if(ksVar('buro'))Object.keys(CALISAN).forEach((k,i)=>{const v=clVar(k,S,T);if(v&&k!=='madenci')return;const[x,y]=v?[1950,850]:[1985+i*34,1212+i%2*10];add(y,()=>D(sprite('kisi'+CALISAN[k].f+0,40,72,20,64,()=>kisi(i,0)),x,y,{sy:1+Math.sin(t*2+i)*.01}))})}
function ksIsik(gl){for(const b of KSK)if(ksVar(b)){const[x,y]=KSB[b].at;gl(x-50,y-30,150);gl(x+50,y-30,150);if(b!=='maden')gl(x,y-80,150,.4)}for(const[x,y]of KLAM2)gl(x+10,y-54,190,.8)}
function ksEtiket(t){const T=now();for(const b of KSK){const d=KSB[b],[x,y]=d.at,L=y+(b==='maden'?64:b==='buro'&&ksVar(b)?104:56);if(ksVar(b)){label(d.n,x,L,13,'#fff','#12393de0');const i=ksOzet(b,T);if(i)bubble(i,x,y-(b==='pansiyon'?238:b==='buro'?118:b==='maden'?150:130),t,1)}else if(S.lv<d.lv)label(`${d.n}, ${d.lv}. seviye`,x,L,13,'#fff','#2f5f45c8');else{label(d.n,x,L,13,'#fff','#d8344a');bubble('para',x,y-(b==='maden'?120:80),t,1)}}}
const ksDokun=(x,y)=>KSK.filter(b=>{const[a,c]=KSB[b].at,v=ksVar(b)||b==='maden';return x>a-124&&x<a+124&&y<c+70&&y>c-(!v?90:b==='pansiyon'?235:130)}).sort((a,b)=>KSB[b].at[1]-KSB[a].at[1])[0];
/* binaya dokununca: kurulmadıysa kurma penceresi, kurulduysa işi */
const ksAc=b=>!ksVar(b)||b==='atolye'||b==='buro'?openS(ksVar(b)?b==='atolye'?'kalet':'kburo':'kkur',ksVar(b)?0:b):sahneye(b);

/* ---- iç mekânlar ortak ---- */
const KSIC={maden:{gir(){kz.x=300;kz.y=318;cx=300;cy=mdKam();Z=vw/600;mdKir={}},ciz:cizMaden,tap:tapMaden},pansiyon:{gir(){kz.x=300;kz.y=1046;cx=300;cy=1200;Z=vw/600},ciz:cizPans,tap:tapPans}};
const icMi=s=>s==='konak'||Object.hasOwn(KSIC,s);
const ksAdlar=s=>s==='maden'?[...[0,1,2,3].filter(i=>i===mdTema(S.ks.md.k)||i===mdTema(S.ks.md.k+1)).flatMap(i=>['z','toprak','tas','kaya'].map(k=>'ks_'+k+i)),'ks_merdiven','ks_mduvar','ks_sandik']:s==='restoran'?['ks_odarest','ks_masa_b',...Object.keys(RSD).map(y=>rdNe(y)&&`ks_${y}_${rdNe(y)}`).filter(Boolean)]:['ks_lobi','ks_catip','ks_pn0','ks_pn1','ks_pn2','ks_pn3'];
const ksGir=s=>{resBirak(['koy_','oda_','es_','sn_','ks_'+(s==='maden'?'oda':'z')]);KSIC[s].gir();ev(s+'gir')};
/* ekranın üstünde sabit duran bilgi şeridi (ekran ölçüsüyle) */
function ksSerit(yz,dolu,renk){const s=1/Z,w=Math.min(vw-110,300)*s,x=wx(Math.min(vw/2,(vw-62)/2))-w/2,y=wy(188);X.fillStyle='#12393de6';X.beginPath();X.roundRect(x,y,w,38*s,19*s);X.fill();if(dolu!==null){X.fillStyle='#ffffff26';X.beginPath();X.roundRect(x+12*s,y+27*s,w-24*s,5*s,2.5*s);X.fill();X.fillStyle=renk;X.beginPath();X.roundRect(x+12*s,y+27*s,Math.max(5*s,(w-24*s)*dolu),5*s,2.5*s);X.fill()}
 X.font=`700 ${15*s}px "Baloo 2",sans-serif`;X.textAlign='center';X.textBaseline='middle';X.fillStyle='#fff';X.fillText(yz,x+w/2,y+(dolu===null?20:15)*s)}
const seritMi=(x,y)=>{const a=(y-cy)*Z+vh/2;return a>184&&a<230&&Math.abs((x-cx)*Z+vw/2-Math.min(vw/2,(vw-62)/2))<Math.min(vw-110,300)/2};
const kisiSp=(i,f)=>sprite('kisi'+i+f,40,72,20,64,()=>kisi(i%8,f));
/* sandalyede oturan: bacaklar çizilmez */
const otur=(i,x,y,fx,t)=>{X.save();X.beginPath();X.rect(x-34,y-96,68,76);X.clip();D(kisiSp(i,0),x,y+Math.sin(t*2+x)*.6,{fx});X.restore()};

/* ---- maden ---- */
const MDX=i=>108+i%MSUT*96,MDY=i=>384+Math.floor(i/MSUT)*76,MRENK=[['#2c1f16','#a9825a'],['#1a2530','#7f93a8'],['#1f1833','#7b6a9e'],['#1f0f0e','#8a4a3a']];let mdKir={},mdYar=null,mdSal=-1e9,mdPerde=-1e9;
const mdKam=()=>{const r=S.ks.md.r;return r.length?Math.min(860,320+Math.floor(Math.max(...r)/MSUT)*76):420};
const mzSp=(k,t)=>ksSp(k+t,96,72,48,36,()=>RR(MRENK[t][1],-48,-32,96,66,2)),mbSp=(k,t)=>ksSp(k+t,100,116,50,72,()=>{RR('#00000040',-44,-40,88,74,12);RR({toprak:MRENK[t][1],tas:'#9a948c',kaya:'#5a5d68'}[k],-43,-56,86,80,16);RR('#ffffff22',-34,-50,68,20,10)});
function cizMaden(ms){const t=ms/1e3,q=still.matches?0:1,m=S.ks.md,k=m.k,T=mdTema(k),x0=wx(0),y0=wy(0),N=[],add=(y,f)=>N.push([y,f]),M=mdMerdiven(k);X.fillStyle=MRENK[T][0];X.fillRect(x0,y0,vw/Z,vh/Z);
 for(let j=-1;j<10;j++)for(let i=0;i<5;i++)D(mzSp('z',T),MDX(i),384+j*76,{fx:1.05,sy:1.1});
 D(ksSp('mduvar',620,190,310,150,()=>{RR('#5e574f',-300,-140,600,150,0);RR('#241c18',-36,-76,72,80,10)}),300,274);
 for(let j=-1;j<11;j++)for(const x of[12,588])add(384+j*76,()=>D(mbSp('kaya',T),x,384+j*76));for(let i=0;i<5;i++)add(1144,()=>D(mbSp('kaya',T),MDX(i),1144));X.fillStyle=MRENK[T][0];X.fillRect(0,1160,600,80);
 for(let i=0;i<MKARE;i++){const x=MDX(i),y=MDY(i),ac=mdAcik(i),kr=mdKir[i],s=kr?(ms-kr)/1e3:9;if(ac&&s>.2){if(i===M)add(y-20,()=>D(ksSp('merdiven',96,100,48,56,()=>{E(0,0,36,20,'#0d0a0c');L('#c98a48',5,'M-10 8V-44M10 8V-44M-10 -4H10M-10 -18H10M-10 -32H10')}),x,y));continue}
  const kk=mdKare(k,i),ul=!ac&&mdUlas(i);add(y,()=>{const sar=s<.2?Math.sin(s*90)*4:0;D(mbSp(kk.c,T),x+sar,y);if(!ul)return;if(kk.o){const c=icon('cv_'+kk.o),z=66;X.drawImage(c.c,x-z/2,y-26-z/2,z,z);if(q&&CEVHER[kk.o][1]>100){const p=(t*.8+i*.37)%1;X.globalAlpha=Math.sin(p*3.14);X.fillStyle='#fff';const a=x-16+i*7%32,b=y-40+i*5%20,r=5*Math.sin(p*3.14);X.beginPath();X.moveTo(a,b-r);X.lineTo(a+r*.3,b);X.lineTo(a,b+r);X.lineTo(a-r*.3,b);X.fill();X.beginPath();X.moveTo(a-r,b);X.lineTo(a,b+r*.3);X.lineTo(a+r,b);X.lineTo(a,b-r*.3);X.fill();X.globalAlpha=1}}})}
 for(const k of[kz,kz2Goster()])if(k){const a=anYer(k);add(a?a.y+24:k.y,()=>{kzCiz(t,k,a);const s=(ms-mdSal)/1e3;if(k===kz&&s<.3){const i=icon('at_kazma'),f=kz.f<0?-1:1;X.save();X.translate(k.x+f*18,k.y-34);X.scale(f,1);X.rotate(-1.1+Math.sin(Math.min(1,s/.22)*1.57)*1.7);X.drawImage(i.c,-8,-34,38,38);X.restore()}})}
 N.sort((a,b)=>a[0]-b[0]);for(const n of N)n[1]();
 if(mdYar){const f=(ms-mdYar.t)/1e3;if(f>1.6)mdYar=null;else for(let i=0;i<3;i++){const x=mdYar.x+Math.sin(f*5+i*2)*60+f*(i-1)*110,y=mdYar.y-30-f*170-i*16,a=Math.sin(f*34+i)*9;X.fillStyle='#2b2233';X.beginPath();X.ellipse(x,y,6,5,0,0,TAU);X.moveTo(x-4,y);X.quadraticCurveTo(x-14,y-12-a,x-24,y-a*.6);X.quadraticCurveTo(x-13,y+1,x-4,y+4);X.moveTo(x+4,y);X.quadraticCurveTo(x+14,y-12-a,x+24,y-a*.6);X.quadraticCurveTo(x+13,y+1,x+4,y+4);X.fill()}}
 /* fener ışığı */
 {const r=(235+75*aletSev('fener'))*(1+Math.sin(t*7)*.008*q),g=X.createRadialGradient(kz.x,kz.y-30,30,kz.x,kz.y-30,r*1.7);g.addColorStop(0,'#fff6e0');g.addColorStop(.45,'#d8c6b4');g.addColorStop(1,'#5f5878');X.globalCompositeOperation='multiply';X.fillStyle=g;X.fillRect(x0,y0,vw/Z,vh/Z);X.globalCompositeOperation='lighter';X.globalAlpha=.55;X.drawImage(glow.c,kz.x-110,kz.y-140,220,220);X.globalCompositeOperation='source-over';X.globalAlpha=1;for(const x of[190,410])D(ksSp('mesale',50,100,25,85,()=>{L('#8a5a34',5,'M0 -26V-50');E(0,-60,8,13,'#ff9a2e')}),x,262);X.globalCompositeOperation='lighter';for(const x of[190,410]){X.globalAlpha=.7+Math.sin(t*9+x)*.1*q;X.drawImage(glow.c,x-110,95,220,220)}X.globalCompositeOperation='source-over';X.globalAlpha=1}
 {const s=(ms-mdPerde)/1e3;if(s<.7){X.fillStyle=`rgba(8,5,8,${s<.3?1:1-(s-.3)/.4})`;X.fillRect(x0,y0,vw/Z,vh/Z)}}
 if(foto)return;anUst(t);if(mdAcik(M))bubble('at_fener',MDX(M),MDY(M)-52,t,1);label('Köye çık',300,206,14,'#fff','#d8344a');const e=enKac(S,BEN,now()),mx=enMax();ksSerit(`${k}. kat${mdKristal(k)?', kristal mağarası':''}   Enerji ${e}/${mx}`,e/mx,'#ffc32e')}
/* açılmış kareler arasında kısa yürüyüş */
function mdYol(i){const h=[i-MSUT,i-1,i+1,i+MSUT].find(j=>j>=0&&j<MKARE&&(j%MSUT===i%MSUT||Math.floor(j/MSUT)===Math.floor(i/MSUT))&&mdAcik(j));kz.f=1;if(h===undefined){kzGit(MDX(i)-14,330);return}kzGit(MDX(h)+(h===i+1?-10:h===i-1?16:-8),MDY(h)+(h<i-1?14:4))}
function tapMaden(x,y){if(seritMi(x,y))return openS('kmaden');if(kzMi(x,y))return openS('dolap','esarp');if(esMi(x,y))return openS('es');if(y<282){if(Math.abs(x-300)<90&&y>150)return sahneye('koy');return openS('kmaden')}
 const c=Math.floor((x-60)/96),r=Math.floor((y+16-346)/76),i=r*MSUT+c;if(c<0||c>=MSUT||r<0||r>=MSAT)return kzGit(x,Math.max(320,y));if(mdAcik(i)){if(i===mdMerdiven(S.ks.md.k))return kzGit(MDX(i)-6,MDY(i)+18,mdIn);return kzGit(x,y)}mdKaz(i)}
function mdKaz(i){const q=kazF(S,i,BEN,now());if(!q){snd('no');return toast('Oraya ulaşmak için yanındaki kareyi aç.')}if(q.yok){snd('no');toast(`Bu blok ${q.yok} enerji ister. Enerjin zamanla dolar.`);return openS('kmaden')}
 const x=MDX(i),y=MDY(i),t=performance.now();mdKir[i]=t;mdSal=t;mdYol(i);snd('kazma');ev('kaz');const R=MRENK[mdTema(S.ks.md.k)][1];setTimeout(()=>{if(sahne!=='maden')return;snd('kir');puff(x,y-20,R);puff(x-16,y-10,q.c==='toprak'?'#c29b70':'#b2ada5');puff(x+14,y-14,'#fff');
  if(q.v==='cevher'){fly('cv_'+q.o,q.n,x,y-46);if(CEVHER[q.o][1]>100){snd('kristal');for(let j=0;j<8;j++)PT.push({x,y:y-30,vx:rnd(-80,80),vy:rnd(-120,-30),g:180,l:.9,m:.9,c:pick(['#fff','#ffe08a','#d9c2ff']),r:rnd(2,3.5)})}}
  if(q.v==='yarasa'){mdYar={x,y,t:performance.now()};snd('yarasa');toast('Yarasalar uyandı, kaçıştılar!')}if(q.v==='termos'){snd('ok');fly('enerji',6,x,y-46);toast('Birinin unuttuğu termos: 6 enerji kazandın!')}
  if(q.v==='sandik'){snd('lv');fly(q.altin?'para':'inci',q.altin||1,x,y-46);toast(q.altin?`Eski sandıktan ${nf(q.altin)} altın çıktı!`:'Eski sandıktan bir inci çıktı!');q.altin&&say('kazan',q.altin);parcaBul(.25,x,y)}if(q.v==='merdiven'){snd('zil');toast('Merdiveni buldun! Dokun, aşağı in.')}xp(q.x);dirty()},still.matches?0:190)}
function mdIn(){const k=S.ks.md.k;if(!inF(S))return;snd('merdiven');ev('kat');mdPerde=performance.now();mdKir={};kz.x=kz.tx=300;kz.y=kz.ty=322;kz.go=0;cy=420;vel=[0,0];cam2=null;clampC();const c=80+k*20;S.coin+=c;say('kazan',c);xp(10+k*2);resAc(ksAdlar('maden'));setTimeout(()=>{if(sahne==='maden'){fly('para',c,300,300);toast(k%5===0?`${k+1}. kat: buranın taşı bile başka!`:mdKristal(k+1)?`${k+1}. kat: kristal mağarası!`:`${k+1}. kata indin, ${nf(c)} altın.`)}},500);dirty()}

/* ---- pansiyon: çatı, üç katta altı oda, altta lobi ---- */
const PX=i=>i%2?442:158,PY=i=>792-(i>>1)*206,PLB=1016;
function cizPans(ms){const t=ms/1e3,q=still.matches?0:1,T=now(),n=nightF(),N=[],add=(y,f)=>N.push([y,f]),g=X.createLinearGradient(0,0,0,1240);g.addColorStop(0,n>.5?'#1f2c5c':KIS?'#a9cfe4':'#74c8ee');g.addColorStop(1,n>.5?'#5a5f97':'#e6f6ee');X.fillStyle=g;X.fillRect(0,wy(0),600,vh/Z);
 if(n>.5){X.fillStyle='#fff';for(let i=0;i<40;i++){X.globalAlpha=.4+.5*Math.sin(t*2+i)*q;X.fillRect(i*83%600,20+i*47%230,2,2)}X.globalAlpha=1}else for(let i=0;i<3;i++){const s=hazirResim('zbulut'+i);if(s&&s.c!==BOS)D(s,(i*260+t*4)%760-80,60+i*40)}
 const zv=zeminVar();X.fillStyle=zv?doseme('zcim'):'#7cc44e';X.fillRect(0,1080,600,700);if(KIS){X.fillStyle='#eef5f8b0';X.fillRect(0,1080,600,700)}X.fillStyle=zv?doseme('zmeydan'):'#dcbc80';X.beginPath();X.roundRect(250,1070,100,600,12);X.fill();X.fillStyle='#fdeab8';X.fillRect(8,246,584,846);
 D(ksSp('catip',620,150,310,120,()=>P('#6f7fb0','M-306 0L-240 -80H240L306 0Z')),300,262);
 for(let i=0;i<PNO;i++){const x=PX(i),y=PY(i),L=odaSev(i);D(ksSp('pn'+L,290,240,145,165,()=>{RR(['#8d8478','#f2dcc2','#cfe3ea','#f3d3dc'][L],-138,-150,276,100,0);RR(L?'#c98d52':'#6e6457',-138,-52,276,100,0);if(L)RR(['','#c0503a','#3f8fa0','#a8436a'][L],-108,-46,70,60,8)}),x,y,zip('oda'+i,ms));const m=pnMisafir(S,i,T);if(m){const a=t*.35+i*2,u=x+34+Math.sin(a)*32,v=y+26,yr=Math.abs(Math.cos(a))>.25&&q;D(kisiSp(m.f,yr?(t*5|0)%2:0),u,v,{fx:Math.cos(a)<0?-1:1})}if(n>.3&&L){X.globalCompositeOperation='lighter';X.globalAlpha=n*.5;X.drawImage(glow.c,x-90,y-150,170,170);X.globalAlpha=1;X.globalCompositeOperation='source-over'}}
 D(ksSp('lobi',600,250,300,170,()=>{RR('#3f8fa0',-276,-120,552,60,0);for(let i=0;i<14;i++)for(let j=0;j<4;j++)RR((i+j)%2?'#efe3cd':'#8fb5bd',-276+i*39.4,-60+j*32,39.4,32,0)}),300,PLB);add(PLB-24,()=>D(kisiSp(1,0),168,PLB-22));
 for(const k of[kz,kz2Goster()])if(k){const a=anYer(k);add(a?a.y+24:k.y,()=>kzCiz(t,k,a))}N.sort((a,b)=>a[0]-b[0]);for(const a of N)a[1]();if(n>0){X.fillStyle=`rgba(30,26,80,${.16*n})`;X.fillRect(0,wy(0),600,vh/Z)}if(foto)return;anUst(t);let dolu=0,ac=0;
 for(let i=0;i<PNO;i++){const x=PX(i),y=PY(i),L=odaSev(i);if(!L){const s=!i||odaSev(i-1);label(s?`+ Aç: ${nf(odaC(i,0))} altın`:'Önce önceki oda',x,y,14,'#fff',s?'#d8344a':'#2f5f45c8');continue}ac++;const m=pnMisafir(S,i,T);if(m&&!m.mutlu){dolu++;Object.keys(m.w).slice(0,3).forEach((k,j,A)=>bubble(k,x+34+(j-(A.length-1)/2)*38,y-46,t,1));if(konukOlur(i,T)){X.fillStyle='#35a24a';X.beginPath();X.arc(x+34,y-92,8,0,TAU);X.fill();X.strokeStyle='#fff';X.lineWidth=2;X.beginPath();X.moveTo(x+30,y-92);X.lineTo(x+33,y-89);X.lineTo(x+38,y-95);X.stroke()}}else if(m)bubble('hd_kalp',x+34,y-46,t,1)}
 label('Köye çık',300,1150,14,'#fff','#d8344a');ksSerit(dolu?`${ac} oda, ${dolu} misafir seni bekliyor`:`${ac} oda, bütün misafirler mutlu`,null)}
function tapPans(x,y){if(kzMi(x,y))return openS('dolap','esarp');if(esMi(x,y))return openS('es');if(y>1112&&Math.abs(x-300)<90)return sahneye('koy');for(let i=0;i<PNO;i++)if(Math.abs(x-PX(i))<138&&y<PY(i)+50&&y>PY(i)-154){TAPT['oda'+i]=performance.now();snd('kapi');return openS('koda',i)}if(y>940)kzGit(x,Math.max(965,Math.min(1200,y)))}

/* ---- çiftlikte çalışanlar: çiftçi tarlada, bakıcı ağılların çevresinde gezer ---- */
const CLG={ciftci:{x:640,y:860,wait:1,fx:1},bakici:{x:1300,y:1100,wait:2,fx:1}};let clSu=0;
function clAdim(dt){const T=now();if(clVar('ciftci',S,T)){walk(CLG.ciftci,dt,46,()=>{const[x,y]=pc(Math.random()*S.land|0);return[x+30,y+14]});}
 clSu-=dt;if(clSu<0&&!paint&&!duz&&!mesgulMu()){clSu=1;const L=ciftciSula(S,T,kazanc('cesme')?.35:.25);if(L.length){for(const i of L.slice(0,8))drops(...pc(i));const[x,y]=pc(L[L.length-1]);Object.assign(CLG.ciftci,{tx:x+30,ty:y+14,wait:0});if(L.length>3)toast(`Çiftçi Osman ${L.length} tarla suladı.`);save()}}
 if(clVar('bakici',S,T))walk(CLG.bakici,dt,42,()=>{const L=Object.keys(GR).filter(g=>GR[g].pen&&S.an[g]?.length);if(!L.length)return[pos('ev')[0]+90,pos('ev')[1]+70];const[x,y]=pos('p:'+pick(L));return[x+rnd(-90,90),y+62]})}
function clCiz(add,t){const T=now();for(const k in CLG)if(clVar(k,S,T)){const n=CLG[k];add(n.y,()=>D(kisiSp(CALISAN[k].f,n.go&&!still.matches?(t*6|0)%2:0),n.x,n.y,{fx:n.fx}),n.x,n.y)}}
