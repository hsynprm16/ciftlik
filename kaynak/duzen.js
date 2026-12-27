/* ---------- Küçük kareler ve çiftliği derleme ----------
   Kareler tarlanın dörtte biridir (yarı genişlik 21, yarı yükseklik 11) ve tarla çizgileriyle çakışır. */
const KRW=21,KRH=11,kareN=w=>Math.max(1,Math.ceil(w/KRW-.2));
/* ayak izinin ortasını karelere oturtur: tek sayılı izler kare ortasına, çiftler kare köşesine gelir */
function kafes(k,dk,x,y){if(k[0]==='t'&&k[1]===':'||duzY(dk))return izgara(x,y);const[w,ox,oy]=iz(k,dk),t=kareN(w)%2*KRW,a=(x+ox-FX-t)/KRW,b=(y+oy-FY)/KRH,i=Math.round((a+b)/2),j=Math.round((b-a)/2);return[FX+t+(i-j)*KRW-ox,FY+(i+j)*KRH-oy]}
/* parmağın altındaki kare doluysa en yakın boş kareler */
function yakinKare(k,dk,x,y,L,s=S,R=4){const[a,b]=kafes(k,dk,x,y);if(bos(k,a,b,null,s,dk,L))return[a,b,true];const q=k[0]==='t'&&k[1]===':'||duzY(dk)?2:1,C=[];for(let i=-R;i<=R;i++)for(let j=-R;j<=R;j++){const u=a+(i-j)*KRW*q,v=b+(i+j)*KRH*q;C.push([Math.hypot(u-x,(v-y)*1.9),u,v])}C.sort((p,r)=>p[0]-r[0]||p[1]-r[1]||p[2]-r[2]);for(const[d,u,v]of C)if(d<92*Math.max(1,R/4)&&v>300&&bos(k,u,v,null,s,dk,L))return[u,v,true];return[a,b,false]}
const baklava=(x,y,n)=>{X.moveTo(x,y-n*KRH);X.lineTo(x+n*KRW,y);X.lineTo(x,y+n*KRH);X.lineTo(x-n*KRW,y);X.closePath()};
/* açık arazinin üstündeki kareler; uzaktan bakınca yalnız tarla boyundakiler görünür */
function cizKareler(){const A=[BOLGE,...Object.keys(S.ar).map(k=>AR[k][3])],ad=Z<.62?2:1,x0=wx(0),x1=wx(vw),y0=wy(0),y1=wy(vh);X.save();X.beginPath();for(const q of A)X.rect(...q);X.clip();X.lineWidth=1.1/Z;
 for(const[yon,renk]of[[1,'rgba(255,255,255,.42)'],[-1,'rgba(255,255,255,.42)']]){X.strokeStyle=renk;X.beginPath();const c=(x,y)=>((x-FX)/KRW+yon*(y-FY)/KRH)/2,C=[c(x0,y0),c(x0,y1),c(x1,y0),c(x1,y1)],z=Math.ceil(Math.max(...C));for(let n=Math.floor(Math.min(...C)/ad)*ad;n<=z;n+=ad){const m=n+(ad===2?1:0),X1=y=>FX+KRW*(2*m-yon*(y-FY)/KRH);X.moveTo(X1(y0),y0);X.lineTo(X1(y1),y1)}X.stroke()}X.restore()}
function cizIz(x,y,k,dk,dolgu,cizgi){const[w,ox,oy]=iz(k,dk);X.beginPath();baklava(x+ox,y+oy,kareN(w));if(dolgu){X.fillStyle=dolgu;X.fill()}if(cizgi){X.strokeStyle=cizgi;X.lineWidth=2/Math.min(1,Z);X.stroke()}}

/* ---- geri alma: yerleşimin önceki hâlleri ---- */
let GERI=[];const yerHali=(s=S)=>JSON.stringify({y:s.yer,d:s.decor.map(d=>[d.i,d.k,d.x,d.y])});
function geriEkle(h){GERI.push(h);if(GERI.length>30)GERI.shift();geriDugme()}
function geriDugme(){const b=$('duzg');if(b)b.disabled=!GERI.length}
function geriAl(){const h=GERI.pop();geriDugme();if(!h)return;const o=JSON.parse(h);S.yer=o.y;for(const[i,k,x,y]of o.d){const d=S.decor.find(d=>d.i===i);if(d){d.x=x;d.y=y}else if(S.env[k]>0){if(!--S.env[k])delete S.env[k];S.decor.push({k,x,y,i})}}degisti();snd('ek');save();hud()}

/* ---- derleme: tarlalar ve binalar yerinde kalır; ağaçlar bir bahçede, ağıllar bir arada düz sıraya girer.
   Rastgelelik yok: aynı çiftlik her telefonda aynı biçimde derlenir. ---- */
const AGACLAR=()=>Object.keys(GR).filter(g=>GR[g].at).sort((a,b)=>(a==='ari')-(b==='ari')||GR[a].lv-GR[b].lv),AGILLAR=()=>Object.keys(GR).filter(g=>GR[g].pen).sort((a,b)=>GR[a].lv-GR[b].lv);
const YOLVAR={set:{yol:1}},BOYU=k=>k[0]==='u'?84:k[0]==='b'||k==='ev'||k==='ambar'?128:k[0]==='t'&&k[1]===':'?0:k[0]==='p'&&k[1]===':'?34:64;
function tertiple(f){const tasinir=k=>/^[pu]:/.test(k),L=nesne(f),sabit=L.filter(o=>!o.d&&!tasinir(o.k)),sus=L.filter(o=>o.d),yap=(k,x,y)=>({k,x,y,i:iz(k)}),yer={};
 // ileride açılacak tarlaların ve binaların yeri de mümkünse boş bırakılır
 const ileri=[];for(let i=f.land;i<NP;i++)ileri.push(yap('t:'+i,...pc0(i)));for(const k of YENI_YER)if(k[0]==='b'&&gizli(k,f))ileri.push(yap(k,...P0(k)));
 const AG1=AGACLAR().flatMap(g=>[0,1,2].map(i=>`u:${g}:${i}`)),AL=AGILLAR().map(g=>'p:'+g);
 /* n parçayı sutun x satır dizer; en az bina, tarla ve süs örten, eski yerine en yakın köşeyi bulur */
 const diz=(K,bicim,ex,ey,D)=>{const m={},ornek=K[0],[w,ox,oy]=iz(ornek),t=kareN(w)%2,V=(u,v)=>m[u*4096+v]??=bos(ornek,FX+u*KRW-ox,FY+v*KRH-oy,null,f,0,D)?1:0;
  let mx=0,my=0;for(const k of K){const[x,y]=pos(k,f);mx+=x/K.length;my+=y/K.length}
  let en=1e9,sonuc=null;for(const[st,sr]of bicim){const A=[];for(let v=-34;v<128;v++)for(let u=-24+((v+t+48)%2);u<114;u+=2){const x=FX+u*KRW+(st-1)*ex*KRW/2,y=FY+v*KRH+(sr-1)*ey*KRH/2;A.push([Math.hypot(x-mx,(y-my)*1.3)*(w>40?.25:1),u,v])}A.sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]);
   ara:for(const[d,u,v]of A){if(d>=en)break;const P=[];for(let i=0;i<K.length;i++){const a=u+i%st*ex,b=v+(i/st|0)*ey;if(!V(a,b))continue ara;P.push([FX+a*KRW-ox,FY+b*KRH-oy])}
    let c=d;for(const[x,y]of P){for(const[a,b]of w>40?[[0,0],[-.95,0],[.95,0],[-.5,0],[.5,0],[0,-.9],[0,.9]]:[[0,0]])if(yolda(x+a*w,y+b*w/2,30,YOLVAR))c+=30;if(w<40&&(Math.abs(x-1010)<215&&y>1408&&y<1408+170||Math.abs(x-880)<80&&y>1340&&y<1480))c+=60;for(const o of sus)if(Math.abs(x+ox-o.x-o.i[1])/(w+o.i[0])+Math.abs(y+oy-o.y-o.i[2])/((w+o.i[0])/2)<.98)c+=30;
     for(const o of D){if(w>40&&Math.abs(x+ox-o.x-o.i[1])/(w+o.i[0])+Math.abs(y+oy-o.y-o.i[2])/((w+o.i[0])/2)<1.4)c+=o.k[0]==='t'?25:45;const dy=o.y-y,h=dy>0?BOYU(o.k):BOYU(ornek);if(h&&Math.abs(dy)>4&&Math.abs(dy)<h*.85&&Math.abs(o.x-x)<(dy>0?o.i[0]*.85+w*.3:w+o.i[0]*.4))c+=o.k[0]==='t'?40:45}if(c>=en)continue ara}
    en=c;sonuc=P}}
  return sonuc&&sonuc.map((p,i)=>yap(K[i],Math.round(p[0]),Math.round(p[1])))};
 let yeni=null;for(const ek of[ileri,[]]){const D=[...sabit,...ek],a=diz(AL,[[3,2],[2,3],[6,1]],10,10,D);if(!a)continue;const D2=[...D,...a],b=diz(AG1,[[6,5],[3,10],[9,4]],4,6,D2)||diz(AG1,[[6,5],[3,10],[9,4]],4,4,D2);if(b){yeni=[...a,...b];break}}
 // tek parça sığmazsa ağıllar tek tek, ağaçlar üçerli sıralar hâlinde
 if(!yeni){const D=[...sabit];yeni=[];for(const K of[...AL.map(k=>[k]),...AGACLAR().map(g=>[0,1,2].map(i=>`u:${g}:${i}`))]){const r=diz(K,[[K.length,1]],4,4,D);if(!r)return false;D.push(...r);yeni.push(...r)}}
 for(const o of yeni)yer[o.k]=[o.x,o.y];Object.assign(f.yer,yer);
 // altta kalan süsler en yakın boş kareye geçer, hiç yer yoksa depoya
 const kalan=[],D=[...sabit,...yeni];for(const o of sus)(yeni.every(n=>Math.abs(n.x+n.i[1]-o.x-o.i[1])/(n.i[0]+o.i[0])+Math.abs(n.y+n.i[2]-o.y-o.i[2])/((n.i[0]+o.i[0])/2)>=.98)?D:kalan).push(o);
 for(const o of kalan){const[x,y,ok]=yakinKare('d',o.d.k,o.x,o.y,D,f,36);if(ok){o.d.x=x;o.d.y=y;D.push({...o,x,y})}else{f.decor=f.decor.filter(d=>d!==o.d);f.env[o.d.k]=(f.env[o.d.k]||0)+1}}
 return true}
function derle(){const h=yerHali();if(!tertiple(S))return bad('Bu kadar eşyaya yer yetmedi. Yeni bir arazi açıp tekrar dene.');degisti();if(yerHali()===h)return toast('Çiftliğin zaten derli toplu.');geriEkle(h);try{localStorage.setItem('ciftlik_yer',h)}catch{}snd('ok');flush();hud();const[x,y]=pos('u:zeytin:1');go(x,y+60,.7);return true}
/* güncellemeyle bir kez: ortak çiftlikte bağlantı kurulunca, hangi telefon önce açılırsa o derler */
let _dzT=0;setInterval(()=>{if(!S||S.dz||document.hidden||!evde()||_gec||mesgulMu()||uretBekle())return _dzT=0;if(ortakMi()?ortakDurum!=='bagli':ORTAK_DB&&ortakKimlik()&&ortakDurum!=='bos')return;if(++_dzT<3)return;S.dz=1;if(!derle())return save();setTimeout(()=>toast('Ağaçlar ve ağıllar sıraya girdi.'),900)},700);
try{const h=localStorage.getItem('ciftlik_yer');if(h)GERI.push(h)}catch{}
$('duzg').onclick=()=>{birak(1);geriAl()};$('duzd').onclick=()=>{birak(1);if(derle())toast('Derlendi. Beğenmezsen Geri al’a bas.')};
