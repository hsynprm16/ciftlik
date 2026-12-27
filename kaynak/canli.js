/* ---------- Canlılık: kuşlar, balıklar, uçuşan yapraklar, parıltılar ----------
   Kayda dokunmaz, yalnız çizer. Hepsi zamandan hesaplanır, saklanan bir durum yoktur. */
const kiv=(x,y,z,c='#fff')=>{X.fillStyle=c;X.beginPath();X.moveTo(x,y-z);X.quadraticCurveTo(x,y,x+z*.75,y);X.quadraticCurveTo(x,y,x,y+z);X.quadraticCurveTo(x,y,x-z*.75,y);X.quadraticCurveTo(x,y,x,y-z);X.fill()};
const mevsim=()=>KIS?'kis':[3,4,5].includes(ay())?'bahar':[9,10,11].includes(ay())?'guz':'yaz';
/* pseudo rastgele: aynı i her karede aynı sayıyı verir */
const ras=(i,k=1)=>{const v=Math.sin(i*127.1+k*311.7)*43758.5453;return v-Math.floor(v)};
/* zeminin hemen üstü: kar ışıltısı, gölde zıplayan balık */
function canliZemin(t,x0,y0,x1,y1){
 if(KIS&&nightF()<.6)for(let i=0;i<46;i++){const a=Math.sin(t*(1.1+ras(i)*.9)+i*2.3);if(a<.62)continue;const w=x1-x0,h=y1-y0,x=x0+((ras(i,2)*W-x0)%w+w)%w,y=y0+((ras(i,3)*H-y0)%h+h)%h;if(y<350)continue;X.globalAlpha=(a-.62)*2.2;kiv(x,y,3+ras(i,4)*4)}
 X.globalAlpha=1;
 if(y1>1300&&y0<1520){const T=7,n=Math.floor(t/T),f=(t%T)/1.1,bx=960+ras(n)*110,by=1392+ras(n,2)*34,d=ras(n,3)<.5?1:-1;
  if(f<1){const x=bx+d*(f-.5)*46,y=by-Math.sin(f*Math.PI)*34;X.save();X.translate(x,y);X.scale(d,1);X.rotate((f-.5)*2.1);X.fillStyle=['#ff9a3c','#8fb4c8','#ffcf5a'][n%3];X.beginPath();X.ellipse(0,0,8,3.8,0,0,TAU);X.fill();X.beginPath();X.moveTo(-6,0);X.lineTo(-12,-4.5);X.lineTo(-12,4.5);X.fill();X.fillStyle='#ffffffb0';X.beginPath();X.ellipse(1,1.4,5,1.5,0,0,TAU);X.fill();X.fillStyle='#22303a';X.beginPath();X.arc(5,-1,.9,0,TAU);X.fill();X.restore()}
  for(const[z,x]of[[0,bx-d*23],[1,bx+d*23]]){const s=(t%T)/1.1-z;if(s<0||s>1)continue;X.strokeStyle=`rgba(255,255,255,${.8*(1-s)})`;X.lineWidth=1.8;X.beginPath();X.ellipse(x,by,3+s*20,(3+s*20)*.4,0,0,TAU);X.stroke();X.fillStyle=`rgba(255,255,255,${.9*(1-s)})`;for(let i=-2;i<3;i++){X.beginPath();X.arc(x+i*(3+s*6),by-Math.sin(Math.min(1,s*1.4)*Math.PI)*(12-Math.abs(i)*3),1.5,0,TAU);X.fill()}}}}
/* kuş sürüsü: V biçiminde geçer, gölgesi yere düşer */
function kuslar(t,w,y0,y1){const T=46,n=Math.floor(t/T),f=(t%T)/20;if(f>1)return;const d=ras(n)<.5?1:-1,y=y0+ras(n,2)*(y1-y0),x=d>0?-160+f*(w+320):w+160-f*(w+320);
 for(let i=0;i<5;i++){const s=(i+1>>1)*(i%2?1:-1),kx=x-d*Math.abs(s)*24,ky=y+s*15+Math.sin(t*1.3+i)*4,k=Math.sin(t*9+i*1.1)*5;X.fillStyle='rgba(20,50,40,.10)';X.beginPath();X.ellipse(kx+46,ky+120,8,2.6,0,0,TAU);X.fill();X.strokeStyle=KIS?'#4a5a68':'#fff';X.lineWidth=2.6;X.lineCap='round';X.lineJoin='round';X.beginPath();X.moveTo(kx-9,ky-k);X.quadraticCurveTo(kx-4,ky-3-k*.3,kx,ky);X.quadraticCurveTo(kx+4,ky-3-k*.3,kx+9,ky-k);X.stroke()}}
/* mevsimin uçuşanları: baharda çiçek yaprağı, güzün yaprak, yazın polen. Görünen alana göre yayılır */
function ucusan(t,x0,y0){const m=mevsim();if(m==='kis')return;const w=vw/Z,h=vh/Z,u=1/Math.max(.6,Math.min(1.5,Z)),n=m==='yaz'?16:22,C={bahar:['#ffc2d6','#ffe3ec','#ff9fbe'],guz:['#e8862e','#d8542f','#f2b632'],yaz:['#fff6c8','#ffffff','#ffe89a']}[m];
 for(let i=0;i<n;i++){const v=m==='yaz'?5+ras(i)*7:20+ras(i)*18,x=x0+((ras(i,2)*w*3+t*(m==='yaz'?6:15)*(.6+ras(i,3))+Math.sin(t*.8+i)*24-x0)%w+w)%w,y=y0+((ras(i,4)*h*3+(m==='yaz'?-1:1)*t*v-y0)%h+h)%h;X.fillStyle=C[i%3];
  if(m==='yaz'){X.globalAlpha=.35+.4*Math.sin(t*1.4+i)**2;X.beginPath();X.arc(x,y,(1.1+ras(i,5)*1.2)*u,0,TAU);X.fill()}else{X.globalAlpha=.9;X.save();X.translate(x,y);X.rotate(t*(.8+ras(i,5))+i);X.scale(u,u*(.45+.55*Math.abs(Math.sin(t*1.7+i))));X.beginPath();X.ellipse(0,0,m==='guz'?5.4:4,m==='guz'?3:2.6,0,0,TAU);X.fill();X.restore()}}X.globalAlpha=1}
/* olgun ürünlerin ve seviye hatıralarının üstündeki parıltı */
function isilti(t,gor){const T=now();for(let i=0;i<S.land;i++){const p=S.plots[i];if(!p||T<p.e)continue;const[x,y]=pc(i);if(!gor(x,y))continue;const a=Math.sin(t*2.1+i*1.7);if(a>.45){X.globalAlpha=(a-.45)*1.7;kiv(x+(ras(i)-.5)*30,y-14-ras(i,2)*20,6,'#fff6c0')}}
 for(const d of S.decor)if(d.k[0]==='s'&&d.k[1]==='_'&&gor(d.x,d.y,90))for(let i=0;i<3;i++){const a=Math.sin(t*1.8+i*2.1+d.x);if(a>.35){X.globalAlpha=(a-.35)*1.5;kiv(d.x+(ras(i,d.k.length)-.5)*60,d.y-22-ras(i,3)*64,6.5,'#fffbe0')}}X.globalAlpha=1}
function canliUst(t,x0,y0,gor,nF,hv){if(nF<.7){isilti(t,gor);if(!hv)kuslar(t,W,420,1500)}if(nF<.5&&!hv)ucusan(t,x0,y0)}
