# Bütün resimleri yeniden çizmeden yenilerini ekler: python ekle.py <png klasörü> <liste.json> ad[,ad] [simge=model,...]
# Var olan resim dosyalarına ekler (köyde kullanılanlar köy dosyasına); paketle.py ile aynı kırpma ve sıkıştırma kullanılır
import sys,pathlib,json,re,hashlib
B0=pathlib.Path(__file__).resolve();kod=(B0.parent/'paketle.py').read_text(encoding='utf-8').split('\nAN=[')[0]
A=sys.argv[:];g={"__file__":str(B0.parent/"paketle.py")};exec(compile(kod,"paketle","exec"),g)
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
def temizAc(ad):
    i=ham(ad);i.putalpha(i.getchannel('A').point(lambda v:0 if v<24 else v));return i # gölge yakalayıcının sönük lekeleri
ham=g['ac'];g['ac']=temizAc
f=K/'resimler.js';t=f.read_text(encoding='utf-8');Y=json.loads('{'+t.split('RES={',1)[1].rsplit('}',1)[0]+'}')
yol,boy,kyol,kboy=re.search(r'RESIM_D="([^"]+)",RESIM_B=(\d+),KOY_D="([^"]+)",KOY_B=(\d+)',t).groups();P=[yol,kyol];H=[(K.parent/p).read_bytes() for p in P];assert [len(h) for h in H]==[int(boy),int(kboy)]
hangi=lambda ad:int(ad.startswith(KOY)) # 1: köy dosyasına girer
Y={k:v for k,v in Y.items() if not DISI.match(k)}
C={k:H[len(v)>6][v[0]:v[0]+v[1]] for k,v in Y.items()}
def koy(ad,b,o):C[ad]=b;Y[ad]=[0,0]+o+[1]*hangi(ad)
for k in A[3].split(','):
    if k.startswith('ic'):koy(*simge(k));continue
    for x in(['','+'] if T[k][6] else['']):koy(*dunya(k,x))
for q in(A[4].split(',') if len(A)>4 else[]):
    s,k=q.split('=')
    for x in(['','+'] if T[k][6] else['']):koy(*kucuk(s,k,x))
yeni=[]
for no,on in enumerate(('ciftlik','koy')):
    B=b''
    for ad in sorted(C):
        if hangi(ad)==no:Y[ad][:2]=[len(B),len(C[ad])];B+=C[ad]
    y=f'resim/{on}-{hashlib.sha256(B).hexdigest()[:10]}.bin'
    if y!=P[no]:(K.parent/P[no]).unlink();(K.parent/y).write_bytes(B)
    yeni+=[y,len(B)]
t=t.replace(f'RESIM_D="{yol}",RESIM_B={boy},KOY_D="{kyol}",KOY_B={kboy}','RESIM_D="%s",RESIM_B=%d,KOY_D="%s",KOY_B=%d'%tuple(yeni)).split('RES={',1)[0]+'RES={'+',\n'.join(f"{json.dumps(k)}:{json.dumps(v,separators=(',',':'))}" for k,v in sorted(Y.items()))+'};\n'
f.write_text(t,encoding='utf-8',newline='\n');print(*yeni)
