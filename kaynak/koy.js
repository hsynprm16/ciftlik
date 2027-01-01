/* ---------- Köy: onarım, dostluk, tren, pazar, şenlik, müze, konak ----------
   Kurallar burada, sayfaya dokunmaz: adı F ile biten işlevler verilen kaydı (s) değiştirir, sonucu döndürür.
   Kayıt: kt onarıma verilenler, kk oyuncu katkısı, do dostluk puanı, dg günlük haklar, tr tren, pz pazar, sn şenlik, mz müze, ko konak, kb alınmış ödüller */
const KOY_LV=5;
const KOY={ // seviye, haritadaki yer, üç aşamanın malzemesi, canlanınca gelen kalıcı kazanç
cesme:{n:'Köy çeşmesi',lv:5,at:[3700,1722],m:[{bugday:20,havuc:10},{domates:12,ekmek:4},{peynir:3,kurabiye:4}],oz:'Suladığın ekinler daha çabuk büyür.',h:'Köyün suyu yıllardır akmıyor. Önce buradan başlayalım.'},
okul:{n:'Köy okulu',lv:7,at:[3262,1462],m:[{ekmek:6,yumurta:12},{kazak:2,patates:12},{un:6,kurabiye:6,aycicegi:8}],oz:'Kazandığın puan yüzde 5 artar.',h:'Elif Öğretmen çatısı akan sınıfta ders anlatıyor.'},
degirmen:{n:'Yel değirmeni',lv:9,at:[4252,1580],m:[{bugday:60,tereyagi:2},{un:12,misir:25},{aycicekyagi:3,seker:3,pogaca:3}],oz:'Un, şeker ve yağ üçte bir daha çabuk hazır olur.',h:'Kanatları kırık, ama taşı hâlâ sağlam.'},
iskele:{n:'Balıkçı iskelesi',lv:11,at:[3852,1990],m:[{alabalik:5,zeytinyagi:2},{balik:5,kilim:2},{corba:5,levrek:4,mum:2}],oz:'Tuttuğun balık bazen bir tane fazla gelir.',h:'Balıkçı Rıza teknesini bağlayacak yer arıyor.'},
cay:{n:'Çay bahçesi',lv:13,at:[3275,1968],m:[{komposto:6,atki:3},{sutlac:5,pasta:3},{kahvalti:5,sabun:3,gomlek:3}],oz:'Her gün bir bardak çay ikramı: 15 dakika puanlar 1,5 kat.',h:'Çınarın altındaki masalar boş kalmasın.'},
istasyon:{n:'Tren istasyonu',lv:15,at:[3735,1372],m:[{kilim:6,gomlek:3},{manti:6,yastik:3},{gulsuyu:2,lokum:3,kahvalti:8}],oz:'Köye tren gelir, yolcular iyi para verir.',h:'Son tren geçeli on yıl olmuş.'},
muze:{n:'Köy müzesi',lv:17,at:[4000,1596],m:[{pekmez:3,atki:6},{asure:6,gulrecel:2},{demlicay:6,uzumsuyu:6,gulsuyu:3}],oz:'Tarlada, gölde ve trende eski eşyalar bulunur.',h:'Toprağın altında kim bilir neler saklı.'},
konak:{n:'Eski konak',lv:20,at:[3272,1712],m:[{limonata:5,yorgan:2},{kunefe:3,tart:5},{baklava:6,kunefe:3,kaymak:5}],oz:'Kapısı açılır, odalarını birlikte döşersiniz.',h:'Göle bakan bu ev bir gün sizin olabilir.'},
firin:{n:'Köy fırını',lv:22,at:[3490,1604],m:[{asure:6,kaymak:5},{tart:6,limonrecel:5,yorgan:2},{kunefe:6,lokum:5,ahudusuyu:5}],oz:'Mutfakta ve fırında yemekler yüzde 10 daha çabuk pişer.',h:'Fırıncı Nuri’nin ocağı kışın çöktü, köy ekmeği kasabadan alıyor.'},
klinik:{n:'Hayvan kliniği',lv:25,at:[4060,1778],m:[{cevizlikek:8,yorgan:4},{pilav:6,gulsuyu:3,yastik:5},{zerde:8,serbet:6,kaymak:5}],oz:'Yem verdiğin hayvanların ürünü yüzde 10 daha çabuk hazır olur.',h:'Veteriner Gül hastalarına ahırda bakıyor. Ona sıcak bir yer lazım.'},
lunapark:{n:'Köy lunaparkı',lv:28,at:[3522,2056],m:[{kuruyemis:8,limonata:7},{findikezme:7,enginarz:5,baklava:4},{helva:12,simit:16,serbet:5}],oz:'Her gün dönme dolapta bir tur: altın, inci ve bolca kahkaha.',h:'Dönme dolap yıllar önce durdu. Çocuklar hâlâ etrafında oynuyor.'}};
const KOY_TAM=3*Object.keys(KOY).length;
const ASAMA_INCI=[3,5,10];
/* köylüler FO ile aynı sırada. sev: sevdikleri, dg: doğum günü, tarif: 3. kalpte öğretilen, sus: 5. kalpte gelen hatıra */
const DOST=[
{n:'Ayşe Teyze',sev:['recel','yogurt','atki'],dg:'3-14',tarif:'tarhana',sus:'k_sardunya',hik:['Kapımı çalan olmayınca çayı tek bardak demliyordum. Bundan sonra iki bardak koyacağım.','Bu sardunyaları gelin geldiğim yıl diktim. Kış demedi, yaz demedi, hep açtı.','Tarhanamın tarifini kızıma bile yazmadım. Sana anlatacağım, ama tuzunu kendin bulacaksın.','Torunum aradı, “Babaanne sesin gülüyor” dedi. Sebebini söylemedim, sen anladın.','Bu saksılar artık senin. Dibine su, yanına laf eksik etme, yeter.']},
{n:'Mehmet Amca',sev:['ekmek','pogaca','kazak'],dg:'10-29',tarif:'gozleme',sus:'k_kagni',hik:['Toprağın sesi olur evlat. Sabah erken dinlersen ne istediğini söyler.','Babam bu tarlayı iki öküzle sürerdi. Akşam eve türkü söyleyerek dönerdi.','Rahmetli hanım gözlemeyi sacda böyle çevirirdi. Bak, elini korkak alıştırma.','Bu sene bir köşeyi boş bıraktım. Senin istediğini ekelim dedim.','Dedemin kağnısını onardım. Çürümesin diye değil, sende dursun diye.']},
{n:'Zeynep',sev:['limonata','cilek','dondurma'],dg:'6-21',tarif:'meyvesalata',sus:'k_bisiklet',hik:['Şehirde okudum, herkes dönmem dedi. Döndüm işte, pişman da değilim.','Sahilde bir film gecesi yapsak ya. Perde benden, mısır senden.','Annem her pikniğe bu meyve salatasını koyardı. Sırrı en sona sıkılan bal.','Bisikletimle bütün köyü dolaştım. En güzel yokuş senin çiftliğine inen.','Yeni bisiklet aldım, eskisini çiçekle doldurdum. Bahçene çok yakışacak.']},
{n:'Muhtar Kemal',sev:['kahvalti','demlicay','kilim'],dg:'4-23',tarif:'keskek',sus:'k_cinar',hik:['Otuz yıldır mühür bende. İlk kez biri bana “Köy için ne yapabilirim?” diye sordu.','Şu meydanda düğün de gördüm, cenaze de. En çok çocuk sesini özledim.','Keşkek tek kişiyle dövülmez. Al tokmağı, karşıma geç.','Defterime bir satır yazdım: “Bu yıl köyün ışıkları geri geldi.”','Meydandaki çınardan bir fidan ayırdım. Gölgesinde torunlarınız otursun.']},
{n:'Elif Öğretmen',sev:['elma','kurabiye','sabun'],dg:'11-24',tarif:'pankek',sus:'k_tahta',hik:['Sınıfta on iki çocuk var, hepsi de senin çiftliğini çiziyor.','Yağmurda tavanın altına kova koyuyorduk. Çocuklar buna “müzik dersi” diyordu.','Cuma günleri çocuklarla pankek yaparız. Sana da öğreteyim, bir gün sen getirirsin.','Ali okumayı söktü. İlk okuduğu kelime tabelandaki “çiftlik” oldu.','Eski kara tahtamıza çocuklar senin için bir şey yazdı. Silmeye kıyamadım.']},
{n:'Balıkçı Rıza',sev:['balik','ekmek','limon'],dg:'7-1',tarif:'balikekmek',sus:'k_sandal',hik:['Balık sabır işidir. Konuşan değil, susan tutar. Ben hariç.','Fırtınada bir gece feneri göremedim. O gün bugündür her akşam ışığı ben yakarım.','İyi balık ekmeğin yarısı balık, yarısı manzaradır. Tarif bu kadar.','Kızım denizci oldu. Her limandan bir kart atıyor, hepsini sana okuyacağım.','İlk sandalım emekli oldu. İçine çiçek ektim, artık senin bahçende demirlesin.']},
{n:'Fırıncı Nuri',sev:['un','tereyagi','simit'],dg:'1-9',tarif:'kandil',sus:'k_tasfirin',hik:['Sabah dörtte kalkarım. Köyün uykusu ekmek kokusuyla açılsın isterim.','Ustam “Hamur elini tanır” derdi. Yirmi yıl sonra anladım.','Kandil simidini ilk kez dükkân dışında birine öğretiyorum. Susamı bol tut.','Dün senin ununla yaptım. Öğlene tek ekmek kalmadı.','Bahçene küçük bir taş fırın ördüm. İlk ekmeği beraber atarız.']},
{n:'Nermin Hanım',sev:['lavanta','gulsuyu','cay'],dg:'5-6',tarif:'kolonya',sus:'k_kelebek',hik:['Dizlerim izin verse pazara kendim çıkardım. İyi ki sen varsın.','Gençken köyün terzisiydim. Yarısının gelinliğini ben diktim.','Kolonyayı misafire dökerken gözüne bak, derdi annem. Tarifi de bu kadar zarif işte.','Penceremden senin tarlaların görünüyor. Akşamları radyoyu kapatıp onu izliyorum.','Bahçemdeki kelebekler çoğaldı, bir köşesini sana ayırdım. Yerlerini değiştirme, küserler.']}];
const KALP=[20,60,130,230,360],HEDIYE_PUAN=[4,10],TARIF_KALP=3;
/* müze: ad, takım */
const ESKI={amfora:['Amfora','comlek'],kandil:['Yağ kandili','comlek'],kase:['Boyalı kâse','comlek'],testi:['Toprak testi','comlek'],tabak:['Çini tabak','comlek'],
altinsikke:['Altın sikke','hazine'],gumussikke:['Gümüş sikke','hazine'],yuzuk:['Taşlı yüzük','hazine'],kolye:['Boncuk kolye','hazine'],tac:['Küçük taç','hazine'],
ammonit:['Ammonit','fosil'],trilobit:['Trilobit','fosil'],yaprakfosil:['Yaprak fosili','fosil'],balikfosil:['Balık fosili','fosil'],dinodis:['Dinozor dişi','fosil'],
cepsaati:['Cep saati','hatira'],gramofon:['Gramofon','hatira'],radyo:['Lambalı radyo','hatira'],anahtar:['Demir anahtar','hatira'],dikis:['Dikiş makinesi','hatira']};
const TAKIM={comlek:['Toprağın elleri','k_amfora'],hazine:['Kayıp hazine','k_sandik'],fosil:['Taşın belleği','k_ammonit'],hatira:['Dededen kalanlar','k_gramofon']},TAKIM_INCI=10;
/* konak: oda, eşyanın odadaki yeri, üç seçenek [ad, fiyat] */
const ODA={salon:'Salon',yatak:'Yatak odası',mutfak:'Mutfak',teras:'Teras'};
const _es=(n,o,p,a,b,c,f)=>({n,o,p,s:{a:[a,f],b:[b,f*2],c:[c,f*3]}});
const ESYA={
s_hali:_es('Halı','salon',[255,362],'Köy kilimi','Mavi halı','Çiçekli halı',900),s_koltuk:_es('Koltuk','salon',[175,258],'Ahşap divan','Turkuaz kanepe','Gül kanepe',2000),s_masa:_es('Sehpa','salon',[265,362],'Kütük sehpa','Pirinç sehpa','Kalp sehpa',1100),s_lamba:_es('Lamba','salon',[495,250],'Hasır lamba','Ayaklı lamba','Çiçek lamba',800),
y_hali:_es('Halı','yatak',[365,360],'Yün post','Lacivert halı','Papatya halı',900),y_yatak:_es('Yatak','yatak',[160,300],'Ahşap yatak','Cibinlikli yatak','Bulut yatak',3000),y_dolap:_es('Dolap','yatak',[505,236],'Ceviz dolap','Boyalı dolap','Aynalı dolap',2200),y_ayna:_es('Komodin','yatak',[285,238],'Tahta komodin','Mermer komodin','Pembe komodin',1000),
m_ocak:_es('Ocak','mutfak',[110,246],'Kuzine soba','Turkuaz ocak','Kırmızı ocak',2400),m_masa:_es('Yemek masası','mutfak',[330,356],'Köy masası','Yuvarlak masa','Bistro masası',1800),m_raf:_es('Raf','mutfak',[475,104],'Tabaklık','Baharat rafı','Çiçekli raf',1200),m_saksi:_es('Pencere önü','mutfak',[300,146],'Fesleğen','Limon ağacı','Sardunya',600),
t_salincak:_es('Salıncak','teras',[155,270],'Tahta salıncak','Hasır salıncak','Gelin salıncağı',2600),t_masa:_es('Çay masası','teras',[355,350],'Fıçı masa','Çini masa','Beyaz masa',1300),t_cicek:_es('Çiçeklik','teras',[490,240],'Lavantalık','Gül tarhı','Begonvil',900),t_fener:_es('Işıklar','teras',[300,72],'Gemici feneri','Ampul dizisi','Yıldız fenerler',1000)};

/* ---- yardımcılar ---- */
const degeri=k=>IT[k][1],elde=(s,k)=>(CEVHER[k]?s.ks.cv:s.store)[k]||0,cik=(s,k,n)=>{if(CEVHER[k])return cvVer(s,k,-n);s.store[k]=elde(s,k)-n;if(!(s.store[k]>0))delete s.store[k]};
/* bir ürünün elde edilebildiği ilk seviye */
const sevAc=k=>CEVHER[k]?DAG_LV:CR[k]?CR[k].lv:RC[k]?Math.max(RC[k].lv,BI[RC[k].b].lv,...Object.keys(RC[k].in).map(sevAc)):FISH[k]||Object.values(GR).find(g=>g.out===k)?.lv||99;
const acikUrun=s=>s===S?istenir():Object.keys(IT).filter(k=>k!=='yem'&&RC[k]?.b!=='takici'&&RC[k]?.d===undefined&&sevAc(k)<=s.lv);
/* günlük hak yenilendi mi: geri alınan saat hak kazandırmaz, çok ileri kalmış tarih de kilitlemez */
const yeniGun=(eski,g)=>{const f=gunNo(g)-gunNo(eski);return!eski||f>0||f<-2};
const koyBos=()=>({kt:{},kk:{1:{},2:{}},do:{},dg:{},tr:null,pz:{h:'',u:[],d:'',n:0},sn:{a:'',d:'',n:0,p:{1:0,2:0}},mz:{},ko:{v:{},y:{}},kb:{}});

/* ---- onarım ---- */
const ihtiyac=(y,a)=>KOY[y].m[a]||{},verilen=(y,a,k,s=S)=>s.kt?.[`${y}:${a}:${k}`]||0;
const asamaTam=(y,a,s)=>Object.entries(ihtiyac(y,a)).every(([k,n])=>verilen(y,a,k,s)>=n);
function asama(y,s=S){let a=0;while(a<3&&asamaTam(y,a,s))a++;return a}
const kazanc=(y,s=S)=>asama(y,s)>=3?1:0,koyCan=(s=S)=>Object.keys(KOY).reduce((a,y)=>a+asama(y,s),0);
const asamaOdul=(y,a)=>({altin:Math.round(Object.entries(ihtiyac(y,a)).reduce((t,[k,n])=>t+n*degeri(k),0)*.5/10)*10,inci:ASAMA_INCI[a]});
function onarF(s,y,k,n,ben){const a=asama(y,s),ist=KOY[y]&&ihtiyac(y,a)[k];if(!ist||s.lv<KOY[y].lv)return null;n=Math.min(n,elde(s,k),ist-verilen(y,a,k,s));if(!(n>0))return null;
 cik(s,k,n);const v=n*degeri(k),q=`${y}:${a}:${k}`;s.kt[q]=(s.kt[q]||0)+n;s.kk[ben][y]=(s.kk[ben][y]||0)+v;s.coin+=v;return{n,altin:v,x:Math.max(1,Math.round(v/9)),oduller:koyOdul(s)}}

/* ---- bir kez verilen ödüller: aynı liste hem oyunda hem birleştirmede kullanılır ---- */
const susVer=(s,k,n)=>{s.env[k]=(s.env[k]||0)+n;if(!(s.env[k]>0))delete s.env[k]};
const SENLIK_HEDEF=1000,SENLIK_INCI=10;
const koyOduller=s=>[...Object.keys(KOY).flatMap(y=>[0,1,2].map(a=>({k:`${y}:${a+1}`,t:'asama',y,a:a+1,ol:s=>asama(y,s)>a,ver(s,q){const o=asamaOdul(y,a);s.coin=Math.max(0,s.coin+q*o.altin);s.inci=Math.max(0,s.inci+q*o.inci)}}))),
 ...DOST.map((d,f)=>({k:'d'+f,t:'dost',f,ol:s=>kalpSev(f,s)>=5,ver(s,q){susVer(s,d.sus,q)}})),
 ...Object.keys(TAKIM).map(t=>({k:'t:'+t,t:'takim',m:t,ol:s=>Object.keys(ESKI).every(k=>ESKI[k][1]!==t||s.mz[k]),ver(s,q){susVer(s,TAKIM[t][1],q);s.inci=Math.max(0,s.inci+q*TAKIM_INCI)}})),
 ...(s.sn.a?[{k:'s:'+s.sn.a,t:'senlik',ol:s=>s.sn.p[1]+s.sn.p[2]>=SENLIK_HEDEF,ver(s,q){s.inci=Math.max(0,s.inci+q*SENLIK_INCI)}}]:[])];
function koyOdul(s){const L=[];for(const o of koyOduller(s))if(!s.kb[o.k]&&o.ol(s)){s.kb[o.k]=1;o.ver(s,1);L.push(o)}return L}

/* ---- dostluk ---- */
const kalpSev=(f,s=S)=>{const p=s.do?.[f]||0;let n=0;while(n<5&&p>=KALP[n])n++;return n};
const dogumMu=(f,g)=>g.split('-').slice(1).map(Number).join('-')===DOST[f].dg,dostArt=(s,f,n)=>{s.do[f]=(s.do[f]||0)+n;return koyOdul(s)};
function dostF(s,f,k,g){if(!elde(s,k)||!yeniGun(s.dg[f]?.[0],g))return 0;const n=HEDIYE_PUAN[DOST[f].sev.includes(k)?1:0]*(dogumMu(f,g)?2:1);cik(s,k,1);s.dg[f]=[g,n];dostArt(s,f,n);return n}
const dostTarif=(r,s=S)=>RC[r]?.d===undefined||kalpSev(RC[r].d,s)>=TARIF_KALP;

/* bir atölyenin tarifleri: açık olanlar kısa süreliden uzuna, kilitliler sonda açılacakları sırayla */
const tarifSira=(b,s=S)=>{const k=([r,o])=>o.lv>s.lv||!dostTarif(r,s);return Object.entries(RC).filter(([,o])=>o.b===binaC(b)).sort((x,y)=>k(x)-k(y)||(k(x)?x[1].lv-y[1].lv:x[1].t-y[1].t||degeri(x[0])-degeri(y[0])))};

/* ---- tren ---- */
const TREN_KAL=6*SA,TREN_ARA=2*SA;
const trenOdul=y=>Math.round(y.reduce((a,q)=>a+q.c,0)*.25);
function trenF(s,t){if(!kazanc('istasyon',s))return false;if(s.tr&&!s.tr.at&&t>=s.tr.end){s.tr={at:t+TREN_ARA};return true}if(s.tr&&!(s.tr.at<=t))return false;
 const A=acikUrun(s).sort((a,b)=>degeri(a)-degeri(b)),F=[0,1,2,3,4,5,6,7].sort(()=>Math.random()-.5),K=[];while(K.length<Math.min(4,A.length)){const k=A[Math.random()<.6?Math.max(0,A.length-1-(Math.random()*12|0)):Math.random()*A.length|0];if(!K.includes(k))K.push(k)}
 s.tr={end:t+TREN_KAL,y:K.map((k,i)=>{const n=RC[k]?1+(Math.random()*2|0):CR[k]?4+(Math.random()*5|0):2+(Math.random()*3|0);return{f:F[i],k,n,c:Math.round(n*sFiy(k,s)*1.7+12),x:Math.round(n*degeri(k)/8)+4,d:0}})};return true}
function trenVerF(s,i,t){const q=s.tr?.y?.[i];if(!q||q.d||elde(s,q.k)<q.n)return null;cik(s,q.k,q.n);q.d=1;s.coin+=q.c;const L=s.tr.y,b=L.every(q=>q.d);let ek=0;if(b){ek=trenOdul(L);s.coin+=ek;s.inci+=2;s.tr={at:t+TREN_ARA}}return{c:q.c,x:q.x,f:q.f,bitti:b,ek}}

/* ---- köy pazarı: haftanın üç ürünü ---- */
const PAZAR_GUN=12,PAZAR_KAT=1.6;
function pazarHafta(h,s=S){if(s.pz.h===h&&s.pz.u.length)return s.pz.u;let q=Math.round(gunNo(h)/7)*7919+31;const r=()=>(q=q*16807%2147483647)/2147483647;for(let i=0;i<5;i++)r();
 const A=Object.keys(IT).filter(k=>k!=='yem'&&RC[k]?.d===undefined&&sevAc(k)<=Math.max(5,s.lv-1)).sort((a,b)=>degeri(b)-degeri(a)||(a<b?-1:1)).slice(0,24),U=[];while(U.length<Math.min(3,A.length)){const k=A[Math.floor(r()*A.length)];if(!U.includes(k))U.push(k)}
 s.pz={...s.pz,h,u:U};return U}
const pazarKalan=(g,s=S)=>yeniGun(s.pz.d,g)?PAZAR_GUN:Math.max(0,PAZAR_GUN-s.pz.n);
function pazarF(s,k,n,h,g){if(!pazarHafta(h,s).includes(k))return null;n=Math.min(n,elde(s,k),pazarKalan(g,s));if(!(n>0))return null;if(yeniGun(s.pz.d,g)){s.pz.d=g;s.pz.n=0}s.pz.n+=n;cik(s,k,n);const c=Math.round(n*sFiy(k,s)*PAZAR_KAT);s.coin+=c;return{n,altin:c}}

/* ---- müze ---- */
const parcaAltin=s=>60+s.lv*20;
function parcaF(s,k){if(!kazanc('muze',s))return null;const eksik=Object.keys(ESKI).filter(k=>!s.mz[k]);k??=eksik.length&&Math.random()<.75?eksik[Math.random()*eksik.length|0]:Object.keys(ESKI)[Math.random()*20|0];
 if(s.mz[k]){const c=parcaAltin(s);s.coin+=c;return{k,altin:c,oduller:[]}}s.mz[k]=1;return{k,yeni:1,oduller:koyOdul(s)}}

/* ---- konak ---- */
function esyaF(s,y,a){const e=ESYA[y]?.s[a];if(!e||!kazanc('konak',s))return false;const q=y+':'+a;if(!s.ko.v[q]){if(s.coin<e[1])return false;s.coin-=e[1];s.ko.v[q]=1}s.ko.y[y]=a;return true}

/* ---- lunapark: günde bir tur. Kayıtta [gün, verilen altın] durur, iki telefon aynı gün binerse ödül bir kez sayılır ---- */
const LUNA_INCI=1,lunaOdul=s=>Math.round((100+s.lv*30)/10)*10;
function lunaF(s,g){if(!kazanc('lunapark',s)||!yeniGun(s.dg.luna?.[0],g))return null;const altin=lunaOdul(s);s.dg.luna=[g,altin];s.coin+=altin;s.inci+=LUNA_INCI;return{altin,inci:LUNA_INCI}}

/* ---- şenlik: mevsime göre oyun ---- */
const SENLIK={kartopu:['Kartopu şenliği','Hedefler kar tepelerinin ardından çıkar. Kaybolmadan vur!'],ucurtma:['Uçurtma şenliği','Parmağını basılı tutunca uçurtma yükselir. Yıldızları topla, bulutlara çarpma.'],balikyaris:['Balık yarışı','Gölgeler geçerken dokun. Büyük balık çok, çizme eksi puan!'],hasat:['Hasat şenliği','Sepeti parmağınla kaydır, düşen ürünleri yakala.']},SENLIK_GUN=3;
const senlikTur=g=>{const a=+g.split('-')[1];return a===12||a<3?'kartopu':a<6?'ucurtma':a<9?'balikyaris':'hasat'};
const senlikKalan=(g,s=S)=>yeniGun(s.sn.d,g)?SENLIK_GUN:Math.max(0,SENLIK_GUN-s.sn.n);
function senlikF(s,puan,ben,g){puan=Math.max(0,Math.min(100,Math.round(puan)));const ay=g.split('-').slice(0,2).join('-');if(!senlikKalan(g,s))return{altin:0,x:0,oduller:[]};if(yeniGun(s.sn.d,g)){if(s.sn.a!==ay)s.sn={a:ay,d:g,n:0,p:{1:0,2:0}};s.sn.d=g;s.sn.n=0}
 s.sn.n++;s.sn.p[ben]+=puan;const c=Math.round((20+s.lv*12)*puan/50);s.coin+=c;return{altin:c,x:Math.round(puan/10)+Math.round(s.lv/2),oduller:koyOdul(s)}}

/* ---- kayıt temizliği ve birleştirme ---- */
function koyTemiz(o){const f=koyBos(),tarih=d=>typeof d==='string'&&d.length<12&&gunNo(d)?d:'';
 for(const[q,v]of Object.entries(obj(o.kt))){const[y,a,k]=q.split(':');if(KOY[y]?.m[a]?.[k]&&num(v)>0)f.kt[q]=num(v,0,9999)|0}
 for(const b of[1,2])for(const y in KOY){const n=num(o.kk?.[b]?.[y]);if(n)f.kk[b][y]=n}
 DOST.forEach((_,i)=>{const n=num(o.do?.[i]);if(n)f.do[i]=n;const g=o.dg?.[i];if(Array.isArray(g)&&tarih(g[0]))f.dg[i]=[g[0],num(g[1],0,99)]});if(tarih(o.dg?.cay))f.dg.cay=o.dg.cay;if(Array.isArray(o.dg?.luna)&&tarih(o.dg.luna[0]))f.dg.luna=[o.dg.luna[0],num(o.dg.luna[1],0,9999)|0];
 {const t=obj(o.tr);if(t.at)f.tr={at:num(t.at)};else{const y=arr(t.y).filter(q=>IT[q?.k]).slice(0,4).map(q=>({f:num(q.f,0,7)|0,k:q.k,n:Math.max(1,num(q.n)|0),c:num(q.c),x:num(q.x),d:q.d?1:0}));if(y.length)f.tr={end:num(t.end),y}}}
 {const p=obj(o.pz);if(tarih(p.h))f.pz={h:p.h,u:arr(p.u).filter(k=>IT[k]).slice(0,3),d:tarih(p.d),n:num(p.n,0,99)|0}}
 {const p=obj(o.sn);if(/^\d{4}-\d{1,2}$/.test(p.a||''))f.sn={a:p.a,d:tarih(p.d),n:num(p.n,0,99)|0,p:{1:num(p.p?.[1]),2:num(p.p?.[2])}}}
 for(const k in ESKI)if(o.mz?.[k])f.mz[k]=1;for(const y in ESYA)for(const a in ESYA[y].s)if(o.ko?.v?.[y+':'+a]){f.ko.v[y+':'+a]=1;if(o.ko.y?.[y]===a)f.ko.y[y]=a}
 for(const k in obj(o.kb))if(/^(\w+:[123]|d[0-7]|t:\w+|s:\d{4}-\d{1,2})$/.test(k))f.kb[k]=1;return f}
/* M: coin, inci ve env alanları birleşmiş kayıt. Taban ya da karşı kayıt köyden önce yazılmış olabilir. */
function koyBirlestir(T,Y,U,M,simdi){const b=o=>{const f=koyBos();for(const k in f)if(o[k]!=null)f[k]=o[k];return f},t=b(T),y=b(Y),u=b(U);
 M.kt=farkMap(t.kt,y.kt,u.kt);M.kk={};for(const i of[1,2])M.kk[i]=farkMap(t.kk[i],y.kk[i],u.kk[i]);
 M.do=farkMap(t.do,y.do,u.do);M.dg={...u.dg};for(const k in y.dg){const g=q=>Array.isArray(q)?q[0]:q||'',a=g(y.dg[k]),c=g(u.dg[k]);if(a&&a===c&&g(t.dg[k])!==a&&k!=='cay'){if(k==='luna'){M.coin=Math.max(0,M.coin-Math.min(y.dg.luna[1],u.dg.luna[1]));M.inci=Math.max(0,M.inci-LUNA_INCI)}else M.do[k]=Math.max(0,M.do[k]-y.dg[k][1])}if(gunNo(a)>gunNo(c))M.dg[k]=y.dg[k]}
 M.mz={...u.mz,...y.mz};M.ko={v:{...u.ko.v,...y.ko.v},y:tekMap(t.ko.y,y.ko.y,u.ko.y)};for(const q in y.ko.v)if(u.ko.v[q]&&!t.ko.v[q]){const[e,a]=q.split(':');M.coin+=ESYA[e].s[a][1]}
 M.pz=y.pz.h===u.pz.h&&y.pz.d===u.pz.d?{...u.pz,n:farkTop(t.pz.d===u.pz.d?t.pz.n:0,y.pz.n,u.pz.n)}:gunNo(y.pz.h)>gunNo(u.pz.h)||y.pz.h===u.pz.h&&gunNo(y.pz.d)>gunNo(u.pz.d)?y.pz:u.pz;
 {const p=y.sn,q=u.sn,yn=gunNo(p.d)>gunNo(q.d)?p:q,h=t.sn;if(p.a!==q.a)M.sn=yn;else{const z=h.a===q.a?h.p:{1:0,2:0};M.sn={...yn,n:p.d===q.d?farkTop(h.d===q.d?h.n:0,p.n,q.n):yn.n,p:{1:farkTop(z[1],p.p[1],q.p[1]),2:farkTop(z[2],p.p[2],q.p[2])}}}}
 {const a=t.tr,p=y.tr,q=u.tr;if(p?.y&&q?.y&&p.end===q.end){const L=q.y.map((c,i)=>c.d?c:p.y[i]);M.tr={...q,y:L};if(L.every(c=>c.d)){M.coin+=trenOdul(L);M.inci+=2;M.tr={at:simdi+TREN_ARA}}}else M.tr=a?.y&&p?.at&&q?.y&&q.end===a.end?p:tekSec(a,p,q)??null}
 M.kb={...u.kb,...y.kb};for(const o of koyOduller(M))if(y.kb[o.k]&&u.kb[o.k]&&!t.kb[o.k])o.ver(M,-1);koyOdul(M)}
/* hazır resmi inmezse kullanılacak basit çizimler */
{const E_=(k,b)=>{IC[k]??=IC[b]};for(const[k,b]of[['tarhana','corba'],['gozleme','pogaca'],['meyvesalata','salata'],['keskek','manti'],['pankek','kurabiye'],['balikekmek','ekmek'],['kandil','kurabiye'],['kolonya','gulsuyu']])E_(k,b);
 for(const k in ESKI)IC['m_'+k]??=IC.hediye;for(const[k,b]of[['koy','ev'],['tren','tekne'],['pazar','tezgah'],['muze','kupa'],['konak','ev'],['kalpli','hd_kalp'],['onar','el'],['senlik','hediye'],['dost','yz2'],['lunapark','senlik']])E_(k,b);
 if(typeof DC!=='undefined')for(const k in DE)if(k.startsWith('k_')){DC[k]??=DC.saksi;IC['d_'+k]??=IC.d_saksi}}
