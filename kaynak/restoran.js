/* ---------- Lokanta: raflara konan yiyecekler kendiliğinden satılır ----------
   Kurallar burada, sayfaya dokunmaz: adı F ile biten işlevler verilen kaydı (s) değiştirir, sonucu döndürür.
   Kayıt s.ks.rs: r raftakiler {i kimlik, k ürün, n konan, s konduğu an, d bir tanenin satış süresi, f fiyatı, al parası alınan sayı},
   esk son bitenler (iki telefonun kaydı birleşirken gerekir), g geliştirme kademeleri, hz tabelanın yükseldiği anlar.
   Satış kayda yazılmaz, geçen süreden hesaplanır; yalnız para alınınca al artar. */
const yemekMi=k=>/^(dondurma|kavundondurma|maras|vanilyadondurma)$/.test(k)||['firin','mutfak','tatlici','serbetci','kuruyemis','kahveci','pastane'].includes(RC[k]?.b)&&k!=='yem';
const RS_HAM=new Set(['havuc','domates','misir','cilek','kabak','patates','biber','karpuz','sogan','uzum','ahududu','enginar','patlican','kavun','yumurta','sut','kecisut','mandasut','bal','elma','zeytin','seftali','kiraz','nar','limon','ceviz','findik','incir','ayva','dut','badem']);
/* rafa konabilen: yemekler, reçel ve süthane ürünleri, meyve, sebze, balık */
const rafaGirer=k=>!!IT[k]&&(RS_HAM.has(k)||!!FISH[k]||yemekMi(k)||['recel','sut'].includes(RC[k]?.b));
const RS_KAT=1.3,RS_SAAT=150,RS_US=.85,RS_ESKN=30;
/* geliştirmeler: v her kademedeki değer, c bir sonraki kademenin fiyatı */
const RSG={
raf:{n:'Raflar',ik:'yg_dolap',v:[4,5,6,7,8,9,10],c:[3000,6000,11000,18000,26000,35000],oz:v=>`Aynı anda ${v} çeşit satılır.`,so:v=>`${v} raf`},
adet:{n:'Tepsiler',ik:'restoran',v:[10,15,20,30,40,50],c:[2500,5000,10000,18000,28000],oz:v=>`Her raf ${v} tane alır.`,so:v=>`${v} tane`},
hiz:{n:'Işıklı tabela',ik:'yg_tabela',v:[1,1.25,1.5,1.8,2.1,2.5],c:[4000,9000,17000,26000,38000],oz:v=>v>1?`Müşteriler yüzde ${Math.round(v*100-100)} daha sık uğrar.`:'Müşteriler daha sık uğrar, raflar çabuk satılır.',so:v=>`yüzde ${Math.round(v*100-100)} hızlı`}};
const rsKad=(k,s=S)=>k==='hiz'?s.ks.rs.hz.length:s.ks.rs.g[k]||0,rsVal=(k,s=S)=>RSG[k].v[Math.min(rsKad(k,s),RSG[k].c.length)];
const rsFiyat=(s,k)=>Math.max(1,Math.round(degeri(k)*RS_KAT*(1+aletKat('semaver',s)))),/* bir tanenin satış süresi: raf saatte 150 altın kazandırır; bir saatten uzun sürecek pahalı ürünün süresi kısaltılır */
 rsSure=k=>{const h=degeri(k)*RS_KAT/RS_SAAT;return Math.max(1,Math.round((h>1?h**RS_US:h)*SA))};
/* a ile b arasında geçen süre, tabelanın o anki hızıyla çarpılmış */
const rsAkan=(r,a,b)=>{let w=0,p=a;for(let j=0;p<b;j++){const e=r.hz[j]??Infinity;if(e<=p)continue;const q=Math.min(b,e);w+=(q-p)*RSG.hiz.v[Math.min(j,RSG.hiz.c.length)];p=q}return w};
const rsSatilan=(r,q,t)=>Math.min(q.n,Math.max(q.al,Math.floor((rsAkan(r,q.s,t)+1e-3)/q.d)));
/* raf ne zaman biter */
const rsBiter=(s,q,t)=>{const w=q.n*q.d-rsAkan(s.ks.rs,q.s,t);return t+Math.max(0,w)/rsVal('hiz',s)};
/* o an görünen durum: kasadaki altın, satılan tabak, raflarda kalan ürün, satışı süren raf */
function rsHesap(s,t){const o={altin:0,n:0,kalan:0,dolu:0};for(const q of s.ks.rs.r){const a=rsSatilan(s.ks.rs,q,t);o.altin+=(a-q.al)*q.f;o.n+=a-q.al;o.kalan+=q.n-a;if(a<q.n)o.dolu++}return o}
const rsBitir=(r,q,t)=>{r.r=r.r.filter(p=>p!==q);r.esk=[...r.esk,{i:q.i,k:q.k,n:q.n,al:q.al,f:q.f,z:t}].slice(-RS_ESKN)};
/* kasadaki parayı alır, tükenen rafı boşaltır */
function kasaF(s,t){const o={altin:0,n:0};if(!ksVar('restoran',s))return o;const r=s.ks.rs;for(const q of[...r.r]){const a=rsSatilan(r,q,t);o.altin+=(a-q.al)*q.f;o.n+=a-q.al;q.al=a;if(a>=q.n)rsBitir(r,q,t)}s.coin+=o.altin;return o}
/* bu üründen rafa daha kaç tane sığar: önce var olan rafı tamamlanır, yoksa boş raf gerekir */
function rsYer(s,k,t){const r=s.ks.rs,en=rsVal('adet',s);let top=0,dolu=0;for(const q of r.r){const a=rsSatilan(r,q,t);if(a>=q.n)continue;dolu++;if(q.k===k)top=Math.max(top,en-(q.n-a))}return top>0?top:dolu<rsVal('raf',s)?en:0}
function rsKoyF(s,k,n,t,kim=yeniKimlik()){if(!ksVar('restoran',s)||!rafaGirer(k))return 0;n=Math.min(n,elde(s,k),rsYer(s,k,t));if(!(n>0))return 0;kasaF(s,t);const r=s.ks.rs,en=rsVal('adet',s),q=r.r.find(q=>q.k===k&&q.n-q.al<en);cik(s,k,n);if(q)q.n+=n;else r.r.push({i:kim,k,n,s:t,d:rsSure(k),f:rsFiyat(s,k),al:0});return n}
/* raftan ambara geri alır; ambarda yer azsa sığan kadarını */
function rsAlF(s,i,t){kasaF(s,t);const r=s.ks.rs,q=r.r.find(q=>q.i===i);if(!q)return 0;const n=Math.min(q.n-q.al,s.cap-Object.values(s.store).reduce((a,b)=>a+b,0));if(!(n>0))return 0;q.n-=n;s.store[q.k]=elde(s,q.k)+n;if(q.n<=q.al)rsBitir(r,q,t);return n}
/* boş rafları ambarda en çok biriken yiyeceklerle doldurur; siparişlerin istediği kadarı ambarda kalır */
function rsDoldurF(s,t){let n=0;const ist={};for(const o of arr(s.orders))for(const k in o.w||{})ist[k]=(ist[k]||0)+o.w[k];kasaF(s,t);const var2=k=>elde(s,k)-(ist[k]||0),en=rsVal('adet',s);
 for(const q of[...s.ks.rs.r])if(var2(q.k)>0)n+=rsKoyF(s,q.k,Math.min(var2(q.k),en-(q.n-q.al)),t);
 for(let j=0;j<RSG.raf.v.at(-1)&&s.ks.rs.r.length<rsVal('raf',s);j++){const k=Object.keys(s.store).filter(k=>rafaGirer(k)&&var2(k)>0&&!s.ks.rs.r.some(q=>q.k===k)).sort((a,b)=>var2(b)-var2(a)||(a<b?-1:1))[0];if(!k)break;n+=rsKoyF(s,k,var2(k),t)}return n}
function rsGelF(s,k,t){const d=RSG[k];if(!d||!ksVar('restoran',s))return false;const c=d.c[rsKad(k,s)];if(!c||s.coin<c)return false;s.coin-=c;if(k==='hiz')s.ks.rs.hz.push(Math.max(t,...s.ks.rs.hz));else s.ks.rs.g[k]=rsKad(k,s)+1;return true}

/* ---- kayıt ---- */
const rsBosK=()=>({v3:1,r:[],esk:[],g:{},hz:[]}),rsGecis=r=>r?.v3?{...rsBosK(),...r}:rsBosK();
const rsIkram=(s,t)=>{s.ks.rs.r=[{i:'ikram',k:'corba',n:10,s:t,d:rsSure('corba'),f:rsFiyat(s,'corba'),al:0}]};
function rsTemiz(o){const r=rsGecis(o),f=rsBosK(),gor=new Set(),oku=(q,z)=>{if(!q||typeof q.i!=='string'||!q.i||q.i.length>20||gor.has(q.i)||!rafaGirer(q.k))return null;gor.add(q.i);const n=num(q.n,0,1e6)|0,p={i:q.i,k:q.k,n,al:Math.min(z?1e6:n,num(q.al,0,1e6)|0),f:num(q.f,1,1e6)|0};return z?{...p,z:num(q.z)}:{...p,s:num(q.s),d:Math.min(rsSure(q.k),Math.max(1,num(q.d,1,1e10)))}};
 for(const q of arr(r.r).slice(0,40)){const p=oku(q);if(p&&p.n>p.al)f.r.push(p)}for(const q of arr(r.esk).slice(-RS_ESKN)){const p=oku(q,1);if(p)f.esk.push(p)}
 for(const k of['raf','adet']){const n=num(r.g?.[k],0,RSG[k].c.length)|0;if(n)f.g[k]=n}f.hz=arr(r.hz).map(n=>num(n)).filter(n=>n>0).slice(0,RSG.hiz.c.length).sort((a,b)=>a-b);return f}
/* T, Y, U: üç kaydın tamamı (ks'leri hazır). Ürünün sayısı korunur: ne satılan iki kez ödenir, ne geri alınan çoğalır. */
function rsBirlestir(T,Y,U,M){const t=T.ks.rs,y=Y.ks.rs,u=U.ks.rs,m={...rsBosK(),g:enMap(y.g,u.g)},bul=(r,i)=>{const q=r.r.find(q=>q.i===i);return q||r.esk.find(q=>q.i===i)};
 for(const k in m.g)for(let i=t.g[k]||0;i<Math.min(y.g[k]||0,u.g[k]||0);i++)M.coin+=RSG[k].c[i];
 for(let i=0;i<Math.max(y.hz.length,u.hz.length);i++){m.hz.push(Math.min(y.hz[i]??Infinity,u.hz[i]??Infinity));if(i>=t.hz.length&&i<y.hz.length&&i<u.hz.length)M.coin+=RSG.hiz.c[i]}m.hz.sort((a,b)=>a-b);
 const ver=(k,n)=>{const a=(M.store[k]||0)+n;if(a>0)M.store[k]=a;else delete M.store[k]},son=(q,z)=>m.esk.push({i:q.i,k:q.k,n:q.n,al:q.al,f:q.f,z});
 for(const i of new Set([y,u].flatMap(r=>[...r.r,...r.esk].map(q=>q.i)))){const a=bul(y,i),b=bul(u,i),o=bul(t,i);
  /* bir tarafta hiç yoksa: ya öteki tarafın yenisidir, ya da çoktan bitip listeden düşmüştür */
  if(!a||!b){const q=a||b;if(q.z!=null)m.esk.push({...q});else if(!o)m.r.push({...q});continue}
  const q={...(a.z==null?a:b),n:a.n+b.n-(o?o.n:Math.min(a.n,b.n)),al:Math.max(a.al,b.al)};if(q.s!=null&&a.s!=null&&b.s!=null)q.s=Math.min(a.s,b.s);
  M.coin-=(a.al+b.al-(o?o.al:0)-q.al)*q.f;
  if(a.z!=null||b.z!=null||q.n<=q.al){ver(q.k,q.n-q.al);q.n=q.al;son(q,Math.max(a.z||0,b.z||0))}else m.r.push(q)}
 m.r.sort((a,b)=>a.s-b.s||(a.i<b.i?-1:1));const en=RSG.raf.v[m.g.raf||0];for(const q of m.r.splice(en)){ver(q.k,q.n-q.al);q.n=q.al;son(q,q.s)}
 m.esk.sort((a,b)=>a.z-b.z||(a.i<b.i?-1:1));m.esk=m.esk.slice(-RS_ESKN);M.coin=Math.max(0,M.coin);return m}

/* ---- Aralık 2026'da kalkan salonlu restoran: ödenen her şey bir kez altın olarak geri verilir ---- */
const RSE={mn:{mn_serpme:[0,{yumurta:6,peynir:2,bal:2,domates:6}],mn_esnaf:[0,{patates:8,havuc:8,ekmek:6}],mn_balik:[4000,{levrek:5,patates:6,biber:4}],mn_koysofra:[6500,{biber:8,domates:10,yogurt:4}],mn_cocuk:[9000,{patates:10,sut:10,cilek:16}],mn_piknik:[12000,{karpuz:4,peynir:4,ekmek:8}],mn_bescay:[16000,{cay:5,kurabiye:10,recel:3}],mn_ege:[20000,{zeytin:14,domates:10,limon:8,peynir:4}],mn_kup:[26000,{ahududu:4,dondurma:4,cilek:6}],mn_saray:[40000,{safran:2,ceviz:6,uzum:4}],mn_gurme:[60000,{enginar:7,susam:8,limon:6}],mn_ziyafet:[90000,{kusburnu:4,findik:8,incir:6}]},
g:{masa:[1500,2000,2700,3700,5000,6700,9100,12300,16600,22400,30200,40800],dolap:[2500,6000,14000,30000,60000],ekip:[3000,8000,18000,38000,75000],kasa:[2000,4000,8000,14000,22000],tabela:[3500,8000,16000,28000,45000],konfor:[3000,7000,14000,24000,38000]},
/* 28 Aralık'taki ucuzlamadan önce alınanlar (rs.fy yoksa) */
ge:{kasa:[2000,5000,12000,26000,50000],tabela:[3500,9000,20000,42000,80000],konfor:[3000,8000,18000,36000,70000]},
v:{masa:[0,3500,5000],lamba:[1500,3500,3000],kose:[7000,5000,9000],tablo:[1200,2200,1800],bar:[2500,5000,6500],hali:[1800,6000,4000],bahce:[6000,9000,12000]}};
function rsGeri(o){const r=o?.ks?.rs;if(!r||typeof r!=='object'||r.v3)return 0;let a=0;for(const y in RSE.v)RSE.v[y].forEach((c,i)=>{if(r.v?.[y+':'+'abc'[i]])a+=c});const dek=Object.keys(RSE.v).filter(y=>r.y?.[y]).length;if(!r.v2)return a;
 for(const k in RSE.mn)if(r.mn?.[k])a+=RSE.mn[k][0];for(const k in RSE.g){const C=!r.fy&&RSE.ge[k]||RSE.g[k];for(let i=0;i<Math.min(num(r.g?.[k])|0,C.length);i++)a+=C[i]}
 const yl=[0,150,600,2000,5000].filter(p=>num(r.p)+140*dek>=p).length,bah=1+.02*yl+.02*dek+.02*Math.min(5,num(r.g?.konfor)|0)+[0,.06,.12,.2][Math.min(3,num(o.ks.al?.semaver)|0)],M=Object.keys(RSE.mn);
 for(const k in obj(r.st)){const n=num(r.st[k],0,9999)|0,m=RSE.mn[k];if(n&&(m||IT[k]))a+=n*Math.round((m?Object.entries(m[1]).reduce((t,[i,c])=>t+degeri(i)*c,0)*.12*(1.67+.25*M.indexOf(k)/(M.length-1)):degeri(k)*1.7)*bah)}return a+Math.round(num(r.ka))}
/* Ocak 2027'de lokanta ve dağ geliştirmeleri ucuzladı: daha önce alınanların farkı bir kez geri verilir (kayıtta fy). Madenden bedava gelen dağ için kayıt zaten o.ks.da'sızdır. */
const FY_ESKI={raf:[3000,7000,15000,30000,55000,90000],adet:[2500,6000,14000,30000,60000],hiz:[4000,10000,22000,45000,85000],dag:[9000,22000,45000,80000]};
function fiyatFark(o){if(!o||o.fy>=1)return 0;const r=o.ks?.rs,f=(E,Y,n)=>E.slice(0,num(n)|0).reduce((a,c,i)=>a+c-Y[i],0);return(r?.v3?f(FY_ESKI.raf,RSG.raf.c,r.g?.raf)+f(FY_ESKI.adet,RSG.adet.c,r.g?.adet)+f(FY_ESKI.hiz,RSG.hiz.c,arr(r.hz).length):0)+f(FY_ESKI.dag,DAG_YC,num(o.ks?.da?.k)-1)}
for(const[k,b]of[['restoran','kahvalti'],...Object.keys(RSG).map(k=>[RSG[k].ik,'onar'])])IC[k]??=IC[b]||IC.hediye;
