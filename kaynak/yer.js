/* ---------- Yerler: her şey taşınabilir, her şey küçük karelere oturur ----------
   KR piksellik kareler GX,GY'den başlar. Tarla 2x2, ağıl 6x4, atölye 7x4 karedir. */
const KR=24,GX=240,GY=448,TK=2*KR;
const BK=b=>b==='mutfak'?'ev':'b:'+b,D0=['ev','ambar','posta','pano','tezgah','cark','tabela','kuyu','depo','restoran'];
/* hazır yerler: ayak izinin ortası */
/* atölyeler açılış sırasıyla: üç sıra ana yolun kuzeyinde, 30. seviyeden sonrakiler güneyde, bahçenin altında tek sırada. Ev mutfaktır, onlarla durur. */
const BSIRA=['b:firin','ev','b:sut','b:recel','b:dokuma','b:gubrelik','b:degirmen','b:sabun','b:tatlici','b:serbetci','b:kuruyemis'],BSIRA2=['b:firin2','b:mutfak2','b:kahveci','b:sut2','b:recel2','b:pastane','b:dokuma2'];
const YER0={ambar:[600,484],posta:[708,556],pano:[660,1156],tezgah:[1080,1144],cark:[1200,1156],tabela:[792,1156],kuyu:[564,760],depo:[564,856],restoran:[384,1084],
 'b:firin':[1116,616],ev:[1308,616],'b:sut':[1500,616],'b:recel':[1692,616],'b:dokuma':[1116,832],'b:gubrelik':[1308,832],'b:degirmen':[1500,832],'b:sabun':[1692,832],'b:tatlici':[1308,1048],'b:serbetci':[1500,1048],'b:kuruyemis':[1692,1048],
 'p:tavuk':[504,664],'p:inek':[888,664],'p:koyun':[888,1072],'p:keci':[1104,976],'p:tiftik':[336,664],'p:manda':[816,496],
 'b:takici':[3690,1069],'b:firin2':[540,2008],'b:mutfak2':[732,2008],'b:kahveci':[924,2008],'b:sut2':[1116,2008],'b:recel2':[1308,2008],'b:pastane':[1500,2008],'b:dokuma2':[1692,2008],
 'p:tavuk2':[336,1624],'p:kaz':[504,1624],'p:inek2':[672,1624],'p:alpaka':[840,1624],'p:koyun2':[336,1768],'p:ipekbocegi':[504,1768],'p:keci2':[672,1768]};
/* meyve bahçesi gölün sağında: üç sütun, dört sıra; ilk sütunun sağından toprak yol iner. Her ağacın kendi yeri var, son iki yer boş. */
const BAHCE=[1324,1396,1468,1540].flatMap(y=>[1224,1464,1680].map(x=>[x,y])),AGSIRA=['elma','zeytin','seftali','kiraz','limon','nar','ceviz','findik','incir','ari','ayva','dut','badem'],ESKI_AG=10;
AGSIRA.slice(0,ESKI_AG).forEach((g,j)=>{for(let i=0;i<3;i++)YER0[`u:${g}:${i}`]=[BAHCE[j][0]+i*72,BAHCE[j][1]]});
/* 4. ve 5. ağaçlar alındıkça haritaya gelir: hazır yerleri bahçenin alt sıralarında ikişer ikişer */
const BAHCE2=[[1464,1540],[1608,1540],[1752,1540],...[1612,1684].flatMap(y=>[1224,1368,1512,1656].map(x=>[x,y]))];
AGSIRA.slice(0,ESKI_AG).forEach((g,j)=>{for(let i=3;i<5;i++)YER0[`u:${g}:${i}`]=[BAHCE2[j][0]+(i-3)*72,BAHCE2[j][1]]});
/* 30. seviyeden sonra gelen 6-8. ağaçlar ve yeni cinsler bahçenin sağında ve altında */
AGSIRA.forEach((g,j)=>{for(let i=j<ESKI_AG?5:0;i<8;i++)YER0[`u:${g}:${i}`]=j<ESKI_AG?[1224+j*72,1324+i*72]:[1896+(j-ESKI_AG)*72,1324+i*72]});
const pc0=i=>i<NP1?[648+i%4*TK,736+(i/4|0)*TK]:[288+(i-NP1)%10*TK,1360+((i-NP1)/10|0)*TK];
/* ayak izi: yarı en, yarı boy, çapaya göre ortası */
const OLC={ev:[7,4,-13,-53],ambar:[6,3,2,-38],posta:[1,1,0,-2],pano:[3,1,0,-4],tezgah:[4,2,0,-6],cark:[2,1,0,-4],tabela:[4,1,0,-2],kuyu:[3,2,0,-4],depo:[3,2,0,-4],restoran:[8,3,0,10],b:[7,4,0,-27],p:[6,4,0,0],u:[2,1,0,-2],t:[2,2,0,0]};
const DW={cit:20,piknik:30,kameriye:38,cesme:31,kuyu:21,gulkemer:25,salincak:28,hamak:34,bank:24,lale:20,ortanca:19,balya:27,araba:38,traktor:38,balon:18,s_horoz:24,s_taht:24,s_kugu:44,s_agacev:32,s_donme:38,s_gokkusagi:54,s_inek:30,s_saat:25,s_tavus:38,s_anit:36},duzY=k=>k==='toprakyol'||k==='tasyol';
const iz=(k,dk)=>{let o;if(k==='d'){const n=duzY(dk)?2:Math.max(1,Math.ceil(2*(DW[dk]||16)/KR-.35));o=[n,duzY(dk)?2:Math.ceil(n/2),0,duzY(dk)?0:-2]}else o=OLC[k]||OLC[k[0]];return[o[0]*KR/2,o[1]*KR/2,o[2],o[3]]};
const _p0={};function P0(k){if(_p0[k])return _p0[k];const t=k.startsWith('t:')?+k.slice(2):-1,m=t>=0&&t<NP?pc0(t):YER0[k];if(!m)return null;const[,,ox,oy]=iz(k);return _p0[k]=[m[0]-ox,m[1]-oy]}
let tut=null,duz=false;const pos=(k,s=S)=>tut&&tut.k===k&&s===S?[tut.x,tut.y]:s.yer[k]||P0(k),pc=i=>pos('t:'+i);
/* yeni bina ve ağaçlar: seviyesi yaklaşana kadar haritada yoktur */
const YENI_YER=['b:kahveci','b:kuruyemis',...['findik','incir'].flatMap(g=>[0,1,2].map(i=>`u:${g}:${i}`)),'p:tavuk2','p:kaz','b:firin2',...['ayva'].flatMap(g=>[0,1,2].map(i=>`u:${g}:${i}`)),'p:inek2','p:alpaka','b:mutfak2','p:koyun2',...[0,1,2].map(i=>'u:dut:'+i),'b:sut2','p:ipekbocegi','p:keci2','b:recel2',...[0,1,2].map(i=>'u:badem:'+i),'b:pastane','b:dokuma2'],_yeniK=new Set(YENI_YER);
/* boş yer bulamayan yeni nesnenin yeri [0,0] yazılır: yer açılana kadar haritada görünmez, dükkân da satmaz */
const yerYok=(k,s=S)=>_yeniK.has(k)&&s.yer[k]?.[0]===0,sahipMi=(k,s)=>k[0]==='b'?!!s.bl[k.slice(2)]:!!s.an[k.split(':')[1]]?.length;
/* yeni ağıllar ilk hayvanı alınana kadar haritada yoktur ve yer kaplamaz */
const gizli=(k,s=S)=>_yeniK.has(k)&&!sahipMi(k,s)&&(k[0]==='p'||s.lv<yeniLv(k)||yerYok(k,s));
/* s kaydındaki bütün nesneler */
function nesne(s=S){const L=[];for(const k of[...D0,...Object.keys(BI).filter(b=>b!=='mutfak'&&!BI[b].sabit).map(b=>'b:'+b)])L.push({k});for(const g in GR){if(GR[g].pen)L.push({k:'p:'+g});else for(let i=0;i<Math.max(3,s.an?.[g]?.length||0);i++)L.push({k:`u:${g}:${i}`})}for(let i=L.length;i--;)if(gizli(L[i].k,s))L.splice(i,1);for(let i=0;i<s.land;i++)L.push({k:'t:'+i});for(const o of L){[o.x,o.y]=pos(o.k,s);o.i=iz(o.k)}for(const d of s.decor)L.push({k:'d',d,x:d.x,y:d.y,i:iz('d',d.k)});return L}
/* sabit binalar (takıcı) burada sayılmaz: yerleri haritanın parçasıdır, taşınmaz */
const BOLGE=[235,440,1625,1120],SAG=s=>s.ar.dagetegi?3600:3060;
const acikMi=(x,y,s=S)=>{const I=q=>x>=q[0]&&x<=q[0]+q[2]&&y>=q[1]&&y<=q[1]+q[3];if(I(BOLGE))return true;for(const k in s.ar)if(I(AR[k][3]))return true;return Object.keys(s.ar).length>0&&y>1172&&y<1290&&x<SAG(s)};
/* iki ayak izi arasındaki boşluk; üst üsteyse eksi */
const aralik=(x,y,i,o)=>Math.max(Math.abs(x+i[2]-o.x-o.i[2])-i[0]-o.i[0],Math.abs(y+i[3]-o.y-o.i[3])-i[1]-o.i[1]);
/* harita engelleri: yol, göl, iskele, durak ve kapalı arazi */
function yerUygun(i,x,y,s){const a=x+i[2],b=y+i[3],[w,h]=i;for(const[p,q]of[[-1,-1],[1,-1],[-1,1],[1,1]])if(!acikMi(a+p*(w-1),b+q*(h-1),s))return false;if(b+h>1188&&b-h<1272)return false;
 const gx=Math.max(a-w,Math.min(1010,a+w)),gy=Math.max(b-h,Math.min(1408,b+h));if(Math.hypot((gx-1010)/184,(gy-1408)/82)<1)return false;const K=(x0,y0,x1,y1)=>a+w>x0&&a-w<x1&&b+h>y0&&b-h<y1;return!K(834,1388,912,1436)&&!K(1272,1154,1328,1182)}
function bos(k,x,y,ben,s=S,dk,L0){const i=iz(k,dk);if(!yerUygun(i,x,y,s))return false;for(const o of L0||nesne(s)){if(ben&&(o.d?o.d===ben:o.k===ben))continue;if(aralik(x,y,i,o)<-1)return false}return true}
/* ayak izinin sol üst köşesini kareye oturtur */
const kafes=(k,dk,x,y)=>{const[w,h,ox,oy]=iz(k,dk);return[GX+Math.round((x+ox-w-GX)/KR)*KR+w-ox,GY+Math.round((y+oy-h-GY)/KR)*KR+h-oy]};
/* parmağın altındaki kare doluysa en yakın boş kareler */
function yakinKare(k,dk,x,y,L,s=S,R=4){const[a,b]=kafes(k,dk,x,y);if(bos(k,a,b,null,s,dk,L))return[a,b,true];let m=KR*R*1.05,r=null;for(let i=-R;i<=R;i++)for(let j=-R;j<=R;j++){const u=a+i*KR,v=b+j*KR,d=Math.hypot(u-x,v-y);if(d<m-.01&&bos(k,u,v,null,s,dk,L)){m=d;r=[u,v,true]}}return r||[a,b,false]}
/* bütün çiftlikte en yakın boş yer; ceza verilirse uzaklığa eklenir */
function enBos(k,dk,x,y,s,L,ceza){const[a,b]=kafes(k,dk,x,y);let m=1e9,r=null;for(let u=a-Math.floor((a-GX)/KR)*KR;u<SAG(s);u+=KR)for(let v=b-Math.floor((b-GY)/KR)*KR;v<2140;v+=KR){let d=Math.hypot(u-x,v-y);if(d>=m-.01||!bos(k,u,v,null,s,dk,L))continue;if(ceza)d+=ceza(u,v);if(d<m-.01){m=d;r=[u,v]}}return r}
let _sat,_ort;const degisti=()=>{_sat=undefined;_ort=null};
function satilik(){if(_sat!==undefined)return _sat;if(S.land>=NP)return _sat=null;const L=nesne(),a=pc0(S.land);if(bos('t',...a,null,S,0,L))return _sat=a;return _sat=enBos('t',0,...pc(S.land-1),S,L)}
/* çalı, taş gibi doğa parçaları eşyaların altında kalınca gizlenir */
function ortu(){if(_ort)return _ort;_ort=new Set();const L=nesne();for(const t of AG)if(t.o)for(const o of L)if(Math.abs(t.x-o.x-o.i[2])<o.i[0]+14&&Math.abs(t.y-o.y-o.i[3])<o.i[1]+12){_ort.add(t);break}return _ort}

/* Düzenli bahçe: her ağacın bir sütunu vardır, hakkı 8'e çıkınca da bozulmasın diye sütunda baştan 8 yer ayrılır; kovanlar en altta yan yana.
   Arazisi kapalıysa ya da yeri doluysa bütün bahçe en yakın yere kayar ya da sıra sayısı azalır; o da olmazsa her cins kendi kümesini bozmadan en yakın yere geçer. */
const DUZX=[1224,1296,1368,1464,1536,1608,1680,1752,1824,1896,1968,2040],BAHCE_N=8,AGSUT=AGSIRA.filter(g=>g!=='ari');
/* ağacın düzenli bahçedeki yeri (ayak izinin ortası); n: ağaç sırası sayısı, kovanlar onun altındadır */
const duzYer=(g,i,n=BAHCE_N)=>g==='ari'?[DUZX[i],1324+n*72]:[DUZX[AGSUT.indexOf(g)],1324+i*72];
/* cinsin i. ağacı, ilk ağacının durduğu yere göre nereye gelir: düzenli sütunda, ağaçlar başka yöne diziliyse o sıranın devamında */
const sutunYer=(f,g,i)=>{const[x,y]=pos(`u:${g}:0`,f),[u,v]=pos(`u:${g}:1`,f),a=duzYer(g,0),c=duzYer(g,1),b=duzYer(g,i);return u-x===c[0]-a[0]&&v-y===c[1]-a[1]?[x+b[0]-a[0],y+b[1]-a[1]]:[x+i*(u-x),y+i*(v-y)]};
/* başka ağaçların dalları üst üste binmesin */
const ferah=(x,y,L)=>!L.some(o=>o.k[0]==='u'&&o.k[1]===':'&&Math.abs(o.x-x)<72&&Math.abs(o.y-y)<72);
function bahceBes(f,D,tam){const G1=AGSIRA.filter(g=>!gizli(`u:${g}:0`,f)),[,,ox,oy]=iz('u:elma:0'),m={},yol=(x,y)=>yolda(x,y,30,YOLVAR),V=(u,v)=>m[u*4096+v]??=bos('u:elma:0',u,v,null,f,0,D)&&!yol(u+ox,v+oy)?1:0,L=[],kac=Math.max(5,agacHak(f.lv),...G1.map(g=>f.an[g]?.length||0)),sira=[...Array(kac).keys()],K=[];
 for(let u=0;u<78;u++)for(let v=0;v<34;v++)K.push([Math.hypot(u,v)*KR,u*KR,v*KR]);K.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
 let en=1e9,sec=null;for(let n=BAHCE_N;n>=kac;n--){const ek=(BAHCE_N-n)*120,P=G1.map(g=>Array.from({length:n},(_,i)=>{const[x,y]=duzYer(g,i,n);return[x-ox,y-oy]}));
  for(const[d,u,v]of K){if(d+ek>=en)break;if(P.every(q=>q.every(([x,y])=>V(x+u,y+v)))){en=d+ek;sec=G1.flatMap((g,j)=>P[j].map(([x,y],i)=>yap(`u:${g}:${i}`,x+u,y+v)));break}}}
 if(sec)return sec;
 if(tam)return null;const N=[],S1=[1,kac,Math.ceil(kac/2),2].map(n=>sira.map(i=>n===1?[0,i]:[i%n,i/n|0])),[ax,ay]=kafes('u:elma:0',0,1224-ox,1324-oy);
 for(let u=GX+Math.round((ax-GX)%KR);u<SAG(f)-20;u+=KR)for(let v=GY+Math.round((ay-GY)%KR);v<2140;v+=KR)N.push([Math.hypot(Math.max(0,ax-u)*3+Math.max(0,u-ax-600),v-ay)+Math.max(0,ay-v)*2+Math.abs(u-ax)*.02,u,v]);N.sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]);
 for(const g of G1){let r=null;const W=(x,y)=>V(x,y)&&L.every(o=>Math.abs(o.x-x)>=TK||Math.abs(o.y-y)>=KR);ara:for(const[,u,v]of N)for(const s of S1)if(s.every(([a,b])=>W(u+a*72,v+b*72))){r=s.map(([a,b],i)=>yap(`u:${g}:${i}`,u+a*72,v+b*72));break ara}if(!r)return null;L.push(...r)}
 return L}
/* bahçeyi yerleştirir: yalnız ağaçlar ve ağaçların altında kalan süsler yer değiştirir, sökülen yol parçaları depoya girer */
function bahceDuz(f){const agac=o=>/^u:/.test(o.k),G2=[];
 // güneydeki binalar da kendi sıralarına döner
 for(const k of BSIRA2){if(gizli(k,f)||!f.yer[k])continue;if(bos(k,...P0(k),null,f,0,nesne(f).filter(o=>!agac(o)&&!o.d&&o.k!==k&&!(BSIRA2.includes(o.k)&&f.yer[o.k])))){delete f.yer[k];G2.push(yap(k,...P0(k)))}}
 const H=nesne(f).filter(o=>!agac(o)),D=H.filter(o=>!o.d),L=bahceBes(f,D);if(!L)return false;for(const k in f.yer)if(k.startsWith('u:'))delete f.yer[k];
 const var1=new Set(nesne(f).filter(agac).map(o=>o.k));for(const o of L)if(var1.has(o.k))yerYaz(f,o);const sus=[],T=[...D,...L];for(const o of H)if(o.d)([...L,...G2].every(n=>aralik(n.x,n.y,n.i,o)>=-1)?T:sus).push(o);
 for(const o of sus)if(duzY(o.d.k)){f.decor=f.decor.filter(d=>d!==o.d);f.env[o.d.k]=(f.env[o.d.k]||0)+1}susKay(f,T,sus.filter(o=>!duzY(o.d.k)));return true}
/* yeni alınan ağaç kendi sütunundaki sırasına, olmazsa kardeşlerinin hemen yanına gelir */
function yanYer(f,g,n){const L=nesne(f),P=Array.from({length:n},(_,i)=>pos(`u:${g}:${i}`,f)),[a,b]=P,s=P[n-1],v=[b[0]-a[0],b[1]-a[1]],A=[sutunYer(f,g,n),[s[0]+v[0],s[1]+v[1]],[a[0]-v[0],a[1]-v[1]],...P.flatMap(([x,y])=>[[x+72,y],[x-72,y],[x,y+72],[x,y-72]])];
 for(const q of[1,0])for(const p of A)if((!q||ferah(...p,L))&&!yolda(p[0],p[1],24,YOLVAR)&&bos(`u:${g}:0`,...p,null,f,0,L))return p;return ekAgacYer(f,`u:${g}:${n}`)}
/* ağaçları bahçedeki yerlerine koyar. D: kıpırdamayacak nesneler. Yeri dolu olan üçlü boş sıraya, o da yoksa en yakın yere geçer; tam: hepsi bahçeye sığmalı */
function bahceDiz(f,D,tam){const L=[],dolu=new Set(),kalan=[],G1=AGACLAR().filter(g=>!gizli(`u:${g}:0`,f)),uc=(g,x,y)=>[0,1,2].map(i=>yap(`u:${g}:${i}`,x+i*72,y)),olur=(P,D)=>P.every(o=>bos(o.k,o.x,o.y,null,f,0,D)),[,,ox,oy]=iz('u:elma:0');
 for(const g of G1){const P=uc(g,...P0(`u:${g}:0`));if(olur(P,D)){L.push(...P);dolu.add(AGSIRA.indexOf(g))}else kalan.push(g)}
 for(const g of kalan){const j=BAHCE.findIndex((b,j)=>!dolu.has(j)&&(j>=ESKI_AG||G1.includes(AGSIRA[j]))&&olur(uc(g,b[0]-ox,b[1]-oy),D));if(j>=0){dolu.add(j);L.push(...uc(g,BAHCE[j][0]-ox,BAHCE[j][1]-oy));continue}
  if(tam)return null;const H=[...D,...L];let m=1e9,r=null;const[a,b]=kafes('u:elma:0',0,1464,1420);for(let u=a-50*KR;u<SAG(f)-60;u+=KR)for(let v=b-40*KR;v<2140;v+=KR){const d=Math.hypot(u-a,v-b);if(d>=m-.01)continue;const P=uc(g,u,v);if(olur(P,H)){m=d;r=P}}
  if(r)L.push(...r);else for(let i=0;i<3;i++){const k=`u:${g}:${i}`,q=enBos(k,0,1464,1420,f,[...D,...L]);L.push(yap(k,...(q||P0(k))))}}
 return L}
/* altta kalan süsler en yakın boş kareye geçer, hiç yer yoksa depoya */
function susKay(f,D,sus){for(const o of sus){const b=enBos('d',o.d.k,o.x,o.y,f,D);if(b){[o.d.x,o.d.y]=b;D.push({...o,x:b[0],y:b[1]})}else{f.decor=f.decor.filter(d=>d!==o.d);f.env[o.d.k]=(f.env[o.d.k]||0)+1}}}
/* 4. ve sonraki ağaçların yeri hep açıkça yazılır: yazılı değilse ağaç kendi sütununa konur */
const yerYaz=(f,o)=>{const p=P0(o.k);if(p[0]===o.x&&p[1]===o.y&&!/^u:\w+:[3-9]/.test(o.k))delete f.yer[o.k];else f.yer[o.k]=[o.x,o.y]};
/* meyve bahçesine ve çiftlikteki restorana geçiş: her çiftlikte bir kez. Tarlalar ve binalar yerinde kalır; aynı kayıt her telefonda aynı sonucu verir. */
function bahceTasi(f){const agac=k=>/^u:/.test(k),agil=k=>/^p:/.test(k);for(const k in f.yer)if(agac(k)||k==='restoran')delete f.yer[k];
 const H=nesne(f).filter(o=>!agac(o.k)&&o.k!=='restoran'),sabit=H.filter(o=>!o.d&&!agil(o.k)),agaclar=bahceDiz(f,sabit),ileri=[];for(let i=f.land;i<NP;i++)ileri.push(yap('t:'+i,...pc0(i)));
 const engel=[...H,...agaclar],p=P0('restoran'),ceza=(x,y)=>engel.reduce((c,o)=>c+(TMI(o.k)&&y>o.y&&y-o.y<140&&Math.abs(o.x-x)<120?60:0),0),r=bos('restoran',...p,null,f,0,H.filter(o=>!o.d).concat(agaclar))?p:enBos('restoran',0,...p,f,[...engel,...ileri],ceza)||enBos('restoran',0,...p,f,engel)||p,R=yap('restoran',...r);
 const yeni=[...agaclar,R],D=[...sabit,...yeni],sus=[],kay=[];for(const o of yeni)yerYaz(f,o);for(const o of H){if(!o.d&&!agil(o.k))continue;if(yeni.every(n=>aralik(n.x,n.y,n.i,o)>=-1))D.push(o);else(o.d?sus:kay).push(o)}
 for(const o of kay){const b=enBos(o.k,0,o.x,o.y,f,[...D,...ileri])||enBos(o.k,0,o.x,o.y,f,D);if(b){f.yer[o.k]=b;D.push(yap(o.k,...b))}}susKay(f,D,sus)}

/* 31 Aralık 2026 düzeni, her çiftlikte bir kez: ambar evin eski yerine geçer, ev (mutfak) atölyelerin yanına gelir, atölyeler açılış sırasıyla dizilir.
   Yeni yerde duran ne varsa en yakın boş yere kayar, süs sığmazsa depoya girer. Aynı kayıt her telefonda aynı sonucu verir. */
function binaDiz(f){const ON=['ambar',...BSIRA];for(const k of ON)delete f.yer[k];const H=nesne(f),D=[],kay=[],sus=[],ileri=[],oncelik=o=>ON.includes(o.k)?0:TMI(o.k)?1:f.yer[o.k]?2:3;for(let i=f.land;i<NP;i++)ileri.push(yap('t:'+i,...pc0(i)));
 // atölyenin arkasında kalana dokunmak zordur: o da kayar
 const arka=(x,y,w)=>D.some(n=>ON.includes(n.k)&&Math.abs(n.x+n.i[2]-x)<n.i[0]+w*.5&&n.y+n.i[3]>y&&n.y+n.i[3]-y<120);
 for(const o of H.filter(o=>!o.d).sort((a,b)=>oncelik(a)-oncelik(b)))(bos(o.k,o.x,o.y,null,f,0,D)&&!(o.k[0]!=='u'&&!ON.includes(o.k)&&arka(o.x+o.i[2],o.y+o.i[3],o.i[0]))?D:kay).push(o);
 const ceza=(x,y)=>(yolda(x,y,40,YOLVAR)?400:0)+(arka(x,y,40)?400:0),sD=H.filter(o=>o.d&&!duzY(o.d.k));
 for(const o of kay){const b=enBos(o.k,0,o.x,o.y,f,[...D,...kay.filter(q=>q!==o&&!D.some(z=>z.k===q.k)),...ileri,...sD],ceza)||enBos(o.k,0,o.x,o.y,f,D);if(b){const n=yap(o.k,...b);yerYaz(f,n);D.push(n)}}
 // güneydeki yeni atölyeler kendi yerlerini aralarında sıraya göre paylaşır
 const G=D.filter(o=>BSIRA2.includes(o.k)),Y=G.map(o=>[o.x,o.y]).sort((a,b)=>a[1]-b[1]||a[0]-b[0]);G.sort((a,b)=>BSIRA2.indexOf(a.k)-BSIRA2.indexOf(b.k)).forEach((o,i)=>{[o.x,o.y]=Y[i];yerYaz(f,o)});
 for(const o of H)if(o.d)(D.every(n=>n.d||aralik(n.x,n.y,n.i,o)>=-1)?D:sus).push(o);susKay(f,D,sus)}

/* ---- derleme: tarlalar ve binalar yerinde kalır; ağaçlar gölün sağındaki bahçede, ağıllar bir arada düz sıraya girer.
   Rastgelelik yok: aynı çiftlik her telefonda aynı biçimde derlenir. ---- */
const AGACLAR=()=>Object.keys(GR).filter(g=>GR[g].at).sort((a,b)=>(a==='ari')-(b==='ari')||GR[a].lv-GR[b].lv),AGILLAR=()=>Object.keys(GR).filter(g=>GR[g].pen).sort((a,b)=>GR[a].lv-GR[b].lv);
const YOLVAR={set:{yol:1},ar:{guney:1}},TMI=k=>k[0]==='t'&&k[1]===':',BOYU=k=>k[0]==='u'?84:k[0]==='b'||k==='ev'||k==='ambar'||k==='restoran'?120:TMI(k)?0:k[0]==='p'&&k[1]===':'?30:64;
const yap=(k,x,y,dk)=>({k,x,y,i:iz(k,dk)});
function tertiple(f){const tasinir=k=>/^[pu]:/.test(k),L=nesne(f),sabit=L.filter(o=>!o.d&&!tasinir(o.k)),sus=L.filter(o=>o.d);
 // ileride açılacak tarlaların ve binaların yeri de mümkünse boş bırakılır
 const ileri=[];for(let i=f.land;i<NP;i++)ileri.push(yap('t:'+i,...pc0(i)));for(const k of YENI_YER)if(k[0]==='b'&&gizli(k,f))ileri.push(yap(k,...P0(k)));
 const AG1=AGACLAR().filter(g=>!gizli(`u:${g}:0`,f)).flatMap(g=>[0,1,2].map(i=>`u:${g}:${i}`)),AL=AGILLAR().map(g=>'p:'+g).filter(k=>!gizli(k,f)),AB=AL.length>6?[6,5,4,3].map(n=>[n,Math.ceil(AL.length/n)]):[[3,2],[2,3],[6,1]];
 /* n parçayı sutun x satır dizer; en az bina, tarla ve süs örten, eski yerine en yakın köşeyi bulur */
 const diz=(K,bicim,ex,ey,D)=>{const m={},ornek=K[0],I=iz(ornek),[w,h,ox,oy]=I,agil=w>40,X0=u=>GX+u*KR+w-ox,Y0=v=>GY+v*KR+h-oy,V=(u,v)=>m[u*256+v]??=bos(ornek,X0(u),Y0(v),null,f,0,D)?1:0;
  let mx=0,my=0;if(!agil){mx=1536;my=1432}else for(const k of K){const[x,y]=pos(k,f);mx+=x/K.length;my+=y/K.length}
  let en=1e9,sonuc=null;for(const[st,sr]of bicim){const A=[];for(let v=0;v<71;v++)for(let u=0;u<Math.ceil((SAG(f)-GX)/KR);u++)A.push([Math.hypot(X0(u)+(st-1)*ex*KR/2-mx,(Y0(v)+(sr-1)*ey*KR/2-my)*1.2)*(agil?.25:1),u,v]);A.sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]);
   ara:for(const[d,u,v]of A){if(d>=en)break;const P=[];for(let i=0;i<K.length;i++){const a=u+i%st*ex,b=v+(i/st|0)*ey;if(!V(a,b))continue ara;P.push([X0(a),Y0(b)])}
    let c=d;for(const[x,y]of P){for(const[a,b]of agil?[[0,0],[-1,0],[1,0],[-.5,0],[.5,0],[0,-1],[0,1],[-1,-1],[1,1]]:[[0,0]])if(yolda(x+a*w,y+b*h,24,YOLVAR))c+=30;if(!agil&&(Math.abs(x-1010)<215&&y>1408&&y<1408+170||Math.abs(x-880)<80&&y>1340&&y<1480))c+=60;for(const o of sus)if(aralik(x,y,I,o)<0)c+=30;
     for(const o of D){const t=TMI(o.k),dy=o.y+o.i[3]-y-oy;if(agil&&aralik(x,y,I,o)<20)c+=t?25:45;const H=dy>0?BOYU(o.k):BOYU(ornek),yan=Math.abs(o.x+o.i[2]-x-ox)<(dy>0?o.i[0]+w*.4:Math.max(w,30)+o.i[0]*.6);if(H&&yan&&Math.abs(dy)>4&&Math.abs(dy)-o.i[1]*(dy<0?1:0)<H*.85)c+=t?40:45}if(c>=en)continue ara}
    en=c;sonuc=P}}
  return sonuc&&sonuc.map((p,i)=>yap(K[i],...p))};
 let yeni=null;for(const ek of[ileri,[]]){const D=[...sabit,...ek],c=bahceBes(f,D,1)||bahceDiz(f,D,1),e=c&&diz(AL,AB,7,5,[...D,...c]);if(e){yeni=[...e,...c];break}}
 if(!yeni)for(const ek of[ileri,[]]){const D=[...sabit,...ek],a=diz(AL,AB,7,5,D);if(!a)continue;const D2=[...D,...a],b=diz(AG1,[[6,5],[3,10],[9,4]],3,3,D2)||diz(AG1,[[6,5],[3,10],[9,4]],3,2,D2);if(b){yeni=[...a,...b];break}}
 // tek parça sığmazsa ağıllar tek tek, ağaçlar üçerli sıralar hâlinde
 if(!yeni){const D=[...sabit];yeni=[];for(const K of[...AL.map(k=>[k]),...AGACLAR().filter(g=>!gizli(`u:${g}:0`,f)).map(g=>[0,1,2].map(i=>`u:${g}:${i}`))]){const r=diz(K,[[K.length,1]],3,3,D);if(!r)return false;D.push(...r);yeni.push(...r)}}
 for(const k of ekAdlar(f)){if(yeni.some(o=>o.k===k))continue;const p=P0(k),D=[...sabit,...yeni],b=bos(k,...p,null,f,0,[...D,...ileri])?p:enBos(k,0,...p,f,[...D,...ileri])||enBos(k,0,...p,f,D);if(!b)return false;yeni.push(yap(k,...b))}
 const var1=new Set(L.map(o=>o.k));for(const o of yeni)if(var1.has(o.k))yerYaz(f,o);
 const kalan=[],D=[...sabit,...yeni];for(const o of sus)(yeni.every(n=>aralik(n.x,n.y,n.i,o)>=-1)?D:kalan).push(o);
 susKay(f,D,kalan);return true}

/* ---- eski eğik (baklava) yerleşimden karelere geçiş: her çiftlikte bir kez, kayıt okunurken ----
   Hiç taşınmamış olanlar yeni hazır yerine, taşınmış olanlar eski yerinin en yakınındaki kareye gelir.
   Yan yana tarlalar yan yana kalır. data.js'teki at ve pen eski yerlerdir. */
function kareyeTasi(f){const E=f.yer,sus=f.decor,L=[],K=nesne({...f,yer:{},decor:[]}).map(o=>o.k);f.yer={};f.decor=[];
 const koyL=(k,x,y)=>{L.push(yap(k,x,y));const p=P0(k);if(p[0]!==x||p[1]!==y)f.yer[k]=[x,y]},yakin=(k,x,y)=>{if(bos(k,x,y,null,f,0,L)&&kafes(k,0,x,y).join()===[x,y].join())return koyL(k,x,y);const b=enBos(k,0,x,y,f,L);koyL(k,...(b||P0(k)))};
 const sira=AGACLAR().filter(g=>{const q=[0,1,2].map(i=>E[`u:${g}:${i}`]);return q[0]&&q[1]&&q[2]&&q[0][1]===q[1][1]&&q[1][1]===q[2][1]}).length,topla=!f.dz||sira>=6,agac=k=>/^[pu]:/.test(k);
 for(const k of K)if(!E[k]&&!(topla&&agac(k)))koyL(k,...P0(k));
 // taşınmış tarlalar: eski kafesteki komşuluk (i sütun, j satır) düz sütun ve satıra çevrilir
 const M=K.filter(k=>TMI(k)&&E[k]).map(k=>{const[x,y]=E[k],a=(x-721)/42,b=(y-760)/22-1;return{k,x,y,i:Math.round((a+b)/2),j:Math.round((b-a)/2)}}),sabit=new Set();for(let n=0;n<Math.min(f.land,NP1);n++)if(!E['t:'+n])sabit.add(n%4+','+(n/4|0));
 const kom=(p,q)=>Math.abs(p.i-q.i)+Math.abs(p.j-q.j)===1,kalan=new Set(M);for(const m of M){if(!kalan.has(m))continue;const C=[m];kalan.delete(m);for(const p of C)for(const q of kalan)if(kom(p,q)){C.push(q);kalan.delete(q)}
  if(C.some(p=>[[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>sabit.has(p.i+a+','+(p.j+b)))))  {for(const p of C)yakin(p.k,648+p.i*TK,736+p.j*TK);continue}
  const n=C.length,ort=q=>C.reduce((s,p)=>s+p[q],0)/n,ox=ort('x')-ort('i')*TK,oy=ort('y')-ort('j')*TK,[bx,by]=kafes('t:0',0,ox+C[0].i*TK,oy+C[0].j*TK),dx=bx-C[0].i*TK,dy=by-C[0].j*TK;let en=1e9,b=null;
  for(let u=-20;u<=20;u++)for(let v=-20;v<=20;v++){const d=Math.hypot(u,v);if(d<en&&C.every(p=>bos(p.k,dx+(p.i+0)*TK+u*KR,dy+p.j*TK+v*KR,null,f,0,L))){en=d;b=[u,v]}}
  for(const p of C)b?koyL(p.k,dx+p.i*TK+b[0]*KR,dy+p.j*TK+b[1]*KR):yakin(p.k,p.x,p.y)}
 for(const k of K)if(E[k]&&!TMI(k)&&!agac(k))yakin(k,...E[k]);
 if(topla){for(const k in E)if(agac(k))f.yer[k]=E[k];if(!tertiple(f)){for(const k of K)if(agac(k)){delete f.yer[k];yakin(k,...(E[k]||P0(k)))}}}
 else for(const k of[...K.filter(k=>k[0]==='p'),...K.filter(k=>k[0]==='u')])if(E[k])yakin(k,...E[k]);
 const D=nesne(f);for(const d of[...sus].sort((a,b)=>duzY(b.k)-duzY(a.k))){const b=enBos('d',d.k,d.x,d.y,f,D);if(b){[d.x,d.y]=b;D.push({...yap('d',...b,d.k),d})}else{d.sil=1;f.env[d.k]=(f.env[d.k]||0)+1}}
 f.decor=sus.filter(d=>!d.sil);f.dz=1}
/* Sonradan eklenen bina, ağaç, kuyu ve deponun hazır yeri doluysa ya da arazisi kapalıysa en yakın boş kareyi seçer. Aynı kayıt her telefonda aynı yeri verir. */
function yeniYer(f,ilk){let d=0;for(const k of YENI_YER){const bek=yerYok(k,f);if(k[0]==='p'&&!sahipMi(k,f)||f.lv<yeniLv(k)&&!sahipMi(k,f)||f.yer[k]&&!bek&&yeniLv(k)!==ilk)continue;
  const p=!bek&&f.yer[k]||P0(k),L=nesne(f).filter(o=>o.k!==k);if(!bek&&bos(k,...p,null,f,0,L))continue;
  // üç ağacın yeri yan yana aranır ki yeni cins bir arada dursun
  if(k[0]==='u'&&k.endsWith(':0')&&yeniLv(k)>YENI_LV&&!sahipMi(k,f)){const u=sutunAc(f,k.slice(2,-2),L)||ucYer(f,k.slice(2,-2),L);if(u){for(const o of u)yerYaz(f,o);d=1;continue}}
  const b=enBos(k,0,...p,f,L);if(b){yerYaz(f,yap(k,...b));d=1}else if(!sahipMi(k,f)&&!bek){f.yer[k]=[0,0];d=1}else if(bek&&sahipMi(k,f)){delete f.yer[k];d=1}}return d}
/* ilk hayvanı alınan yeni ağılı kurar: hazır yeri doluysa en yakın boş kareye. Yer yoksa 0. */
function agilYer(f,g){const k='p:'+g,p=!yerYok(k,f)&&f.yer[k]||P0(k),L=nesne(f).filter(o=>o.k!==k);if(bos(k,...p,null,f,0,L)){if(yerYok(k,f))delete f.yer[k];return 1}const b=enBos(k,0,...p,f,L);if(!b)return 0;yerYaz(f,yap(k,...b));return 1}
/* yeni cinsin sütunu: bahçe neredeyse onun devamında, sekiz yeri de boşsa */
function sutunAc(f,g,L0){const L=L0.filter(o=>!o.k.startsWith(`u:${g}:`)),[,,ox,oy]=iz('u:elma:0'),[x,y]=pos('u:elma:0',f),a=duzYer('elma',0),P=Array.from({length:BAHCE_N},(_,i)=>{const b=duzYer(g,i);return[x+b[0]-a[0],y+b[1]-a[1]]});
 return P.every(([x,y])=>bos(`u:${g}:0`,x,y,null,f,0,L)&&!yolda(x+ox,y+oy,24,YOLVAR))?P.slice(0,3).map((q,i)=>yap(`u:${g}:${i}`,...q)):null}
/* en yakın boş sıra: önce sekizi de sığan, dalları ferah bir sütun ya da sıra; yoksa altısı, o da yoksa üçü sığan */
function ucYer(f,g,L0){const L=L0.filter(o=>!o.k.startsWith(`u:${g}:`)),k=`u:${g}:0`,m={},F={},[,,ox,oy]=iz(k),V=(x,y)=>m[x*4096+y]??=bos(k,x,y,null,f,0,L)&&!yolda(x+ox,y+oy,24,YOLVAR)?1:0,/* ötekilerin henüz alınmamış ağaçlarının yeri de dolu sayılır */L2=[...L,...AGSIRA.filter(q=>q!==g&&!gizli(`u:${q}:0`,f)).flatMap(q=>Array.from({length:BAHCE_N},(_,i)=>{const[x,y]=sutunYer(f,q,i);return{k:`u:${q}:${i}`,x,y}}))],Fr=(x,y)=>F[x*4096+y]??=ferah(x,y,L2)?1:0,[a,b]=P0(k);
 for(const[n,q]of[[BAHCE_N,1],[6,1],[3,1],[3,0]]){let en=1e9,r=null;for(let x=a-Math.floor((a-GX)/KR)*KR;x<SAG(f);x+=KR)for(let y=b-Math.floor((b-GY)/KR)*KR;y<2140;y+=KR){const u=Math.hypot(x-a,y-b);if(u>=en-.01||!V(x,y))continue;
   for(const[p,t]of[[0,72],[72,0]]){let i=0;while(i<n&&V(x+i*p,y+i*t)&&(!q||Fr(x+i*p,y+i*t)))i++;if(i===n){en=u;r=[0,1,2].map(i=>yap(`u:${g}:${i}`,x+i*p,y+i*t));break}}}
  if(r)return r}return null}
/* 4. ve 5. ağaçlar: kendi yeri boşsa orası, değilse en yakın boş kare. İki telefon aynı anda alınca üst üste gelenler de burada ayrılır; aynı kayıt her telefonda aynı sonucu verir. */
const ekAdlar=f=>Object.keys(GR).filter(g=>GR[g].at).flatMap(g=>Array.from({length:Math.max(0,(f.an[g]?.length||0)-3)},(_,i)=>`u:${g}:${i+3}`));
function ekAgacYer(f,k,D){const L=D||nesne(f).filter(o=>o.k!==k),[,g,i]=k.split(':'),p=f.yer[k]||P0(k);for(const q of[f.yer[k],sutunYer(f,g,+i),p])if(q&&bos(k,...q,null,f,0,L))return q;return enBos(k,0,...p,f,L)}
function ekAgaclar(f){for(const k of ekAdlar(f)){const b=ekAgacYer(f,k);if(b)yerYaz(f,yap(k,...b))}}
/* sonradan gelen kuyu, depo ve gübrelik: kuyu ile depo yan yana, tarlaların önünü kapatmadan */
function suYer(f){const SR=['kuyu','depo','b:gubrelik'];for(const k of SR){if(f.yer[k])continue;const L=nesne(f).filter(o=>o.k!==k&&!(SR.indexOf(o.k)>SR.indexOf(k)&&!f.yer[o.k]));if(bos(k,...P0(k),null,f,0,L))continue;const p=k==='depo'&&f.yer.kuyu?[f.yer.kuyu[0]+72,f.yer.kuyu[1]]:P0(k),T=[];for(let i=f.land;i<NP;i++)T.push(yap('t:'+i,...pc0(i)));
 for(const D of[[...L,...T],L]){const b=enBos(k,0,...p,f,D,(x,y)=>D.reduce((c,o)=>c+(TMI(o.k)&&y>o.y&&y-o.y<110&&Math.abs(o.x-x)<62?60:0),0));if(b){f.yer[k]=b;break}}}}

