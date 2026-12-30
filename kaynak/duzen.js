/* ---------- Taşıma ekranı: kareler, geri alma ve derleme düğmeleri ---------- */
/* açık arazinin üstündeki küçük kareler; uzaktan bakınca yalnız tarla boyundakiler görünür */
function cizKareler(){const A=[BOLGE,...Object.keys(S.ar).map(k=>AR[k][3])],a=Z<.5?TK:KR,x0=Math.max(GX,GX+Math.floor((wx(0)-GX)/a)*a),y0=Math.max(GY,GY+Math.floor((wy(0)-GY)/a)*a),x1=Math.min(W,wx(vw)),y1=Math.min(H,wy(vh));X.save();X.beginPath();for(const q of A)X.rect(...q);X.clip();X.lineWidth=1.1/Z;X.strokeStyle='rgba(255,255,255,.42)';X.beginPath();for(let x=x0;x<=x1;x+=a){X.moveTo(x,y0);X.lineTo(x,y1)}for(let y=y0;y<=y1;y+=a){X.moveTo(x0,y);X.lineTo(x1,y)}X.stroke();X.restore()}
function cizIz(x,y,k,dk,dolgu,cizgi){const[w,h,ox,oy]=iz(k,dk);X.beginPath();X.roundRect(x+ox-w,y+oy-h,2*w,2*h,4);if(dolgu){X.fillStyle=dolgu;X.fill()}if(cizgi){X.strokeStyle=cizgi;X.lineWidth=2/Math.min(1,Z);X.stroke()}}

/* ---- geri alma: yerleşimin önceki hâlleri ---- */
let GERI=[];const yerHali=(s=S)=>JSON.stringify({y:s.yer,d:s.decor.map(d=>[d.i,d.k,d.x,d.y])});
function geriEkle(h){GERI.push(h);if(GERI.length>30)GERI.shift();geriDugme()}
function geriDugme(){const b=$('duzg');if(b)b.disabled=!GERI.length}
function geriAl(){const h=GERI.pop();geriDugme();if(!h)return;const o=JSON.parse(h);S.yer=o.y;for(const[i,k,x,y]of o.d){const d=S.decor.find(d=>d.i===i);if(d){d.x=x;d.y=y}else if(S.env[k]>0){if(!--S.env[k])delete S.env[k];S.decor.push({k,x,y,i})}}degisti();snd('ek');save();hud()}

function derle(){const h=yerHali();if(!tertiple(S))return bad('Bu kadar eşyaya yer yetmedi. Yeni bir arazi açıp tekrar dene.');degisti();if(yerHali()===h)return toast('Çiftliğin zaten derli toplu.');geriEkle(h);try{localStorage.setItem('ciftlik_yer3',h)}catch{}snd('ok');flush();hud();const[x,y]=pos('u:seftali:1');go(x-80,y+40,Math.max(.7,zmin));return true}
try{const h=localStorage.getItem('ciftlik_yer3');if(h)GERI.push(h)}catch{}
$('duzg').onclick=()=>{birak(1);geriAl()};$('duzd').onclick=()=>{birak(1);if(derle())toast('Derlendi. Beğenmezsen Geri al’a bas.')};
