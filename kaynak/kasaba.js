/* ---------- İş kasabası: aletler ve pansiyon. Dağ dag.js, lokanta restoran.js içinde ----------
   Kurallar burada, sayfaya dokunmaz: adı F ile biten işlevler verilen kaydı (s) değiştirir, sonucu döndürür.
   Kayıt s.ks: b kurulan binalar, cv cevherler, da dağ, al alet kademeleri, rs lokanta, pn pansiyon (o oda, s ağırlanan tur) */
const KSB={ // seviye, fiyat, haritadaki yer
restoran:{n:'Marketin',lv:14,c:15000,h:'Çiftliğinin kendi marketi. Raflara yiyecek koyarsın, kendiliğinden satılır, para kasada birikir. Acele yok, kimse küsmez.'},
pansiyon:{n:'Göl pansiyonu',lv:18,c:25000,at:[4255,1945],h:'Göl kenarında altı odalı bir ev. Odaları tek tek aç, misafirleri kendi ürünlerinle ağırla.'}};
/* köy haritasındakiler */
const KSK=Object.keys(KSB).filter(b=>KSB[b].at);
const ksBos=()=>({ks:{b:{},cv:{},da:{k:0,t:0,s:0},al:{},rs:rsBosK(),pn:{o:{},s:{}}}});
const ksVar=(b,s=S)=>!!s.ks.b[b];
/* aynı sayılarla her telefonda aynı sonucu veren karışık sayı, 0-1 */
const ksH=(...n)=>{let h=2166136261;for(const x of n){h=Math.imul(h^(x|0),16777619);h^=h>>>13}h=Math.imul(h^h>>>16,0x5bd1e995);h^=h>>>15;return(h>>>0)/4294967296};
function ksKurF(s,b,t=now()){const d=KSB[b];if(!d||s.ks.b[b]||s.lv<d.lv||s.coin<d.c)return false;s.coin-=d.c;s.ks.b[b]=1;if(b==='pansiyon')s.ks.pn.o[0]=Math.max(1,s.ks.pn.o[0]||0);/* açılış ikramı */if(b==='restoran')rsIkram(s,t);return true}

const cvIk=k=>(CEVHER[k]?'cv_':'')+k,cvVer=(s,k,n)=>{s.ks.cv[k]=(s.ks.cv[k]||0)+n;if(!(s.ks.cv[k]>0))delete s.ks.cv[k]},cvElde=(s,k)=>s.ks.cv[k]||0;

/* ---- aletler takıcıda yükselir: sekiz alet, üç kademe ---- */
const ALC=[2500,9000,28000];
const ALET={ // kademe adları, etkileri, cevherler
kazma:{ad:['Bakır kazma','Gümüş kazma','Sihirli kazma'],oz:['Dağ yüzde 15 fazla cevher verir.','Dağ yüzde 30 fazla cevher verir.','Dağ yüzde 45 fazla cevher verir.'],m:[{bakir:6,komur:6},{demir:12,gumus:5},{altinc:10,zumrut:3}]},
sulama:{ad:['Bakır sulama kabı','Gümüş sulama kabı','Altın sulama kabı'],oz:['Tek dokunuş 4 ekin daha sular.','Tek dokunuş 12 ekin daha sular.','Tek dokunuş bütün tarlaları sular.'],m:[{bakir:10,komur:4},{gumus:8,demir:6},{altinc:14,ametist:4}]},
orak:{ad:['Keskin orak','Gümüş orak','Hızlı orak'],oz:['Tek dokunuş 3 olgun ekin daha biçer.','Tek dokunuş 10 olgun ekin daha biçer.','Tek dokunuş bütün olgun ekinleri biçer.'],m:[{demir:6,komur:8},{demir:14,gumus:6},{altinc:10,yakut:2}]},
tencere:{ad:['Bakır tencere','Çelik tencere','Altın tencere'],oz:['Yemekler yüzde 10 daha çabuk pişer.','Yemekler yüzde 18 daha çabuk pişer.','Yemekler yüzde 25 daha çabuk pişer.'],m:[{bakir:12},{demir:16,komur:16},{altinc:12,zumrut:3}]},
terazi:{ad:['Bakır terazi','Gümüş terazi','Altın terazi'],oz:['Siparişler yüzde 3 fazla öder.','Siparişler yüzde 6 fazla öder.','Siparişler yüzde 10 fazla öder.'],m:[{bakir:10,demir:4},{gumus:12,demir:8},{altinc:14,elmas:1}]},
olta:{ad:['Sağlam olta','Gümüş olta','Altın olta'],oz:['Üç balıktan biri çift gelir.','Üç balıktan ikisi çift gelir.','Her balık çift gelir.'],m:[{demir:5,bakir:5},{gumus:8,ametist:2},{altinc:8,yakut:2}]},
semaver:{ad:['Bakır semaver','Gümüş semaver','Altın semaver'],oz:['Marketinin fiyatı ve pansiyonun ücreti yüzde 6 artar.','Marketinin fiyatı ve pansiyonun ücreti yüzde 12 artar.','Marketinin fiyatı ve pansiyonun ücreti yüzde 20 artar.'],m:[{bakir:14,komur:10},{gumus:12,bakir:16},{altinc:14,zumrut:4}]},
fener:{ad:['Bakır fener','Gümüş fener','Kristal fener'],oz:['Dağın vagonu 10 saatlik cevher alır.','Dağın vagonu 12 saatlik cevher alır.','Dağın vagonu 14 saatlik cevher alır.'],m:[{bakir:5,komur:8},{gumus:6,ametist:3},{ametist:8,elmas:1}]}};
const aletSev=(k,s=S)=>s.ks.al[k]||0,ALN={sulama:[0,4,12,60],orak:[0,3,10,60]};
const aletKat=(k,s=S)=>({terazi:[1,1.03,1.06,1.1],tencere:[1,.9,.82,.75],semaver:[0,.06,.12,.2],olta:[0,.34,.67,1]})[k][aletSev(k,s)];
const cvYeter=(s,m)=>Object.entries(m).every(([k,n])=>cvElde(s,k)>=n);
function aletF(s,k){const L=aletSev(k,s),d=ALET[k];if(!d||!s.bl.takici||L>=3||s.coin<ALC[L]||!cvYeter(s,d.m[L]))return false;s.coin-=ALC[L];for(const c in d.m[L])cvVer(s,c,-d.m[L][c]);s.ks.al[k]=L+1;return true}
function cvSatF(s,k,n){n=Math.min(n,cvElde(s,k));if(!CEVHER[k]||!(n>0))return 0;cvVer(s,k,-n);const c=n*CEVHER[k][1];s.coin+=c;return c}

/* ---- Kaldırılan çalışanlar ve iş bürosu ----
   Çiftçi, garson ve madenci Aralık 2026'da, bakıcı, aşçı ve iş bürosu Ocak 2027'de oyundan kalktı. Kalan günlerin ücreti (bakıcınınki son sepetinden beri)
   ve büronun parası bir kez geri verilir: kayıt temizlenince hepsi silindiğinden ikinci kez verilmez. */
const CL_KALKTI=Date.UTC(2026,11,30,12),BURO_KALKTI=Date.UTC(2027,0,1,12),BURO_C=12000;
const clIade=o=>[['ciftci',0,200,25,14],['garson',CL_KALKTI,150,20,14],['madenci',CL_KALKTI,250,30,14],['bakici',0,200,25,21],['asci',BURO_KALKTI,150,20,21]].reduce((a,[k,en,x,y,cok])=>{const c=o.ks?.cl?.[k],g=c?(num(c.b)-Math.max(en,num(c.t)))/(24*SA):0;return a+(g>0?Math.round(Math.min(cok,g)*(x+Math.max(1,num(o.lv,1,99))*y)/10)*10:0)},o.ks?.b?.buro?BURO_C:0);

/* ---- pansiyon: altı oda, beş saatte bir yeni misafir ---- */
const PNO=6,PNT=5*SA,PNC=[0,7000,9000,12000,15000,18000],PNY=[0,0,6000,14000],PN_AD=['Boş oda','Sade oda','Konforlu oda','Kral dairesi'];
const PNI=['yumurta','sut','bal','kiraz','elma','ekmek','kurabiye','pogaca','simit','pankek','menemen','kahvalti','corba','peynir','tereyagi','yogurt','recel','kirazrecel','incirrecel','demlicay','cay','limonata','kecisut','pekmez','komposto','seftali','nar','limon','elmasuyu','kirazkek','seftalirecel','ayvarecel','dutsurup','findikkurabiye','muhallebi','acibadem'];
const GEZGIN=['Bisikletli Can','Ressam Naz','Dağcı Mert','Yazar İpek','Fotoğrafçı Efe','Müzisyen Lale','Balayı çifti','Öğretmen emeklisi Nuran','Kuş gözlemcisi Tolga','Aşçı adayı Beren'];
const odaSev=(i,s=S)=>s.ks.pn.o[i]||0,odaC=(i,L)=>L===0?PNC[i]:PNY[L+1]||0;
function odaF(s,i){const L=odaSev(i,s);if(!ksVar('pansiyon',s)||!(i>=0&&i<PNO)||L>=3||i>0&&!odaSev(i-1,s))return false;const c=odaC(i,L);if(s.coin<c)return false;s.coin-=c;s.ks.pn.o[i]=L+1;return true}
function pnMisafir(s,i,t){const L=odaSev(i,s);if(!L)return null;const o=t+i*47*DK,c=Math.floor(o/PNT),A=acikUrun(s),B=PNI.filter(k=>A.includes(k));if(!B.length)return null;const w={};for(let j=0;j<Math.min(L>1?3:2,B.length);j++){const k=B[Math.floor(ksH(c,i,j,11)*B.length)];w[k]=(w[k]||0)+(RC[k]?1:2)}
 const v=Object.entries(w).reduce((a,[k,n])=>a+n*degeri(k),0),tip=1+aletKat('semaver',s);return{c,w,f:[13,14,15,2,4,0,6][Math.floor(ksH(c,i,12)*7)],ad:GEZGIN[Math.floor(ksH(c,i,13)*GEZGIN.length)],son:(c+1)*PNT-i*47*DK,mutlu:(s.ks.pn.s[i]||0)>=c,oda:Math.round(L*(40+5*s.lv)*tip),fiyat:Math.round((v*1.4+L*(40+5*s.lv))*tip)}}
function konukF(s,i,t){if(!ksVar('pansiyon',s))return null;const q=pnMisafir(s,i,t);if(!q||q.mutlu||!Object.entries(q.w).every(([k,n])=>elde(s,k)>=n))return null;for(const k in q.w)cik(s,k,q.w[k]);s.coin+=q.fiyat;s.ks.pn.s[i]=q.c;return{...q,x:5+Math.round(q.fiyat/40)}}

/* ---- kayıt temizliği ve birleştirme ---- */
function ksTemiz(o){const F=ksBos(),f=F.ks,k=obj(o.ks),tarih=d=>typeof d==='string'&&d.length<12&&gunNo(d)?d:'';
 for(const b in KSB)if(k.b?.[b])f.b[b]=1;for(const c in CEVHER){const n=num(k.cv?.[c],0,1e6)|0;if(n)f.cv[c]=n}
 f.da=dagTemiz(o);
 for(const a in ALET){const n=num(k.al?.[a],0,3)|0;if(n)f.al[a]=n}
 f.rs=rsTemiz(k.rs);
 for(let i=0;i<PNO;i++){const n=num(k.pn?.o?.[i],0,3)|0,c=num(k.pn?.s?.[i]);if(n)f.pn.o[i]=n;if(c)f.pn.s[i]=c}return F}
/* M: coin birleşmiş kayıt. İki tarafın da ödediği şeyin parası bir kez geri verilir. */
function ksBirlestir(T,Y,U,M){const B=ksBos().ks,b=o=>{const k=o.ks||{},f={};for(const a in B)f[a]=k[a]??B[a];f.da={...B.da,...f.da};f.rs=rsGecis(f.rs);f.pn={...B.pn,...f.pn};return f},t=b(T),y=b(Y),u=b(U),m=M.ks={};
 m.b={...u.b,...y.b};for(const k in y.b)if(u.b[k]&&!t.b[k])M.coin+=KSB[k].c;m.cv=farkMap(t.cv,y.cv,u.cv);
 m.al=enMap(y.al,u.al);for(const k in m.al)for(let i=t.al[k]||0;i<Math.min(y.al[k]||0,u.al[k]||0);i++){M.coin+=ALC[i];for(const c in ALET[k].m[i])m.cv[c]=(m.cv[c]||0)+ALET[k].m[i][c]}
 m.da=dagBirlestir({...T,ks:t},{...Y,ks:y},{...U,ks:u},M,m.cv);
 m.rs=rsBirlestir({...T,ks:t},{...Y,ks:y},{...U,ks:u},M);
 m.pn={o:enMap(y.pn.o,u.pn.o),s:enMap(y.pn.s,u.pn.s)};for(const i in m.pn.o)for(let L=t.pn.o[i]||0;L<Math.min(y.pn.o[i]||0,u.pn.o[i]||0);L++)if(i>0||L>0)M.coin+=odaC(+i,L);}
/* hazır resmi inmezse kullanılacak basit çizimler */
for(const[k,b]of[['maden','onar'],['vagon','onar'],['pansiyon','konak'],...Object.keys(CEVHER).map(k=>['cv_'+k,'inci']),...Object.keys(RC).filter(k=>RC[k].b==='takici').map(k=>[k,'inci']),['b_takici','onar'],...Object.keys(ALET).map(k=>['at_'+k,k==='olta'?'olta':'onar']),...[8,9,10,11,12,13,14,15].map(i=>['yz'+i,'yz'+i%8])])IC[k]??=IC[b]||IC.hediye;
