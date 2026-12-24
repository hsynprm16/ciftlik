// Derlenmiş oyunu sahte veritabanıyla açar. Oyunun içine yalnız burada bir deneme kapısı eklenir.
const fs=require('node:fs'),path=require('node:path'),{sahteDb}=require('./sahte');
const KAPI=`window.__t={get S(){return S},get sheet(){return sheet},get kz(){return kz},get kz2(){return typeof kz2==='undefined'?null:kz2},get ORT(){return ORT},plant,openS,closeS,sahneye,dirty,flush,kapa,acik,kavra,surukle(x,y){tut.x=x;tut.y=y;if(tut.d){tut.d.x=x;tut.d.y=y}},birak,sf:()=>sahne,kisiCiz,KR0E,KR0,DOLAP,uygunTur,tut:()=>tut,giy,gunluk,kzGit,oyuncuGeldi,kz2Goster:()=>!!kz2Goster(),bak(x,y){cx=x;cy=y;Z=2.2;clampC()},ciz(c,f){const o=G;G=c;try{f()}finally{G=o}}};`;
sahteDb({port:+process.argv[2]||0,sayfa(q,r){const f=q.url.split(/[?#]/)[0];
  if(f==='/_db'){r.setHeader('Content-Type','application/json');return r.end(JSON.stringify({kayit:db.oku(),oyuncu:db.oku('oyuncu'),yazma:db.yazma.length}))}
  if(f==='/'||f==='/index.html'){let h=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');const i=h.lastIndexOf('}\n</script>');h=h.slice(0,i)+KAPI+h.slice(i);h=h.replace('<script>',`<script>window.CIFTLIK_DB=location.search.includes('db=yok')?'':location.origin</script><script>`);r.setHeader('Content-Type','text/html; charset=utf-8');return r.end(h)}
  const p=path.join(__dirname,'..',path.basename(f));if(!fs.existsSync(p)||!/\.(png|jpg)$/.test(p)){r.statusCode=404;return r.end()}r.end(fs.readFileSync(p))}}).then(x=>{globalThis.db=x;console.log(x.adres)});
let db;Object.defineProperty(globalThis,'db',{set:v=>db=v,get:()=>db});
