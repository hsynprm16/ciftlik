// Oyunun kaynak parçalarını tarayıcı olmadan yükler, istenen adları döndürür.
const vm=require('node:vm'),fs=require('node:fs'),path=require('node:path');
const KAYNAK=path.join(__dirname,'../kaynak');
const bosluk=()=>new Proxy(function(){},{get:(_,k)=>k===Symbol.toPrimitive?()=>0:k===Symbol.iterator?function*(){}:bosluk(),set:()=>true,apply:()=>bosluk(),construct:()=>bosluk()});
module.exports=function yukle(parcalar,adlar,ek={}){
  const kod=parcalar.map(p=>fs.readFileSync(path.join(KAYNAK,p+'.js'),'utf8')).join('\n');
  const cik=adlar.map(a=>`${a}:typeof ${a}==='undefined'?undefined:${a}`).join(',');
  const t=bosluk(),c={console,setTimeout,clearTimeout,setInterval:()=>0,performance,URLSearchParams,AbortController,document:t,window:t,navigator:t,localStorage:t,matchMedia:()=>({matches:false}),addEventListener(){},innerWidth:390,innerHeight:844,devicePixelRatio:2,Path2D:function(){},Image:function(){},...ek};
  return vm.runInNewContext(`(()=>{${kod}\nreturn{${cik}${parcalar.includes('mantik')?',kayitKoy:o=>{S=o}':''}}})()`,c);
};
