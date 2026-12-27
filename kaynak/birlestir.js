/* ---------- Ortak çiftlik: üç yollu birleştirme ----------
   T = son eşitlenen hâl, Y = bu telefon, U = ortak kayıttaki hâl. Sayfaya ve ağa dokunmaz. */
const need=l=>Math.round(18*l**1.7*(l>6?1+(l-6)*.3:1));
const toplamPuan=(lv,xp)=>{let t=xp;for(let i=1;i<lv;i++)t+=need(i);return t};
const yeniKimlik=()=>Math.random().toString(36).slice(2,10);
const ortakParca=s=>{const{kr,kz,set,ts,...o}=s;return o};
const _dz=v=>Array.isArray(v)?v.map(_dz):v&&typeof v==='object'?Object.fromEntries(Object.keys(v).sort().map(k=>[k,_dz(v[k])])):v??null;
const ayniMi=(a,b)=>JSON.stringify(_dz(a))===JSON.stringify(_dz(b));
/* tek öğe: yalnız bir taraf değiştirdiyse o, ikisi de değiştirdiyse ortak kayda ilk ulaşan */
const tekSec=(t,y,u)=>ayniMi(y,t)?u:ayniMi(u,t)?y:u;
const farkTop=(t,y,u)=>Math.max(0,(+u||0)+(+y||0)-(+t||0));
const _an=(...o)=>[...new Set(o.flatMap(x=>Object.keys(x||{})))];
const farkMap=(t={},y={},u={},sifir=0)=>{const m={};for(const k of _an(u,y)){const v=farkTop(t[k],y[k],u[k]);if(v>0||sifir)m[k]=v}return m};
const tekMap=(t={},y={},u={})=>{const m={};for(const k of _an(u,y)){const v=tekSec(t[k],y[k],u[k]);if(v!=null)m[k]=v}return m};
const enMap=(y={},u={})=>{const m={};for(const k of _an(u,y))m[k]=Math.max(+u[k]||0,+y[k]||0);return m};
/* kimlikli liste: silinen geri gelmez, iki tarafın ekledikleri kalır */
function kimlikListe(t=[],y=[],u=[]){const T=new Map(t.map(q=>[q.i,q])),Y=new Map(y.map(q=>[q.i,q])),U=new Set(u.map(q=>q.i));
 return[...u.filter(q=>Y.has(q.i)||!T.has(q.i)).map(q=>Y.has(q.i)?tekSec(T.get(q.i),Y.get(q.i),q):q),...y.filter(q=>!U.has(q.i)&&!T.has(q.i))]}
/* seviye atlayınca gelen altın: ilk 10 seviyede eskisi gibi, sonra siparişlerin büyümesine ayak uydurur */
const seviyeAltin=l=>l*20+(l>10?(l-10)**2*8:0);
const sevOdul=(a,b)=>{let c=0,i=0;for(let l=a+1;l<=b;l++){c+=seviyeAltin(l);i+=l%5?1:3}return[c,i]};
/* iki tarafın da ödediği basamakların tutarı */
const ortakBasamak=(t,y,u,f)=>{let c=0;for(let i=t;i<Math.min(y,u);i++)c+=f(i);return c};
/* haftalık hedef: iki oyuncunun katkısı istenene ulaştı mı */
const HAFTA_INCI=5,haftaTamam=h=>!!h&&Object.entries(h.w).every(([k,n])=>(h.p[1][k]||0)+(h.p[2][k]||0)>=n);
function haftaBirlestir(t,y,u){if(!y||!u)return y||u||null;if(y.d!==u.d)return gunNo(y.d)>gunNo(u.d)?y:u;
 if(!ayniMi([y.h,y.w],[u.h,u.w]))return u;const a=t&&t.d===u.d&&ayniMi(t.w,u.w)?t.p:{};return{...u,p:{1:farkMap(a[1],y.p[1],u.p[1]),2:farkMap(a[2],y.p[2],u.p[2])},o:y.o||u.o?1:0}}
function birlestir(T,Y,U,simdi){[T,Y,U]=JSON.parse(JSON.stringify([T,Y,U]));const M={...U};let altin=0,inci=0;
 for(const k of['name','v','u','mk','gift','ca','gi','yeni'])M[k]=tekSec(T[k],Y[k],U[k]);
 for(const k of['gub','cap','nord'])M[k]=farkTop(T[k],Y[k],U[k]);
 M.store=farkMap(T.store,Y.store,U.store);M.env=farkMap(T.env,Y.env,U.env);M.st=farkMap(T.st,Y.st,U.st,1);M.ol={n:farkTop(T.ol?.n,Y.ol?.n,U.ol?.n)};
 for(const k of['ac','sev','bo'])M[k]=enMap(Y[k],U[k]);
 for(const k of['plots','orders','tz'])M[k]=Array.from({length:Math.max(Y[k].length,U[k].length)},(_,i)=>i>=U[k].length?Y[k][i]:i>=Y[k].length?U[k][i]:tekSec(T[k][i],Y[k][i],U[k][i])??null);
 M.dz=Math.max(+Y.dz||0,+U.dz||0);M.yer=tekMap(T.yer,Y.yer,U.yer);M.decor=kimlikListe(T.decor,Y.decor,U.decor);
 M.sd=Math.max(Y.sd||0,U.sd||0);altin+=ortakBasamak(T.sd||0,Y.sd||0,U.sd||0,n=>SU_F[n]||0);M.su=Math.min(SU_K[M.sd],T.su==null?Math.max(Y.su||0,U.su||0):farkTop(T.su,Y.su,U.su));
 // satın alınanlar: aynı şeyi iki taraf da aldıysa ikinci ödeme geri verilir
 const alinan=(k,fiyat)=>{M[k]={...U[k],...Y[k]};for(const a in Y[k])if(U[k]?.[a]&&!T[k]?.[a])altin+=fiyat(a)};
 alinan('pet',k=>PET[k].c);alinan('ar',k=>AR[k][2]);alinan('gar',a=>{const[t,k]=a.split(':');return DOLAP[t][k][FI[t]]});
 M.land=Math.max(Y.land,U.land);altin+=ortakBasamak(T.land,Y.land,U.land,landC);
 altin+=ortakBasamak(T.tz.length,Y.tz.length,U.tz.length,n=>[250,500,900,1500][n-4]||0);
 M.an={};for(const g of _an(U.an,Y.an)){const t=T.an[g]||[],y=Y.an[g]||[],u=U.an[g]||[],n=t.length,d=GR[g];
  const h=[...u.slice(0,n).map((q,i)=>tekSec(t[i],y[i]??q,q)),...u.slice(n),...y.slice(n)],f=h.length-d.max;M.an[g]=h.slice(0,d.max);
  for(let i=1;i<=f;i++)altin+=d.c*(1+y.length-i)}
 M.bl={};for(const b of _an(U.bl,Y.bl)){const t=T.bl[b],y=Y.bl[b],u=U.bl[b];if(!y||!u){M.bl[b]=y||u;continue}if(!t)altin+=BI[b].c;
  M.bl[b]={s:Math.max(y.s,u.s),q:kimlikListe(t?.q,y.q,u.q).sort((a,b)=>a.e-b.e)};altin+=ortakBasamak(t?.s??3,y.s,u.s,n=>[300,600,1000,1600][n-3]||0)}
 // birlikte oynama (taban ya da karşı kayıt bu alanlar eklenmeden önce yazılmış olabilir)
 M.hd=kimlikListe(T.hd,Y.hd,U.hd);M.kim={};for(const b of[1,2])M.kim[b]=farkMap(T.kim?.[b],Y.kim?.[b],U.kim?.[b]);
 {const t=T.hf,y=Y.hf,u=U.hf,h=M.hf=haftaBirlestir(t,y,u),sus=h&&HAFTA[h.h][2];
  if(h&&y?.o&&u?.o&&y.d===u.d&&!(t?.o&&t.d===u.d)){inci-=HAFTA_INCI;const s=HAFTA[y.h][2];if(!(--M.env[s]>0))delete M.env[s]}
  if(h&&!h.o&&haftaTamam(h)){h.o=1;inci+=HAFTA_INCI;M.env[sus]=(M.env[sus]||0)+1}}
 // tekne
 {const t=T.te,y=Y.te,u=U.te;if(y?.cr&&u?.cr&&y.end===u.end){const cr=u.cr.map((c,i)=>c.d?c:y.cr[i]);M.te={...u,cr};
   if(cr.every(c=>c.d)){altin+=Math.round(cr.reduce((a,c)=>a+c.c,0)*.25);inci+=2;M.te={at:simdi+25*DK}}}
  else M.te=t?.cr&&y?.at&&u?.cr&&u.end===t.end?y:tekSec(t,y,u)}
 // görevler ve günlük işler
 M.gd={...U.gd,...Y.gd};for(const k in Y.gd)if(U.gd[k]&&!T.gd[k])altin-=GO.find(g=>g[0]===k)?.[4]||0;
 M.gp=Y.gi===U.gi?(T.gi===U.gi?farkTop(T.gp,Y.gp,U.gp):Math.max(Y.gp,U.gp)):M.gi===Y.gi?Y.gp:U.gp;
 {const t=T.gun,y=Y.gun,u=U.gun,is=g=>JSON.stringify([g.d,g.g.map(q=>[q.k,q.n])]);
  if(is(y)===is(u)){const a=is(t)===is(u);M.gun={...u,b:y.b||u.b?1:0,g:u.g.map((q,i)=>({...q,p:Math.min(q.n,a?farkTop(t.g[i].p,y.g[i].p,q.p):Math.max(y.g[i].p,q.p)),o:q.o||y.g[i].o?1:0}))}}else M.gun=tekSec(t,y,u)}
 {const v=new Set([...T.notes,...U.notes].map(q=>q[0]));M.notes=[...U.notes,...Y.notes.filter(q=>!v.has(q[0]))]}
 // puan ve seviye: farklar toplanır, atlanan her seviyenin ödülü tam bir kez verilir
 {let p=farkTop(toplamPuan(T.lv,T.xp),toplamPuan(Y.lv,Y.xp),toplamPuan(U.lv,U.xp)),l=1;while(p>=need(l)){p-=need(l);l++}M.lv=l;M.xp=p;
  const a=sevOdul(T.lv,l),b=sevOdul(T.lv,Y.lv),c=sevOdul(T.lv,U.lv);altin+=a[0]-b[0]-c[0];inci+=a[1]-b[1]-c[1]}
 M.coin=Math.max(0,U.coin+Y.coin-T.coin+altin);M.inci=Math.max(0,U.inci+Y.inci-T.inci+inci);
 koyBirlestir(T,Y,U,M,simdi);ksBirlestir(T,Y,U,M);
 M.ts=Math.max(Y.ts||0,U.ts||0);for(const k of['kr','kz','set'])M[k]=Y[k];return M}
