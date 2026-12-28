# Oyunun müziklerini ve kısa seslerini üretir (hepsi bu dosyada bestelenir, hazır kayıt kullanılmaz).
# Kullanım: python kaynak/ses/uret.py <SesAraclari klasörü> <geçici klasör> [ad,ad: yalnız bu kısa sesler üretilip efekt.js'e eklenir]
# Gerekenler: FluidSynth, ffmpeg, GeneralUser-GS.sf2. Çıktı: muzik/<ad>-<özet>.mp3 ve kaynak/efekt.js
import sys,struct,subprocess,pathlib,math,random,wave,hashlib,base64,json
from concurrent.futures import ThreadPoolExecutor
A,G=map(pathlib.Path,sys.argv[1:3]);G.mkdir(parents=True,exist_ok=True);K=pathlib.Path(__file__).resolve().parents[1]
FS=next(A.glob('fluidsynth/*/bin/fluidsynth.exe'));FF=next(A.glob('ffmpeg/*/bin/ffmpeg.exe'));SF=A/'sf/GeneralUser-GS.sf2'
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nota(s):v=N[s[0]];s=s[1:];v+=s.count('#')-s.count('b');return v+12*(int(s.strip('#b'))+1)
def ezgi(s,t=0,v=80,k=.95):
    """'G4:1 A4:.5 -:1' -> notalar; + ile aynı anda"""
    L=[]
    for p in s.replace('|',' ').split():
        n,d=p.split(':');d=float(d)
        if n!='-':L+=[(t,d*k,nota(q),v+random.randint(-5,5)) for q in n.split('+')]
        t+=d
    return L
def akor(a):
    """'Em' -> kök ve üçlü sesler"""
    k=N[a[0]]+a.count('#')-a[1:].count('b');m='m' in a;return k,[k,k+(3 if m else 4),k+7]
def midi(ad,bpm,P):
    """P: [(çalgı, kanal, ses, sağ-sol, yankı, notalar)]"""
    T=480;D=struct.pack('>4sIHHH',b'MThd',6,1,len(P)+1,T);u=int(6e7/bpm);iz=b'\0\xff\x51\x03'+u.to_bytes(3,'big')+b'\0\xff\x2f\0';D+=b'MTrk'+struct.pack('>I',len(iz))+iz
    for c,k,s,yon,yan,L in P:
        O=[(0,bytes([0xC0|k,c]))]+[(0,bytes([0xB0|k,a,b])) for a,b in((7,s),(10,yon),(91,yan),(93,12))]
        for t,d,n,v in L:h=random.uniform(-.008,.012) if t>0 else 0;O+=[(max(0,int((t+h)*T)),bytes([0x90|k,n,max(1,min(127,v))])),(int((t+h+d)*T),bytes([0x80|k,n,0]))]
        O.sort(key=lambda a:(a[0],a[1][0]&0xF0!=0xC0 and a[1][0]&0xF0!=0xB0,a[1][0]&0xF0));b=b'';o=0
        for t,m in O:
            q=t-o;o=t;w=[q&127];q>>=7
            while q:w.insert(0,q&127|128);q>>=7
            b+=bytes(w)+m
        b+=b'\0\xff\x2f\0';D+=b'MTrk'+struct.pack('>I',len(b))+b
    (G/(ad+'.mid')).write_bytes(D);subprocess.run([str(FS),'-ni','-q','-g','.55','-r','44100','-F',str(G/(ad+'.wav')),str(SF),str(G/(ad+'.mid'))],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    return G/(ad+'.wav')
def ff(*a):subprocess.run([str(FF),'-v','error','-y',*map(str,a)],check=True)
# ---------- müzikler: iki kez çalınır, ikinci tur kesilir; böylece başa sarınca yankı kopmaz ----------
def tur(P,V):return[(c,k,s,y,r,L+[(t+V,d,n,v) for t,d,n,v in L]+[(t+2*V,d,n,v) for t,d,n,v in L if t<2]) for c,k,s,y,r,L in P]
def arpej(A_,ol,desen,ok=4,v=58,d=1.6):
    L=[]
    for i,a in enumerate(A_):
        _,u=akor(a);S=[n+12*(ok) for n in u]+[u[0]+12*(ok+1),u[1]+12*(ok+1)]
        L+=[(i*ol+t,d,S[j]+(0 if S[j]<76 else -12),v+random.randint(-7,6)) for t,j in desen]
    return L
def bas(A_,ol,vur,v=62):return[(i*ol+t,d,akor(a)[0]+36+(7 if b else 0),v) for i,a in enumerate(A_) for t,d,b in vur]
def yay(A_,ol,v=44,ok=4):return[(i*ol,ol*.98,n+12*ok,v) for i,a in enumerate(A_) for n in akor(a)[1]]
def ciftlik():
    A_='G Em C D G Em Am D C D Bm Em Am D G G C G Am Em C G D D'.split();V=96
    m='D5:1.5 E5:.5 G5:1 B5:1|A5:1.5 G5:.5 E5:2|G5:1 E5:.5 D5:.5 C5:1 E5:1|D5:3 -:1|D5:1.5 E5:.5 G5:1 B5:1|D6:1.5 B5:.5 G5:2|A5:1 G5:.5 E5:.5 G5:1 A5:1|A5:3 -:1|E5:1 G5:1 C6:1.5 B5:.5|A5:1 F#5:1 D5:2|D5:1 F#5:1 B5:1.5 A5:.5|G5:3 -:1|E5:1 A5:1 C6:1 A5:1|B5:.5 A5:.5 F#5:1 D5:2|G5:4|-:4'
    c='-:2 G5:1 E5:1|D5:2 B4:2|C5:1 E5:1 A5:2|G5:3 -:1|-:2 E5:1 G5:1|B5:2 G5:2|A5:1 G5:1 F#5:1 E5:1|D5:3 -:1'
    return V,84,[(24,0,92,50,60,arpej(A_,4,[(0,0),(.5,2),(1,3),(1.5,1),(2,2),(2.5,3),(3,4),(3.5,2)])),(73,1,74,70,75,ezgi(m,0,74)),(71,2,66,56,75,ezgi(c,64,70)),(48,3,46,64,90,yay(A_,4)),(32,4,78,64,30,bas(A_,4,[(0,1.8,0),(2,1,1),(3,.9,0)])),(9,5,42,86,90,[(i*4+t,1,n,52) for i in range(0,24,2) for t,n in((3,akor(A_[i])[1][2]+72),(3.5,akor(A_[i])[0]+84))])]
def gece():
    A_='Em C G D Em C Am Bm C G Am Em C D G G'.split();V=64
    m='B5:2 G5:1 E5:1|G5:3 E5:1|D5:2 G5:1 B5:1|A5:4|B5:2 G5:1 E5:1|C6:2 B5:1 G5:1|A5:2 E5:1 C5:1|D5:4|E5:1 G5:1 C6:2|B5:2 G5:2|A5:1 C6:1 E6:2|B5:4|G5:1 A5:1 B5:1 C6:1|A5:2 F#5:2|G5:4|-:4'
    return V,62,[(46,0,84,46,85,arpej(A_,4,[(0,0),(.5,1),(1,2),(1.5,3),(2,4),(2.5,3),(3,2),(3.5,1)],4,48,2.5)),(10,1,72,74,90,ezgi(m,0,62)),(89,2,44,64,95,yay(A_,4,42)),(48,3,36,64,95,yay(A_,4,36,3)),(32,4,58,64,40,bas(A_,4,[(0,3.6,0)],50))]
def koy():
    A_='D G D A D G Em A Bm G D A G A D D G D C G Em G A A'.split();V=96
    m='F#5:.5 G5:.5 A5:1 A5:.5 B5:.5 A5:1|G5:.5 A5:.5 B5:1 D6:1 B5:1|A5:.5 G5:.5 F#5:1 E5:.5 F#5:.5 D5:1|E5:3 -:1|F#5:.5 G5:.5 A5:1 A5:.5 B5:.5 A5:1|B5:.5 C#6:.5 D6:1 B5:2|G5:.5 A5:.5 B5:.5 G5:.5 E5:1 G5:1|A5:3 -:1|D6:1 C#6:.5 B5:.5 F#5:2|B5:1 A5:.5 G5:.5 D5:2|F#5:.5 E5:.5 D5:.5 F#5:.5 A5:1 F#5:1|E5:3 -:1|G5:.5 A5:.5 B5:1 D6:.5 B5:.5 G5:1|A5:.5 B5:.5 C#6:1 E6:1 C#6:1|D6:3 -:1|-:4'
    c='B5:1 A5:.5 G5:.5 B5:1 D6:1|A5:2 F#5:2|G5:.5 E5:.5 C5:1 E5:1 G5:1|B5:3 -:1|G5:1 F#5:.5 E5:.5 G5:1 B5:1|D6:1.5 B5:.5 G5:2|A5:.5 B5:.5 C#6:.5 D6:.5 E6:1 C#6:1|A5:3 -:1'
    R=[(i*4+t,.2,n,v) for i in range(24) for t,n,v in((0,64,66),(1,63,40),(1.5,63,46),(2,64,58),(3,63,48),(3.5,62,38))]
    S=[(i*4+t,.3,n+48+(12 if n<4 else 0),46) for i,a in enumerate(A_) for t in(1,1.5,3,3.5) for n in akor(a)[1]]
    return V,104,[(15,0,80,44,65,ezgi(m,0,84)),(21,1,50,80,60,ezgi(m,0,60)),(71,2,76,60,70,ezgi(c,64,82)),(25,3,70,86,50,S),(32,4,84,64,25,bas(A_,4,[(0,.9,0),(1,.4,1),(2,.9,0),(3,.8,1)],70)),(48,5,34,64,85,yay(A_,4,40)),(0,9,62,64,45,R)]
def konak():
    A_='F Dm Gm C F Dm Bb C Dm Am Bb F Gm C F F'.split();V=96;A2=A_+A_[8:16]+A_[:8]
    m='A5:2 C6:1|D6:1 C6:1 A5:1|Bb5:2 G5:1|E5:3|F5:1 A5:1 C6:1|F6:2 D6:1|D6:1 C6:1 Bb5:1|G5:3|A5:2 F5:1|C6:1 B5:1 C6:1|D6:2 Bb5:1|A5:3|G5:1 A5:1 Bb5:1|D6:1 C6:1 E5:1|F5:3|-:3'
    p=[(i*3+t,.8,n+60-(12 if n>7 else 0),42) for i,a in enumerate(A2) for t in(1,2) for n in akor(a)[1]]+[(i*3,1.4,akor(a)[0]+36+(12 if akor(a)[0]<4 else 0),58) for i,a in enumerate(A2)]
    return V,96,[(0,0,84,58,60,p),(0,1,88,70,65,ezgi(m,0,72)),(40,2,56,46,80,ezgi(m,48,66)),(48,3,36,64,90,yay(A2,3,40)),(46,4,54,88,80,[(i*3+t,1.4,akor(a)[1][j]+72,46) for i,a in enumerate(A2) if i>15 for t,j in((0,0),(1,1),(2,2))])]
def senlik():
    # 9/8: 2+2+2+3, oyun havası
    A_='Am Am Dm Am Dm Am E Am F G F E Dm Am E Am'.split();V=72
    m='A5:1 C6:1 B5:1 A5:1.5|E5:.5 A5:.5 C6:1 B5:.5 C6:.5 A5:1.5|D6:1 C6:.5 B5:.5 A5:1 F5:1.5|E5:1 A5:1 A5:2.5|D6:.5 E6:.5 F6:1 E6:.5 D6:.5 D6:1.5|C6:.5 D6:.5 E6:1 C6:.5 B5:.5 A5:1.5|B5:.5 C6:.5 B5:.5 A5:.5 G#5:1 E5:1.5|A5:1 A5:1 A5:2.5|C6:.5 D6:.5 C6:.5 A5:.5 F5:1 A5:1.5|D6:.5 E6:.5 D6:.5 B5:.5 G5:1 B5:1.5|C6:1 A5:1 F5:.5 A5:.5 C6:1.5|B5:1 G#5:1 E5:2.5|F5:.5 G5:.5 A5:1 D6:1 A5:1.5|C6:.5 B5:.5 A5:1 E5:1 A5:1.5|G#5:.5 A5:.5 B5:1 D6:.5 C6:.5 B5:1.5|A5:2 -:2.5'
    R=[(i*4.5+t,.2,n,v) for i in range(16) for t,n,v in((0,64,80),(.5,62,40),(1,63,60),(1.5,62,42),(2,64,70),(2.5,62,40),(3,63,66),(3.5,63,50),(4,62,56),(0,54,40),(1,54,34),(2,54,40),(3,54,46))]
    return V,132,[(71,0,88,58,55,ezgi(m,0,90)),(15,1,62,84,50,ezgi(m,0,72)),(21,2,54,44,50,[(i*4.5+t,.4,n+60-(12 if n>7 else 0),54) for i,a in enumerate(A_) for t in(1,2,3.5) for n in akor(a)[1]]),(32,3,86,64,20,[(i*4.5+t,.7,akor(a)[0]+36,74) for i,a in enumerate(A_) for t in(0,2,3)]),(0,9,84,64,35,R)]
def maden():
    # yeraltı: çelesta, damla sesi, derin telli çalgılar
    A_='Am F C G Am F Dm E Am C F G Dm Am E Am'.split();V=64
    m='E5:1.5 A5:.5 C6:2|A5:1.5 G5:.5 F5:2|G5:1 E5:1 C5:1 E5:1|D5:4|E5:1.5 A5:.5 C6:1 E6:1|F6:1.5 E6:.5 C6:2|D6:1 C6:1 A5:1 F5:1|E5:4|C6:1 B5:.5 A5:.5 E5:2|G5:1 A5:.5 G5:.5 E5:2|F5:1 A5:1 C6:1 D6:1|B5:3 G5:1|A5:1.5 F5:.5 D5:2|C6:1 B5:.5 A5:.5 E5:2|G#5:1 B5:1 D6:1 B5:1|A5:4'
    D=[(i*4+t,.5,n,v) for i in range(16) for t,n,v in((1.5,96,40),(1.75,91,30),(3.5,88+(i%3)*3,34))]
    R=[(i*4+t,.2,n,v) for i in range(16) for t,n,v in((0,76,44),(1.5,77,30),(2,77,38),(3.5,76,26))]
    return V,76,[(8,0,86,56,95,ezgi(m,0,72)),(11,1,46,80,95,ezgi(m,0,52)),(45,2,70,50,80,arpej(A_,4,[(0,0),(.5,2),(1,1),(1.5,3),(2,2),(2.5,1),(3,3),(3.5,2)],3,56,.4)),(89,3,50,64,95,yay(A_,4,44,3)),(32,4,74,64,45,bas(A_,4,[(0,1.6,0),(2,.8,0),(3,.8,1)],58)),(14,5,30,92,100,D),(0,9,46,40,90,R)]
def restoran():
    # sıcak akşam yemeği: bossa nova; piyano, naylon tel gitar, klarnet
    A_='F Gm C F Dm Gm C F Bb C Am Dm Gm C F F F Gm C F Dm Gm C F'.split();V=96
    m='C6:1.5 A5:.5 G5:.5 A5:1.5|Bb5:1.5 G5:.5 D5:2|E5:.5 G5:.5 Bb5:1 A5:.5 G5:1.5|A5:3 -:1|D6:1.5 C6:.5 A5:.5 F5:1.5|G5:.5 A5:.5 Bb5:1 D6:2|C6:.5 Bb5:.5 G5:1 E5:.5 G5:1.5|F5:3 -:1|D6:1 D6:.5 C6:.5 Bb5:1 F5:1|E6:1 D6:.5 C6:.5 G5:2|C6:1.5 B5:.5 C6:.5 E5:1.5|A5:3 -:1|Bb5:.5 A5:.5 G5:1 D5:1 G5:1|E5:.5 G5:.5 C6:1 D6:.5 C6:1.5|A5:2 F5:2|-:4'
    c='-:1 A5:1 C6:1 F6:1|D6:2 Bb5:2|G5:1 Bb5:1 E6:1 D6:1|C6:3 -:1|A5:1 D6:1 F6:1 D6:1|Bb5:2 D6:2|E6:1 D6:1 C6:1 Bb5:1|A5:3 -:1'
    G_=[(i*4+t,d,n+60-(12 if n>7 else 0),50) for i,a in enumerate(A_) for t,d in((0,.4),(1.5,.4),(2.5,.7)) for n in akor(a)[1]+[akor(a)[1][0]+(10 if a in('C','Gm','Dm','Am') else 11)]]
    R=[(i*4+t,.2,n,v) for i in range(24) for t,n,v in((0,36,44),(1.5,36,34),(2,36,44),(3.5,36,34),(0,37,34),(1.5,37,34),(3,37,34),*[(q/2,42,26+(q%2)*8) for q in range(8)])]
    return V,112,[(24,0,80,44,60,G_),(0,1,78,72,65,ezgi(m,0,74)),(71,2,66,56,70,ezgi(c,64,72)),(32,3,84,64,30,[(i*4+t,d,akor(a)[0]+36+q,68) for i,a in enumerate(A_) for t,d,q in((0,1.3,0),(1.5,.4,7),(2,1.3,7),(3.5,.4,0))]),(48,4,28,64,85,yay(A_,4,36)),(0,9,58,64,45,R)]
def muzik(f):
    ad=f.__name__;random.seed(ad);V,b,P=f();sn=V*60/b;w=midi('mz_'+ad,b,tur(P,V));c=G/f'{ad}.mp3'
    ff('-ss',f'{sn:.4f}','-t',f'{sn+.6:.4f}','-i',w,'-af','loudnorm=I=-21:TP=-3:LRA=9','-ac','2','-ar','44100','-c:a','libmp3lame','-b:a','80k',c);return ad,c,round(sn,4)
# ---------- kısa sesler ----------
SR=32000
def yaz(ad,L):
    m=max(1e-6,max(map(abs,L)));w=wave.open(str(G/(ad+'.wav')),'wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes(b''.join(struct.pack('<h',int(v/m*26000)) for v in L));w.close();return G/(ad+'.wav')
def gurultu(sn,zarf,al,yuk=0):
    """süzülmüş gürültü: al alçak geçiren (0-1), yuk yüksek geçiren"""
    a=b=0;L=[]
    for i in range(int(sn*SR)):t=i/SR;r=random.uniform(-1,1);k=al(t) if callable(al) else al;a+=(r-a)*k;b+=(a-b)*yuk;L.append((a-b)*zarf(t))
    return L
def ton(f0,f1,sn,v=1,k=6):
    L=[];p=0
    for i in range(int(sn*SR)):t=i/SR;f=f0*(f1/f0)**(t/sn);p+=2*math.pi*f/SR;L.append(math.sin(p)*v*math.exp(-k*t/sn)*min(1,t/.004))
    return L
def kar(*P):
    n=max(int(t*SR)+len(L) for t,L in P);O=[0]*n
    for t,L in P:
        o=int(t*SR)
        for i,v in enumerate(L):O[o+i]+=v
    return O
def cal(ad,bpm,*P):random.seed(ad);return midi('ef_'+ad,bpm,[(c,k,s,64,y,L) for k,(c,s,y,L) in enumerate(P)])
Z=lambda k,a=.004:lambda t:min(1,t/a)*math.exp(-k*t)
def vurus(f=180,s=.09):return kar((0,ton(f,f*.55,s,1,5)),(0,gurultu(s,Z(60),.5)))
def efektler():
    E={}
    E['pop1']=cal('pop1',120,(108,110,30,ezgi('G5:.25 D6:.5',0,100)),(45,80,25,ezgi('G4:.3',0,80)));E['pop2']=cal('pop2',120,(108,110,30,ezgi('A5:.25 E6:.5',0,100)),(45,80,25,ezgi('A4:.3',0,80)));E['pop3']=cal('pop3',120,(108,110,30,ezgi('B5:.25 G6:.5',0,100)),(45,80,25,ezgi('G4:.3',0,80)))
    random.seed(1);E['ek1']=yaz('ek1',kar((0,vurus(150,.12)),(.01,gurultu(.16,Z(26),.22,.02)),(.05,gurultu(.12,Z(30),.5,.1))));E['ek2']=yaz('ek2',kar((0,vurus(175,.11)),(.02,gurultu(.15,Z(28),.25,.02)),(.07,gurultu(.1,Z(32),.5,.1))))
    for j in(1,2):random.seed(10+j);E[f'su{j}']=yaz(f'su{j}',kar((0,[v*.5 for v in gurultu(.6,lambda t:min(1,t/.05)*math.exp(-5*t),lambda t:.35-.3*t,.06)]),*[(random.uniform(0,.5),ton(f:=random.uniform(500,1100),f*random.uniform(1.4,2.1),random.uniform(.04,.09),random.uniform(.25,.6),3)) for _ in range(16)]))
    random.seed(20);E['cup']=yaz('cup',kar((0,ton(420,120,.16,1.1,4)),(.03,gurultu(.55,Z(8,.02),lambda t:.6-.8*t if t<.6 else .1,.05)),*[(random.uniform(.12,.5),ton(f:=random.uniform(400,900),f*1.8,.06,.4,3)) for _ in range(9)]))
    E['para']=cal('para',150,(9,104,45,ezgi('B6:.22 E7:.9',0,96)),(112,46,40,ezgi('E7:.2',.22,70)));E['ok']=cal('ok',150,(46,112,50,ezgi('G5:.22 B5:.22 D6:.22 G6:1',0,92)),(9,56,50,ezgi('G6:1',.66,70)))
    E['lv']=cal('lv',140,(46,100,55,ezgi('C5:.2 E5:.2 G5:.2 C6:.2 E6:.2 G6:.2 C7:1.6',0,92)),(61,74,55,ezgi('G4+C5+E5:.4 -:.1 G4+C5+E5:.2 A4+C5+F5:.5 C5+E5+G5:1.8',.2,92)),(9,76,60,ezgi('C7:.5 E7:.5 G7:1',1.4,84)))
    E['no']=cal('no',150,(12,108,25,ezgi('E4:.3 C4:.5',0,84)));E['tik']=cal('tik',150,(115,84,10,ezgi('G5:.1',0,70)));E['kapi']=cal('kapi',110,(11,104,55,ezgi('E6:.5 C6:1.2',0,92)))
    E['duduk']=cal('duduk',90,(58,112,70,ezgi('F2:1.7',0,104)),(57,86,70,ezgi('C3:1.7',0,90)))
    random.seed(30);t1=[]
    for i in range(int(1.7*SR)):
        t=i/SR;z=min(1,t/.06)*(1 if t<.35 else max(0,1-(t-.35)/.05) if t<.45 else min(1,(t-.45)/.06)*max(0,1-max(0,t-1.1)/.55));t1.append(z*(sum(math.sin(2*math.pi*f*(1+.004*math.sin(30*t))*t)*.25 for f in(622,740,880,1108))+random.uniform(-.09,.09)))
    E['tren']=yaz('tren',kar((0,t1),*[(1.3+i*.24,[v*.7 for v in gurultu(.2,Z(16,.02),.3,.02)]) for i in range(5)]))
    random.seed(31);E['cekic']=yaz('cekic',kar(*[(t,kar((0,vurus(260,.08)),(0,ton(1650,1500,.07,.35,7)),(.004,gurultu(.05,Z(70),.8)))) for t in(0,.24,.48)]))
    E['kalp']=cal('kalp',130,(10,112,60,ezgi('E6:.25 G6:.25 C7:1',0,88)),(46,60,60,ezgi('C5+E5+G5:1.2',0,60)))
    random.seed(33);E['sayfa']=yaz('sayfa',kar((0,gurultu(.2,lambda t:math.sin(math.pi*t/.2)**2*(.6+.4*math.sin(90*t)),.7,.3)),(.13,[v*.7 for v in gurultu(.1,Z(35,.01),.8,.3)])))
    E['toren']=cal('toren',120,(61,96,65,ezgi('G4+B4+D5:.33 G4+B4+D5:.33 G4+B4+D5:.34 C5+E5+G5:1 A4+C5+F5:.5 B4+D5+G5:.5 C5+E5+C6:2.6',0,98)),(47,84,60,[(3+i*.125,.12,43,60+i*5) for i in range(8)]+[(4,1,36,110)]),(9,76,65,ezgi('C6:.25 E6:.25 G6:.25 C7:.25 E7:.25 G7:.25 C7:1',4,84)),(126,58,60,[(4,3,60,86)]))
    random.seed(34);E['kar1']=yaz('kar1',kar((0,vurus(210,.07)),(0,gurultu(.22,Z(20),.35,.04))));E['atis']=yaz('atis',gurultu(.22,lambda t:math.sin(math.pi*t/.22)**2,lambda t:.15+1.8*t,.08))
    E['zil']=cal('zil',150,(14,104,70,ezgi('C6:.5 G5:.5 C6:1.6',0,92)));E['say']=cal('say',120,(12,108,30,ezgi('C6:.4',0,96)));E['basla']=cal('basla',120,(12,108,40,ezgi('C6+E6+G6:1',0,100)),(9,70,50,ezgi('C7:1',0,90)))
    for j in(1,2,3):random.seed(40+j);E[f'kazma{j}']=yaz(f'kazma{j}',kar((0,ton(2100+j*160,1900+j*150,.11,.5,8)),(0,ton(3300+j*210,3200,.07,.25,9)),(0,vurus(230+j*20,.08)),(.006,gurultu(.1,Z(38),.7,.08)),*[(random.uniform(.05,.2),[v*.35 for v in gurultu(.04,Z(90),.6,.1)]) for _ in range(4)]))
    for j in(1,2):random.seed(50+j);E[f'kir{j}']=yaz(f'kir{j}',kar((0,vurus(120+j*18,.16)),(0,gurultu(.3,Z(12),.4,.03)),*[(random.uniform(.03,.34),kar((0,ton(f:=random.uniform(300,800),f*.6,.05,random.uniform(.15,.4),5)),(0,[v*.5 for v in gurultu(.05,Z(70),.6,.1)]))) for _ in range(11)]))
    E['kristal']=cal('kristal',140,(9,106,90,ezgi('E6:.12 A6:.12 C7:.12 E7:.12 A7:1.4',0,90)),(98,54,90,ezgi('A5+E6:1.4',0,64)),(14,40,90,ezgi('A6:1.2',.4,60)))
    random.seed(60);E['ors']=yaz('ors',kar(*[(0,ton(f,f*.995,.9,v,k)) for f,v,k in((1480,.5,6),(2230,.4,7),(3710,.3,9),(5240,.18,11))],(0,vurus(300,.06)),(0,gurultu(.03,Z(90),.9,.2))))
    random.seed(61);E['coz']=yaz('coz',kar((0,gurultu(1.0,lambda t:min(1,t/.03)*math.exp(-3.4*t)*(.7+.3*math.sin(70*t)),lambda t:.9-.5*t,.35)),*[(random.uniform(.05,.6),ton(f:=random.uniform(500,1200),f*1.7,.05,.15,3)) for _ in range(9)]))
    E['tabak']=cal('tabak',130,(9,92,50,ezgi('C7:.12 G6:.5',0,92)),(112,58,45,ezgi('G6:.4',.02,80)),(15,66,40,ezgi('C6:.2 E6:.4',.25,70)));E['afiyet']=cal('afiyet',128,(24,104,55,ezgi('F4+A4+C5:.33 G4+Bb4+D5:.33 A4+C5+F5:1.2',0,88)),(9,70,55,ezgi('C6:.33 D6:.33 F6:1.1',0,80)))
    E['zilr']=cal('zilr',120,(9,110,65,ezgi('G6:.12 G6:.9',0,104)),(14,42,70,ezgi('G6:1',0,70)))
    random.seed(62);E['merdiven']=yaz('merdiven',kar(*[(i*.13,[v*(1-i*.12) for v in kar((0,vurus(330-i*28,.07)),(0,gurultu(.05,Z(60),.35)))]) for i in range(6)]));E['yarasa']=yaz('yarasa',kar(*[(i*.075,[v*(1-i*.09) for v in gurultu(.07,lambda t:math.sin(math.pi*t/.07)**2,.35,.08)]) for i in range(9)],*[(t,ton(4200,3300,.05,.25,3)) for t in(.04,.2,.31)]))
    E['kasa']=cal('kasa',150,(14,96,60,ezgi('E7:.1 -:.1 E7:.7',0,96)),(9,100,45,ezgi('G6:.12 C7:.12 E7:.12 G7:.8',.3,90)),(112,60,35,ezgi('C7:.1 G6:.1 C7:.1 E7:.1 C7:.1 G6:.3',.45,74)))
    random.seed(70);E['cizir']=yaz('cizir',kar((0,[v*.8 for v in gurultu(1.5,lambda t:min(1,t/.12)*min(1,(1.5-t)/.7)*(.62+.38*math.sin(47*t)*math.sin(31*t+1)),.75,.45)]),*[(random.uniform(.05,1.2),[v*random.uniform(.5,1.1) for v in gurultu(.025,Z(150),.9,.35)]) for _ in range(34)],*[(t,ton(1900,1750,.09,.22,7)) for t in(.12,.34,.86)]))
    E['seri']=cal('seri',170,(11,100,50,ezgi('G5:.18 C6:.18 E6:.18 G6:.18 C7:.9',0,94)),(9,84,55,ezgi('E7:.18 G7:.9',.72,92)),(46,60,60,ezgi('C5+E5+G5+C6:1.2',.72,72)))
    return E
SURE={'kasa':1.4,'cizir':1.5,'seri':1.7,'kristal':1.6,'tabak':1.0,'afiyet':1.8,'zilr':1.2,'tik':.12,'pop1':.75,'pop2':.75,'pop3':.75,'no':.7,'say':.5,'basla':1.2,'para':1.2,'ok':1.5,'lv':2.6,'kapi':1.9,'duduk':1.8,'kalp':1.7,'toren':5.2,'zil':2.2}
SES={'tik':.4,'ek1':.75,'ek2':.75,'no':.7,'cizir':.6}
def mp3(a):
    ad,w=a;s=SURE.get(ad);c=G/f'e_{ad}.mp3'
    # baştaki sessizliği at, en yüksek yeri eşitle
    r=subprocess.run([str(FF),'-i',str(w),'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr;m=float(r.split('max_volume:')[1].split('dB')[0])
    f=f'volume={-3-m+20*math.log10(SES.get(ad,1)):.2f}dB,silenceremove=start_periods=1:start_threshold=-46dB'+(f',atrim=0:{s},afade=t=out:st={s*.6:.3f}:d={s*.4:.3f}' if s else '')
    ff('-i',w,'-af',f,'-ac','1','-ar','32000','-c:a','libmp3lame','-b:a','56k',c);return ad,base64.b64encode(c.read_bytes()).decode()
if __name__=='__main__':
    if len(sys.argv)>3:
        import re
        t=(K/'efekt.js').read_text(encoding='utf-8');E=efektler();Y=dict(mp3((ad,E[ad])) for ad in sys.argv[3].split(','));H=dict(re.findall(r'"([a-z0-9]+)":"([A-Za-z0-9+/=]+)"',t[t.index('SESE={'):]));H.update(Y)
        (K/'efekt.js').write_text(t[:t.index('SESE={')]+'SESE={'+',\n'.join(f'"{k}":"{v}"' for k,v in sorted(H.items()))+'};\n',encoding='utf-8',newline='\n');print(len(H),'kısa ses, yeni:',*[f'{k} {len(v)//1024} KB' for k,v in Y.items()]);sys.exit()
    with ThreadPoolExecutor(4) as p:
        M=list(p.map(muzik,(ciftlik,gece,koy,konak,senlik,maden,restoran)));E=dict(p.map(mp3,efektler().items()))
    D=K.parent/'muzik';D.mkdir(exist_ok=True)
    for e in D.glob('*.mp3'):e.unlink()
    L={}
    for ad,c,sn in M:b=c.read_bytes();y=f'muzik/{ad}-{hashlib.sha256(b).hexdigest()[:8]}.mp3';(K.parent/y).write_bytes(b);L[ad]=[y,sn];print(ad,sn,'sn',len(b)//1024,'KB')
    (K/'efekt.js').write_text('/* kaynak/ses/uret.py üretir, elle düzenleme. Kaynaklar: SESLER.txt */\nconst MUZ='+json.dumps(L,separators=(',',':'))+',\nSESE={'+',\n'.join(f'"{k}":"{v}"' for k,v in sorted(E.items()))+'};\n',encoding='utf-8',newline='\n');print(len(E),'kısa ses',sum(map(len,E.values()))//1024,'KB')
