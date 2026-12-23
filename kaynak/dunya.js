/* ---------- Yerler: her şey taşınabilir ---------- */
const BK=b=>b==='mutfak'?'ev':'b:'+b,D0={ev:[620,530],ambar:[800,530],posta:[706,566],pano:[660,1170],tezgah:[1020,1172],cark:[1165,1174],tabela:[770,1165]};
const _p0={};function P0(k){if(D0[k])return D0[k];if(_p0[k])return _p0[k];const[a,b,c]=k.split(':');let p=null;if(a==='b')p=BI[b]?.at;else if(a==='p')p=GR[b]?.pen;else if(a==='u')p=GR[b]?.at?.[c];else if(a==='t'&&b>=0&&b<NP)p=pc0(+b);return p?_p0[k]=p:null}
let tut=null,duz=false;const pos=(k,s=S)=>tut&&tut.k===k&&s===S?[tut.x,tut.y]:s.yer[k]||P0(k),pc=i=>pos('t:'+i);
/* ayak izi: yarı genişlik ve merkez kayması; biçim hep 2:1 eşkenar dörtgen */
const DW={cit:13,piknik:30,kameriye:38,cesme:31,kuyu:21,gulkemer:25,salincak:28,toprakyol:41,tasyol:41,hamak:34,bank:24,lale:20,ortanca:19},duzY=k=>k==='toprakyol'||k==='tasyol';
function iz(k,dk){if(k==='d')return[DW[dk]||16,0,-2];const f={ev:[80,-13,-41],ambar:[72,2,-38],posta:[11,0,-2],pano:[32,0,-4],tezgah:[46,0,-6],cark:[26,0,-4],tabela:[48,0,-2]}[k];if(f)return f;const t=k[0];return t==='b'?[86,-2,-27]:t==='p'?[96,0,0]:t==='u'?[19,0,-2]:[41,0,0]}
/* s kaydındaki bütün nesneler */
function nesne(s=S){const L=[];for(const k of[...Object.keys(D0),...Object.keys(BI).filter(b=>b!=='mutfak').map(b=>'b:'+b)])L.push({k});for(const g in GR){if(GR[g].pen)L.push({k:'p:'+g});else for(let i=0;i<3;i++)L.push({k:`u:${g}:${i}`})}for(let i=0;i<s.land;i++)L.push({k:'t:'+i});for(const o of L){[o.x,o.y]=pos(o.k,s);o.i=iz(o.k)}for(const d of s.decor)L.push({k:'d',d,x:d.x,y:d.y,i:iz('d',d.k)});return L}
const BOLGE=[235,440,1625,1120];
const acikMi=(x,y,s=S)=>{const I=q=>x>=q[0]&&x<=q[0]+q[2]&&y>=q[1]&&y<=q[1]+q[3];if(I(BOLGE))return true;for(const k in s.ar)if(I(AR[k][3]))return true;return Object.keys(s.ar).length>0&&y>1172&&y<1290&&x<3060};
function bos(k,x,y,ben,s=S,dk,L0){const[w,ox,oy]=iz(k,dk),cx0=x+ox,cy0=y+oy,h=w/2;for(const[a,b]of[[-.9,0],[.9,0],[0,-.9],[0,.9]])if(!acikMi(cx0+a*w,cy0+b*h,s))return false;
 if(cy0+h*.8>1186&&cy0-h*.8<1272)return false;if(Math.hypot((cx0-1010)/(182+w*.8),(cy0-1408)/(80+h*.8))<1)return false;if(Math.abs(cx0-1300)<w+26&&Math.abs(cy0-1168)<h+12)return false;if(Math.hypot((cx0-872)/(w+40),(cy0-1412)/(h+24))<1)return false;
 const t=k[0]==='t'||duzY(dk);for(const o of L0||nesne(s)){if(ben&&(o.d?o.d===ben:o.k===ben))continue;const W1=w+o.i[0],dx=Math.abs(cx0-o.x-o.i[1]),dy=Math.abs(cy0-o.y-o.i[2]);if(t&&(o.k[0]==='t'||o.d&&duzY(o.d.k))?dx/84+dy/44<.98:dx/W1+dy/(W1/2)<.98)return false}return true}
/* tarla ve yollar ızgaraya oturur, yan yana birleşir */
const izgara=(x,y)=>{const a=(x-FX)/TW,b=(y-FY)/TH-1,i=Math.round((a+b)/2),j=Math.round((b-a)/2);return[FX+(i-j)*TW,FY+(i+j+1)*TH]};
let _sat,_ort;const degisti=()=>{_sat=undefined;_ort=null};
function satilik(){if(_sat!==undefined)return _sat;if(S.land>=NP)return _sat=null;const L=nesne(),a=pc0(S.land);if(bos('t',...a,null,S,0,L))return _sat=a;const q=pc(S.land-1);let m=1e9,b=null;for(let i=-38;i<=38;i++)for(let j=-38;j<=38;j++){const[x,y]=izgara(q[0]+(i-j)*TW,q[1]+(i+j)*TH),d=Math.hypot(x-q[0],y-q[1]);if(d<m&&y>440&&y<2120&&bos('t',x,y,null,S,0,L)){m=d;b=[x,y]}}return _sat=b}
/* çalı, taş gibi doğa parçaları eşyaların altında kalınca gizlenir */
function ortu(){if(_ort)return _ort;_ort=new Set();const L=nesne();for(const t of AG)if(t.o)for(const o of L)if(Math.abs(t.x-o.x-o.i[1])/(o.i[0]+22)+Math.abs(t.y-o.y-o.i[2])/(o.i[0]/2+13)<1){_ort.add(t);break}return _ort}

/* ---------- Dünya ---------- */
const cv=$('cv'),X=cv.getContext('2d',{alpha:false});let vw=0,vh=0,dpr=1,Z=1,cx=700,cy=740,zmin=.4,cam2=null,sahne='ciftlik',sakli=null;
let ground,gS=1.1,carsiG=null,PT=[],truck=-1e9,boatT=-1e9,RT={pet:{kedi:{x:668,y:618,tx:668,ty:618,wait:2,f:1}}},placing=null,seed=null,paint=null,TAPT={};
const CW=1060,CH=1420,WW=()=>sahne==='carsi'?CW:W,HH=()=>sahne==='carsi'?CH:H;
const kz={x:700,y:700,tx:700,ty:700,go:0,f:1,arka:0,son:null,t:0};
const kzGit=(x,y,son=null)=>{kz.tx=Math.min(WW()-20,Math.max(20,x));kz.ty=Math.min(HH()-10,Math.max(sahne==='carsi'?330:350,y));kz.son=son;kz.go=1};
const still=matchMedia('(prefers-reduced-motion:reduce)');
const ay=()=>new Date().getMonth()+1,kisMi=()=>S.set.kar&&[12,1,2].includes(ay()),yilb=()=>{const d=new Date(),g=d.getDate();return S.set.kar&&(d.getMonth()===11&&g>=15||d.getMonth()===0&&g<=7)};
function hava(){const d=new Date(),t=d.getDate()*24+d.getHours()+d.getMonth()*744,q=Math.abs((Math.sin(t*127.1)*43758.5)%1);if(kisMi())return q<.6?'kar':'';if(!S.set.kar)return'';return q<.13&&d.getMinutes()<25?'yagmur':''}
const kiyi=x=>262+Math.sin(x*.0105)*11+Math.sin(x*.027+1)*5;
const YP=[[[640,540],[688,582],[702,640],[706,735]],[[680,975],[694,1060],[714,1130],[716,1215]],[[690,580],[800,562],[930,566],[960,600],[958,1200]],[[960,566],[985,470],[1000,345]],[[960,745],[1720,745]],[[716,1240],[660,1285],[620,1290]],[[716,1240],[790,1335],[862,1398]]];
const yolda=(x,y,q=27)=>y>1182&&y<1272||S.set.yol&&YP.some(l=>l.some((b,i)=>{if(!i)return 0;const a=l[i-1],dx=b[0]-a[0],dy=b[1]-a[1],t=Math.min(1,Math.max(0,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy)));return Math.hypot(x-a[0]-t*dx,y-a[1]-t*dy)<q}));
let AG=[];
function ormanKur(){_s=7;AG=[];const ek=(n,x,y,w,h,ar)=>{for(let i=0;i<n;i++){const q=sr();AG.push({x:x+sr()*w,y:y+sr()*h,s:.75+sr()*.5,t:q<.5?'cam':q<.77?'yuv0':'yuv1',ar})}};
 ek(26,0,335,460,70);ek(8,1120,335,240,50);ek(60,1400,335,1800,75);ek(54,0,410,200,770);ek(40,0,1290,200,860);ek(70,0,2150,W,90);ek(48,3090,410,110,760);ek(40,3090,1290,110,860);
 for(const k in AR){const[x,y,w,h]=AR[k][3],n=Math.round(w*h/6200);ek(n,x+16,y+20,w-32,h-30,k)}
 for(let i=0;i<330;i++){const x=240+sr()*2800,y=446+sr()*1660,q=sr();if(y>1165&&y<1290)continue;const t=q<.36?'cali':q<.5?'tas':q<.58?'saman':q<.92?'cicek':'kutuk',ar=Object.keys(AR).find(k=>{const r=AR[k][3];return x>=r[0]&&x<=r[0]+r[2]&&y>=r[1]&&y<=r[1]+r[3]});if(yolda(x,y,40)||Math.hypot((x-1010)/215,(y-1408)/104)<1)continue;AG.push({x,y,s:1,t,o:1,ac:ar,v:i%4})}AG.sort((a,b)=>a.y-b.y);_ort=null}
const agSp=t=>t.o?sprite('ag_'+t.t+(t.t==='cicek'?t.v:''),64,60,32,46,()=>{_s=100+(t.v||0)*77;MISC[t.t]()}):sprite('agc'+t.t,84,130,42,116,()=>t.t==='cam'?cam(1.15):yuvarlak(1.15,t.t==='yuv0'?undefined:['#4f9a3c','#73bd4f','#a0d972']));
function mkGround(){_s=7;KIS=kisMi()?1:0;for(const k in SP)delete SP[k];for(const k in _u)if(/^(b_|n_barn|d_|a_|ev|tezgah|tekne|arazi)/.test(k))delete _u[k];carsiG=null;mkGlow();ormanKur();
 const s=gS,c=document.createElement('canvas');c.width=W*s;c.height=H*s;G=c.getContext('2d');G.scale(s,s);const kara=d=>{let p=`M0 ${kiyi(0)+d}`;for(let x=40;x<=W;x+=40)p+=`L${x} ${kiyi(x)+d}`;return p+`V${H}H0Z`};
 G.fillStyle=LG(0,0,0,120,'#8fd9f0','#dff5f3');G.fillRect(0,0,W,130);E(1010,58,30,30,'#fff3c4');
 for(let i=0;i<9;i++){const x=200+i*370,y=36+i%3*20,q=.8+i%2*.25;for(const[a,b,r]of[[-34,4,16],[-12,-6,22],[14,-2,20],[36,5,14]])E(x+a*q,y+b*q,r*q,r*.7*q,'#fff')}
 for(const[c1,y,h,f]of[[KIS?'#c9dde6':'#9cc9c4',92,26,.012],[KIS?'#a9c6d2':'#74b3a4',112,16,.009]]){let p=`M0 142V${y}`;for(let x=0;x<=W;x+=20)p+=`L${x} ${y-Math.abs(Math.sin(x*f+y))*h}`;P(c1,p+`V142Z`)}
 G.fillStyle=LG(0,130,0,290,'#3fa9c9','#5cc6d3','#9be3d9');G.fillRect(0,130,W,220);
 for(let i=0;i<140;i++){const x=sr()*W,y=140+sr()*105,w=8+(y-130)*.22*sr();L('#ffffff55',1.6,`M${x} ${y}h${w}`)}
 for(const[x,y,q,k]of[[560,176,1,'#e4475c'],[300,205,1.2,'#ffc32e'],[1420,184,1.1,'#fff'],[1760,200,1.2,'#e4475c'],[2250,180,1,'#ffc32e'],[2760,196,1.2,'#8a5bd0']]){P('#0a616340',`M${x-22*q} ${y+3}H${x+22*q}L${x+10*q} ${y+8*q}H${x-12*q}Z`);P('#fff',`M${x-22*q} ${y-6*q}H${x+22*q}L${x+15*q} ${y+3*q}H${x-15*q}Z`);P(k,`M${x+1*q} ${y-40*q}L${x+18*q} ${y-9*q}H${x+1*q}Z`);P('#e8f4f4',`M${x-2*q} ${y-34*q}L${x-15*q} ${y-9*q}H${x-2*q}Z`)}
 P('#ffffffb0',kara(-9));P('#f5e2ae',kara(0));P('#ead18f',kara(16));P(LG(0,290,0,H,'#93d35f','#7fc850','#75bd4a'),kara(32));
 G.save();G.beginPath();G.rect(0,320,W,H);G.clip();for(let i=-30;i<70;i++)for(let j=-30;j<70;j++)if((i+j)%2===0){const x=900+(i-j)*63,y=(i+j)*33+300;if(x<-70||x>W+70||y<290||y>H+40)continue;Q('#ffffff0e',[x,y-33],[x+63,y],[x,y+33],[x-63,y])}G.restore();
 for(let i=0;i<380;i++)E(sr()*W,330+sr()*1900,30+sr()*70,12+sr()*24,i%2?'#ffffff12':'#4f9a3014');
 for(const k in AR)if(!S.ar[k]){const[x,y,w,h]=AR[k][3];RR('#4c8f3a50',x-4,y-6,w+8,h+12,46)}
 if(S.set.yol){const yp=YP.map(l=>'M'+l.map(p=>p.join(' ')).join('L'));for(const[w,k]of[[33,'#c79a5e'],[26,'#e3c088']])for(const p of yp)L(k,w,p);for(let i=0;i<230;i++){const l=YP[i%5],j=1+(sr()*(l.length-1)|0),t=sr(),a=l[j-1],b=l[j];E(a[0]+(b[0]-a[0])*t+(sr()-.5)*16,a[1]+(b[1]-a[1])*t+(sr()-.5)*12,2+sr()*2.4,1.3+sr(),'#cfa76c')}}
 G.fillStyle='#b98d55';G.fillRect(0,1196,W,64);G.fillStyle='#dcb97f';G.fillRect(0,1199,W,55);for(let x=0;x<W;x+=52)RR('#f1dcae',x,1224,26,4,2);
 for(let i=0;i<820;i++){const x=sr()*W,y=320+sr()*1900;if(yolda(x,y))continue;if(sr()<.55)L('#5fa83d',1.5,`M${x} ${y}l-3 -6M${x} ${y}v-8M${x} ${y}l3 -6`);else{const k=['#fff','#ffd84d','#ff9fb6','#c9a6f5'][sr()*4|0];for(const[a,b,z]of[[0,0,2.5],[6,3,2],[-5,4,2]]){E(x+a,y+b,z,z*.85,k);E(x+a,y+b,.9,.8,'#e79b1b')}}}
 E(1010,1408,186,84,'#4b8f35');E(1010,1404,178,79,'#e3c98b');E(1010,1406,168,72,'#3f9fc0');E(1010,1408,150,60,'#57bdd4');E(980,1390,96,24,'#8bdbe690');for(const[x,y]of[[1110,1420],[1086,1436],[930,1438],[1130,1396]]){E(x,y,12,5.4,'#4fa544');E(x+3,y-3,3.6,2.8,'#ff9fb6')}for(const[x,y]of[[1176,1372],[1184,1384],[846,1440]])for(let i=0;i<4;i++){L('#4b8f35',2,`M${x+i*5} ${y}V${y-22-i%2*7}`);RR('#8a5a2e',x+i*5-2,y-30-i%2*7,4,10,2)}
 if(KIS)for(let i=0;i<230;i++){const x=sr()*W,y=330+sr()*1880;if(Math.hypot((x-1010)/190,(y-1406)/88)<1)continue;const a=12+sr()*26,B=[];if([[0,0],[-a*1.6,0],[a*1.6,0]].some(([u,v])=>yolda(x+u,y+v,22+a*.5)))continue;for(let j=0;j<5;j++)B.push([x+(j-2)*a*.52,y+(sr()-.5)*a*.34,a*(.62+sr()*.5)]);for(const[u,v,w]of B)E(u,v+1.4,w+1.5,w*.27+1,'#cfe6d8');for(const[u,v,w]of B)E(u,v,w,w*.26,'#f7fcff')}
 ground=c;degisti()}
/* çarşı meydanı */
const LAM=[[285,560],[775,560],[285,1010],[775,1010],[520,560]],GEZN=[[300,480],[520,470],[770,520],[300,730],[520,740],[770,770],[330,1010],[700,1010],[420,1150],[640,1170],[520,860]];
const carsiYer={butik:[400,440],esarp:[650,440],market:[400,700],kafe:[650,700],aksesuar:[400,960],evcil:[650,960]};let NP2=[];
function mkCarsi(){_s=21;const s=1.4,c=document.createElement('canvas');c.width=CW*s;c.height=CH*s;G=c.getContext('2d');G.scale(s,s);G.fillStyle=LG(0,0,0,CH,'#93d35f','#7cc44e');G.fillRect(0,0,CW,CH);for(let i=0;i<90;i++)E(sr()*CW,sr()*CH,30+sr()*60,12+sr()*22,i%2?'#ffffff12':'#4f9a3014');
 G.fillStyle='#8fd9f0';G.fillRect(0,0,CW,150);P(KIS?'#c9dde6':'#9cc9c4','M0 160V120Q140 60 280 116Q420 50 560 110Q720 56 860 112Q960 80 1060 104V160Z');P(KIS?'#a9c6d2':'#74b37e','M0 190V140Q200 100 400 146Q620 106 820 142Q960 116 1060 136V190Z');P('#93d35f','M0 170H1060V260H0Z');
 RR('#c9b58f',206,268,648,970,60);RR('#e6d8bb',212,268,636,960,56);G.save();G.beginPath();G.roundRect(212,268,636,960,56);G.clip();for(let i=-10;i<40;i++)for(let j=-10;j<40;j++){const x=530+(i-j)*22,y=250+(i+j)*11.4;if(y<250||y>1250||x<190||x>870)continue;Q(['#dccdab','#e9dcc1','#e2d3b3'][(i*3+j*5+90)%3],[x,y-10.6],[x+21,y],[x,y+10.6],[x-21,y])}G.restore();
 E(530,1108,120,58,'#cdbb95');E(530,1106,112,53,'#ded0ae');G.fillStyle='#b98d55';G.fillRect(0,1268,CW,66);G.fillStyle='#dcb97f';G.fillRect(0,1271,CW,58);for(let x=0;x<CW;x+=52)RR('#f1dcae',x,1298,26,4,2);P('#e6d8bb','M470 1220H590V1272H470Z');
 for(let i=0;i<240;i++){const x=sr()*CW,y=230+sr()*1180;if(x>200&&x<860&&y>250&&y<1240||y>1255&&y<1345)continue;const k=['#fff','#ffd84d','#ff9fb6','#c9a6f5'][sr()*4|0];for(const[a,b,z]of[[0,0,2.5],[6,3,2],[-5,4,2]]){E(x+a,y+b,z,z*.85,k);E(x+a,y+b,.9,.8,'#e79b1b')}}
 const T=[];for(let i=0;i<74;i++){const x=sr()*CW,y=235+sr()*1190;if(x>168&&x<892&&y>262&&y<1250||y>1250&&y<1356)continue;T.push([x,y])}for(let i=0;i<24;i++)T.push([sr()*CW,205+sr()*48]);T.sort((a,b)=>a[1]-b[1]).forEach(([x,y])=>{G.save();G.translate(x,y);sr()<.45?cam(.8+sr()*.4):yuvarlak(.8+sr()*.4,sr()<.5?undefined:['#4f9a3c','#73bd4f','#a0d972']);G.restore()});
 for(const x of[236,824])for(let y=330;y<1200;y+=108){G.save();G.translate(x,y);DC.saksi();G.restore()}carsiG=c;NP2=[0,2,4,7,1].map((id,i)=>({id,x:GEZN[i*2][0],y:GEZN[i*2][1],wait:i*.8,fx:1}))}
const NPL=['Bugün hava ne güzel, değil mi?','Eşarbın çok yakışmış!','Tezgâhtaki ürünlerin dillere destan.','Kafede çay taze demlendi, haberin olsun.','Çiftliğini duydum, ellerine sağlık.','Markete yeni ürünler gelmiş.','Balık için sabah erken gitmeli derler.','Torunlara senden reçel alacağım.'];
function sahneye(s,sonra){if(sahne===s||_gec)return;closeS();if(duz)duzBit();if(placing)unplace();seedbar(0);_gec=1;$('perde').classList.add('on');setTimeout(()=>{sakli={...(sakli||{}),[sahne]:{cx,cy,Z,x:kz.x,y:kz.y}};sahne=s;vel=[0,0];cam2=null;PT=[];const q=sakli[s];if(s==='carsi'){if(!carsiG)mkCarsi();kz.x=500;kz.y=1215;cx=530;cy=830;Z=Math.max(vw/CW,vh/CH,Math.min(1.2,vw/470));ev('carsi');market()}else{({cx,cy,Z}=q);kz.x=q.x;kz.y=q.y}kz.tx=kz.x;kz.ty=kz.y;kz.go=0;kz.son=null;size();hud();$('perde').classList.remove('on');_gec=0;if(s==='carsi')kzGit(500,1010);sonra?.()},still.matches?0:360)}
let _gec=0;
function fence(front){const a=100,b=50;const post=(x,y)=>{RR('#d9dee0',x-2.6,y-20,5.2,21,2);RR('#fff',x-2.6,y-20,3.4,21,2)};const seg=(x1,y1,x2,y2)=>{for(const h of[-15,-8])L('#fff',3,`M${x1} ${y1+h}L${x2} ${y2+h}`),L('#cfd8da',1,`M${x1} ${y1+h+2}L${x2} ${y2+h+2}`);for(let i=0;i<=5;i++)post(x1+(x2-x1)*i/5,y1+(y2-y1)*i/5)};if(front){seg(-a,0,0,b);seg(a,0,0,b)}else{seg(-a,0,0,-b);seg(a,0,0,-b)}}
const penFloor=k=>sprite('pf'+k,212,112,106,56,()=>{_s=33;Q(k?'#b9d978':'#a9c96c',[-100,0],[0,-50],[100,0],[0,50]);for(let i=0;i<26;i++){const x=(sr()-.5)*130,y=(sr()-.5)*54;L('#d9bd6e',1.8,`M${x} ${y}l${sr()*9} ${sr()*4-2}`)}});
const unit=(g,i)=>{if(GR[g].at)return pos(`u:${g}:${i}`);const p=pos('p:'+g),a=RT[g]?.[i];return a?[p[0]+a.x,p[1]+a.y]:p};
const inPen=(p,x,y,k=1)=>Math.abs(x-p[0])/(100*k)+Math.abs(y-p[1])/(50*k)<1;
const inPlot=(x,y)=>{for(let i=0;i<S.land;i++){const[a,b]=pc(i);if(Math.abs(x-a)/42+Math.abs(y-b)/22<1)return i}return-1};
/* dokunma kutuları, çapaya göre */
const KUTU={ev:[-95,-120,165,125],ambar:[-82,-135,165,140],posta:[-22,-84,44,90],pano:[-38,-85,76,90],tezgah:[-55,-77,110,84],cark:[-40,-114,80,120],tabela:[-54,-60,108,64]};
const SABIT=[[590,1178,100,56,'pano'],[968,205,64,140,'iskele'],[1030,130,135,115,'iskele'],[838,1375,120,60,'gol'],[1262,1100,76,82,'durak'],[1268,1186,124,66,'durak']];

/* parçacıklar */
const puff=(x,y,c)=>{for(let i=0;i<8;i++)PT.push({x,y,vx:rnd(-60,60),vy:rnd(-90,-20),g:220,l:.5,m:.5,c,r:rnd(2,4)})};
const heart=(x,y)=>PT.push({x:x+rnd(-6,6),y,vx:rnd(-10,10),vy:-42,l:1.2,m:1.2,h:1});
const fly=(k,n,x,y)=>PT.push({x,y,vx:0,vy:-46,l:1.3,m:1.3,k,t:'+'+nf(n)});
const arc=(k,x,y)=>{const n=PT.filter(p=>p.a).length;if(n<14)PT.push({x,y,x0:x,y0:y,vx:0,vy:0,l:.75,m:.75,k,a:1})};

const ZMAX=3.6;let kalite=1;function size(){dpr=Math.max(1,Math.min(2.5,devicePixelRatio||1)*kalite);const o=vw;vw=innerWidth;vh=innerHeight;cv.width=vw*dpr;cv.height=vh*dpr;zmin=Math.max(vw/WW(),vh/HH());if(!o)Z=Math.min(1.35,Math.max(.8,Math.min(vw/425,vh/760)));clampC()}
function clampC(){Z=Math.min(ZMAX,Math.max(zmin,Z));const a=vw/2/Z,b=vh/2/Z;cx=Math.min(WW()-a,Math.max(a,cx));cy=Math.min(HH()-b,Math.max(b,cy))}
const go=(x,y,z)=>{if(sahne==='carsi')return sahneye('ciftlik',()=>go(x,y,z));cam2={x,y,z:z||Math.max(.75,Math.min(1.5,Z))};vel=[0,0]},goK=(k,dy=-40)=>{const p=pos(k);go(p[0],p[1]+dy)};
const wx=x=>(x-vw/2)/Z+cx,wy=y=>(y-vh/2)/Z+cy;
const D=(s,x,y,o)=>{if(o){X.save();X.translate(x,y);X.transform(o.fx||1,0,o.k||0,o.sy||1,0,0);X.drawImage(s.c,-s.ox,-s.oy,s.w,s.h);X.restore()}else X.drawImage(s.c,x-s.ox,y-s.oy,s.w,s.h)};
const zip=(k,ms)=>{const t=(ms-(TAPT[k]||-1e9))/1e3;return t<.4?{sy:1+Math.sin(t*22)*.06*(1-t/.4)}:0};
const sB=(k,w,h,ox,oy)=>sprite('b'+k,w,h,ox,oy,()=>BL[k]());
function nightF(){if(!S.set.night)return 0;const d=new Date(),h=d.getHours()+d.getMinutes()/60;return h<5.5||h>=19.5?1:h<7.5?(7.5-h)/2:h<17?0:(h-17)/2.5}
let glow;const mkGlow=()=>glow=sprite('glow',160,160,80,80,()=>{const g=G.createRadialGradient(0,0,0,0,0,80);g.addColorStop(0,'rgba(255,214,120,.85)');g.addColorStop(.35,'rgba(255,190,90,.32)');g.addColorStop(1,'rgba(255,170,60,0)');G.fillStyle=g;G.fillRect(-80,-80,160,160)},1);
function bubble(k,x,y,t,small,pr){const b=still.matches||pr!=null?0:Math.sin(t*3+x)*2.5,s=(small?.8:1)*Math.max(1,.8/Z);X.save();X.translate(x,y+b);X.scale(s,s);X.fillStyle='rgba(18,57,61,.28)';X.beginPath();X.arc(0,-19,19,0,TAU);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(0,-22,19,0,TAU);X.moveTo(-6,-6);X.lineTo(0,3);X.lineTo(6,-6);X.fill();if(pr!=null){X.strokeStyle='#d5e4e4';X.lineWidth=4;X.beginPath();X.arc(0,-22,16.5,0,TAU);X.stroke();X.strokeStyle='#0f8b8d';X.beginPath();X.arc(0,-22,16.5,-1.571,-1.571+TAU*pr);X.stroke()}const i=icon(k),z=pr!=null?23:28;X.drawImage(i.c,-z/2,-22-z/2,z,z);X.restore()}
function label(t,x,y,sz=13,col='#fff',bg='#12393dd9'){sz*=Math.max(1,.75/Z);X.font=`700 ${sz}px "Baloo 2",sans-serif`;X.textAlign='center';X.textBaseline='middle';const w=X.measureText(t).width+14;X.fillStyle=bg;X.beginPath();X.roundRect(x-w/2,y-sz*.75,w,sz*1.5,sz*.75);X.fill();X.fillStyle=col;X.fillText(t,x,y+1)}

const SPOT=[[-46,8],[42,2],[2,27],[22,-14]],GEZ={kedi:[[664,620],[752,622],[600,620],[700,730],[655,1000],[690,1080],[740,1130]],kopek:[[930,600],[940,760],[930,900],[880,820],[960,1000],[780,1165],[1010,740]],tavsan:[[470,820],[430,760],[400,860],[470,700],[380,930],[440,620]],kuzu:[[1200,960],[1100,940],[1400,960],[1220,1130],[980,900]],tospik:[[850,1330],[800,1300],[1180,1310],[860,1500],[1000,1520]]};
function step(dt){walkKz(dt);if(sahne==='carsi'){for(const n of NP2)walk(n,dt,46,()=>pick(GEZN))}else{
 for(const g in GR){const n=S.an[g]?.length||0;if(!GR[g].pen)continue;const A=RT[g]??=[];while(A.length<n){const q=A.length;A.push({x:SPOT[q][0],y:SPOT[q][1],tx:0,ty:0,wait:rnd(0,3),f:1})}A.length=n;for(const[i,a]of A.entries())walk(a,dt,g==='tavuk'?20:12,()=>{const b=SPOT[i];return[b[0]+rnd(-13,13),b[1]+rnd(-6,6)]})}
 for(const k in GEZ){if(k!=='kedi'&&!S.pet[k])continue;const a=RT.pet[k]??={x:GEZ[k][0][0],y:GEZ[k][0][1],wait:1,f:1};walk(a,dt,{kedi:30,tospik:7,kuzu:30}[k]||44,()=>pick(GEZ[k]))}
 for(const g of GU){g.b=Math.max(0,g.b-dt);if(g.yol.length||!g.git&&!g.var){const h=g.yol[0]||dur(g.i),dx=h[0]-g.x,dy=h[1]-g.y,d=Math.hypot(dx,dy),v=95*dt;g.go=1;if(Math.abs(dx)>2)g.fx=dx>0?1:-1;if(d<=v){[g.x,g.y]=h;if(g.yol.length)g.yol.shift();else{g.var=1;g.go=0}}else{g.x+=dx/d*v;g.y+=dy/d*v}}else if(!g.git){g.go=0;g.sab-=dt;if(g.sab<0)leave(g)}}
 GU=GU.filter(g=>!(g.git&&!g.yol.length));guT-=dt;if(guT<0){guT=rnd(50,120);newGuest()}}
 for(const p of PT){p.l-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;if(p.g)p.vy+=p.g*dt}PT=PT.filter(p=>p.l>0);
 if(cam2){const f=1-Math.exp(-dt*7);cx+=(cam2.x-cx)*f;cy+=(cam2.y-cy)*f;Z+=(cam2.z-Z)*f;const ox=cx,oy=cy;clampC();if(Math.hypot(cam2.x-cx,cam2.y-cy)<2||Math.abs(ox-cx)>.5&&Math.abs(oy-cy)>.5)cam2=null}}
function walk(a,dt,v,pk){a.b=Math.max(0,(a.b||0)-dt);if(a.wait>0){a.wait-=dt;a.go=0;if(a.wait<=0)[a.tx,a.ty]=pk();return}const dx=a.tx-a.x,dy=a.ty-a.y,d=Math.hypot(dx,dy);if(!(d>=2)){a.wait=rnd(1.5,5);return}a.go=1;a.x+=dx/d*v*dt;a.y+=dy/d*v*dt;if(Math.abs(dx)>2)a.f=a.fx=dx>0?1:-1}
function walkKz(dt){kz.t+=dt;if(!kz.go)return;const dx=kz.tx-kz.x,dy=kz.ty-kz.y,d=Math.hypot(dx,dy),v=(d>420?320:165)*dt;if(d<=v){kz.x=kz.tx;kz.y=kz.ty;kz.go=0;kz.arka=0;const s=kz.son;kz.son=null;s?.();return}kz.x+=dx/d*v;kz.y+=dy/d*v;if(Math.abs(dx)>3)kz.f=dx>0?1:-1;kz.arka=dy<-Math.abs(dx)*.9?1:0}
const hop=a=>a.b>0?{sy:1+Math.sin(a.b*30)*.12}:{};
const kzSp=(f,ar,kr)=>sprite('kz'+f+ar+kr,66,104,33,94,()=>{G.scale(.5,.5);sh(24,8);kiz(S.kr,f,ar,kr)});
const kzCiz=t=>{const f=kz.go&&!still.matches?1+(kz.t*8|0)%4:0,kr=!kz.go&&kz.t%3.6<.14?1:0;D(kzSp(f,kz.arka,kr),kz.x,kz.y,{fx:kz.f<0?-1:1,sy:kz.go?1:1+Math.sin(t*2.2)*.008})};

function cizAna(ms){const t=ms/1000,q=still.matches?0:1,T=now(),x0=wx(0),y0=wy(0),x1=wx(vw),y1=wy(vh);
 X.drawImage(ground,0,0,W,H);
 if(q&&y0<290){X.strokeStyle='rgba(255,255,255,.55)';X.lineWidth=1.8;X.lineCap='round';X.beginPath();for(let i=0;i<54;i++){const x=(i*211+t*(5+i%4)*2)%W,y=142+(i*37)%104,w=(10+(i%5)*5)*(.55+.45*Math.sin(t*1.3+i));if(x>x0-40&&x<x1){X.moveTo(x,y);X.lineTo(x+Math.max(2,w),y)}}X.stroke();X.strokeStyle='rgba(255,255,255,.75)';X.lineWidth=3;X.beginPath();for(let x=Math.max(0,x0-20),i=0;x<Math.min(W,x1+20);x+=14,i++){const y=kiyi(x)-6+Math.sin(t*1.1+x*.01)*4;i?X.lineTo(x,y):X.moveTo(x,y)}X.stroke()}
 if(q&&y1>1320&&y0<1500){X.strokeStyle='rgba(255,255,255,.5)';X.lineWidth=1.6;for(let i=0;i<4;i++){const f=(t*.35+i/4)%1;X.globalAlpha=1-f;X.beginPath();X.ellipse([960,1060,1120,1000][i],[1420,1396,1412,1442][i],4+f*20,(4+f*20)*.38,0,0,TAU);X.stroke()}X.globalAlpha=1}
 const gor=(x,y,r=60)=>x>x0-r&&x<x1+r&&y>y0-20&&y<y1+r+40;
 for(const g in GR)if(GR[g].pen){const p=pos('p:'+g);if(gor(...p,120))D(penFloor(['koyun','keci','tiftik'].includes(g)?1:0),...p)}
 const LB=[],N=[],add=(y,f,x,r=120)=>{if(x!==undefined&&!gor(x,y,r))return;N.push([y,f])};
 for(const d of S.decor)if(duzY(d.k)&&gor(d.x,d.y))D(sprite('d'+d.k,92,52,46,26,()=>DC[d.k]()),d.x,d.y);
 for(let i=0;i<S.land;i++){const[x,y]=pc(i),p=S.plots[i];if(!gor(x,y))continue;D(soil(p?.w&&!ripe(p)?'wet':'dry'),x,y);
  if(p){const f=(T-p.s)/Math.max(1,p.e-p.s),st=f>=1?3:f>.55?2:f>.18?1:0;add(y,()=>D(crop(p.c,st),x,y-2,st>1&&q?{k:Math.sin(t*1.6+x*.05+y*.03)*.035}:0))}}
 const sat=duz?null:satilik();if(sat&&gor(...sat))D(soil('sale'),...sat);
 const O=ortu();for(const a of AG){if(a.ar?S.ar[a.ar]:0)continue;if(a.o&&(O.has(a)||a.ac&&!S.ar[a.ac]))continue;if(!gor(a.x,a.y,70))continue;add(a.y,()=>{const s=agSp(a);X.drawImage(s.c,a.x-s.ox*a.s,a.y-s.oy*a.s,s.w*a.s,s.h*a.s)})}
 {const[x,y]=pos('ev');add(y,()=>D(sB('ev',230,190,130,150),x,y,zip('b:mutfak',ms)),x)}{const[x,y]=pos('ambar');add(y+1,()=>D(sB('ambar',230,190,110,150),x,y,zip('ambar',ms)),x)}
 for(const b in BI){if(b==='mutfak')continue;const[x,y]=pos('b:'+b),on=S.bl[b];if(on)add(y,()=>{const z=zip('b:'+b,ms);D(sB(b,210,170,108,128),x,y,z);if(b==='degirmen'){const s=sprite('kanat',110,110,55,55,BL.kanat);X.save();X.translate(x-4,y-84);X.rotate(waitQ(b).length?t*1.4*q:t*.25*q);X.drawImage(s.c,-55,-55,110,110);X.restore()}},x,130);else add(y,()=>{D(sprite('arsa',200,110,100,72,()=>{YER();L('#8a5a2e',4,'M-52 -22V-46M44 -22V-46');RR('#b47a41',-62,-62,116,30,5);RR('#d79a5a',-62,-62,116,26,5);MISC.tas();G.translate(26,-6);MISC.tas()}),x,y);X.font='700 14px "Baloo 2",sans-serif';X.textAlign='center';X.textBaseline='middle';X.fillStyle='#5a3414';X.fillText(BI[b].n,x-4,y-48,104);const o=S.lv>=BI[b].lv;label(o?'Kur':`${BI[b].lv}. seviye`,x-4,y-18,13,'#fff',o?'#d8344a':'#2f5f45c8')},x,120)}
 const m=(k2,x,y,w=90,h=90,z)=>add(y,()=>D(sprite('m'+k2,w,h,w/2,h-14,()=>MISC[k2]()),x,y,zip(z||k2,ms)),x);m('posta',...pos('posta'));m('pano',...pos('pano'),90,96);m('tezgah',...pos('tezgah'),126,104);if(yilb())m('yilbasi',955,528,90,134);m('carsitabela',1300,1172,90,90,'durak');m('otobus',1330,1238,130,76,'durak');
 {const[x,y]=pos('tezgah');S.tz.forEach((z,i)=>{if(z&&i<4)add(y+1,()=>{const s=icon(T>=z.e?'para':z.k);X.drawImage(s.c,x-40+i*21,y-52,19,19)},x)})}
 {const[x,y]=pos('cark');add(y,()=>{D(sprite('mcark',90,70,45,56,MISC.cark),x,y);const s=sprite('mcy',76,76,38,38,MISC.carkyuz);X.save();X.translate(x,y-50);X.rotate(S.ca!==today()&&S.lv>1?t*.8*q:0);X.drawImage(s.c,-38,-38,76,76);X.restore();Qx('#d8344a',[x-6,y-88],[x+6,y-88],[x,y-76])},x)}
 add(338,()=>D(sprite('misk',80,170,40,150,MISC.iskele),1000,338),1000,170);
 const bt=(ms-boatT)/1e3,bv=S.te?.cr;let bx=bv?(bt<3?1085+(1-bt/3)**2*900:1085):bt<4?1085+(bt/4)**2*1000:0;if(bx)add(236,()=>D(sprite('mtek',150,116,72,94,MISC.tekne),bx,232+(q?Math.sin(t*1.4)*2.4:0)),bx,150);
 add(1426,()=>D(sprite('mgol',116,80,46,56,MISC.golisk),872,1418,zip('gol',ms)),872);
 if(q)[[1040,1392,0],[1078,1408,2],[960,1412,4]].forEach(([x,y,o])=>{const a=t*.22+o;add(y+Math.sin(a*1.3)*10,()=>D(anim('ordek',0),x+Math.cos(a)*26,y+Math.sin(a*1.3)*10,{fx:Math.sin(a)<0?1:-1}),x)});
 const tt=(ms-truck)/1e3;let tx=640;if(tt<2.4)tx+=tt*tt*170;else if(tt<5)tx=-200+840*(1-(1-(tt-2.4)/2.6)**2);add(1232,()=>D(sprite('kam',110,70,55,58,MISC.kamyon),tx,1232+(tt<5&&q?Math.sin(t*30)*.8:0)),tx);
 {const[x,y]=pos('tabela');add(y,()=>{X.fillStyle='#8a5a2e';X.fillRect(x-37,y-37,6,38);X.fillRect(x+31,y-37,6,38);X.fillStyle='#b47a41';X.beginPath();X.roundRect(x-54,y-57,108,34,8);X.fill();X.fillStyle='#dd9f60';X.beginPath();X.roundRect(x-52,y-57,104,29,7);X.fill();X.fillStyle='#5a3414';X.font='800 15px "Baloo 2",sans-serif';X.textAlign='center';X.textBaseline='middle';X.fillText(S.name,x,y-41,94)},x)}
 for(const g in GR){const d=GR[g],A=S.an[g]||[];if(d.pen){const[x,y]=pos('p:'+g);if(!gor(x,y,140))continue;add(y-50,()=>D(sprite('fb',212,100,106,76,()=>fence(0)),x,y));add(y+50,()=>D(sprite('ff',212,100,106,46,()=>fence(1)),x,y));
   if(g==='tavuk')add(y-14,()=>D(sB('kumes',100,80,56,60),x-8,y-14));else add(y-24,()=>D(sprite('yalak',60,30,30,18,()=>{RR('#8a5a2e',-22,-9,44,13,3);RR('#b47a41',-22,-9,44,9,3);E(0,-8,18,4,'#e8c65a')}),x,y-24));
   A.forEach((a,i)=>{const r=RT[g]?.[i];if(r)add(y+r.y,()=>D(anim(g,r.go&&q?(t*5+i|0)%2:0),x+r.x,y+r.y,{fx:r.f,...hop(r)}))});if(!A.length)LB.push([g,x,y+14])}
  else for(let i=0;i<3;i++){const[x,y]=unit(g,i),a=A[i];if(a)add(y,()=>D(g==='ari'?sprite('kovan',50,66,25,56,MISC.kovan):sprite('ag'+g+(T>=a.e?1:0),100,116,50,100,()=>agac(g,T>=a.e)),x,y,q&&g!=='ari'?{k:Math.sin(t*1.1+x)*.018}:0),x);else if(!A.length||duz){if(g!=='ari'||duz)add(y,()=>D(sprite('fidan',44,48,22,40,MISC.fidan),x,y),x);if(!i&&!A.length)LB.push([g,x+(g==='ari'?40:12),y+(g==='ari'?0:16)])}}}
 for(const d of S.decor)if(d!==placing?.me&&!duzY(d.k))add(d.k==='piknik'?d.y-18:d.y,()=>D(sprite('d'+d.k,104,116,52,98,()=>DC[d.k]()),d.x,d.y,d.k==='ruzgar'||d.k==='salincak'?{k:q*Math.sin(t*1.3+d.x)*.03}:0),d.x);
 for(const k in AR)if(!S.ar[k]){const[n,l,c,[x,y,w,h]]=AR[k],ax=x+w/2,ay2=y+h/2;add(ay2+30,()=>{D(sprite('marazi',100,84,50,72,MISC.arazi),ax,ay2+30);X.textAlign='center';X.textBaseline='middle';X.fillStyle='#5a3414';X.font='800 11.5px "Baloo 2",sans-serif';X.fillText(n,ax,ay2-23,82);const o=S.lv>=l;label(o?nf(c)+' altın':l+'. seviye',ax,ay2-6,11,o?'#12393d':'#fff',o?'#ffc32e':'#2f5f45e0')},ax,90)}
 for(const n in RT.pet){const a=RT.pet[n];if(n==='kedi'||S.pet[n])add(a.y,()=>D(anim(n,a.go&&q?(t*7|0)%2:0),a.x,a.y,{fx:a.f,...hop(a)}),a.x)}
 for(const g of GU)add(g.y,()=>D(sprite('kisi'+g.f+(g.go&&q?(t*6|0)%2:0),40,72,20,64,()=>kisi(g.f,g.go&&q?(t*6|0)%2:0)),g.x,g.y,{fx:g.fx,sy:g.go?1:1+Math.sin(t*2.4+g.f)*.012*q}),g.x);
 add(kz.y,()=>kzCiz(t),kz.x);
 N.sort((a,b)=>a[0]-b[0]);for(const n of N)n[1]();
 const[ex,ey]=pos('ev');
 if(q){const du=(a,b,o)=>{for(let i=0;i<4;i++){const f=(t*.22+i/4+o)%1;X.fillStyle=`rgba(255,255,255,${.5*(1-f)})`;X.beginPath();X.arc(a+Math.sin(f*5+i)*6+f*16,b-f*58,5+f*10,0,TAU);X.fill()}};if(waitQ('mutfak').length)du(ex-50,ey-138,0);for(const[b,a,c]of[['firin',-6,-134],['recel',28,-124],['sabun',12,-126],['tatlici',12,-126]])if(waitQ(b).length){const p=pos('b:'+b);du(p[0]+a,p[1]+c,.3)}
  if(S.an.ari?.length){const[bx0,by0]=unit('ari',1);if(S.an.ari.length)for(let i=0;i<5;i++){const x=bx0+Math.sin(t*(1+i*.2)+i*2)*52,y=by0-48+Math.cos(t*(1.3+i*.17)+i)*20;X.fillStyle='#4b2a1c';X.beginPath();X.ellipse(x,y,2.6,1.8,0,0,TAU);X.fill();X.fillStyle='#ffc32e';X.fillRect(x-1,y-1.6,1.6,3.2)}}}
 const nF=nightF(),hv=hava();
 if(q&&nF<.5&&!KIS&&!hv)for(let i=0;i<12;i++){const x=440+(i*271%2300)+Math.sin(t*.4+i*2)*50,y=700+(i*139%1200)+Math.cos(t*.5+i)*30,w=Math.abs(Math.sin(t*9+i))*4+1;X.fillStyle=['#ff9fb6','#fff','#ffd84d'][i%3];X.beginPath();X.ellipse(x-w*.7,y,w,3.6,-.4,0,TAU);X.ellipse(x+w*.7,y,w,3.6,.4,0,TAU);X.fill()}
 if(q){X.fillStyle='rgba(20,60,40,.055)';for(let i=0;i<5;i++){const x=(i*760+t*14)%(W+500)-250,y=560+i*340;X.beginPath();X.ellipse(x,y,190,70,0,0,TAU);X.ellipse(x+110,y+26,140,56,0,0,TAU);X.fill()}}
 if(nF>0){gece(nF,x0,y0);const gl=(x,y,s)=>{if(x>x0-s&&x<x1+s&&y>y0-s&&y<y1+s)X.drawImage(glow.c,x-s/2,y-s/2,s,s)};gl(ex-58,ey-52,90);gl(ex+34,ey-40,84);{const[x,y]=pos('ambar');gl(x-42,y-50,76)}{const[x,y]=pos('tezgah');gl(x,y-62,120)}gl(1330,1200,150);for(const b in S.bl)if(b!=='mutfak'){const[x,y]=pos('b:'+b);gl(x-34,y-46,70);gl(x+30,y-34,74)}for(const d of S.decor)if(d.k==='fener'||d.k==='ates'||d.k==='isikkalp')gl(d.x,d.y-(d.k==='ates'?14:d.k==='fener'?54:40),d.k==='ates'?190+Math.sin(t*9)*12*q:200);gl(kz.x,kz.y-30,110);
   for(const[x,y]of[...(yilb()?[[955,528]]:[]),...S.decor.filter(d=>d.k==='yilagac').map(d=>[d.x,d.y])])for(let i=0;i<8;i++){X.globalAlpha=nF*(.45+.55*Math.sin(t*3+i*2)**2);gl(x+[-20,10,22,-14,15,-9,7,0][i],y+[-13,-10,-14,-31,-32,-49,-48,-102][i],30)}
   if(q&&!KIS)for(let i=0;i<24;i++){const x=480+(i*197%2300)+Math.sin(t*.5+i*3)*26,y=560+(i*173%1400)+Math.cos(t*.4+i)*18;X.globalAlpha=nF*(.3+.7*Math.max(0,Math.sin(t*1.7+i*2)));gl(x,y,16)}X.globalAlpha=1;X.globalCompositeOperation='source-over'}
 yagis(t,q,hv,x0,y0);
 if(duz)return cizDuz();
 for(const[g,x,y]of LB){const o=S.lv>=GR[g].lv,n=g==='tiftik'?'Tavşan':GR[g].n.split(' ')[0];label(o?n+' al':`${n}: ${GR[g].lv}. seviye`,x,y,13,'#fff',o?'#d8344a':'#2f5f45c8')}
 const[zx,zy]=pos('tezgah'),[qx,qy]=pos('cark');if(S.lv<3)label('3. seviye',zx,zy-82);if(S.lv<2)label('2. seviye',qx,qy-98);if(S.lv<5)label('Tekne: 5. seviye',1040,206);if(S.lv<4)label('Balık: 4. seviye',900,1360);label('Çarşı',1298,1098,13,'#fff','#d8344a');
 for(const g in GR){const d=GR[g];(S.an[g]||[]).forEach((a,i)=>{const[x,y]=unit(g,i),r=a.e&&T>=a.e,h=g==='inek'||g==='manda'?50:g==='keci'?48:g==='koyun'?38:d.at?(g==='ari'?46:80):34;if(!gor(x,y,80))return;if(r)bubble(d.out,x,y-h,t,1);else if(!a.e&&d.feed)bubble(d.feed[0],x,y-h,t,1)})}
 for(const b in S.bl){const[x,y]=pos(BK(b)),d=S.bl[b].q.find(c=>T>=c.e),w=S.bl[b].q.find(c=>T<c.e),h=b==='degirmen'?122:100;if(d)bubble(d.r,x-20,y-h,t);else if(w)bubble(w.r,x-20,y-h,t,1,Math.min(1,Math.max(0,(T-w.s)/(w.e-w.s))))}
 const[px,py]=pos('posta'),[ox,oy]=pos('pano');if(S.gift.d!==today())bubble('mektup',px,py-46,t);if(S.orders.some(o=>o.w&&can(o.w)))bubble('para',ox,oy-74,t);if(S.lv>1&&S.ca!==today())bubble('hediye',qx,qy-92,t,1);if(S.tz.some(z=>z&&T>=z.e))bubble('para',zx,zy-84,t);if(S.lv>=5&&bv&&bt>3)bubble(S.te.cr.some(c=>!c.d&&crate(c))?'para':'sandik',1085,150,t,1);if(S.lv>=4&&S.ol.n>=1)bubble('olta',872,1366,t,1);
 for(const g of GU)if(g.var&&!g.git)bubble(g.k,g.x,g.y-62,t,1);
 if(sat&&S.coin>=landC(S.land))label(nf(landC(S.land)),sat[0],sat[1]+11,12,'#12393d','#ffc32e');
 if(placing){const p=placing,o=bos('d',p.x,p.y,p.me,S,p.k);X.fillStyle=o?'rgba(255,255,255,.6)':'rgba(216,52,74,.6)';const w=iz('d',p.k)[0]+6;X.beginPath();X.ellipse(p.x,p.y,w,w/2,0,0,TAU);X.fill();X.globalAlpha=o?1:.6;D(duzY(p.k)?sprite('d'+p.k,92,52,46,26,()=>DC[p.k]()):sprite('d'+p.k,104,116,52,98,()=>DC[p.k]()),p.x,p.y);X.globalAlpha=1}}
function gece(nF,x0,y0){const c=[255-128*nF,255-112*nF,255-48*nF].map(Math.round);X.globalCompositeOperation='multiply';X.fillStyle=`rgb(${c})`;X.fillRect(x0,y0,vw/Z,vh/Z);X.globalCompositeOperation='lighter';X.globalAlpha=nF}
function yagis(t,q,hv,x0,y0){if(!q||!hv)return;const sw=vw/Z,shh=vh/Z,u=1/Math.max(.6,Math.min(1.4,Z));X.fillStyle='#fff';X.strokeStyle='rgba(190,225,245,.65)';X.lineWidth=1.6*u;X.beginPath();for(let i=0;i<(hv==='kar'?70:90);i++){const v=hv==='kar'?26+i%5*9:420,x=x0+((i*83.7+(hv==='kar'?Math.sin(t*.7+i)*22+t*8:-t*60))%sw+sw)%sw,y=y0+((i*57.3+t*v)%shh+shh)%shh;if(hv==='kar'){const r=(1.4+i%4*.7)*u;X.moveTo(x+r,y);X.arc(x,y,r,0,TAU)}else{X.moveTo(x,y);X.lineTo(x-3*u,y+13*u)}}hv==='kar'?X.fill():X.stroke()}
/* düzenleme modu: ayak izleri ve tutulan nesne */
function dort(x,y,w,c,s){X.beginPath();X.moveTo(x,y-w/2);X.lineTo(x+w,y);X.lineTo(x,y+w/2);X.lineTo(x-w,y);X.closePath();if(c){X.fillStyle=c;X.fill()}if(s){X.strokeStyle=s;X.lineWidth=2/Math.min(1,Z);X.stroke()}}
function cizDuz(){for(const o of nesne()){if(tut&&(o.d?o.d===tut.d:o.k===tut.k))continue;dort(o.x+o.i[1],o.y+o.i[2],o.i[0],null,'rgba(255,255,255,.55)')}if(tut){const i=iz(tut.k,tut.d?.k);dort(tut.x+i[1],tut.y+i[2],i[0]+4,tut.ok?'rgba(120,230,140,.45)':'rgba(230,60,80,.5)',tut.ok?'#fff':'#d8344a')}}
function cizCarsi(ms){const t=ms/1000,q=still.matches?0:1,x0=wx(0),y0=wy(0);X.drawImage(carsiG,0,0,CW,CH);const N=[],add=(y,f)=>N.push([y,f]);
 for(const k in DUK){const[x,y]=carsiYer[k];add(y,()=>{D(sprite('duk'+k,240,210,120,170,()=>dukkan(k)),x,y,zip('duk'+k,ms))})}
 add(1120,()=>D(sprite('havuz',150,120,75,84,MISC.havuz),530,1110));for(const[x,y]of LAM)add(y,()=>D(sprite('sokak',50,96,20,86,MISC.sokak),x,y));for(const[x,y]of[[548,752],[560,800]])add(y,()=>D(sprite('masa',80,96,40,84,MISC.masa),x,y));add(1296,()=>D(sprite('motobus',130,76,65,62,MISC.otobus),360,1296,zip('durak',ms)));
 for(const n of NP2)add(n.y,()=>D(sprite('kisi'+n.id+(n.go&&q?(t*6|0)%2:0),40,72,20,64,()=>kisi(n.id,n.go&&q?(t*6|0)%2:0)),n.x,n.y,{fx:n.fx}));add(kz.y,()=>kzCiz(t));N.sort((a,b)=>a[0]-b[0]);for(const n of N)n[1]();
 if(q)for(let i=0;i<10;i++){const f=(t*.9+i/10)%1,a=i*.63;X.fillStyle=`rgba(200,240,250,${.9-f*.7})`;X.beginPath();X.arc(530+Math.cos(a)*f*34,1050-Math.sin(f*3.14)*22+f*52+Math.sin(a)*f*12,2.2,0,TAU);X.fill()}
 const nF=nightF();if(nF>0){gece(nF,x0,y0);const gl=(x,y,s)=>X.drawImage(glow.c,x-s/2,y-s/2,s,s);for(const[x,y]of LAM)gl(x+14,y-66,190);for(const k in carsiYer){const[x,y]=carsiYer[k];gl(x-48,y-46,110);gl(x+30,y-42,90)}gl(kz.x,kz.y-30,110);X.globalAlpha=1;X.globalCompositeOperation='source-over'}yagis(t,q,hava(),x0,y0);
 for(const k in DUK){const[x,y]=carsiYer[k];bubble(DUK[k].i,x-8,y-112,t);label(DUK[k].n,x-8,y-104,13,'#fff','#12393de0')}label('Çiftliğe dön',360,1226,13,'#fff','#d8344a')}
function draw(ms){if(!PTR.size){const w=Z*dpr>4.3?1:0;if(w!==LOD){LOD=w;if(!w)for(const k in SP)if(k.endsWith('§'))delete SP[k]}}const k=dpr*Z;X.setTransform(k,0,0,k,dpr*vw/2-cx*k,dpr*vh/2-cy*k);sahne==='carsi'?cizCarsi(ms):cizAna(ms);
 const bb=$('dock').hidden?null:[wx(vw/2-Math.min(vw,560)*.125),wy(vh-46)];
 for(const p of PT){X.globalAlpha=Math.min(1,p.l/p.m*2);if(p.a){if(!bb)continue;const f=1-p.l/p.m,e=f*f,i=icon(p.k),s=26*(1-f*.4);X.globalAlpha=1;X.drawImage(i.c,p.x0+(bb[0]-p.x0)*e-s/2,p.y0+(bb[1]-p.y0)*e-Math.sin(f*3.14)*46-s/2,s,s)}else if(p.k){const i=icon(p.k);X.drawImage(i.c,p.x-24,p.y-14,28,28);X.font='800 19px "Baloo 2",sans-serif';X.textAlign='left';X.textBaseline='middle';X.lineWidth=5;X.lineJoin='round';X.strokeStyle='#12393d';X.strokeText(p.t,p.x+6,p.y+1);X.fillStyle='#fff';X.fillText(p.t,p.x+6,p.y+1)}else if(p.h){X.save();X.translate(p.x,p.y);const o=G;G=X;kalp(0,0,.8,'#e4475c');G=o;X.restore()}else{X.fillStyle=p.c;X.beginPath();X.arc(p.x,p.y,p.r,0,TAU);X.fill()}}X.globalAlpha=1}
const Qx=(c,...p)=>{X.fillStyle=c;X.beginPath();p.forEach((a,i)=>i?X.lineTo(...a):X.moveTo(...a));X.fill()};

/* ---------- Dokunma ---------- */
const PTR=new Map();let vel=[0,0],pinch=0,moved=0,last=0,downAt=[0,0],_uz=0;
function act(i){if(i<0||i>=S.land||paint.done.has(i))return;const p=S.plots[i];let o=0;if(paint.m==='h'&&ripe(p)){if(!harvest(i))return paint=null;o=1}else if(paint.m==='e'&&!p){if(!plant(i,seed))return paint=null;o=1}if(o){paint.done.add(i);const[x,y]=pc(i);kzGit(x+34,y+12)}}
const petAt=(x,y)=>sahne==='ciftlik'?Object.keys(RT.pet).find(k=>{const a=RT.pet[k];return(k==='kedi'||S.pet[k])&&Math.abs(x-a.x)<20&&y<a.y+8&&y>a.y-34}):null,kzMi=(x,y)=>Math.abs(x-kz.x)<18&&y<kz.y+6&&y>kz.y-80;
/* taşınabilir nesneyi bul: önce öndekiler */
function tasiBul(x,y){const L=nesne().map(o=>({...o,b:o.d?(duzY(o.d.k)?null:['lale','ortanca','piknik','cit','bank','ates'].includes(o.d.k)?[-26,-32,52,44]:[-24,-60,48,70]):KUTU[o.k]||(o.k[0]==='b'?[-78,o.k==='b:degirmen'?-130:-112,150,118]:o.k[0]==='u'?[-30,o.k.startsWith('u:ari')?-46:-88,60,98]:null)})).sort((a,b)=>b.y-a.y);
 return L.find(o=>o.b&&x>o.x+o.b[0]&&x<o.x+o.b[0]+o.b[2]&&y>o.y+o.b[1]&&y<o.y+o.b[1]+o.b[3])||L.find(o=>!o.b&&Math.abs(x-o.x)/(o.i[0]+2)+Math.abs(y-o.y)/(o.i[0]/2+2)<1)}
function hit(x,y){const g=GU.find(g=>g.var&&!g.git&&Math.abs(x-g.x)<20&&y<g.y+6&&y>g.y-98);if(g)return['misafir',g];const pt=petAt(x,y);if(pt)return['pet',pt];if(kzMi(x,y))return['kz'];const i=inPlot(x,y+4);if(i>=0)return['plot',i];const s=satilik();if(s&&Math.abs(x-s[0])/42+Math.abs(y+4-s[1])/22<1)return['plot',S.land];
 for(const k in AR)if(!S.ar[k]){const[a,b,w,h]=AR[k][3];if(x>a&&x<a+w&&y>b&&y<b+h)return['arsa',k]}
 const o=tasiBul(x,y);if(o){const k=o.k;if(o.d)return duzY(o.d.k)?['yol',o.d]:['decor',o.d];if(k==='ev')return['b:mutfak'];if(k[0]==='p'&&k[1]===':')return['an',k.slice(2)];if(k[0]==='u'){const[,g2,i2]=k.split(':'),n=S.an[g2]?.length||0;if(+i2<Math.max(1,n))return['an',g2]}else return[k]}
 for(const[a,b,w,h,k]of SABIT)if(x>a&&x<a+w&&y>b&&y<b+h)return[k];if(Math.hypot((x-1010)/170,(y-1406)/74)<1)return['gol'];for(const g2 in GR)if(GR[g2].pen&&inPen(pos('p:'+g2),x,y+18,.9))return['an',g2]}
const kilit=(l,n)=>S.lv<l&&(bad(`${n} ${l}. seviyede açılır.`),true);
function tap(x,y){if(sahne==='carsi')return tapCarsi(x,y);const h=hit(x,y);if(!h||h[0]==='yol'){PT.push({x,y,vx:0,vy:0,l:.35,m:.7,c:'#ffffffa0',r:7});return kzGit(x,y)}const[k,a]=h;TAPT[k]=performance.now();const yn=(q,dx=0,dy=16)=>{const p=pos(q);kzGit(p[0]+dx,p[1]+dy)};if(k==='kz')openS('dolap','esarp');else if(k==='pet'){const p=RT.pet[a];kzGit(p.x-26,p.y+4);love(a)}else if(k==='misafir')openS('misafir',a);else if(k.startsWith('b:')){const b=k.slice(2);if(!S.bl[b])return S.lv<BI[b].lv?bad(`${BI[b].n} ${BI[b].lv}. seviyede açılır.`):openS('shop',1);yn(BK(b),20,22);doneQ(b).length?collect(b):openS('cook',b)}
 else if(k==='ambar'){yn(k,30,14);openS('barn')}else if(k==='pano'){yn('pano',44,8);openS('orders')}else if(k==='posta'){yn(k,24,8);gift()}else if(k==='tezgah'){if(!kilit(3,'Tezgâh')){yn(k,60,6);openS('tezgah')}}else if(k==='cark'){if(!kilit(2,'Şans çarkı')){yn(k,44,8);wheel()}}else if(k==='tabela')openS('set');else if(k==='iskele')kilit(5,'Tekne')||openS('tekne');else if(k==='gol'){if(!kilit(4,'Balık tutma')){kzGit(850,1428);fishing()}}else if(k==='durak'){kilit(2,'Çarşı')||sahneye('carsi')}else if(k==='arsa')openS('arsa',a);else if(k==='an')tend(a);else if(k==='decor')openS('decor',a);
 else if(k==='plot'){const p=S.plots[a];if(a>=S.land)return openS('shop',3);if(!p){const q=pc(a);kzGit(q[0]+34,q[1]+12);seedbar(1)}else if(!ripe(p))water(a)}}
function tapCarsi(x,y){if(kzMi(x,y))return openS('dolap','esarp');const n=NP2.find(n=>Math.abs(x-n.x)<20&&y<n.y+6&&y>n.y-62);if(n){n.wait=3;kzGit(n.x-32,n.y+4);return toast(`${FO[n.id][0]}: ${pick(NPL)}`)}
 for(const k in DUK){const[a,b]=carsiYer[k];if(x>a-92&&x<a+84&&y>b-150&&y<b+14){TAPT['duk'+k]=performance.now();return kzGit(a-22,b+18,()=>dukGir(k))}}if(x>290&&x<430&&y>1210&&y<1320)return sahneye('ciftlik');if(y<330)return;PT.push({x,y,vx:0,vy:0,l:.35,m:.7,c:'#ffffffa0',r:7});kzGit(x,y)}
const dukGir=k=>{if(sheet||acik())return;snd('kapi');({butik:()=>openS('dolap','kiyafet'),esarp:()=>openS('dolap','esarp'),aksesuar:()=>openS('dolap','sapka'),market:()=>openS('market'),kafe:()=>openS('kafe'),evcil:()=>openS('evcil')})[k]()};
/* taşıma */
function duzBas(){if(sahne==='carsi')return sahneye('ciftlik',duzBas);closeS();seedbar(0);if(placing)unplace();duz=true;$('duzen').hidden=false;$('dock').hidden=true;$('hud').classList.add('duz')}
function duzBit(){birak(1);duz=false;$('duzen').hidden=true;$('dock').hidden=false;$('hud').classList.remove('duz');flush()}
function kavra(x,y){const o=tasiBul(x,y);if(!o)return false;tut={k:o.k,d:o.d,x:o.x,y:o.y,ox:o.x,oy:o.y,dx:o.x-x,dy:o.y-y,ok:true,L:nesne().filter(z=>o.d?z.d!==o.d:z.k!==o.k)};snd('ek');return true}
function surukle(x,y){let a=x+tut.dx,b=y+tut.dy;if(tut.k[0]==='t'&&tut.k[1]===':'||tut.d&&duzY(tut.d.k))[a,b]=izgara(a,b);a=Math.round(Math.min(W,Math.max(0,a)));b=Math.round(Math.min(H,Math.max(300,b)));if(a===tut.x&&b===tut.y)return;tut.x=a;tut.y=b;if(tut.d){tut.d.x=a;tut.d.y=b}tut.ok=bos(tut.k,a,b,null,S,tut.d?.k,tut.L)}
function birak(iptal){if(!tut)return;const t=tut,yer=t.x!==t.ox||t.y!==t.oy;tut=null;if(!yer)return;if(iptal===1||!t.ok){if(t.d){t.d.x=t.ox;t.d.y=t.oy}if(!t.ok&&iptal!==1)bad('Buraya sığmıyor, eski yerine döndü.');return}if(!t.d)S.yer[t.k]=[t.x,t.y];degisti();snd('ok');puff(t.x,t.y,'#fff');ev('tasi');save();gsync();hud()}
cv.addEventListener('pointerdown',e=>{sesYukle();try{cv.setPointerCapture(e.pointerId)}catch{}PTR.set(e.pointerId,[e.clientX,e.clientY]);moved=0;vel=[0,0];cam2=null;downAt=[e.clientX,e.clientY];last=e.timeStamp;clearTimeout(_uz);
 if(PTR.size===2){paint=null;birak(1);const[a,b]=[...PTR.values()];pinch=Math.hypot(a[0]-b[0],a[1]-b[1]);moved=99;return}
 if(placing||sahne==='carsi'||PTR.size>2)return;const x=wx(e.clientX),y=wy(e.clientY);if(duz){kavra(x,y);return}_uz=setTimeout(()=>{if(PTR.size===1&&moved<8&&!paint&&!sheet&&tasiBul(x,y)&&!petAt(x,y)){duzBas();kavra(x,y);toast('Taşıma açıldı, sürükle.')}},600);if(petAt(x,y)||kzMi(x,y)&&!seed)return;const i=inPlot(x,y+4);if(i>=0){const p=S.plots[i];if(ripe(p))paint={m:'h',done:new Set()};else if(!p&&seed)paint={m:'e',done:new Set()};if(paint)act(i)}});
cv.addEventListener('pointermove',e=>{const o=PTR.get(e.pointerId);if(!o)return;const n=[e.clientX,e.clientY],dx=n[0]-o[0],dy=n[1]-o[1];PTR.set(e.pointerId,n);
 if(PTR.size===2){const[a,b]=[...PTR.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]),mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,px=wx(mx),py=wy(my);if(pinch)Z=Math.min(ZMAX,Math.max(zmin,Z*d/pinch));pinch=d;cx=px-(mx-vw/2)/Z-dx/2/Z;cy=py-(my-vh/2)/Z-dy/2/Z;clampC();return}
 moved=Math.max(moved,Math.hypot(n[0]-downAt[0],n[1]-downAt[1]));
 const kenar=(sx,sy)=>{if(sx<46)cx-=7/Z;if(sx>vw-46)cx+=7/Z;if(sy<150)cy-=7/Z;if(sy>vh-150)cy+=7/Z;clampC()};
 if(tut){if(moved<6)return;kenar(...n);surukle(wx(n[0]),wy(n[1]));return}
 if(paint){const s=Math.ceil(Math.hypot(dx,dy)/14)||1;for(let k=1;k<=s&&paint;k++)act(inPlot(wx(o[0]+dx*k/s),wy(o[1]+dy*k/s)+4));return}
 if(placing){const p=placing;p.hx=(p.hx??p.x)+dx/Z;p.hy=(p.hy??p.y)+dy/Z;const a=[(p.hx-cx)*Z+vw/2,(p.hy-cy)*Z+vh/2],c0=[cx,cy];kenar(...a);p.hx+=cx-c0[0];p.hy+=cy-c0[1];p.hx=Math.min(W,Math.max(0,p.hx));p.hy=Math.min(H,Math.max(300,p.hy));[p.x,p.y]=duzY(p.k)?izgara(p.hx,p.hy):[p.hx,p.hy];return}
 if(moved<8)return;cx-=dx/Z;cy-=dy/Z;const dt=Math.max(8,e.timeStamp-last);vel=[-dx/dt*1e3/Z,-dy/dt*1e3/Z];last=e.timeStamp;clampC()});
const pup=e=>{clearTimeout(_uz);if(!PTR.delete(e.pointerId))return;pinch=0;if(tut){birak(e.type==='pointerup'?0:1);return}if(e.type==='pointerup'&&moved<8&&!paint&&!placing&&!duz&&!PTR.size)tap(wx(e.clientX),wy(e.clientY));if(e.timeStamp-last>90)vel=[0,0];if(!PTR.size)paint=null;else moved=99};
cv.addEventListener('pointerup',pup);cv.addEventListener('pointercancel',pup);
const yak=(f,sx=vw/2,sy=vh/2)=>{cam2=null;const x=wx(sx),y=wy(sy);Z=Math.min(ZMAX,Math.max(zmin,Z*f));cx=x-(sx-vw/2)/Z;cy=y-(sy-vh/2)/Z;clampC()};
cv.addEventListener('wheel',e=>{e.preventDefault();yak(Math.exp(-e.deltaY*.0012),e.clientX,e.clientY)},{passive:false});
document.addEventListener('gesturestart',e=>e.preventDefault());document.addEventListener('contextmenu',e=>{if(!/INPUT|TEXTAREA/.test(e.target.tagName))e.preventDefault()});document.addEventListener('click',sesYukle,{once:true});
