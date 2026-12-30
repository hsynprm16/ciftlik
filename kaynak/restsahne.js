/* ---------- Lokantanın çiftlikteki binası: çizim, dokunma, kapıya gelen misafirler. Kurallar restoran.js, pencere restui.js içinde ---------- */
let rsDisZ=-1e9,rsDisH=null,rsDisN=-1;
/* binanın dışından görünen durum: saniyede bir hesaplanır */
const rsDis=()=>{const t=now();if(!rsDisH||Math.abs(t-rsDisZ)>900){rsDisZ=t;rsDisH=rsHesap(S,t)}return rsDisH};
const rsBina=()=>sprite('rstbina',260,176,120,124,()=>{sh(104,26);RR('#fff1d6',-88,-96,176,102,8);P('#d8344a','M-98 -92L-70 -124H70L98 -92Z');for(let i=0;i<8;i++)RR(i%2?'#fff':'#d8344a',-88+i*22,-58,22,20,4);RR('#7a2331',-15,-34,30,40,4)}),rsArsa=()=>sprite('rstarsa',220,90,110,46,()=>{E(0,0,98,34,'#e6d3a4');RR('#17635f',-44,-40,88,26,5)});
function rsCiz(add,ms,t,q){const[x,y]=pos('restoran');if(!ksVar('restoran'))return add(y,()=>D(rsArsa(),x,y,zip('restoran',ms)),x,180);add(y+18,()=>D(rsBina(),x,y,zip('restoran',ms)),x,180);
 /* kapıya yürüyen ve karnı doymuş dönen misafirler: saate bağlı süstür, hiçbir şeyi değiştirmez */
 const n=Math.min(6,1+rsDis().dolu);if(!q||n<2)return;const yol=S.yer.restoran?[[x-190,y+64],[x-6,y+60],[x,y+34]]:[[x-420,1236],[x-8,1222],[x,y+34]],sag=yol.map(([a,b])=>[2*x-a,b]);
 for(let i=0;i<n;i++){const P=15+i%3*2,f0=(t/P+i/n)%1,tur=Math.floor(t/P+i/n),L=(tur+i)%2?yol:sag,git=f0<.5,f=git?f0*2:2-f0*2,u=[0,1].map(j=>Math.hypot(L[j+1][0]-L[j][0],L[j+1][1]-L[j][1])),e=f*(u[0]+u[1]),j=e<u[0]?0:1,k=(j?e-u[0]:e)/u[j],a=L[j][0]+(L[j+1][0]-L[j][0])*k,b=L[j][1]+(L[j+1][1]-L[j][1])*k,s=Math.min(1,(1-f)*14,f*10),yn=(L[j+1][0]-L[j][0])*(git?1:-1);
  if(s<=0)continue;add(Math.max(b,y+19),()=>{X.globalAlpha=s;D(kisiSp((i*3+tur)%8,(t*6+i|0)%2),a,b,{fx:yn<0?-1:1});X.globalAlpha=1},a)}}
function rsIsik(gl){if(!ksVar('restoran'))return;const[x,y]=pos('restoran');for(const a of[-55,-28,0,28,55])gl(x+a,y-52,62);gl(x-52,y+2,110);gl(x+52,y+2,110);gl(x,y+24,150)}
function rsUst(t){const[x,y]=pos('restoran');if(!ksVar('restoran')){const o=S.lv>=KSB.restoran.lv;label(o?'Lokantayı kur':`Lokanta: ${KSB.restoran.lv}. seviye`,x,y+22,13,'#fff',o?'#d8344a':'#2f5f45c8');if(o)bubble('para',x,y-44,t,1);return}
 const d=rsDis();if(d.altin>0){if(!d.dolu||d.altin>=100)bubble('para',x,y-118,t);label(`${nf(d.altin)} altın`,x,y+60,13,'#12393d','#ffc32e')}else if(!d.dolu)label('Raflar boş',x,y+60,13,'#fff','#d8344a')}
/* pencere açıkken satış ilerledikçe yenilenir */
function rsAdim(){if(sheet!=='kmenu'||arg)return;const n=rsDis().n;if(n!==rsDisN){rsDisN=n;render()}}
/* kasadaki parayı alır; ses: pencere açılırken sessiz kalmasın */
function rsTopla(){const o=kasaF(S,now());rsDisH=null;if(!o.n)return 0;const[x,y]=pos('restoran');say('kazan',o.altin);ev('servis',o.n);snd('kasa');if(evde())fly('para',o.altin,x,y-70);xp(Math.max(1,Math.round(o.altin/60)));toast(`Lokantada ${o.n} ürün satıldı: ${nf(o.altin)} altın.`);dirty();return o.altin}
const rsDokun=()=>{if(!ksVar('restoran'))return openS('kkur','restoran');TAPT.restoran=performance.now();rsTopla();openS('kmenu')};
