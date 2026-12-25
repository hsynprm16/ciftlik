const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),yukle=require('./yukle');
const {RESIM_D,RESIM_B,RES}=yukle(['resimler'],['RESIM_D','RESIM_B','RES']);
const dosya=fs.readFileSync(path.join(__dirname,'..',RESIM_D));
test('resim dosyası listeyle aynı boyda, tek başına duruyor',()=>{assert.equal(dosya.length,RESIM_B);assert.equal(fs.readdirSync(path.join(__dirname,'../resim')).length,1)});
test('listedeki her resim dosyada WebP olarak var',()=>{let son=0;for(const[k,[y,b,w,h]]of Object.entries(RES)){assert.equal(y,son,k);son+=b;assert.equal(dosya.toString('latin1',y,y+4)+dosya.toString('latin1',y+8,y+12),'RIFFWEBP',k);assert.ok(w>0&&h>0,k)}assert.equal(son,RESIM_B)});
test('bütün ürün, bina, hayvan, ağaç, ekin ve süslerin hazır resmi var',()=>{
  const{CR,RC,GR,BI,DE,PET,FISH}=yukle(['art','art2','art3','erkek','yapilar','data'],['CR','RC','GR','BI','DE','PET','FISH']),yok=[],bak=k=>RES[k]||yok.push(k);
  for(const k in CR){bak('ic'+k);bak('cr'+k+'2');bak('cr'+k+'3')}for(const k in RC)bak('ic'+k);for(const k in FISH)bak('ic'+k);
  for(const g in GR){bak('ica_'+g);bak('ic'+GR[g].out);if(GR[g].pen){bak('an'+g+'0');bak('an'+g+'1')}else if(g!=='ari')bak('ag'+g+'1')}
  for(const b in BI){bak('icb_'+b);bak(b==='mutfak'?'bev':'b'+b)}for(const k in DE){bak('d'+k);bak('icd_'+k)}for(const k in PET){bak('ica_'+k);bak('an'+k+'0')}assert.deepEqual(yok,[])});
test('arazinin ve komşuların hazır resmi var',()=>{const yok=[...['zcim','ztop','zkum','ztarla','zmeydan','zyol','zdeniz','zufuk','zgol','pf0','pf1'],...[0,1,2].flatMap(i=>['zot','ztas','zkar','zkabuk','zbulut','zyelken'].map(k=>k+i)),...[0,1,2,3].map(i=>'zcic'+i),...[0,1,2,3,4,5,6,7].flatMap(i=>['kisi'+i+'0','kisi'+i+'1','icyz'+i])].filter(k=>!RES[k]);assert.deepEqual(yok,[])});
