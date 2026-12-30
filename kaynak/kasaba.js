/* ---------- İş kasabası: aletler, pansiyon, çalışanlar. Dağ dag.js, lokanta restoran.js içinde ----------
   Kurallar burada, sayfaya dokunmaz: adı F ile biten işlevler verilen kaydı (s) değiştirir, sonucu döndürür.
   Kayıt s.ks: b kurulan binalar, cv cevherler, da dağ, al alet kademeleri, rs lokanta, pn pansiyon (o oda, s ağırlanan tur), cl çalışanlar */
const KSB={ // seviye, fiyat, haritadaki yer
restoran:{n:'Lokanta',lv:14,c:15000,h:'Çiftliğinin kendi lokantası. Raflara yiyecek koyarsın, kendiliğinden satılır, para kasada birikir. Acele yok, kimse küsmez.'},
buro:{n:'İş bürosu',lv:16,c:12000,at:[3490,1604],h:'Bakıcı ve aşçı burada iş arıyor. Çalıştıkça ustalaşırlar.'},
pansiyon:{n:'Göl pansiyonu',lv:18,c:25000,at:[4255,1945],h:'Göl kenarında altı odalı bir ev. Odaları tek tek aç, misafirleri kendi ürünlerinle ağırla.'}};
/* köy haritasındakiler */
const KSK=Object.keys(KSB).filter(b=>KSB[b].at);
const ksBos=()=>({ks:{b:{},cv:{},da:{k:0,t:0,s:0},al:{},rs:rsBosK(),pn:{o:{},s:{}},cl:{}}});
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
semaver:{ad:['Bakır semaver','Gümüş semaver','Altın semaver'],oz:['Lokantanın fiyatı ve pansiyonun ücreti yüzde 6 artar.','Lokantanın fiyatı ve pansiyonun ücreti yüzde 12 artar.','Lokantanın fiyatı ve pansiyonun ücreti yüzde 20 artar.'],m:[{bakir:14,komur:10},{gumus:12,bakir:16},{altinc:14,zumrut:4}]},
fener:{ad:['Bakır fener','Gümüş fener','Kristal fener'],oz:['Dağın vagonu 10 saatlik cevher alır.','Dağın vagonu 12 saatlik cevher alır.','Dağın vagonu 14 saatlik cevher alır.'],m:[{bakir:5,komur:8},{gumus:6,ametist:3},{ametist:8,elmas:1}]}};
const aletSev=(k,s=S)=>s.ks.al[k]||0,ALN={sulama:[0,4,12,60],orak:[0,3,10,60]};
const aletKat=(k,s=S)=>({terazi:[1,1.03,1.06,1.1],tencere:[1,.9,.82,.75],semaver:[0,.06,.12,.2],olta:[0,.34,.67,1]})[k][aletSev(k,s)];
const cvYeter=(s,m)=>Object.entries(m).every(([k,n])=>cvElde(s,k)>=n);
function aletF(s,k){const L=aletSev(k,s),d=ALET[k];if(!d||!s.bl.takici||L>=3||s.coin<ALC[L]||!cvYeter(s,d.m[L]))return false;s.coin-=ALC[L];for(const c in d.m[L])cvVer(s,c,-d.m[L][c]);s.ks.al[k]=L+1;return true}
function cvSatF(s,k,n){n=Math.min(n,cvElde(s,k));if(!CEVHER[k]||!(n>0))return 0;cvVer(s,k,-n);const c=n*CEVHER[k][1];s.coin+=c;return c}

/* ---- çalışanlar: bugünün ücreti, ustalık (çalışılan gün) ve toplanmayı bekleyen sepet ---- */
const GUNMS=24*SA,USTA_AD=['Çırak','Kalfa','Usta'],USTA_GUN=[0,2,7],SEPET_SA=[8,12,16];
const CALISAN={bakici:{n:'Bakıcı Gül',f:9,u:l=>200+l*25,oz:'Her saat sepete süt, yumurta gibi hayvan ürünü koyar.'},asci:{n:'Aşçı Emre',f:10,u:l=>150+l*20,oz:'Yemeklerin pişme süresini kısaltır.'}};
const SEPETLI=['bakici'],clVar=(k,s,t)=>!!s.ks.cl[k]&&s.ks.cl[k].b>t,clGun=(k,s,t)=>{const c=s.ks.cl[k];return c?Math.max(0,c.g-Math.max(0,c.b-t)/GUNMS):0};
const clUsta=(k,s,t)=>{const g=clGun(k,s,t);return g>=USTA_GUN[2]?2:g>=USTA_GUN[1]?1:0},clEtki=(k,s,t)=>clVar(k,s,t)?({asci:[.1,.15,.2]})[k][clUsta(k,s,t)]:0;
const clUcret=(k,gun,s)=>Math.round(CALISAN[k].u(s.lv)*gun*(gun>=7?.85:gun>=3?.95:1)/10)*10;
function clHavuz(k,s){const v=CALISAN[k].u(s.lv)/9,A=Object.keys(GR).filter(g=>GR[g].lv<=s.lv&&!GR[g].at&&!GR[g].es).map(g=>[GR[g].out,degeri(GR[g].out)]);const B=A.filter(q=>q[1]<=v*1.6&&q[1]>=v/4);return B.length?B:[A.sort((a,b)=>Math.abs(a[1]-v)-Math.abs(b[1]-v))[0]]}
/* sepette biriken tam saat; en: ustalığın izin verdiği en çok saat */
function sepetSaat(k,s,t){const c=s.ks.cl[k];if(!c||!SEPETLI.includes(k))return{n:0,en:0};const son=Math.min(t,c.b),en=SEPET_SA[clUsta(k,s,son)];return{n:Math.max(0,Math.min(en,Math.floor((son-c.t)/SA))),en}}
/* az: yalnız ilk şu kadar saatin ürünü */
function sepet(k,s,t,az=99){const c=s.ks.cl[k];if(!c||!SEPETLI.includes(k))return{};const u=clUsta(k,s,Math.min(t,c.b)),n=Math.min(az,sepetSaat(k,s,t).n),H=clHavuz(k,s),v=CALISAN[k].u(s.lv)/9*(1+.15*u),o={},b=Math.floor(c.t/SA);for(let h=1;h<=n;h++){const[i,d]=H[Math.floor(ksH(b+h,CALISAN[k].f)*H.length)];o[i]=(o[i]||0)+Math.max(1,Math.round(v/d))}return o}
/* Ambara sığan saatlerin ürünü alınır, kalanı sepette bekler. Başlamış saat silinmez; sepet dolup taştıysa fazlası gider. */
function sepetF(s,k,t){const say=o=>Object.values(o).reduce((a,b)=>a+b,0),c=s.ks.cl[k],{n:sa,en}=sepetSaat(k,s,t);if(!sa)return null;let h=sa,o=sepet(k,s,t);const bos=s.cap-say(s.store);while(h>0&&say(o)>bos)o=sepet(k,s,t,--h);if(!h)return{dolu:say(sepet(k,s,t))};for(const i in o)s.store[i]=elde(s,i)+o[i];
 c.t=sa>=en?Math.min(t,c.b)-(sa-h)*SA:c.t+h*SA;return{o,n:say(o),kalan:sa-h}}
/* Çiftçi, garson ve madenci Aralık 2026'da oyundan kalktı: kalan günlerinin ücreti (çiftçinin toplanmamış sepetiyle) bir kez geri verilir. Kayıt temizlenince silindiklerinden ikinci kez verilmez. */
const CL_KALKTI=Date.UTC(2026,11,30,12),clIade=o=>[['ciftci',0,200,25],['garson',CL_KALKTI,150,20],['madenci',CL_KALKTI,250,30]].reduce((a,[k,en,x,y])=>{const c=o.ks?.cl?.[k],g=c?(num(c.b)-Math.max(en,num(c.t)))/GUNMS:0;return a+(g>0?Math.round(Math.min(14,g)*(x+Math.max(1,num(o.lv,1,99))*y)/10)*10:0)},0);
function iseF(s,k,gun,t){if(!CALISAN[k]||![1,3,7].includes(gun)||!ksVar('buro',s))return false;const u=clUcret(k,gun,s),c=s.ks.cl[k];if(s.coin<u||c&&c.b-t>14*GUNMS)return false;s.coin-=u;s.ks.cl[k]=c&&c.b>t?{...c,b:c.b+gun*GUNMS,g:c.g+gun}:{b:t+gun*GUNMS,g:(c?.g||0)+gun,t};return true}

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
 for(let i=0;i<PNO;i++){const n=num(k.pn?.o?.[i],0,3)|0,c=num(k.pn?.s?.[i]);if(n)f.pn.o[i]=n;if(c)f.pn.s[i]=c}
 for(const c in CALISAN){const q=k.cl?.[c];if(q&&num(q.b))f.cl[c]={b:num(q.b),g:num(q.g,0,9999)|0,t:num(q.t)}}return F}
/* M: coin birleşmiş kayıt. İki tarafın da ödediği şeyin parası bir kez geri verilir. */
function ksBirlestir(T,Y,U,M){const B=ksBos().ks,b=o=>{const k=o.ks||{},f={};for(const a in B)f[a]=k[a]??B[a];f.da={...B.da,...f.da};f.rs=rsGecis(f.rs);f.pn={...B.pn,...f.pn};return f},t=b(T),y=b(Y),u=b(U),m=M.ks={};
 m.b={...u.b,...y.b};for(const k in y.b)if(u.b[k]&&!t.b[k])M.coin+=KSB[k].c;m.cv=farkMap(t.cv,y.cv,u.cv);
 m.al=enMap(y.al,u.al);for(const k in m.al)for(let i=t.al[k]||0;i<Math.min(y.al[k]||0,u.al[k]||0);i++){M.coin+=ALC[i];for(const c in ALET[k].m[i])m.cv[c]=(m.cv[c]||0)+ALET[k].m[i][c]}
 m.da=dagBirlestir({...T,ks:t},{...Y,ks:y},{...U,ks:u},M,m.cv);
 m.rs=rsBirlestir({...T,ks:t},{...Y,ks:y},{...U,ks:u},M);
 m.pn={o:enMap(y.pn.o,u.pn.o),s:enMap(y.pn.s,u.pn.s)};for(const i in m.pn.o)for(let L=t.pn.o[i]||0;L<Math.min(y.pn.o[i]||0,u.pn.o[i]||0);L++)if(i>0||L>0)M.coin+=odaC(+i,L);
 m.cl={};for(const k of _an(u.cl,y.cl)){const a=t.cl[k],p=y.cl[k],q=u.cl[k];if(!p||!q){m.cl[k]=p||q;continue}m.cl[k]=ayniMi(p,a)?q:ayniMi(q,a)?p:{b:Math.max(p.b,q.b),g:Math.max(p.g,q.g),t:Math.max(p.t,q.t)};const e=Math.min(p.g-(a?.g||0),q.g-(a?.g||0));if(e>0)M.coin+=clUcret(k,e,M)}}
/* hazır resmi inmezse kullanılacak basit çizimler */
for(const[k,b]of[['maden','onar'],['vagon','onar'],['pansiyon','konak'],['buro','yz5'],...Object.keys(CEVHER).map(k=>['cv_'+k,'inci']),...Object.keys(RC).filter(k=>RC[k].b==='takici').map(k=>[k,'inci']),['b_takici','onar'],...Object.keys(ALET).map(k=>['at_'+k,k==='olta'?'olta':'onar']),...[8,9,10,11,12,13,14,15].map(i=>['yz'+i,'yz'+i%8])])IC[k]??=IC[b]||IC.hediye;
