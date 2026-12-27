# Bütün resimleri yeniden çizmeden yenilerini ekler: python ekle.py <png klasörü> <liste.json> ad[,ad] [simge=model,...]
# Var olan resim dosyasının sonuna yazar; paketle.py ile aynı kırpma ve sıkıştırma kullanılır
import sys,pathlib,json,re,hashlib
B0=pathlib.Path(__file__).resolve();kod=(B0.parent/'paketle.py').read_text(encoding='utf-8').split('\nAN=[')[0]
A=sys.argv[:];g={"__file__":str(B0.parent/"paketle.py")};exec(compile(kod,"paketle","exec"),g)
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
def temizAc(ad):
    i=ham(ad);i.putalpha(i.getchannel('A').point(lambda v:0 if v<24 else v));return i # gölge yakalayıcının sönük lekeleri
ham=g['ac'];g['ac']=temizAc
f=K/'resimler.js';t=f.read_text(encoding='utf-8');Y=json.loads('{'+t.split('RES={',1)[1].rsplit('}',1)[0]+'}');b0,yol,boy=re.search(r'RESIM_D="([^"]+)",RESIM_B=(\d+)',t),None,None
yol,boy=b0.group(1),int(b0.group(2));B=(K.parent/yol).read_bytes();assert len(B)==boy
C={k:B[v[0]:v[0]+v[1]] for k,v in Y.items() if len(v)<7}
def koy(ad,b,o):C[ad]=b;Y[ad]=[0,0]+o
for k in A[3].split(','):
    if k.startswith('ic'):koy(*simge(k));continue
    for x in(['','+'] if T[k][6] else['']):koy(*dunya(k,x))
for q in(A[4].split(',') if len(A)>4 else[]):
    s,k=q.split('=')
    for x in(['','+'] if T[k][6] else['']):koy(*kucuk(s,k,x))
B=b''
for ad in sorted(C):Y[ad][:2]=[len(B),len(C[ad])];B+=C[ad]
yeni=f'resim/ciftlik-{hashlib.sha256(B).hexdigest()[:10]}.bin';(K.parent/yol).unlink();(K.parent/yeni).write_bytes(B)
t=t.replace(f'RESIM_D="{yol}",RESIM_B={boy}',f'RESIM_D="{yeni}",RESIM_B={len(B)}').split('RES={',1)[0]+'RES={'+',\n'.join(f"{json.dumps(k)}:{json.dumps(v,separators=(',',':'))}" for k,v in sorted(Y.items()))+'};\n'
f.write_text(t,encoding='utf-8',newline='\n');print(yeni,len(B))
