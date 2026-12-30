/* ---------- Köydeki iş bürosu ve pansiyon, pansiyonun içi, çalışanlar. Kurallar kasaba.js, pencereler kasabaui.js içinde. Dağ ve takıcı: dagsahne.js, lokanta: restsahne.js ---------- */
const ksSp=(k,w,h,ox,oy,f)=>sprite('ks_'+k,w,h,ox,oy,f||(()=>{sh(w*.3,h*.08);RR('#b98d5a',-w*.32,-h*.45,w*.64,h*.47,8)}));
const KSRENK={buro:'#4f9a5b',pansiyon:'#6f7fb0'};
const ksBina=b=>{const v=ksVar(b);return ksSp(v?b:'arsa',300,240,150,170,()=>{if(!v)return E(0,0,96,34,'#cbbd9f');sh(110,24);RR('#fff4dc',-90,-84,180,90,8);P(KSRENK[b],'M-104 -80L-70 -130H70L104 -80Z');RR('#5b3a22',-16,-44,32,50,6)})};
const ksOzet=(b,t)=>b==='pansiyon'?[0,1,2,3,4,5].some(i=>konukOlur(i,t))?'pansiyon':'':SEPETLI.some(k=>S.ks.cl[k]&&Math.min(t,S.ks.cl[k].b)-S.ks.cl[k].t>=2*SA)?'hediye':'';
const konukOlur=(i,t)=>{const q=pnMisafir(S,i,t);return!!q&&!q.mutlu&&Object.entries(q.w).every(([k,n])=>have(k)>=n)};
/* köydeki bölüm: koyCiz çağırır */
function ksCizKoy(T,ms,t){for(const b of KSK){const[x,y]=KSB[b].at;T(x,y,()=>KD(ksBina(b),x,y,zip('kyks'+b,ms)))}
 /* iş arayanlar büronun önünde durur, işe alınanlar gider */
 const N=now();if(ksVar('buro'))Object.keys(CALISAN).forEach((k,i)=>{if(clVar(k,S,N))return;const x=3440+i*32,y=1650+i%2*9;T(x,y,()=>D(kisiSp(CALISAN[k].f,0),x,y,{fx:.9,sy:.9*(1+Math.sin(t*2+i)*.01)}),40)})}
function ksEtiket(t,lb,bb){const T=now();for(const b of KSK){const d=KSB[b],[x,y]=d.at,L=y+38;if(ksVar(b)){lb(d.n,x,L);const i=ksOzet(b,T);if(i)bb(i,x,y-(b==='pansiyon'?190:94),t,1)}else if(S.lv<d.lv)lb(`${d.n}, ${d.lv}. seviye`,x,L,'#2f5f45c8');else{lb(d.n,x,L,'#d8344a');bb('para',x,y-64,t,1)}}}
const ksDokun=(x,y)=>KSK.filter(b=>{const[a,c]=KSB[b].at;return x>a-102&&x<a+102&&y<c+52&&y>c-(!ksVar(b)?72:b==='pansiyon'?190:104)}).sort((a,b)=>KSB[b].at[1]-KSB[a].at[1])[0];
/* binaya dokununca: kurulmadıysa kurma penceresi, kurulduysa işi */
const ksAc=b=>!ksVar(b)?openS('kkur',b):b==='buro'?openS('kburo'):sahneye(b);

/* ---- iç mekânlar ortak ---- */
const KSIC={pansiyon:{gir(){kz.x=300;kz.y=1046;cx=300;cy=1200;Z=vw/600},ciz:cizPans,tap:tapPans}};
const icMi=s=>s==='konak'||Object.hasOwn(KSIC,s);
const ksAdlar=()=>['ks_lobi','ks_catip','ks_pn0','ks_pn1','ks_pn2','ks_pn3'];
const ksGir=s=>{resBirak(['oda_','es_','sn_']);KSIC[s].gir();ev(s+'gir')};
/* ekranın üstünde sabit duran bilgi şeridi (ekran ölçüsüyle) */
function ksSerit(yz,dolu,renk){const s=1/Z,w=Math.min(vw-110,300)*s,x=wx(Math.min(vw/2,(vw-62)/2))-w/2,y=wy(188);X.fillStyle='#12393de6';X.beginPath();X.roundRect(x,y,w,38*s,19*s);X.fill();if(dolu!==null){X.fillStyle='#ffffff26';X.beginPath();X.roundRect(x+12*s,y+27*s,w-24*s,5*s,2.5*s);X.fill();X.fillStyle=renk;X.beginPath();X.roundRect(x+12*s,y+27*s,Math.max(5*s,(w-24*s)*dolu),5*s,2.5*s);X.fill()}
 X.font=`700 ${15*s}px "Baloo 2",sans-serif`;X.textAlign='center';X.textBaseline='middle';X.fillStyle='#fff';X.fillText(yz,x+w/2,y+(dolu===null?20:15)*s)}
const seritMi=(x,y)=>{const a=(y-cy)*Z+vh/2;return a>184&&a<230&&Math.abs((x-cx)*Z+vw/2-Math.min(vw/2,(vw-62)/2))<Math.min(vw-110,300)/2};
const kisiSp=(i,f)=>sprite('kisi'+i+f,40,72,20,64,()=>kisi(i%8,f));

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
 label('Çiftliğe dön',300,1150,14,'#fff','#d8344a');ksSerit(dolu?`${ac} oda, ${dolu} misafir seni bekliyor`:`${ac} oda, bütün misafirler mutlu`,null)}
function tapPans(x,y){if(kzMi(x,y))return openS('dolap','esarp');if(esMi(x,y))return openS('es');if(y>1112&&Math.abs(x-300)<90)return sahneye('ciftlik');for(let i=0;i<PNO;i++)if(Math.abs(x-PX(i))<138&&y<PY(i)+50&&y>PY(i)-154){TAPT['oda'+i]=performance.now();snd('kapi');return openS('koda',i)}if(y>940)kzGit(x,Math.max(965,Math.min(1200,y)))}

/* ---- çiftlikte çalışan: bakıcı ağılların çevresinde gezer ---- */
const CLG={bakici:{x:1300,y:1100,wait:2,fx:1}};
function clAdim(dt){const T=now();if(clVar('bakici',S,T))walk(CLG.bakici,dt,42,()=>{const L=Object.keys(GR).filter(g=>GR[g].pen&&S.an[g]?.length);if(!L.length)return[pos('ev')[0]+90,pos('ev')[1]+70];const[x,y]=pos('p:'+pick(L));return[x+rnd(-90,90),y+62]})}
function clCiz(add,t){const T=now();for(const k in CLG)if(clVar(k,S,T)){const n=CLG[k];add(n.y,()=>D(kisiSp(CALISAN[k].f,n.go&&!still.matches?(t*6|0)%2:0),n.x,n.y,{fx:n.fx}),n.x,n.y)}}
