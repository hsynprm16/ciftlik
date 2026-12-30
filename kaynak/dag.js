/* ---------- Dağ: haritanın en sağında kendiliğinden cevher çıkarır. Eski madenin yerine geçti; kazma, enerji ve kat inme geri gelmez ----------
   Kurallar burada, sayfaya dokunmaz. Kayıt s.ks.da: k kademe (0: açılmadı), t son toplanan saatin anı, s bugüne dek toplanan saat.
   Vagondaki cevher kayda yazılmaz: geçen saatlerin numarasından ksH ile bulunur, her telefonda aynıdır. */
const DAG_LV=10,DAG_C=4000,DAG_K=5,DAG_YC=[9000,22000,45000,80000],DAG_DEG=[90,170,280,420,600],DAG_SA=8;
const dagVar=(s=S)=>s.ks.da.k>0,cevherAcik=(k,s=S)=>s.ks.da.k>=CEVHER[k][2],dagEn=(s=S)=>DAG_SA+2*aletSev('fener',s);
/* bir saatte çıkan cevherin değeri: kazma her kademede yüzde 15 artırır */
const dagDeger=(s=S,k=s.ks.da.k)=>k?DAG_DEG[k-1]*(1+.15*aletSev('kazma',s)):0;
const dagSaat=(s,t)=>dagVar(s)?Math.max(0,Math.min(dagEn(s),Math.floor((t-s.ks.da.t)/SA))):0,dagDolu=(s,t)=>dagSaat(s,t)>=dagEn(s);
/* ilk n saatin cevheri: değerin yüzde 30'u sıradan, kalanı açık olan değerli cevherlerden */
function dagUrun(s,n){const d=s.ks.da,o={},v=dagDeger(s),b=Math.floor(d.t/SA),A=Object.keys(CEVHER).filter(k=>cevherAcik(k,s)),Y=A.filter(k=>CEVHER[k][2]===1),N=A.filter(k=>CEVHER[k][2]>1),kat=(L,p,h,q)=>{const k=L[Math.floor(ksH(h,q)*L.length)],a=v*p/CEVHER[k][1],m=Math.floor(a)+(ksH(h,q+1)<a%1?1:0);if(m)o[k]=(o[k]||0)+m};
 for(let h=1;h<=n;h++){kat(Y,N.length?.3:.5,b+h,31);kat(N.length?N:Y,N.length?.7:.5,b+h,41)}return o}
function dagAlF(s,t){const n=dagSaat(s,t);if(!n)return null;const o=dagUrun(s,n),d=s.ks.da;for(const k in o)cvVer(s,k,o[k]);d.t=n>=dagEn(s)?t:d.t+n*SA;d.s+=n;return{o,n:Object.values(o).reduce((a,b)=>a+b,0),saat:n}}
/* açılınca vagonda üç saatlik cevher hazır bekler */
function dagAcF(s,t){if(dagVar(s)||s.lv<DAG_LV||s.coin<DAG_C)return false;s.coin-=DAG_C;s.ks.da={k:1,t:t-3*SA,s:0};return true}
/* büyütmeden önce vagondaki alınır ki eski saatler yeni kademeyle sayılmasın */
function dagYukF(s,t){const k=s.ks.da.k;if(!k||k>=DAG_K||s.coin<DAG_YC[k-1])return null;const r=dagAlF(s,t);s.coin-=DAG_YC[k-1];s.ks.da.k++;return r||{o:{},n:0,saat:0}}
/* eski madende inilen kat başlangıç kademesini belirler */
const katKademe=k=>k>=20?5:k>=15?4:k>=10?3:k>=5?2:1;
function dagTemiz(o){const k=obj(o.ks),d=obj(k.da),n=num(d.k,0,DAG_K)|0;if(n)return{k:n,t:num(d.t),s:num(d.s)|0};return k.b?.maden?{k:katKademe(num(k.md?.k,1)|0),t:num(o.ts)||now()-DAG_SA*SA,s:0}:{k:0,t:0,s:0}}
/* eski kesedeki takılar ambara girer; usta atölyesini kurmuş olanın takıcısı hazırdır */
function takiciGecis(o,f){for(const k of['bilezik','kolye','yuzuk','tac']){const n=num(o.ks?.cv?.[k],0,1e5)|0;if(n)f.store[k]=(f.store[k]||0)+n}if(o.ks?.b?.atolye)f.bl.takici??={s:3,q:[]}}
/* İki telefon aynı saatleri ayrı ayrı topladıysa o saatlerin cevheri bir kez sayılır, ödenen para bir kez geri verilir */
function dagBirlestir(T,Y,U,M,cv){const B={k:0,t:0,s:0},[t,y,u]=[T,Y,U].map(q=>q.ks?.da||B),d={k:Math.max(y.k,u.k),t:Math.max(y.t,u.t),s:0};
 for(let i=t.k;i<Math.min(y.k,u.k);i++)M.coin+=i?DAG_YC[i-1]:DAG_C;
 const iki=t.k?Math.max(0,Math.min(y.s-t.s,u.s-t.s,Math.floor((Math.min(y.t,u.t)-t.t)/SA))):0;d.s=Math.max(0,y.s+u.s-t.s-iki);
 if(iki){const o=dagUrun({ks:{al:T.ks.al||{},da:t}},iki);for(const k in o){cv[k]=(cv[k]||0)-o[k];if(!(cv[k]>0))delete cv[k]}}return d}
