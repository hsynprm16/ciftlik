/* ---------- Restoran: çiftlikte durur, sen yokken de servis eder ----------
   Kurallar burada, sayfaya dokunmaz: adı F ile biten işlevler verilen kaydı (s) değiştirir, sonucu döndürür.
   Kayıt s.ks.rs: st hazır porsiyonlar (menü ya da yemek adı: sayı), mn satın alınan menüler, g geliştirme kademeleri,
   ka kasada biriken altın, kn kasadaki tabak sayısı, oa/on ekibin bugüne dek kazandığı altın ve tabak, z son hesap anı, zs son uğrama anı,
   p yıldız puanı, u son ünlünün günü, v/y dekor. Ekip z ile zs+çalışma süresi arasında çalışır; ne sattığı rsHesap ile bulunur, kayda ancak oyuncu bir şey yapınca yazılır. */
const RSB=['firin','mutfak','tatlici','serbetci','kuruyemis','kahveci'],yemekMi=k=>/^(dondurma|kavundondurma|maras)$/.test(k)||RSB.includes(RC[k]?.b)&&k!=='yem';
/* sofralar: tek dokunuşla çiftlik malzemesinden 10 porsiyon. Ad, seviye, fiyat, malzeme */
const MENU={
mn_serpme:['Serpme kahvaltı',14,0,{yumurta:6,peynir:2,bal:2,domates:6}],
mn_esnaf:['Esnaf menüsü',14,0,{patates:8,havuc:8,ekmek:6}],
mn_balik:['Balık sofrası',15,4000,{levrek:5,patates:6,biber:4}],
mn_koysofra:['Köy sofrası',16,6500,{biber:8,domates:10,yogurt:4}],
mn_cocuk:['Çocuk menüsü',17,9000,{patates:10,sut:10,cilek:16}],
mn_piknik:['Piknik sepeti',18,12000,{karpuz:4,peynir:4,ekmek:8}],
mn_bescay:['Beş çayı',19,16000,{cay:5,kurabiye:10,recel:3}],
mn_ege:['Ege tabağı',20,20000,{zeytin:14,domates:10,limon:8,peynir:4}],
mn_kup:['Dondurma kupası',21,26000,{ahududu:4,dondurma:4,cilek:6}],
mn_saray:['Saray sofrası',25,40000,{safran:2,ceviz:6,uzum:4}],
mn_gurme:['Şefin tabağı',28,60000,{enginar:7,susam:8,limon:6}],
mn_ziyafet:['Düğün ziyafeti',32,90000,{kusburnu:4,findik:8,incir:6}]};
const MN_AD=10,RS_EN=8,rsAd=k=>MENU[k]?MENU[k][0]:IT[k][0],rsDeg=k=>MENU[k]?Object.entries(MENU[k][3]).reduce((a,[m,n])=>a+degeri(m)*n,0)*1.2/MN_AD:degeri(k);
/* satış katı: sofralar malzemesinin 2 katından başlar, listede ilerledikçe 2,3 katına çıkar (kullanıcı güzel kâr istedi; tezgâhta her şey en çok 2 katına satılır, restoran ondan geri kalmamalı); atölye yemeği 1,7 katına satılır. Bahşiş buna eklenir */
const MN_S=Object.keys(MENU),rsKat=k=>MENU[k]?1.67+.25*MN_S.indexOf(k)/(MN_S.length-1):1.7,rsHam=k=>rsDeg(k)/(MENU[k]?1.2:1);
/* geliştirmeler: v her kademedeki değer, c bir sonraki kademenin fiyatı */
const RSG={
masa:{n:'Masa ve sandalye',v:[4,5,6,7,8,9,10,11,12,13,14,15,16],c:[1500,2000,2700,3700,5000,6700,9100,12300,16600,22400,30200,40800],oz:v=>`${v} masa. Çok masa, çok misafir demek.`,so:v=>`${v} masa`},
dolap:{n:'Mutfak dolabı',v:[20,50,100,180,300,450],c:[2500,6000,14000,30000,60000],oz:v=>`Her yemekten ${v} porsiyon hazır durur.`,so:v=>`${v} porsiyon`},
ekip:{n:'Mutfak ekibi',v:[60,90,140,200,280,400],c:[3000,8000,18000,38000,75000],oz:v=>`Sen dokunmasan da saatte ${v} tabak servis ederler.`,so:v=>`${v} tabak`},
kasa:{n:'Çalışma saati',v:[2,4,6,8,10,12],c:[2000,4000,8000,14000,22000],oz:v=>`Sen yokken ${v} saat açık kalır.`,so:v=>`${v} saat`},
tabela:{n:'Işıklı tabela',v:[0,.1,.2,.3,.4,.5],c:[3500,8000,16000,28000,45000],oz:v=>v?`Misafirler yüzde ${Math.round(v*100)} daha sık gelir.`:'Misafirler daha sık gelir.',so:v=>`yüzde ${Math.round(v*100)}`},
konfor:{n:'Rahat koltuklar',v:[0,.02,.04,.06,.08,.1],c:[3000,7000,14000,24000,38000],oz:v=>v?`Bahşiş yüzde ${Math.round(v*100)} artar, misafir daha uzun bekler.`:'Bahşiş artar, misafir daha uzun bekler.',so:v=>`yüzde ${Math.round(v*100)}`}};
/* 28 Aralık 2026'da ucuzlayan geliştirmeler: eski fiyattan alınmışsa fark açılışta bir kez geri verilir, rs.fy verildiğini gösterir */
const RS_ESKIC={kasa:[2000,5000,12000,26000,50000],tabela:[3500,9000,20000,42000,80000],konfor:[3000,8000,18000,36000,70000]};
const rsIade=o=>{const r=o?.ks?.rs;let a=0;if(r?.v2&&!r.fy)for(const k in RS_ESKIC)for(let i=0;i<Math.min(num(r.g?.[k])|0,5);i++)a+=RS_ESKIC[k][i]-RSG[k].c[i];return a};
const rsKad=(k,s=S)=>s.ks.rs.g[k]||0,rsVal=(k,s=S)=>RSG[k].v[rsKad(k,s)],rsMasa=(s=S)=>rsVal('masa',s);
/* saatte kaç tabak: ekibin hızı ile masaların aldığı misafirin küçüğü */
const rsHiz=(s=S)=>Math.min(rsVal('ekip',s),rsMasa(s)*25)*(1+rsVal('tabela',s));
const _rd=(n,a,b,c,f)=>({n,s:{a:[a,f[0]],b:[b,f[1]],c:[c,f[2]]}});
const RSD={masa:_rd('Masalar','Köy sofrası','Mumlu masa','Pembe pastane',[0,3500,5000]),lamba:_rd('Işık','Hasır lamba','Avize','Renkli küreler',[1500,3500,3000]),kose:_rd('Köşe','Piyano','Akvaryum','Fıskiye',[7000,5000,9000]),tablo:_rd('Duvar','Tablolar','Büyük saat','Çiçek rafları',[1200,2200,1800]),bar:_rd('Tezgâh','Köy tezgâhı','Kahve barı','Pasta vitrini',[2500,5000,6500]),hali:_rd('Halı','Kilim','Saray halısı','Papatya halı',[1800,6000,4000]),bahce:_rd('Bahçe','Gül çardağı','Süs havuzu','Fenerli ağaç',[6000,9000,12000])};
const rdNe=(y,s=S)=>s.ks.rs.y[y]||(y==='masa'?'a':''),rdSay=s=>Object.keys(RSD).filter(y=>s.ks.rs.y[y]).length;
const RSY=[0,150,600,2000,5000],RD_PUAN=140,UNLU_PUAN=40;
const rsPuan=(s=S)=>s.ks.rs.p+RD_PUAN*rdSay(s),rsYildiz=(s=S)=>{const p=rsPuan(s);let n=0;while(n<5&&p>=RSY[n])n++;return n};
const bahsis=(s,t)=>.02*rsYildiz(s)+.02*rdSay(s)+rsVal('konfor',s)+aletKat('semaver',s)+clEtki('garson',s,t),rsFiyat=(s,k,t)=>Math.round(rsDeg(k)*rsKat(k)*(1+bahsis(s,t)));
const rsStok=(s=S)=>Object.values(s.ks.rs.st).reduce((a,b)=>a+b,0),rsBos=(s,k)=>{const r=s.ks.rs;return r.st[k]||Object.keys(r.st).length<RS_EN?Math.max(0,rsVal('dolap',s)-(r.st[k]||0)):0};
const rsMnAcik=(s,k)=>!!MENU[k]&&s.lv>=MENU[k][1]&&(!MENU[k][2]||!!s.ks.rs.mn[k]);

/* ---- sen yokken: z ile t arasında ekibin sattıkları. Aynı kayıt her telefonda aynı sonucu verir ---- */
function rsHesap(s,t){const r=s.ks.rs,o={n:0,altin:0,g:{},z:Math.max(r.z,t)};if(!r.z||!ksVar('restoran',s))return o;const top=rsStok(s),bit=r.zs+rsVal('kasa',s)*SA,son=Math.min(t,bit),h=rsHiz(s)/SA;
 if(!top||son<=r.z)return o;const n=o.n=Math.min(top,Math.floor((son-r.z)*h+1e-6)),kal={...r.st};if(n<top&&t<=bit)o.z=r.z+n/h;
 /* her tabak o an en çok bulunan yemekten gider: kaç kez hesaplandığı sonucu değiştirmez */
 const K=Object.keys(kal).sort();for(let q=0;q<n;q++){let b=K[0];for(const k of K)if(kal[k]>kal[b])b=k;kal[b]--;o.g[b]=(o.g[b]||0)+1}
 for(const k in o.g)o.altin+=o.g[k]*rsFiyat(s,k,r.z);return o}
const rsDus=(r,k,n)=>{r.st[k]=(r.st[k]||0)-n;if(!(r.st[k]>0))delete r.st[k]};
/* hesabı kayda işler; oyuncu her uğradığında çalışma süresi yeniden başlar */
function rsIsle(s,t){const r=s.ks.rs,h=rsHesap(s,t);for(const k in h.g)rsDus(r,k,h.g[k]);r.ka+=h.altin;r.oa+=h.altin;r.kn+=h.n;r.on+=h.n;r.p+=h.n;r.z=h.z;r.zs=Math.max(r.zs,t);return h}
function kasaF(s,t){if(!ksVar('restoran',s))return null;rsIsle(s,t);const r=s.ks.rs,o={altin:r.ka,n:r.kn};s.coin+=r.ka;r.ka=r.kn=0;return o}

/* ---- mutfak ---- */
function mnAcF(s,k){const m=MENU[k];if(!m||!ksVar('restoran',s)||!m[2]||s.ks.rs.mn[k]||s.lv<m[1]||s.coin<m[2])return false;s.coin-=m[2];s.ks.rs.mn[k]=1;return true}
/* bir sofradan en çok kaç kez 10 porsiyon yapılabilir */
const mnKac=(s,k)=>rsMnAcik(s,k)?Math.max(0,Math.min(Math.floor(rsBos(s,k)/MN_AD),...Object.entries(MENU[k][3]).map(([m,n])=>Math.floor(elde(s,m)/n)))):0;
function mnYapF(s,k,kat,t){if(!ksVar('restoran',s))return 0;rsIsle(s,t);kat=Math.min(kat,mnKac(s,k));if(!(kat>0))return 0;for(const m in MENU[k][3])cik(s,m,MENU[k][3][m]*kat);s.ks.rs.st[k]=(s.ks.rs.st[k]||0)+kat*MN_AD;return kat*MN_AD}
/* ambardaki hazır yemek porsiyon olur, istenirse geri alınır */
function rsKoyF(s,k,n,t){if(!ksVar('restoran',s)||!yemekMi(k))return 0;rsIsle(s,t);n=Math.min(n,elde(s,k),rsBos(s,k));if(!(n>0))return 0;cik(s,k,n);s.ks.rs.st[k]=(s.ks.rs.st[k]||0)+n;return n}
function rsAlF(s,k,t){if(!IT[k])return 0;rsIsle(s,t);const n=Math.min(s.ks.rs.st[k]||0,s.cap-Object.values(s.store).reduce((a,b)=>a+b,0));if(!(n>0))return 0;rsDus(s.ks.rs,k,n);s.store[k]=elde(s,k)+n;return n}
function rsGelF(s,k,t){const d=RSG[k];if(!d||!ksVar('restoran',s))return false;const c=d.c[rsKad(k,s)];if(!c||s.coin<c)return false;rsIsle(s,t);s.coin-=c;s.ks.rs.g[k]=rsKad(k,s)+1;return true}
function rdF(s,y,a){const e=RSD[y]?.s[a];if(!e||!ksVar('restoran',s))return false;const q=y+':'+a;if(!s.ks.rs.v[q]&&e[1]){if(s.coin<e[1])return false;s.coin-=e[1]}s.ks.rs.v[q]=1;s.ks.rs.y[y]=a;return true}

/* ---- içerideyken: oyuncu ya da garson tabağı götürür. seri: art arda kaçıncı servis ---- */
const seriKat=n=>1+.02*Math.min(10,Math.max(0,n-1));
function servisF(s,k,t,seri=0){const r=s.ks.rs;if(!ksVar('restoran',s)||!r.st[k])return null;const e=rsYildiz(s),fiyat=Math.round(rsFiyat(s,k,t)*seriKat(seri));rsDus(r,k,1);s.coin+=fiyat;r.p++;r.z=Math.max(r.z,t);r.zs=Math.max(r.zs,t);return{k,fiyat,x:1+Math.round(fiyat/90),yeni:rsYildiz(s)>e?rsYildiz(s):0}}
const UNLU={13:'Şarkıcı Selin',14:'Gurme Vedat Bey',15:'Film yıldızı Derya'};
/* üç yıldızdan sonra her gün bir ünlü gelir, mutfaktaki en değerli yemeği ister */
const rsUnlu=(s,g)=>{if(!ksVar('restoran',s)||rsYildiz(s)<3||!yeniGun(s.ks.rs.u,g))return null;const k=Object.keys(s.ks.rs.st).sort((a,b)=>rsDeg(b)-rsDeg(a)||(a<b?-1:1))[0];return{f:13+Math.floor(ksH(gunNo(g),9)*3),k,fiyat:k?Math.round(rsDeg(k)*(MENU[k]?10:4)):0,inci:1}};
function unluF(s,g){const q=rsUnlu(s,g);if(!q?.k)return null;rsDus(s.ks.rs,q.k,1);s.coin+=q.fiyat;s.inci+=q.inci;s.ks.rs.p+=UNLU_PUAN;s.ks.rs.u=g;return q}

/* ---- kayıt ---- */
const rsBosK=()=>({st:{},mn:{},g:{},ka:0,kn:0,oa:0,on:0,z:0,zs:0,p:0,u:'',v:{},y:{},v2:1,fy:1});
/* köydeki eski restoran: yıldızı, masaları, dekoru aynen gelir; mutfakta iki tepsi kahvaltı hazır bekler */
function rsGecis(r,kurulu){r=obj(r);if(r.v2)return{...rsBosK(),...r};const f={...rsBosK(),u:r.u||'',v:obj(r.v),y:obj(r.y)},eski=num(r.p)+6*Object.keys(f.y).length;f.p=Math.round(num(r.p)*23);f.g=eski>=220?{masa:4}:eski>=100?{masa:2}:eski>=40?{masa:1}:{};if(kurulu)f.st={mn_serpme:2*MN_AD};return f}
function rsTemiz(o,kurulu,tarih){const r=rsGecis(o,kurulu),f=rsBosK();for(const k in obj(r.st))if(MENU[k]||IT[k]&&yemekMi(k)){const n=num(r.st[k],0,9999)|0;if(n)f.st[k]=n}for(const k in MENU)if(MENU[k][2]&&r.mn?.[k])f.mn[k]=1;for(const k in RSG){const n=num(r.g?.[k],0,RSG[k].c.length)|0;if(n)f.g[k]=n}
 for(const k of['ka','kn','oa','on','p'])f[k]=Math.round(num(r[k]));f.z=num(r.z);f.zs=num(r.zs);f.u=tarih(r.u);for(const y in RSD)for(const a in RSD[y].s)if(r.v?.[y+':'+a]){f.v[y+':'+a]=1;if(r.y?.[y]===a)f.y[y]=a}return f}
/* T, Y, U: üç kaydın tamamı (ks'leri hazır). İki telefon da aynı saatleri hesaplamışsa ekibin satışı bir kez sayılır. */
function rsBirlestir(T,Y,U,M){const t=T.ks.rs,y=Y.ks.rs,u=U.ks.rs,m={st:{},mn:{...u.mn,...y.mn},g:enMap(y.g,u.g),z:Math.max(y.z,u.z),zs:Math.max(y.zs,u.zs),u:gunNo(y.u)>gunNo(u.u)?y.u:u.u,v:{...u.v,...y.v},y:tekMap(t.y,y.y,u.y),v2:1,fy:1};for(const k of['ka','kn','oa','on','p'])m[k]=u[k]+y[k]-t[k];
 for(const k in y.mn)if(u.mn[k]&&!t.mn[k]&&MENU[k])M.coin+=MENU[k][2];for(const k in m.g)for(let i=t.g[k]||0;i<Math.min(y.g[k]||0,u.g[k]||0);i++)M.coin+=RSG[k].c[i];for(const q in y.v)if(u.v[q]&&!t.v[q]){const[e,a]=q.split(':');M.coin+=RSD[e].s[a][1]}
 const h=rsHesap(T,Math.min(y.z,u.z)),n=Math.max(0,Math.min(h.n,y.on-t.on,u.on-t.on)),c=Math.max(0,Math.min(h.altin,y.oa-t.oa,u.oa-t.oa));
 for(const k of _an(u.st,y.st,t.st)){const a=(u.st[k]||0)+(y.st[k]||0)-(t.st[k]||0)+(n?Math.round((h.g[k]||0)*n/h.n):0);if(a>0)m.st[k]=a}
 m.kn-=n;m.on-=n;m.p-=n;m.ka-=c;m.oa-=c;/* aynı parayı iki telefon da aldıysa fazlası altından düşülür */if(m.ka<0)M.coin=Math.max(0,M.coin+m.ka);for(const k of['ka','kn','oa','on','p'])m[k]=Math.max(0,m[k]);return m}
for(const[k,b]of[['restoran','kahvalti'],...Object.keys(MENU).map(k=>[k,'kahvalti']),...Object.keys(RSG).map(k=>['yg_'+k,'onar'])])IC[k]??=IC[b]||IC.hediye;
