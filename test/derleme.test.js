const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const h=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
test('derlenmiş oyunda ad çakışması ve sözdizimi hatası yok',()=>{assert.doesNotThrow(()=>new Function(h.slice(h.lastIndexOf('<script>')+8,h.lastIndexOf('</script>'))))});
test('derlenmiş oyunda ortak çiftlik kodu yok',()=>{assert.doesNotMatch(h,/#c=[\w-]{20,}/)});
