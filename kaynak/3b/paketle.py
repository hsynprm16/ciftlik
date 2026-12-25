# Çizilmiş resimleri oyuna hazırlar: python paketle.py <png klasörü> <liste.json>
# Çıktı: resim/ciftlik-<özet>.bin (WebP'ler art arda) ve kaynak/resimler.js (hangi resim nerede)
import sys,io,json,hashlib,pathlib
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageChops
D=pathlib.Path(sys.argv[1]);T=json.load(open(sys.argv[2]));K=pathlib.Path(__file__).resolve().parents[1];BINA=['ev','ambar','firin','kumes','degirmen','sut','recel','dokuma','sabun','tatlici','serbetci','kuruyemis']
O,IK=2.6,4 # haritadaki resimlerin ve simgelerin sıklığı
def ac(ad):return Image.open(D/(ad+'.png')).convert('RGBA')
def webp(i,q):b=io.BytesIO();i.save(b,'WEBP',quality=q,alpha_quality=90,method=6);return b.getvalue()
def oyunAdi(k):
    if k in BINA:return'b'+k
    if k in('yuv0','yuv1','cam'):return'agc'+k
    return k
def dunya(k,kar):
    w,h,ox,oy,_,ek,_=T[k];i=ac(k+kar);b=i.getchannel('A').point(lambda a:255*(a>12)).getbbox() or (0,0,1,1)
    if b[2]>=i.width or b[0]<=0 or b[1]<=0 or b[3]>=i.height:print('KENARDA',k+kar,b,i.size)
    s=4;w,h=i.width//4,i.height//4;x0,y0=int(b[0]/s),int(b[1]/s);x1,y1=min(w,int(b[2]/s)+1),min(h,int(b[3]/s)+1) # boş kenarları at
    i=i.crop((round(x0*s),round(y0*s),round(x1*s),round(y1*s)));w2,h2=x1-x0,y1-y0
    return oyunAdi(k)+kar,webp(i.resize((round(w2*O),round(h2*O)),Image.LANCZOS),80),[w2,h2,ox+ek[0]-x0,oy+ek[1]-y0]
def simge(k):return k,webp(ac(k).resize((64*IK,64*IK),Image.LANCZOS),80),[64,64,32,32]
def golgeMi(i):
    *R,a=i.split();m=a.point(lambda v:255*(v<175))
    for k,h in zip(R,(26,48,15)):m=ImageChops.multiply(m,k.point(lambda v,h=h:255*(abs(v-h)<9)))
    return m
def kucuk(ad,k,kar=''):
    """haritadaki resimden menü simgesi: gölgesini at, kutuya sığdır"""
    i=ac(k+kar);m=golgeMi(i);i.paste((0,0,0,0),(0,0),m);a=i.getchannel('A').point(lambda v:255*(v>170));b=a.getbbox();i=i.crop(b);n=64*IK;q=min(n*.95/i.width,n*.95/i.height);i=i.resize((max(1,round(i.width*q)),max(1,round(i.height*q))),Image.LANCZOS);y=Image.new('RGBA',(n,n));y.alpha_composite(i,((n-i.width)//2,(n-i.height)//2));return'ic'+ad+kar,webp(y,80),[64,64,32,32]
AN=['tavuk','inek','koyun','keci','kopek','kedi','tavsan','tiftik','manda','kuzu','tospik'];AG=['zeytin','seftali','elma','kiraz','nar','limon','ceviz','findik','incir']
I=[]
for k,v in T.items():
    if k.startswith('ic'):I.append((simge,k));continue
    I.append((dunya,k,''));v[6] and I.append((dunya,k,'+'))
def ek(ad,k):I.append((kucuk,ad,k));T[k][6] and I.append((kucuk,ad,k,'+'))
for k in AN:ek('a_'+k,'an'+k+'0')
for k in AG:ek('a_'+k,'ag'+k+'1')
ek('a_ari','kovan');ek('ev','ev');ek('b_mutfak','ev')
for k in BINA:k not in('ev','kumes') and ek('b_'+k,k)
for k in T:k[0]=='d' and not k.startswith('duk') and ek('d_'+k[1:],k)
with ThreadPoolExecutor(8) as p:R=list(p.map(lambda a:a[0](*a[1:]),I))
B=b'';Y={}
for ad,b,o in sorted(R):Y[ad]=[len(B),len(b)]+o;B+=b
oz=hashlib.sha256(B).hexdigest()[:10];(K.parent/'resim').mkdir(exist_ok=True)
for e in(K.parent/'resim').glob('ciftlik-*.bin'):e.unlink()
(K.parent/'resim'/f'ciftlik-{oz}.bin').write_bytes(B)
S=[f"{json.dumps(k)}:{json.dumps(v,separators=(',',':'))}" for k,v in Y.items()]
(K/'resimler.js').write_text('/* kaynak/3b/paketle.py üretir, elle düzenleme: ad:[yer,boy,en,yükseklik,tutma x,tutma y] */\nconst RESIM_D='+json.dumps(f'resim/ciftlik-{oz}.bin')+f',RESIM_B={len(B)},RES={{'+',\n'.join(S)+'};\n',encoding='utf-8',newline='\n')
print(len(Y),'resim',len(B)//1024,'KB; simge',sum(len(b) for a,b,_ in R if a.startswith('ic'))//1024,'karlı',sum(len(b) for a,b,_ in R if a.endswith('+'))//1024)
