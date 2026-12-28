/* ---------- Kuyu ve su deposu ----------
   Ekinler depodaki suyla sulanır, her tarla 1 su. Kuyuya bir kez dokununca depo dolana kadar
   su saniyede bir kova gelir; susuz kalınca beklemek gerekir. Kuyu, çiftlikten çıkınca da çalışır. suSn: iki kova arasındaki süre. */
const suSn=()=>1,depoF=(s=S)=>SU_F[s.sd]||0,KOVA_SN=1,suKalan=()=>fmt(Math.max(0,suCap()-S.su)*suSn()*SN);let suCek=null;
function suYok(){if(suCek)return toast(`Depo boş. Kuyudan saniyede bir kova su geliyor, biraz bekle.`);bad('Depoda su kalmadı. Kuyuya dokunup su çek.');goK('kuyu',-40)}
/* n tarlalık su varsa düşer, kaç tarlaya yettiğini söyler */
const suHarca=n=>{const k=Math.min(n,S.su);S.su-=k;return k};
/* t: sıradaki suya kalan, k: kovanın çizimi, s: son su sesi */
const suBasla=()=>{suCek={t:0,k:0,s:-1}};
function kuyuCek(){if(suCek)return toast(`Depo doluyor: ${S.su}/${suCap()}, dolmasına ${suKalan()} var.`);if(S.su>=suCap())return toast(`Depo dolu: ${S.su} su var.`);suBasla();snd('kapi')}
/* bütün tarlaları tek düğmeyle sular: depodaki su yetmezse kuyudan gelen her su sıradaki tarlaya gider */
let suHep=false;const kuruT=()=>{const L=[];for(let i=0;i<S.land;i++){const p=S.plots[i];if(p&&!p.w&&!ripe(p))L.push(i)}return L};
function hepsiniSula(){const K=kuruT();if(!K.length){suHep=false;return 0}const n=suHarca(K.length);K.slice(0,n).forEach(islat);if(n&&!suCek)snd('su');suHep=n<K.length;return n}
function sulaBas(){if(!kuruT().length)return;const n=hepsiniSula(),k=kuruT().length;if(k&&!suCek)suBasla();toast(k?`${n?n+' tarla sulandı. ':''}Kuyudan su geliyor, kalan ${k} tarla sırayla sulanacak.`:`${n} tarla sulandı! Depoda ${S.su} su kaldı.`);dirty()}
let _slb='';function sulaDugme(){const n=evde()&&!duz&&!placing&&!foto&&$('seeds').hidden?kuruT().length:0,a=n+(suHep?'h':'');if(a===_slb)return;_slb=a;const b=$('sulab');b.hidden=!n;if(n)b.innerHTML=ic('su',34)+`<b>${suHep?'Sulanıyor':'Hepsini sula'}</b><s>${n}</s>`}
setInterval(()=>{if(S)sulaDugme()},250);$('sulab').onclick=sulaBas;
/* her adımda depoya tam 1 su girer */
function suAdim(dt){if(!suCek)return;const c=suCap();if(S.su>=c&&!suHep){suCek=null;return}suCek.t+=dt;suCek.k+=dt;if(suCek.t<suSn())return;suCek.t=0;
 if(S.su<c)S.su++;const ses=evde()&&(suCek.s<0||suCek.k-suCek.s>2.8);if(ses){suCek.s=suCek.k;snd('su')}if(evde()){const[x,y]=pos('depo');fly('su',1,x-8,y-96);if(ses){const[a,b]=pos('kuyu');drops(a,b+22)}}
 const h=suHep;if(h){hepsiniSula();if(!suHep&&!sheet)toast('Bütün tarlalar sulandı!')}if(S.su>=c&&!suHep){suCek=null;snd('ok');if(!sheet)toast(`Depo doldu: ${S.su} su.`)}h?dirty():save();if(sheet==='depo')render()}
function depoBuyut(){const f=depoF();if(!f||!pay(f))return;S.sd++;snd('lv');const[x,y]=pos('depo');for(let i=0;i<6;i++)puff(x-30+i*12,y-20,'#9fdcf0');toast(`Depon artık ${suCap()} su alıyor!`);dirty()}
const depoGor=(n=S.sd)=>[0,0,1,1,2,2][Math.min(5,n)];
/* çizimler: resimler inmezse sade biçimleri görünür */
MISC.kuyu=()=>{G.scale(1.3,1.3);DC.kuyu()};
for(const i of[0,1,2])MISC['depo'+i]=()=>{const h=[44,72,92][i],k=['#b57d44','#c08a50','#7fc4d6'][i];sh(34,11);if(i)RR('#8a5a34',-22,-26,44,24,4);RR(k,-29,-h,58,h-(i?22:2),10);for(const q of[.3,.7])RR('#48575e',-30,-h+(h-(i?22:2))*q,60,4,2);E(0,-h,29,11,i?'#d8344a':'#4bbcd8');if(i)P('#d8344a',`M-34 ${-h+2}L0 ${-h-22}L34 ${-h+2}Z`)};
MISC.kova=()=>{P('#b87a45','M-8 -12H8L6 0H-6Z');E(0,-12,8,3,'#5cc9e6')};
IC.b_kuyu=()=>{G.translate(0,26);G.scale(.7,.7);MISC.kuyu()};for(const i of[0,1,2])IC['b_depo'+i]=()=>{G.translate(0,26);G.scale(.6,.6);MISC['depo'+i]()};
function cizSu(add,ms,t){const[x,y]=pos('kuyu'),[a,b]=pos('depo');
 add(y,()=>{D(sprite('mkuyu',104,120,52,106,MISC.kuyu),x,y,zip('kuyu',ms));if(!suCek)return;const f=Math.sin(suCek.k/KOVA_SN%1*Math.PI),k=y-31+(1-f)*24;X.save();X.beginPath();X.rect(x-40,y-90,80,77);X.ellipse(x,y-13.4,22,11,0,0,TAU);X.clip();X.strokeStyle='#e3cda0';X.lineWidth=1.8;X.beginPath();X.moveTo(x,y-46);X.lineTo(x,k-12);X.stroke();D(sprite('mkova',30,36,15,28,MISC.kova),x,k);X.restore()},x);
 add(b,()=>D(sprite('mdepo'+depoGor(),104,150,52,136,MISC['depo'+depoGor()]),a,b,zip('depo',ms)),a)}
function suUst(t){const[x,y]=pos('kuyu'),[a,b]=pos('depo'),c=suCap(),w=56*Math.max(1,.75/Z),h=17*Math.max(1,.75/Z),o=Math.min(1,S.su/c),Y=b+17;X.fillStyle='#12393de0';X.beginPath();X.roundRect(a-w/2,Y-h/2,w,h,h/2);X.fill();if(o>0){X.save();X.beginPath();X.roundRect(a-w/2+2,Y-h/2+2,w-4,h-4,h/2);X.clip();X.fillStyle='#2f9fd8';X.fillRect(a-w/2+2,Y-h/2+2,(w-4)*o,h-4);X.restore()}X.font=`700 ${12*Math.max(1,.75/Z)}px "Baloo 2",sans-serif`;X.textAlign='center';X.textBaseline='middle';X.fillStyle='#fff';X.fillText(`${S.su}/${c}`,a,Y+1);if(!suCek&&S.su<c/4)bubble('su',x,y-88,t)}
const depoSatir=()=>`<div class="row">${ic('b_depo'+depoGor(S.sd+1),64)}<div><h3>Su deposunu büyüt</h3><small>${S.sd<SU_F.length?`${suCap()} yerine ${SU_K[S.sd+1]} su saklar.`:`${suCap()} su alıyor, en büyük hâli.`}</small></div>${depoF()?`<button class="go" data-a="depob">${price(depoF())}</button>`:'<button class="go" disabled>En büyük</button>'}</div>`;
const depoSayfa=()=>{const c=suCap(),d=S.su>=c;return`<div class="orta" style="margin-bottom:8px">${ic('b_depo'+depoGor(),110)}<h3>${S.su}/${c} su</h3></div><div class="bar su"><i style="width:${S.su/c*100}%"></i></div><p>Her tarla 1 su ister. Kuyuya bir kez dokun, saniyede bir kova su gelsin.${suCek&&!d?` Dolmasına <b>${suKalan()}</b> var.`:''}</p><div class="act"><button class="go t" data-a="cek" ${d||suCek?'disabled':''}>${d?'Depo dolu':suCek?'Su çekiliyor…':'Kuyudan doldur'}</button></div>${depoSatir()}`};
