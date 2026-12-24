// Firebase Realtime Database'in kullandığımız kısmını taklit eder.
const http=require('node:http'),crypto=require('node:crypto');
const KOD='testkod_ciftlik_1234567890';
function sahteDb({port=0,sayfa}={}){
  let kok={},din=new Set(),kapali=false,kayip=false,gec=0,akis=0,asili=0,yazma=[];
  const oku=p=>p.reduce((o,k)=>o?.[k]??null,kok),koy=(p,v)=>{let o=kok;for(const k of p.slice(0,-1))o=o[k]??={};if(v===null)delete o[p.at(-1)];else o[p.at(-1)]=v};
  const etag=v=>v===null?'null_etag':crypto.createHash('md5').update(JSON.stringify(v)).digest('base64');
  const s=http.createServer((q,r)=>{
    if(kapali)return q.socket.destroy();
    if(asili&&q.method==='GET'&&!(q.headers.accept||'').includes('event-stream')&&q.url.includes('/kayit')){asili--;return}
    const u=new URL(q.url,'http://x');
    if(!u.pathname.startsWith('/c/'))return sayfa?sayfa(q,r):(r.statusCode=404,r.end());
    r.setHeader('Access-Control-Allow-Origin','*');r.setHeader('Access-Control-Allow-Headers','*, if-match, x-firebase-etag, content-type');r.setHeader('Access-Control-Allow-Methods','GET,PUT');r.setHeader('Access-Control-Expose-Headers','ETag');
    if(q.method==='OPTIONS')return r.end();
    const p=u.pathname.replace(/\.json$/,'').split('/').filter(Boolean).slice(1);
    if(p[0]!==KOD){r.statusCode=401;return r.end('{"error":"Permission denied"}')}
    if((q.headers.accept||'').includes('event-stream')){r.setHeader('Content-Type','text/event-stream');r.write(`event: put\ndata: ${JSON.stringify({path:'/',data:oku(p)})}\n\n`);const d={r,n:p.length};din.add(d);q.on('close',()=>din.delete(d));return}
    if(q.method==='PUT'){let b='';q.on('data',d=>b+=d).on('end',()=>{
      const im=q.headers['if-match'],v=JSON.parse(b,(_,x)=>x?.['.sv']==='timestamp'?Date.now():x);
      if(im&&im!==etag(oku(p))){r.statusCode=412;r.setHeader('ETag',etag(oku(p)));return r.end(JSON.stringify(oku(p)))}
      koy(p,v);yazma.push(p.slice(1).join('/'));for(const d of din){const m=`event: put\ndata: ${JSON.stringify({path:'/'+p.slice(d.n).join('/'),data:v})}\n\n`;akis?setTimeout(()=>d.r.write(m),akis):d.r.write(m)}
      if(kayip&&p[1]==='kayit'){kayip=false;return q.socket.destroy()}
      const g=p[1]==='kayit'?gec:0;if(g)gec=0;setTimeout(()=>r.end(b),g)});return}
    if(q.headers['x-firebase-etag'])r.setHeader('ETag',etag(oku(p)));
    r.setHeader('Content-Type','application/json');r.end(JSON.stringify(oku(p)));
  });
  return new Promise(tamam=>s.listen(port,'127.0.0.1',()=>tamam({adres:'http://127.0.0.1:'+s.address().port,oku:(y='kayit')=>oku([KOD,...y.split('/')]),yaz:(y,v)=>koy([KOD,...y.split('/')],v),yazma,
    sonrakiYanitiKaybet(){kayip=true},sonrakiYanitiGeciktir(ms){gec=ms},akisGecikmesi(ms){akis=ms},sonrakiOkumayiAskidaBirak(){asili=1},kapat(){kapali=true;for(const d of din)d.r.destroy();din.clear()},ac(){kapali=false},bitir(){s.closeAllConnections();s.close()}})));
}
// Node için küçük EventSource
class Kaynak{constructor(u){this.d={};this.r=http.get(u,{headers:{accept:'text/event-stream'}},y=>{if(y.statusCode!==200){y.resume();return this.onerror?.()}this.onopen?.();let b='';y.setEncoding('utf8');y.on('data',v=>{b+=v;let i;while((i=b.indexOf('\n\n'))>=0){const o=b.slice(0,i);b=b.slice(i+2);const[,t]=/^event: (.*)$/m.exec(o)||[],[,d]=/^data: (.*)$/m.exec(o)||[];for(const f of this.d[t]||[])f({data:d})}});y.on('error',()=>{});y.on('close',()=>this.k||this.onerror?.())});this.r.on('error',()=>this.k||this.onerror?.())}
  addEventListener(t,f){(this.d[t]??=[]).push(f)}close(){this.k=true;this.r.destroy()}}
module.exports={sahteDb,Kaynak,KOD};
