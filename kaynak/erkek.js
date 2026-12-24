/* ---------- Erkek karakter: gardırop ve çizim ---------- */
const E_SAC={kisa:['Kısa saç',0,1],yana:['Yana taralı saç',0,1],dalgali:['Dalgalı saç',120,2],kivircik:['Kıvırcık saç',220,4]};
const E_SAKAL={yok:['Sakalsız',0,1],kirli:['Kirli sakal',0,1],biyik:['Bıyık',0,1],kisa:['Kısa sakal',0,1],gur:['Gür sakal',150,3]};
const E_UST={ // ad, ana, koyu, süs, fiyat, seviye
tisort:['Beyaz tişört','#f4f5f2','#d5dbdc','#0f8b8d',0,1],kareli:['Kareli gömlek','#c9413f','#8f2a31','#f6e3cf',90,1],tulum:['Çiftlik tulumu','#4a78ad','#345a87','#f3e3cf',180,2],kazak:['Örgü kazak','#2f7a68','#1f594b','#e8dcc8',340,4],kot:['Kot ceket','#5d86b8','#41648f','#f4f5f2',460,6],takim:['Takım elbise','#33405c','#232d43','#b5304a',1200,12]};
const E_ALT={kot:['Kot pantolon','#466f9f','#345579',0,1],haki:['Haki pantolon','#a48f62','#837049',120,2],siyah:['Siyah pantolon','#34363d','#22242a',260,4]};
const E_AY={siyah:['Siyah bot','#2b2c31','#4a4c54',0,1],spor:['Spor ayakkabı','#f2f4f5','#9fb7c4',80,1],lastik:['Lastik çizme','#3f8a4f','#2c6338',140,2],taba:['Taba bot','#a8683a','#7a4623',220,4]};
const E_SAP={yok:['Şapkasız',0,1],hasir:['Hasır şapka',200,2],kasket:['Kasket',280,4],bere:['Yün bere',280,4]};
const E_GOZ={yok:['Gözlüksüz',0,1],ince:['İnce çerçeve',160,2],gunes:['Güneş gözlüğü',420,6]};
Object.assign(DOLAP,{e_sac:E_SAC,e_sakal:E_SAKAL,e_ust:E_UST,e_alt:E_ALT,e_ayakkabi:E_AY,e_sapka:E_SAP,e_gozluk:E_GOZ});
Object.assign(FI,{e_sac:1,e_sakal:1,e_ust:4,e_alt:3,e_ayakkabi:3,e_sapka:1,e_gozluk:1});
const KR0E=()=>({tip:'e',ten:0,goz:0,kas:1,dudak:0,e_sac:'kisa',e_sakal:'kirli',e_ust:'tisort',e_alt:'kot',e_ayakkabi:'siyah',e_sapka:'yok',e_gozluk:'yok'});
const SAC_RENK=[['#8a6242','#69472e','#a87d58'],['#5b3d2a','#412a1b','#7a5740'],['#3a2a22','#261a14','#58443a'],['#c39a6b','#9f7849','#dcb98c']];
/* bu görünüşe uyan dolap bölümü mü */
const uygunTur=(t,kr)=>t.startsWith('e_')===(kr.tip==='e');
const kisiCiz=(o,...a)=>(o.tip==='e'?erkek:kiz)(o,...a);
/* kiz ile aynı ölçü: 170 birim boyunda, ayaklar (0,0) */
function erkek(o,f=0,arka=0,kirp=0){const[,c1,c2,c3]=E_UST[o.e_ust]||E_UST.tisort,[,p1,p2]=E_ALT[o.e_alt]||E_ALT.kot,a=E_AY[o.e_ayakkabi]||E_AY.siyah,[tn,tk]=TEN[o.ten]||TEN[0],[s1,s2,s3]=SAC_RENK[o.kas]||SAC_RENK[1],u=o.e_ust,s=[0,1,0,-1,0][f]||0,yk=f===1||f===3?-2:0,b1=u==='tulum'?c1:p1,b2=u==='tulum'?c2:p2;
 for(const[x,z]of[[-9.5,s],[9.5,-s]]){const y=-5-Math.max(0,z)*5;L(x>0?b2:b1,13,`M${x*.85} ${-50+yk}L${x} ${y-7}`);if(x>0)L(b1,8,`M${x*.8-1.6} ${-50+yk}L${x-1.8} ${y-7}`);
  if(o.e_ayakkabi==='lastik')RR(a[1],x-7.4,y-20,14.8,17,4);P(a[1],`M${x-7.6} ${y-9}H${x+6.6}L${x+9} ${y+3}Q${x+8} ${y+6} ${x} ${y+6}Q${x-9} ${y+6} ${x-9} ${y+2}Z`);L(a[2],1.8,`M${x-6} ${y-5}H${x+5.6}`);RR('#00000030',x-9,y+3.6,17.6,2.4,1)}
 G.save();G.translate(0,yk);
 const kisaKol=u==='tisort'||u==='tulum',kc=u==='tulum'?c3:c1,kk=u==='tulum'?'#dcc7ac':c2;
 const kol=(x,z,ust)=>{const kx=x*30+z*4*x,ky=-54+Math.abs(z)*-3;L(kisaKol?(ust?tk:tn):ust?kk:kc,kisaKol?9.5:12.5,`M${x*20} -85Q${x*29} -75 ${kx} ${ky-3}`);if(kisaKol)L(ust?kk:kc,13,`M${x*19} -86Q${x*24} -82 ${x*26.4} -75`);
  if(u==='kareli'){L(c2,2.2,`M${x*25} -80l${x*5} -3M${x*27} -68l${x*6} -1`)}if(u==='takim'||u==='kazak')L(u==='kazak'?c2:'#fff',2.4,`M${kx-5.4} ${ky-1}H${kx+5.4}`);E(kx,ky+4.6,5.2,5.6,ust?tk:tn)};
 kol(-1,s,arka?0:1);
 const govde='M-22 -91Q0 -99 22 -91Q24 -70 21 -46Q0 -40 -21 -46Q-24 -70 -22 -91Z',golge='M9 -95.4Q17 -94 22 -91Q24 -70 21 -46Q16 -43.6 10 -42.8Q14 -70 9 -95.4Z';
 if(u==='tulum'){P(c3,govde);P('#dcc7ac',golge);for(let i=0;i<4;i++)L('#e0a3a8',1.5,`M-21 ${-85+i*8}Q0 ${-81+i*8} 21 ${-85+i*8}`);P(c1,'M-15 -78H15L17 -66L21 -46Q0 -38 -21 -46L-17 -66Z');P(c2,'M8 -78H15L17 -66L21 -46Q16 -43 10 -42Z');L(c1,4.6,'M-12 -76L-15 -94M12 -76L15 -94');if(!arka){RR(c2,-7,-72,14,11,2.4);E(-12,-75,2,2,'#ffd65e');E(12,-75,2,2,'#ffd65e')}}
 else{P(c1,govde);
  if(u==='kareli'){G.save();G.clip(new Path2D(govde));for(let i=-3;i<4;i++)L(c2+'b0',4,`M${i*9} -100V-38`);for(let i=0;i<7;i++)L(c2+'b0',4,`M-26 ${-92+i*9}H26`);for(let i=-3;i<4;i++)L(c3+'90',1,`M${i*9+4.5} -100V-38`);G.restore()}
  P(u==='kareli'?c2+'60':c2,golge);
  if(u==='tisort'&&!arka)L(c3,2.2,'M-20 -72Q0 -67 21 -72');
  if(u==='kazak'){for(const y of[-80,-70])L(c3,2.4,`M-22 ${y}l5.5 5l5.5 -5l5.5 5l5.5 -5l5.5 5l5.5 -5l5.5 5l5.5 -5`);L(c2,4,'M-20 -47Q0 -41 20 -47')}
  if(!arka){if(u==='kareli'){L('#fff6',1.2,'M0 -92V-43');for(const y of[-82,-71,-60,-50])E(0,y,1.5,1.5,c3);P(c1,'M-10 -96L0 -86L-7 -80ZM10 -96L0 -86L7 -80Z');L(c2,1,'M-10 -96L-7 -80L0 -86L7 -80L10 -96')}
   if(u==='kot'){P(c3,'M-7 -96H7L5 -42Q0 -41 -5 -42Z');L(c2,1.8,'M-7 -95L-5.4 -43M7 -95L5.4 -43');for(const x of[-14,14]){RR(c2,x-4.6,-78,9.2,8,1.6);E(x,-75,1.2,1.2,'#ffd65e')}P(c2,'M-13 -96L-6 -95L-8 -82ZM13 -96L6 -95L8 -82Z')}
   if(u==='takim'){P('#fff','M-9 -96H9L0 -66Z');P(c3,'M-2.6 -92H2.6L3.6 -74L0 -68L-3.6 -74Z');P(c2,'M-14 -95L-8 -96L0 -66L-6 -72ZM14 -95L8 -96L0 -66L6 -72Z');L(c2,1.4,'M0 -66V-43');for(const y of[-60,-52])E(3,y,1.5,1.5,'#ffd65e');P('#fff','M10 -78l3 -4l1.6 3l2.4 -2v4h-7Z')}}
  if(u!=='kazak'&&u!=='kot'&&u!=='takim')L('#5b3d2a',3.4,'M-20.6 -46.4Q0 -40.6 20.6 -46.4')}
 kol(1,-s,arka?1:0);
 /* baş */
 G.translate(0,-88);G.scale(1.15,1.15);G.translate(0,88);const sap=o.e_sapka!=='yok'&&E_SAP[o.e_sapka]?o.e_sapka:'',sac=o.e_sac;
 RR(tk,-6.5,-102,13,13,4);for(const x of[-18.6,18.6]){E(x,-118.6,3.8,5,x>0?tk:tn);E(x*.98,-118.4,1.8,2.8,tk)}
 const yuz='M-18.4 -124Q-18.6 -144 0 -145Q18.6 -144 18.4 -124Q18.4 -107 9.4 -98.6Q0 -92.8 -9.4 -98.6Q-18.4 -107 -18.4 -124Z';
 const bukle=(L0,q)=>{for(const[x,y]of L0)E(x,y,q,q,s1);for(const[x,y]of L0)E(x-1.4,y-1.6,q*.45,q*.38,s3+'90')};
 if(arka){P(s1,'M-19.6 -122Q-22 -149 0 -151Q22 -149 19.6 -122Q19 -106 11 -101Q0 -97 -11 -101Q-19 -106 -19.6 -122Z');P(s2+'80','M7 -150Q22 -147 19.6 -122Q19 -106 11 -101Q6 -99 3 -98.8Q14 -122 7 -150Z');if(sac==='kivircik')bukle([[-17,-137],[-8,-147],[3,-149],[13,-143],[19,-132],[-20,-126],[-13,-128],[0,-134],[11,-126],[-16,-113],[-4,-117],[8,-111],[18,-117],[-7,-104],[4,-102]],6.6);else L(s2,1.3,'M-10 -142Q-14 -122 -9 -106M0 -145Q-1 -122 1 -103M10 -142Q14 -122 9 -106')}
 else{P(tn,yuz);P(tk+'55','M18.4 -124Q18.4 -107 9.4 -98.6Q4 -95.2 -2 -95.6Q10 -103 13 -122Q13.6 -138 7 -144Q18.6 -141 18.4 -124Z');
  const sk=o.e_sakal,cene='M-18.5 -122Q-17.6 -112.6 -12 -111.6Q-6 -113.8 0 -112.6Q6 -113.8 12 -111.6Q17.6 -112.6 18.5 -122';
  if(sk==='kirli')P(s1+'36',cene+'Q18.8 -106 9.6 -98.2Q0 -92.4 -9.6 -98.2Q-18.8 -106 -18.5 -122Z');
  if(sk==='kisa'){P(s1+'d8',cene+'Q19.2 -105 9.8 -97.2Q0 -91.4 -9.8 -97.2Q-19.2 -105 -18.5 -122Z')}
  if(sk==='gur'){P(s1,cene+'Q21 -101 11.4 -91.6Q0 -82.6 -11.4 -91.6Q-21 -101 -18.5 -122Z');L(s2,1.2,'M-9 -100Q-7 -93 -3 -90M9 -100Q7 -93 3 -90M0 -98V-89');L(s3+'90',1.1,'M-14 -106Q-13 -98 -9 -94')}
  const g=GOZ[o.goz]||GOZ[0];for(const x of[-7.6,7.6]){if(kirp)L('#3b2a22',1.7,`M${x-4} -119Q${x} -116.4 ${x+4} -119`);else{E(x,-119.2,4.5,4.6,'#fff');E(x,-118.9,3.5,4,g);E(x,-118.7,2,2.5,'#1f1512');E(x-1.1,-120.6,1.4,1.5,'#fff');L('#3b2a22',1.7,`M${x-4.8} -120.8Q${x} -125.6 ${x+4.8} -120.8`)}L(s2,2.7,x<0?'M-12.8 -128.4Q-8 -131.2 -3.2 -129.4':'M12.8 -128.4Q8 -131.2 3.2 -129.4')}
  L(tk,1.6,'M-.8 -116Q-2.8 -110.8 1.2 -110.8');for(const x of[-12,12])E(x,-112.4,3.2,2,'#f08a8a3c');
  P('#fff','M-5.6 -106.6Q0 -104.8 5.6 -106.6Q3.4 -101.8 0 -101.8Q-3.4 -101.8 -5.6 -106.6Z');L('#8e4a44',1.5,'M-6.4 -107Q0 -104.6 6.4 -107Q3.6 -101.4 0 -101.4Q-3.6 -101.4 -6.4 -107Z');
  if(sk==='biyik'||sk==='gur'||sk==='kisa')P(sk==='kisa'?s1+'e0':s1,'M0 -110.6Q-4.6 -113 -9.6 -107.4Q-4.6 -105.8 0 -107.8Q4.6 -105.8 9.6 -107.4Q4.6 -113 0 -110.6Z');
  if(sac==='yana'){P(s1,'M-19.8 -119Q-24 -146 -5 -151Q15 -156 20.6 -136Q21.6 -127 19.4 -119Q18.4 -129 14.6 -133.4Q0 -131 -10.6 -140Q-17 -133 -19.8 -119Z');L(s3+'b0',1.4,'M-9 -143Q2 -136 14 -138M-5 -148Q6 -143 16 -143');L(s2,1.2,'M-10.6 -140Q-9 -146 -4 -150')}
  else if(sac==='dalgali'){P(s1,'M-19.8 -117Q-26 -128 -22 -138Q-20 -150 -8 -151Q0 -157 9 -151.6Q21 -150 22 -138Q26 -128 19.8 -117Q19 -127 15 -131Q11 -139 5 -133.4Q0 -140 -5 -133.4Q-11 -140 -15 -131Q-19 -127 -19.8 -117Z');L(s3+'b0',1.4,'M-16 -140Q-12 -147 -5 -145M1 -148Q9 -149 13 -142');L(s2,1.2,'M-5 -134Q-4 -141 1 -143M5 -134Q8 -140 14 -139')}
  else if(sac==='kivircik'){P(s1,'M-19.6 -120Q-23 -148 0 -150Q23 -148 19.6 -120Q18 -132 11 -136Q0 -139 -11 -136Q-18 -132 -19.6 -120Z');bukle([[-20,-127],[-20,-136],[-14,-144],[-5,-149.5],[5,-149.5],[14,-144],[20,-136],[20,-127],[-10,-138],[0,-141],[10,-138]],5.8)}
  else{P(s1,'M-19.6 -119Q-23 -148 0 -150.6Q23 -148 19.6 -119Q18.6 -130 13.4 -135Q0 -139.6 -13.4 -135Q-18.6 -130 -19.6 -119Z');L(s3+'a0',1.4,'M-13 -141Q-6 -147 3 -146');L(s2,1.1,'M-6 -137.6l-1.4 -4M1 -138.4l0 -4.4M8 -137.4l1.6 -4')}
  if(o.e_gozluk==='ince'){G.strokeStyle='#4b3226';G.lineWidth=1.5;for(const x of[-7.8,7.8]){G.beginPath();G.roundRect(x-6.4,-125,12.8,10.6,3.4);G.fillStyle='#d9f1ee40';G.fill();G.stroke()}L('#4b3226',1.5,'M-1.4 -121Q0 -122 1.4 -121M-14.2 -121L-18 -122M14.2 -121L18 -122')}
  if(o.e_gozluk==='gunes'){for(const x of[-7.8,7.8]){RR('#26272c',x-7,-125.6,14,10.6,3.6);L('#ffffff60',1.6,`M${x-4} -118l5 -5`)}L('#26272c',2.4,'M-2 -122.4H2M-14 -122L-18.4 -123M14 -122L18.4 -123')}}
 if(sap==='hasir'){E(0,-139,36,10.4,'#b98a35');E(0,-141,35,9.4,'#e6bb60');P('#d9a94f','M-20 -142Q-20 -163 -6 -163Q0 -159 6 -163Q20 -163 20 -142Q0 -135 -20 -142Z');P('#f2cf80','M-20 -142Q-20 -163 -6 -163Q-10 -155 -9 -139Z');L('#6b4a30',4.2,'M-20 -144Q0 -137 20 -144')}
 if(sap==='kasket'){P('#7a7f88','M-23 -134Q-27 -155 -2 -157Q25 -156 24 -134Q0 -143 -23 -134Z');P('#5f646d','M8 -156.6Q25 -154 24 -134Q17 -137 10 -138Z');L('#9aa0a9',1.1,'M-14 -138Q-13 -150 -3 -156M-2 -140V-157M10 -138Q10 -150 1 -156');if(!arka)P('#50555d','M-22 -134Q0 -144 22 -134Q24 -128 18 -129Q0 -136 -18 -129Q-24 -128 -22 -134Z');E(-1,-157,2.6,1.8,'#50555d')}
 if(sap==='bere'){P('#2f5f8a','M-22 -132Q-24 -160 0 -161Q24 -160 22 -132Q0 -141 -22 -132Z');P('#234a6d','M9 -160Q24 -156 22 -132Q17 -135 11 -136Z');P('#e8dcc8','M-23.4 -130Q0 -141 23.4 -130L22.6 -138Q0 -149 -22.6 -138Z');for(let i=-3;i<4;i++)L('#c9b797',1.2,`M${i*6} ${-136-(3-Math.abs(i))*1.4}v-6`)}
 G.restore()}
