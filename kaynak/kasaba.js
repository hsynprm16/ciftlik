/* ---------- İş kasabası: maden, usta atölyesi, pansiyon, çalışanlar. Restoran çiftliktedir, kuralları restoran.js içinde ----------
   Kurallar burada, sayfaya dokunmaz: adı F ile biten işlevler verilen kaydı (s) değiştirir, sonucu döndürür.
   Kayıt s.ks: b kurulan binalar, cv cevher ve takılar, md maden (k kat, r açılan kareler, e oyuncu enerjisi, a azık hakkı),
   al alet kademeleri, rs restoran (restoran.js), pn pansiyon (o oda, s ağırlanan tur), cl çalışanlar */
const KSB={ // seviye, fiyat, haritadaki yer
maden:{n:'Maden',lv:10,c:4000,at:[2030,770],h:'Eski madenin ağzı yıllar önce tahtayla kapatılmış. İçeride kömür, altın ve kristal var; indikçe değerlenir.'},
atolye:{n:'Usta atölyesi',lv:12,c:8000,at:[1660,800],h:'Madenden çıkanlarla burada alet dövülür. Her alet çiftlikte bir işi gözle görülür kolaylaştırır.'},
restoran:{n:'Restoran',lv:14,c:15000,h:'Çiftliğinin kendi restoranı. Sofraları sen hazırlarsın, misafirler sürekli gelir, sen yokken de ekibin servis eder.'},
buro:{n:'İş bürosu',lv:16,c:12000,at:[2060,1140],h:'Çiftçi, bakıcı, aşçı, madenci ve garson burada iş arıyor. Çalıştıkça ustalaşırlar.'},
pansiyon:{n:'Göl pansiyonu',lv:18,c:25000,at:[1900,1490],h:'Göl kenarında altı odalı bir ev. Odaları tek tek aç, misafirleri kendi ürünlerinle ağırla.'}};
/* köy haritasındakiler */
const KSK=Object.keys(KSB).filter(b=>KSB[b].at);
const ksBos=()=>({ks:{b:{},cv:{},md:{k:1,r:[],e:{1:[30,0],2:[30,0]},a:{1:['',0],2:['',0]}},al:{},rs:rsBosK(),pn:{o:{},s:{}},cl:{}}});
const ksVar=(b,s=S)=>!!s.ks.b[b];
/* aynı sayılarla her telefonda aynı sonucu veren karışık sayı, 0-1 */
const ksH=(...n)=>{let h=2166136261;for(const x of n){h=Math.imul(h^(x|0),16777619);h^=h>>>13}h=Math.imul(h^h>>>16,0x5bd1e995);h^=h>>>15;return(h>>>0)/4294967296};
function ksKurF(s,b){const d=KSB[b];if(!d||s.ks.b[b]||s.lv<d.lv||s.coin<d.c)return false;s.coin-=d.c;s.ks.b[b]=1;if(b==='pansiyon')s.ks.pn.o[0]=Math.max(1,s.ks.pn.o[0]||0);/* açılış ikramı: iki tepsi kahvaltı */if(b==='restoran')s.ks.rs.st.mn_serpme=(s.ks.rs.st.mn_serpme||0)+2*MN_AD;return true}

/* ---- maden: 5 sütun 10 sıra; en üst sıradan başlanır, açılan karenin komşusu kazılır ---- */
const MSUT=5,MSAT=10,MKARE=50,SERT={toprak:1,tas:2,kaya:4},ENDK=4*DK,AZIK_HAK=3,AZIK_EN=10;
const CEVHER={ // ad, değer, çıkmaya başladığı kat, sıklık
komur:['Kömür',12,1,8],bakir:['Bakır',28,1,8],demir:['Demir',45,3,8],ametist:['Ametist',160,5,2],gumus:['Gümüş',90,6,6],altinc:['Altın cevheri',170,8,4],zumrut:['Zümrüt',300,10,2],yakut:['Yakut',460,14,1.6],elmas:['Elmas',850,18,.9]};
const TAKI={bilezik:['Bakır bilezik',260,{bakir:5,komur:3}],kolye:['Ametist kolye',1000,{gumus:4,ametist:2,komur:3}],yuzuk:['Zümrüt yüzük',1650,{altinc:3,zumrut:2,komur:4}],tac:['Elmas taç',6000,{altinc:6,yakut:3,elmas:2,komur:8}]};
const cvBilgi=k=>CEVHER[k]||TAKI[k],cvIk=k=>(TAKI[k]?'mc_':'cv_')+k,cvVer=(s,k,n)=>{s.ks.cv[k]=(s.ks.cv[k]||0)+n;if(!(s.ks.cv[k]>0))delete s.ks.cv[k]},cvElde=(s,k)=>s.ks.cv[k]||0;
const mdTema=k=>Math.floor((k-1)/5)%4,mdKristal=k=>k%5===0,mdMerdiven=k=>25+Math.floor(ksH(k,777)*25);
function mdSec(k,h){const d=Math.min(k,24),L=Object.entries(CEVHER).filter(([a,c])=>c[2]<=d&&(!mdKristal(k)||c[1]>40||d<6)).map(([a,c])=>[a,c[3]*(c[2]===1?Math.max(.3,1-d*.045):1)]);let t=L.reduce((a,q)=>a+q[1],0)*h;for(const[a,w]of L){t-=w;if(t<=0)return a}return L[L.length-1][0]}
/* karenin içi: kat ve sıradan bulunur, kayda yazılmaz */
function mdKare(k,i){const d=Math.min(k,20),h=ksH(k,i,1),c=h<.62-d*.021?'toprak':h<.93-d*.0195?'tas':'kaya';if(i===mdMerdiven(k))return{c,v:'merdiven'};let s=Math.floor(ksH(k,778)*MKARE);if(s===mdMerdiven(k))s=(s+7)%MKARE;if(i===s)return{c,v:'sandik'};
 const q=ksH(k,i,2);if(q<(mdKristal(k)?.72:.4)){const o=mdSec(k,ksH(k,i,3));return{c,v:'cevher',o,n:CEVHER[o][1]<100&&ksH(k,i,4)<.3?2:1}}return{c,v:q>.975?'termos':q>.95?'yarasa':''}}
const mdAcik=(i,s=S)=>s.ks.md.r.includes(i),mdUlas=(i,s=S)=>i<MSUT||[i-MSUT,i+MSUT,i%MSUT?i-1:-1,i%MSUT<MSUT-1?i+1:-1].some(j=>j>=0&&mdAcik(j,s));
const enMax=(s=S)=>30+10*(s.ks.al.fener||0);
/* enerji zamanla dolar; geri alınan saat eksiltmez */
const enKac=(s,ben,t)=>{const[n,z]=s.ks.md.e[ben];return Math.min(enMax(s),n+(z?Math.max(0,Math.floor((t-z)/ENDK)):enMax(s)))};
const enSure=(s,ben,t)=>{const z=s.ks.md.e[ben][1];return enKac(s,ben,t)>=enMax(s)?0:ENDK-Math.max(0,t-z)%ENDK};
function enYaz(s,ben,t,d){const m=enMax(s),n=enKac(s,ben,t),z=s.ks.md.e[ben][1],a=n>=m||!z||z>t?t:z+Math.floor((t-z)/ENDK)*ENDK;s.ks.md.e[ben]=[Math.max(0,Math.min(m,n+d)),a]}
const mdBedel=(c,s=S)=>Math.max(1,SERT[c]-(s.ks.al.kazma||0));
function kazF(s,i,ben,t){if(!ksVar('maden',s)||!(i>=0&&i<MKARE)||mdAcik(i,s)||!mdUlas(i,s))return null;const m=s.ks.md,q=mdKare(m.k,i),b=mdBedel(q.c,s);if(enKac(s,ben,t)<b)return{yok:b};enYaz(s,ben,t,-b);m.r.push(i);m.r.sort((a,b)=>a-b);
 const o={...q,b,x:2+Math.floor(m.k/4)};if(q.v==='cevher')cvVer(s,q.o,q.n);if(q.v==='termos')enYaz(s,ben,t,6);if(q.v==='sandik'){const h=ksH(m.k,779);if(h<.7){o.altin=120+Math.min(m.k,30)*30;s.coin+=o.altin}else{o.inci=1;s.inci++}}return o}
function inF(s){const m=s.ks.md;if(!mdAcik(mdMerdiven(m.k),s))return false;m.k++;m.r=[];return true}
const azikKalan=(s,ben,g)=>yeniGun(s.ks.md.a[ben][0],g)?AZIK_HAK:Math.max(0,AZIK_HAK-s.ks.md.a[ben][1]);
function azikF(s,k,ben,t,g){if(!RC[k]||!yemekMi(k)||!elde(s,k)||!azikKalan(s,ben,g)||enKac(s,ben,t)>=enMax(s))return false;cik(s,k,1);const a=s.ks.md.a[ben];s.ks.md.a[ben]=yeniGun(a[0],g)?[g,1]:[a[0],a[1]+1];enYaz(s,ben,t,AZIK_EN);return true}

/* ---- usta atölyesi: sekiz alet, üç kademe ---- */
const ALC=[2500,9000,28000];
const ALET={ // kademe adları, etkileri, cevherler
kazma:{ad:['Bakır kazma','Gümüş kazma','Sihirli kazma'],oz:['Taş ve kaya 1 enerji daha az ister.','Kaya 2, taş 1 enerjiyle kırılır.','Her blok 1 enerjiyle kırılır.'],m:[{bakir:6,komur:6},{demir:12,gumus:5},{altinc:10,zumrut:3}]},
sulama:{ad:['Bakır sulama kabı','Gümüş sulama kabı','Altın sulama kabı'],oz:['Tek dokunuş 4 ekin daha sular.','Tek dokunuş 12 ekin daha sular.','Tek dokunuş bütün tarlaları sular.'],m:[{bakir:10,komur:4},{gumus:8,demir:6},{altinc:14,ametist:4}]},
orak:{ad:['Keskin orak','Gümüş orak','Hızlı orak'],oz:['Tek dokunuş 3 olgun ekin daha biçer.','Tek dokunuş 10 olgun ekin daha biçer.','Tek dokunuş bütün olgun ekinleri biçer.'],m:[{demir:6,komur:8},{demir:14,gumus:6},{altinc:10,yakut:2}]},
tencere:{ad:['Bakır tencere','Çelik tencere','Altın tencere'],oz:['Yemekler yüzde 10 daha çabuk pişer.','Yemekler yüzde 18 daha çabuk pişer.','Yemekler yüzde 25 daha çabuk pişer.'],m:[{bakir:12},{demir:16,komur:16},{altinc:12,zumrut:3}]},
terazi:{ad:['Bakır terazi','Gümüş terazi','Altın terazi'],oz:['Siparişler yüzde 3 fazla öder.','Siparişler yüzde 6 fazla öder.','Siparişler yüzde 10 fazla öder.'],m:[{bakir:10,demir:4},{gumus:12,demir:8},{altinc:14,elmas:1}]},
olta:{ad:['Sağlam olta','Gümüş olta','Altın olta'],oz:['Üç balıktan biri çift gelir.','Üç balıktan ikisi çift gelir.','Her balık çift gelir.'],m:[{demir:5,bakir:5},{gumus:8,ametist:2},{altinc:8,yakut:2}]},
semaver:{ad:['Bakır semaver','Gümüş semaver','Altın semaver'],oz:['Restoran ve pansiyon bahşişi yüzde 6 artar.','Restoran ve pansiyon bahşişi yüzde 12 artar.','Restoran ve pansiyon bahşişi yüzde 20 artar.'],m:[{bakir:14,komur:10},{gumus:12,bakir:16},{altinc:14,zumrut:4}]},
fener:{ad:['Bakır fener','Gümüş fener','Kristal fener'],oz:['Madende 10 enerji fazlası ve daha geniş ışık.','Madende 20 enerji fazlası ve daha geniş ışık.','Madende 30 enerji fazlası ve daha geniş ışık.'],m:[{bakir:5,komur:8},{gumus:6,ametist:3},{ametist:8,elmas:1}]}};
const aletSev=(k,s=S)=>s.ks.al[k]||0,ALN={sulama:[0,4,12,60],orak:[0,3,10,60]};
const aletKat=(k,s=S)=>({terazi:[1,1.03,1.06,1.1],tencere:[1,.9,.82,.75],semaver:[0,.06,.12,.2],olta:[0,.34,.67,1]})[k][aletSev(k,s)];
const cvYeter=(s,m)=>Object.entries(m).every(([k,n])=>cvElde(s,k)>=n);
function aletF(s,k){const L=aletSev(k,s),d=ALET[k];if(!d||!ksVar('atolye',s)||L>=3||s.coin<ALC[L]||!cvYeter(s,d.m[L]))return false;s.coin-=ALC[L];for(const c in d.m[L])cvVer(s,c,-d.m[L][c]);s.ks.al[k]=L+1;return true}
/* kalite 0-3: örste ne kadar isabetli vurulduysa o kadar prim */
function takiF(s,k,kalite){const d=TAKI[k];if(!d||!ksVar('atolye',s)||!cvYeter(s,d[2]))return null;for(const c in d[2])cvVer(s,c,-d[2][c]);cvVer(s,k,1);const prim=Math.round(d[1]*.08*Math.max(0,Math.min(3,kalite|0)));s.coin+=prim;return{prim}}
function cvSatF(s,k,n){n=Math.min(n,cvElde(s,k));if(!cvBilgi(k)||!(n>0))return 0;cvVer(s,k,-n);const c=n*cvBilgi(k)[1];s.coin+=c;return c}

/* ---- çalışanlar: bugünün ücreti, ustalık (çalışılan gün) ve toplanmayı bekleyen sepet ---- */
const GUNMS=24*SA,USTA_AD=['Çırak','Kalfa','Usta'],USTA_GUN=[0,2,7],SEPET_SA=[8,12,16];
const CALISAN={ciftci:{n:'Çiftçi Osman',f:8,u:l=>200+l*25,oz:'Sen yokken de tarlaları sular, her saat sepete ekin koyar.'},bakici:{n:'Bakıcı Gül',f:9,u:l=>200+l*25,oz:'Her saat sepete süt, yumurta gibi hayvan ürünü koyar.'},asci:{n:'Aşçı Emre',f:10,u:l=>150+l*20,oz:'Yemeklerin pişme süresini kısaltır.'},madenci:{n:'Madenci Kadir',f:11,u:l=>250+l*30,oz:'Her saat sepete cevher koyar. Maden açık olmalı.'},garson:{n:'Garson Melis',f:12,u:l=>150+l*20,oz:'Restoranın bahşişini artırır.'}};
const SEPETLI=['ciftci','bakici','madenci'],clVar=(k,s,t)=>!!s.ks.cl[k]&&s.ks.cl[k].b>t,clGun=(k,s,t)=>{const c=s.ks.cl[k];return c?Math.max(0,c.g-Math.max(0,c.b-t)/GUNMS):0};
const clUsta=(k,s,t)=>{const g=clGun(k,s,t);return g>=USTA_GUN[2]?2:g>=USTA_GUN[1]?1:0},clEtki=(k,s,t)=>clVar(k,s,t)?({asci:[.1,.15,.2],garson:[.08,.14,.2]})[k][clUsta(k,s,t)]:0;
const clUcret=(k,gun,s)=>Math.round(CALISAN[k].u(s.lv)*gun*(gun>=7?.85:gun>=3?.95:1)/10)*10,clOlur=(k,s)=>k==='madenci'?ksVar('maden',s):k==='garson'?ksVar('restoran',s):true;
function clHavuz(k,s){const v=CALISAN[k].u(s.lv)/9,A=k==='madenci'?Object.keys(CEVHER).filter(c=>CEVHER[c][2]<=s.ks.md.k).map(c=>[c,CEVHER[c][1]]):k==='ciftci'?Object.keys(CR).filter(c=>CR[c].lv<=s.lv).map(c=>[c,degeri(c)]):Object.keys(GR).filter(g=>GR[g].lv<=s.lv&&!GR[g].at).map(g=>[GR[g].out,degeri(GR[g].out)]);const B=A.filter(q=>q[1]<=v*1.6&&q[1]>=v/4);return B.length?B:[A.sort((a,b)=>Math.abs(a[1]-v)-Math.abs(b[1]-v))[0]]}
/* sepette biriken tam saat; en: ustalığın izin verdiği en çok saat */
function sepetSaat(k,s,t){const c=s.ks.cl[k];if(!c||!SEPETLI.includes(k))return{n:0,en:0};const son=Math.min(t,c.b),en=SEPET_SA[clUsta(k,s,son)];return{n:Math.max(0,Math.min(en,Math.floor((son-c.t)/SA))),en}}
/* az: yalnız ilk şu kadar saatin ürünü */
function sepet(k,s,t,az=99){const c=s.ks.cl[k];if(!c||!SEPETLI.includes(k))return{};const u=clUsta(k,s,Math.min(t,c.b)),n=Math.min(az,sepetSaat(k,s,t).n),H=clHavuz(k,s),v=CALISAN[k].u(s.lv)/9*(1+.15*u),o={},b=Math.floor(c.t/SA);for(let h=1;h<=n;h++){const[i,d]=H[Math.floor(ksH(b+h,CALISAN[k].f)*H.length)];o[i]=(o[i]||0)+Math.max(1,Math.round(v/d))}return o}
/* Ambara sığan saatlerin ürünü alınır, kalanı sepette bekler. Başlamış saat silinmez; sepet dolup taştıysa fazlası gider. */
function sepetF(s,k,t){const say=o=>Object.values(o).reduce((a,b)=>a+b,0),c=s.ks.cl[k],{n:sa,en}=sepetSaat(k,s,t);if(!sa)return null;let h=sa,o=sepet(k,s,t);if(k!=='madenci'){const bos=s.cap-say(s.store);while(h>0&&say(o)>bos)o=sepet(k,s,t,--h);if(!h)return{dolu:say(sepet(k,s,t))};for(const i in o)s.store[i]=elde(s,i)+o[i]}else for(const i in o)cvVer(s,i,o[i]);
 c.t=sa>=en?Math.min(t,c.b)-(sa-h)*SA:c.t+h*SA;return{o,n:say(o),kalan:sa-h}}
/* Çiftçi her tarlayı ekildikten birkaç dakika sonra sular; oyun kapalıyken geçen süre de sayılır. Ne zaman suladığı kayıttan hesaplanır, iki telefon aynı sonucu bulur. Sulanan tarlaların sırasını döndürür. */
const CSU_DK=[8,5,3];
function ciftciSula(s,t,k){const c=s.ks.cl.ciftci,L=[];if(!c)return L;for(let i=0;i<s.land;i++){const p=s.plots[i];if(!p||p.w||t>=p.e)continue;const u=clUsta('ciftci',s,Math.min(t,c.b)),ne=Math.max(c.t,p.s+(.15+.85*(i*37%100)/100)*CSU_DK[u]*6e4);if(ne>t||ne>=c.b||ne>=p.e)continue;p.w=1;p.e=ne+(p.e-ne)*(1-k);L.push(i)}return L}
function iseF(s,k,gun,t){if(!CALISAN[k]||![1,3,7].includes(gun)||!ksVar('buro',s)||!clOlur(k,s))return false;const u=clUcret(k,gun,s),c=s.ks.cl[k];if(s.coin<u||c&&c.b-t>14*GUNMS)return false;s.coin-=u;s.ks.cl[k]=c&&c.b>t?{...c,b:c.b+gun*GUNMS,g:c.g+gun}:{b:t+gun*GUNMS,g:(c?.g||0)+gun,t};return true}

/* ---- pansiyon: altı oda, beş saatte bir yeni misafir ---- */
const PNO=6,PNT=5*SA,PNC=[0,7000,9000,12000,15000,18000],PNY=[0,0,6000,14000],PN_AD=['Boş oda','Sade oda','Konforlu oda','Kral dairesi'];
const PNI=['yumurta','sut','bal','kiraz','elma','ekmek','kurabiye','pogaca','simit','pankek','menemen','kahvalti','corba','peynir','tereyagi','yogurt','recel','kirazrecel','incirrecel','demlicay','cay','limonata','kecisut','pekmez','komposto'];
const GEZGIN=['Bisikletli Can','Ressam Naz','Dağcı Mert','Yazar İpek','Fotoğrafçı Efe','Müzisyen Lale','Balayı çifti','Öğretmen emeklisi Nuran','Kuş gözlemcisi Tolga','Aşçı adayı Beren'];
const odaSev=(i,s=S)=>s.ks.pn.o[i]||0,odaC=(i,L)=>L===0?PNC[i]:PNY[L+1]||0;
function odaF(s,i){const L=odaSev(i,s);if(!ksVar('pansiyon',s)||!(i>=0&&i<PNO)||L>=3||i>0&&!odaSev(i-1,s))return false;const c=odaC(i,L);if(s.coin<c)return false;s.coin-=c;s.ks.pn.o[i]=L+1;return true}
function pnMisafir(s,i,t){const L=odaSev(i,s);if(!L)return null;const o=t+i*47*DK,c=Math.floor(o/PNT),A=acikUrun(s),B=PNI.filter(k=>A.includes(k));if(!B.length)return null;const w={};for(let j=0;j<Math.min(L>1?3:2,B.length);j++){const k=B[Math.floor(ksH(c,i,j,11)*B.length)];w[k]=(w[k]||0)+(RC[k]?1:2)}
 const v=Object.entries(w).reduce((a,[k,n])=>a+n*degeri(k),0),tip=1+aletKat('semaver',s);return{c,w,f:[13,14,15,2,4,0,6][Math.floor(ksH(c,i,12)*7)],ad:GEZGIN[Math.floor(ksH(c,i,13)*GEZGIN.length)],son:(c+1)*PNT-i*47*DK,mutlu:(s.ks.pn.s[i]||0)>=c,oda:Math.round(L*(40+5*s.lv)*tip),fiyat:Math.round((v*1.4+L*(40+5*s.lv))*tip)}}
function konukF(s,i,t){if(!ksVar('pansiyon',s))return null;const q=pnMisafir(s,i,t);if(!q||q.mutlu||!Object.entries(q.w).every(([k,n])=>elde(s,k)>=n))return null;for(const k in q.w)cik(s,k,q.w[k]);s.coin+=q.fiyat;s.ks.pn.s[i]=q.c;return{...q,x:5+Math.round(q.fiyat/40)}}

/* ---- kayıt temizliği ve birleştirme ---- */
function ksTemiz(o){const F=ksBos(),f=F.ks,k=obj(o.ks),tarih=d=>typeof d==='string'&&d.length<12&&gunNo(d)?d:'';
 for(const b in KSB)if(k.b?.[b])f.b[b]=1;for(const c of[...Object.keys(CEVHER),...Object.keys(TAKI)]){const n=num(k.cv?.[c],0,1e6)|0;if(n)f.cv[c]=n}
 {const m=obj(k.md);f.md.k=Math.max(1,num(m.k,1,9999)|0);f.md.r=[...new Set(arr(m.r).filter(i=>Number.isInteger(i)&&i>=0&&i<MKARE))].sort((a,b)=>a-b);for(const b of[1,2]){const e=m.e?.[b],a=m.a?.[b];if(Array.isArray(e))f.md.e[b]=[num(e[0],0,60)|0,num(e[1])];if(Array.isArray(a)&&tarih(a[0]))f.md.a[b]=[a[0],num(a[1],0,99)|0]}}
 for(const a in ALET){const n=num(k.al?.[a],0,3)|0;if(n)f.al[a]=n}
 f.rs=rsTemiz(k.rs,!!f.b.restoran,tarih);
 for(let i=0;i<PNO;i++){const n=num(k.pn?.o?.[i],0,3)|0,c=num(k.pn?.s?.[i]);if(n)f.pn.o[i]=n;if(c)f.pn.s[i]=c}
 for(const c in CALISAN){const q=k.cl?.[c];if(q&&num(q.b))f.cl[c]={b:num(q.b),g:num(q.g,0,9999)|0,t:num(q.t)}}return F}
/* M: coin birleşmiş kayıt. İki tarafın da ödediği şeyin parası bir kez geri verilir. */
function ksBirlestir(T,Y,U,M){const B=ksBos().ks,b=o=>{const k=o.ks||{},f={};for(const a in B)f[a]=k[a]??B[a];f.md={...B.md,...f.md};f.rs=rsGecis(f.rs,!!f.b.restoran);f.pn={...B.pn,...f.pn};return f},t=b(T),y=b(Y),u=b(U),m=M.ks={};
 m.b={...u.b,...y.b};for(const k in y.b)if(u.b[k]&&!t.b[k])M.coin+=KSB[k].c;m.cv=farkMap(t.cv,y.cv,u.cv);
 m.md={k:Math.max(y.md.k,u.md.k),r:y.md.k===u.md.k?[...new Set([...u.md.r,...y.md.r])].sort((a,b)=>a-b):y.md.k>u.md.k?y.md.r:u.md.r,e:tekMap(t.md.e,y.md.e,u.md.e),a:tekMap(t.md.a,y.md.a,u.md.a)};
 m.al=enMap(y.al,u.al);for(const k in m.al)for(let i=t.al[k]||0;i<Math.min(y.al[k]||0,u.al[k]||0);i++){M.coin+=ALC[i];for(const c in ALET[k].m[i])m.cv[c]=(m.cv[c]||0)+ALET[k].m[i][c]}
 m.rs=rsBirlestir({...T,ks:t},{...Y,ks:y},{...U,ks:u},M);
 m.pn={o:enMap(y.pn.o,u.pn.o),s:enMap(y.pn.s,u.pn.s)};for(const i in m.pn.o)for(let L=t.pn.o[i]||0;L<Math.min(y.pn.o[i]||0,u.pn.o[i]||0);L++)if(i>0||L>0)M.coin+=odaC(+i,L);
 m.cl={};for(const k of _an(u.cl,y.cl)){const a=t.cl[k],p=y.cl[k],q=u.cl[k];if(!p||!q){m.cl[k]=p||q;continue}m.cl[k]=ayniMi(p,a)?q:ayniMi(q,a)?p:{b:Math.max(p.b,q.b),g:Math.max(p.g,q.g),t:Math.max(p.t,q.t)};const e=Math.min(p.g-(a?.g||0),q.g-(a?.g||0));if(e>0)M.coin+=clUcret(k,e,M)}}
/* hazır resmi inmezse kullanılacak basit çizimler */
for(const[k,b]of[['maden','onar'],['atolye','onar'],['pansiyon','konak'],['buro','yz5'],['enerji','xp'],...Object.keys(CEVHER).map(k=>['cv_'+k,'inci']),...Object.keys(TAKI).map(k=>['mc_'+k,'inci']),...Object.keys(ALET).map(k=>['at_'+k,k==='olta'?'olta':'onar']),...[8,9,10,11,12,13,14,15].map(i=>['yz'+i,'yz'+i%8])])IC[k]??=IC[b]||IC.hediye;
