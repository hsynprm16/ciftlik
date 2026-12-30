/* ---------- Dağ ve takıcının haritadaki hâli: çizim, vagon, dokunma. Kurallar dag.js, pencereler kasabaui.js içinde ---------- */
const DAG_YER=[4078,1130],VAGON=[4078,1158],DAG_KR=[[-196,-196],[166,-232],[-92,-330],[74,-372]];let dagZ=-1e9,dagN=0;
/* vagonda biriken tam saat: saniyede bir hesaplanır */
const dagBak=()=>{const t=now();if(Math.abs(t-dagZ)>900){dagZ=t;dagN=dagSaat(S,t)}return dagN};
const dagSp=()=>sprite('dag',680,690,340,600,()=>{sh(320,70);P('#8d8a86','M-330 20L-230 -210L-120 -330L-10 -480L90 -360L220 -230L330 20Z');P('#f5fafd','M-70 -400L-10 -480L50 -410L20 -380L-20 -400Z');RR('#5a3a22',-60,-110,120,112,8);RR('#1c1712',-44,-92,88,94,4)});
const vagonSpr=n=>sprite('vagon'+n,100,110,50,86,()=>{sh(34,10);RR('#c8402e',-36,-46,72,40,5);if(n)for(let i=0;i<5;i++)E(-24+i*12,-48,9,8,['#3b3f45','#e09a3a','#b9c5ca','#8c4fd6','#1fa866'][i]);for(const x of[-22,22])E(x,-4,7,7,'#3d454b')});
function dagCiz(add,ms,t,q,x0,y0,x1,y1){const[x,y]=DAG_YER;if(x1<x-370||y1<y-540||y0>y+90)return;const k=S.ks.da.k;
 add(y-60,()=>{D(dagSp(),x,y,zip('dag',ms));for(let i=2;i<=k;i++){const[a,b]=DAG_KR[i-2];D(sprite('dagk'+i,150,130,75,96,()=>P(['#8c4fd6','#1fa866','#8fdcec','#e8b53a'][i-2],'M-30 0L-20 -34L0 -58L18 -30L34 0Z')),x+a,y+b)}
  /* taşlar ara ara parlar */
  if(q&&k)for(let i=0;i<4+k*2;i++){const a=Math.sin(t*1.3+i*2.4);if(a<.75)continue;const s=(a-.75)*26,u=x+Math.cos(i*2.4)*(90+i*14),v=y-150-(i*67)%230;X.fillStyle='#fff';X.globalAlpha=(a-.75)*3.4;X.beginPath();X.moveTo(u,v-s);X.quadraticCurveTo(u,v,u+s,v);X.quadraticCurveTo(u,v,u,v+s);X.quadraticCurveTo(u,v,u-s,v);X.quadraticCurveTo(u,v,u,v-s);X.fill();X.globalAlpha=1}});
 if(k)add(VAGON[1],()=>{const n=dagBak();D(vagonSpr(n?1:0),VAGON[0],VAGON[1],zip('dag',ms))})}
function dagIsik(gl){const[x,y]=DAG_YER;gl(x-64,y-44,110);gl(x+64,y-44,110);if(dagVar())gl(x,y-40,130);for(let i=2;i<=S.ks.da.k;i++)gl(x+DAG_KR[i-2][0],y+DAG_KR[i-2][1]-24,120)}
function dagUst(t){const[x,y]=DAG_YER;if(!dagVar()){const o=S.lv>=DAG_LV;label(o?'Dağı aç':`Dağ: ${DAG_LV}. seviye`,x,y+44,14,'#fff',o?'#d8344a':'#2f5f45c8');if(o)bubble('para',x,y-118,t);return}
 const n=dagBak(),en=dagEn();if(n)bubble('vagon',x,y-96,t,n<en?1:0);label(n>=en?'Vagon doldu':`${n}/${en} saat`,x,y+58,13,n>=en?'#12393d':'#fff',n>=en?'#ffc32e':'#12393dd9')}
/* yerinden oynamayan bina: takıcı */
const sabitBina=(x,y)=>Object.keys(BI).find(b=>{if(!BI[b].sabit)return false;const[a,c]=pos('b:'+b);return x>a-86&&x<a+82&&y>c-116&&y<c+14});
const dagMi=(x,y)=>{const[a,b]=DAG_YER,h=(b+40-y)/520;return h>0&&h<1&&Math.abs(x-a)<340*(1-h*.72)};
/* vagondakini alır */
function dagTopla(){const r=dagAlF(S,now());dagZ=-1e9;if(!r)return 0;ev('kaz',r.n);snd('ok');const L=Object.entries(r.o);if(evde())L.forEach(([k,n],i)=>fly(cvIk(k),n,VAGON[0]-20+i%3*34,VAGON[1]-50-i*16));xp(Math.max(1,r.saat));toast(`Vagondan ${L.map(([k,n])=>`${n} ${kc(CEVHER[k][0])}`).join(', ')} aldın.`);dirty();return r.n}
function dagDokun(){TAPT.dag=performance.now();if(dagVar())dagTopla();openS('kdag')}
const dagGit=()=>go(DAG_YER[0],DAG_YER[1]-120);
