# Çizilmiş resimleri oyuna hazırlar: python paketle.py <png klasörü> <liste.json>
# Çıktı: resim/ciftlik-<özet>.bin ile resim/koy-<özet>.bin (WebP'ler art arda) ve kaynak/resimler.js (hangi resim nerede)
# Köy dosyası köye ilk gidişte iner; listedeki yedinci sayı (1) resmin orada olduğunu söyler
import sys,io,re,json,hashlib,pathlib
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageChops,ImageDraw
D=pathlib.Path(sys.argv[1]);T=json.load(open(sys.argv[2]));K=pathlib.Path(__file__).resolve().parents[1];BINA=['ev','ambar','firin','kumes','degirmen','sut','recel','dokuma','sabun','tatlici','serbetci','kuruyemis','gubrelik','kahveci','takici','pastane','firin2','mutfak2','sut2','recel2','dokuma2']
DOKU=['zcim','ztop','zkum','ztarla','zmeydan','zyol','zdeniz','zufuk']
KOY=('koy_','oda_','es_','sn_','ks_') # köy dosyasına girenler
O,IK=2.6,4 # haritadaki resimlerin ve simgelerin sıklığı
def ac(ad):return Image.open(D/(ad+'.png')).convert('RGBA')
def webp(i,q):b=io.BytesIO();i.save(b,'WEBP',quality=q,alpha_quality=90,method=6);return b.getvalue()
# oyundan kalkan sahnelerin (maden, usta atölyesi, eski restoran salonu) resimleri pakete girmez
DISI=re.compile(r'(ks_(atolye|maden\d|kaya\d|tas\d|toprak\d|z\d|mduvar|merdiven|mesale|sandik|odarest|restoran|(bahce|bar|hali|kose|lamba|masa|tablo)_[abc])|icmc_\w+|ks_buro|icburo|icenerji|icatolye|icmaden)\+?$')
def oyunAdi(k):
    if k in BINA:return'b'+k
    if k in('yuv0','yuv1','cam'):return'agc'+k
    return k
def doku(k,kar):
    """yan yana döşenen resim: kenarını karşı kenardan devam ettirip küçült ki ek yeri görünmesin"""
    w,h=T[k][:2];i=ac(k+kar);n=32;y=k not in('zyol','zdeniz','zufuk');b=Image.new('RGBA',(i.width+2*n,i.height+2*n))
    for a in(-1,0,1):
        for c in((-1,0,1) if y else(0,)):b.paste(i,(n+a*i.width,n+c*i.height))
    return k+kar,webp(b.resize((round(w*1.4),round(h*1.4)),Image.LANCZOS,(n,n,n+i.width,n+i.height)),82),[w,h,0,0]
def yuz(k):
    """komşunun yüzü: yuvarlak zemin önünde, başı çerçeveden taşar"""
    n=64*IK;q=n*4;m=Image.new('L',(q,q));d=ImageDraw.Draw(m);d.ellipse([q*.055,q*.095,q*.945,q*.985],fill=255);ic=Image.new('L',(q,q));d=ImageDraw.Draw(ic);d.ellipse([q*.085,q*.125,q*.915,q*.955],fill=255);ust=ic.copy();ImageDraw.Draw(ust).rectangle([0,0,q,q*.54],fill=255)
    m,ic,ust=(x.resize((n,n),Image.LANCZOS) for x in(m,ic,ust));z=Image.new('RGBA',(n,n));z.paste((255,253,247,255),(0,0),m);g=Image.linear_gradient('L').resize((n,n));z.paste(Image.composite(Image.new('RGBA',(n,n),'#6fc3bf'),Image.new('RGBA',(n,n),'#c4ece4'),g),(0,0),ic)
    b=ac(k).resize((n,n),Image.LANCZOS);b.putalpha(ImageChops.multiply(b.getchannel('A'),ust));z.alpha_composite(b);return k,webp(z,84),[64,64,32,32]
def dunya(k,kar):
    w,h,ox,oy,_,ek,_=T[k];i=ac(k+kar);b=i.getchannel('A').point(lambda a:255*(a>12)).getbbox() or (0,0,1,1)
    if b[2]>=i.width or b[0]<=0 or b[1]<=0 or b[3]>=i.height:print('KENARDA',k+kar,b,i.size)
    s=4;w,h=i.width//4,i.height//4;x0,y0=int(b[0]/s),int(b[1]/s);x1,y1=min(w,int(b[2]/s)+1),min(h,int(b[3]/s)+1) # boş kenarları at
    i=i.crop((round(x0*s),round(y0*s),round(x1*s),round(y1*s)));w2,h2=x1-x0,y1-y0
    return oyunAdi(k)+kar,webp(i.resize((round(w2*O),round(h2*O)),Image.LANCZOS),80),[w2,h2,ox+ek[0]-x0,oy+ek[1]-y0]
def simge(k):return k,webp(ac(k).resize((64*IK,64*IK),Image.LANCZOS),80),[64,64,32,32]
def golgeMi(i):
    *R,a=i.split();m=a.point(lambda v:255*(v<175))
    for k,h in zip(R,(18,41,31)):m=ImageChops.multiply(m,k.point(lambda v,h=h:255*(abs(v-h)<9)))
    return m
def kucuk(ad,k,kar=''):
    """haritadaki resimden menü simgesi: gölgesini at, kutuya sığdır"""
    i=ac(k+kar);m=golgeMi(i);i.paste((0,0,0,0),(0,0),m);a=i.getchannel('A').point(lambda v:255*(v>170));b=a.getbbox();i=i.crop(b);n=64*IK;q=min(n*.95/i.width,n*.95/i.height);i=i.resize((max(1,round(i.width*q)),max(1,round(i.height*q))),Image.LANCZOS);y=Image.new('RGBA',(n,n));y.alpha_composite(i,((n-i.width)//2,(n-i.height)//2));return'ic'+ad+kar,webp(y,80),[64,64,32,32]
AN=['tavuk','inek','koyun','keci','kopek','kedi','tavsan','tiftik','manda','kuzu','tospik','tavuk2','inek2','koyun2','keci2','kaz','alpaka','ipekbocegi'];AG=['zeytin','seftali','elma','kiraz','nar','limon','ceviz','findik','incir','ayva','dut','badem']
I=[]
for k,v in T.items():
    if DISI.match(k):continue
    if k.startswith('ic'):I.append((yuz if k.startswith('icyz') else simge,k));continue
    if k in DOKU:[I.append((doku,k,x)) for x in(['','+'] if v[6] else[''])];continue
    I.append((dunya,k,''));v[6] and I.append((dunya,k,'+'))
def ek(ad,k):I.append((kucuk,ad,k));T[k][6] and I.append((kucuk,ad,k,'+'))
for k in AN:ek('a_'+k,'an'+k+'0')
for k in AG:ek('a_'+k,'ag'+k+'1')
ek('a_ari','kovan');ek('ev','ev');ek('dag','dag');ek('b_mutfak','ev')
for k in BINA:k not in('ev','kumes') and ek('b_'+k,k)
for k in T:k[0]=='d' and not k.startswith(('duk','dag')) and ek('d_'+k[1:],k)
with ThreadPoolExecutor(8) as p:R=list(p.map(lambda a:a[0](*a[1:]),I))
Y={};DO=K.parent/'resim';DO.mkdir(exist_ok=True);C=[]
for no,on in enumerate(('ciftlik','koy')):
    B=b''
    for ad,b,o in sorted(R):
        if ad.startswith(KOY)==bool(no):Y[ad]=[len(B),len(b)]+o+[1]*no;B+=b
    yol=f'{on}-{hashlib.sha256(B).hexdigest()[:10]}.bin'
    for e in DO.glob(on+'-*.bin'):e.unlink()
    (DO/yol).write_bytes(B);C+=[json.dumps('resim/'+yol),len(B)]
S=[f"{json.dumps(k)}:{json.dumps(v,separators=(',',':'))}" for k,v in Y.items()]
(K/'resimler.js').write_text('/* kaynak/3b/paketle.py üretir, elle düzenleme: ad:[yer,boy,en,yükseklik,tutma x,tutma y,köy dosyasında mı] */\nconst RESIM_D=%s,RESIM_B=%d,KOY_D=%s,KOY_B=%d,RES={'%tuple(C)+',\n'.join(S)+'};\n',encoding='utf-8',newline='\n')
print(len(Y),'resim',C[1]//1024,'KB; köy',C[3]//1024,'KB; simge',sum(len(b) for a,b,_ in R if a.startswith('ic'))//1024,'karlı',sum(len(b) for a,b,_ in R if a.endswith('+'))//1024)
