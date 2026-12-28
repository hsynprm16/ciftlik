# 36-45. seviyeler: kahveci binası ve yeni ürünlerin simgeleri. Ekinleri tarla.py içinde.
from ikonlar import *
from binalar import bina
BAK=lambda k='#c9743c':mat(k,.24,.06,2,parla=1)
def cezve(c,s=1,a=0,ic='#4a2614'):
    """bakır cezve; a: sapın yönü"""
    c=Vector(c);torna([(r*s,z*s) for r,z in((1.0,0),(1.2,.12),(1.25,.5),(.95,1.5),(.85,1.9),(1.05,2.3),(.97,2.32),(.8,2.0))],BAK(),c,40);torna([(.9*s,2.05*s),(.02,2.12*s)],mat(ic,.4,.12,3),c,28);halka(c+Z*2.3*s,1.0*s,.07*s,BAK('#e59a5e'))
    d=YAN*cos(a)+ON*sin(a);cubuk(c+d*.95*s+Z*1.9*s,c+d*3.1*s+Z*2.75*s,.15*s,tahta(KOYU));kure(c+d*1.0*s+Z*1.92*s,.24*s,BAK())
def fincanB(c,s=1,k='#fffaf0',ic='#5a3018',kus='#1f8f8d'):
    c=Vector(c);t=mat(k,.2,.02,parla=.8);torna([(r*s,z*s) for r,z in((1.2,0),(1.75,.18),(1.85,.32),(1.1,.2))],t,c,40);torna([(r*s,z*s) for r,z in((.6,.2),(.85,.45),(1.1,1.5),(1.02,1.52),(.95,1.2))],t,c,40);torna([(1.0*s,1.3*s),(.02,1.36*s)],mat(ic,.35,.1,3),c,28);halka(c+Z*1.0*s,1.03*s,.07*s,mat(kus,.4));halka(c+YAN*1.22*s+Z*.9*s,.36*s,.1*s,t,yonM()@Matrix.Rotation(pi/2,3,'X'),24)
def tane(p,M,s=1,k='#6b3a1e'):
    """kahve çekirdeği; M'nin z ekseni yarığa bakar"""
    p=Vector(p);kure(p,(.95*s,.66*s,.5*s),mat(k,.35,.12,2,parla=.7),M.to_euler(),4);boru([p+M@Vector((x*s,.1*s*sin(x*3.4),(.5*math.sqrt(max(0,1-(x/.95)**2))+.01)*s)) for x in[-.86+i*.1911 for i in range(10)]],.065*s,mat('#2f160a',.6))
yonu=lambda a:K@Matrix.Rotation(a,3,'Z')
# --- ham ürünler ---
@ik('patlican',0)
def _():
    M=K@Matrix.Rotation(-.75,3,'Z')@Matrix.Rotation(-pi/2,3,'X');q=lambda x,y,z=0:K@Matrix.Rotation(-.75,3,'Z')@Vector((x,y,z));torna([(.02,-2.95),(.35,-2.92),(.7,-2.78),(1.02,-2.5),(1.25,-2.1),(1.4,-1.6),(1.4,-1.1),(1.2,-.3),(.88,.7),(.72,1.3),(.1,1.6)],mat('#4b2270',.14,.08,parla=1),n=48,M=M)
    torna([(.1,1.95),(.6,1.75),(.85,1.3),(.92,.95),(.8,1.1)],yes('#5f9f45'),n=30,M=M);[kure(q(cos(a)*.82,.75,sin(a)*.82),(.24,.55,.1),yes('#5f9f45','#74b456'),(K@Matrix.Rotation(-.75,3,'Z')@Matrix.Rotation(a-pi/2,3,'Y')).to_euler()) for a in[i*1.047 for i in range(6)]];boru([q(0,1.8),q(.05,2.4),q(.35,2.9)],.2,yes('#6f9a45'));kF(q(-.72,-1.2,1.05),(.16,.75,.1),mat('#ffffff',.2,0,isik=.5),(0,0,-.75),2)
def kavunD(C,r=2.0,a=0,z=.25):
    """öne bakan kavun dilimi"""
    R=Matrix.Rotation(a,3,'Z');f=lambda L:[tuple((R@Vector((x,y,0)))[:2]) for x,y in L];yay=lambda q,h:[(cos(pi+pi*i/22)*q,sin(pi+pi*i/22)*q*.95) for i in range(23)]+[(q*.86,.1),(0,h),(-q*.86,.1)]
    levha(f(yay(r,-.62*r)),mat('#d9c052',.5,.06),-z,z,.05,C);levha(f(yay(r*.93,-.6*r)),mat('#cfe08a',.5,.04),-z-.03,z+.04,.03,C);levha(f(yay(r*.86,-.58*r)),PAR('#ff9d42'),-z-.05,z+.09,.03,C)
@ik('kavun',0,.92,-.2)
def _():
    c=F(-.55,.55,-1.2);kure(c,(2.1,2.1,2.1),mat('#e8c24b',.45,.08,1.5,parla=.5),alt=4);m=mat('#fbf0c4',.7,.05);B=K@Matrix.Rotation(.35,3,'Z')
    for i in range(9):a=i*pi/9;halka(c,2.1,.055,m,B@Matrix.Rotation(a,3,'Y'),48)
    for h in(-1.35,-.7,0,.7,1.35):halka(c+B@Vector((0,h,0)),math.sqrt(2.1**2-h*h),.055,m,B@Matrix.Rotation(pi/2,3,'X'),48)
    boru([c+B@Vector((0,2.0,0)),c+B@Vector((.05,2.5,.1)),c+B@Vector((.45,2.75,.2))],.17,mat('#6d8a34',.7,.1));kavunD(F(.75,.15,1.5),2.0,.25)
@ik('cekirdek',0)
def _():
    yaprakF(F(-.3,1.2,-.4),2.3,2.4,.75,yes('#2f7d42'));yaprakF(F(.2,1.2,-.4),.85,2.4,.75,yes('#46964f'))
    for x,y,z,a,s,k in((-1.35,-.2,0,.9,1.35,'#70401f'),(1.25,-.05,.1,-.5,1.35,'#5d3218'),(-.1,-1.55,.7,.15,1.4,'#7d4825')):tane(F(x,y,z),yonu(a),s,k)
    for x,y in((-.35,1.35),(.55,1.55)):kF(F(x,y,.6),(.55,.55,.55),PAR('#d3202c'))
@ik('salep',0,.93)
def _():
    boru([F(.2,-2.9,-.4),F(.35,-1.4,-.5),F(0,.4,-.4)],.17,yes('#6cae4c'));yaprakF(F(.25,-2.6),.35,2.3,.5);yaprakF(F(.2,-2.6),2.6,2.3,.5)
    def cicekO(x,y,s,z=0):
        for a in(pi/2,pi/2+1.35,pi/2-1.35,pi/2+2.55,pi/2-2.55):kF(F(x+cos(a)*1.05*s,y+sin(a)*1.05*s,z),(1.0*s,.62*s,.2*s),mat('#ee8fd0' if abs(a-pi/2)<1.4 else '#dd6cbc',.5,.08),(0,0,a))
        kF(F(x,y-.42*s,z+.35*s),(.52*s,.62*s,.3*s),mat('#b52f8c',.4,.08));kF(F(x,y-.2*s,z+.62*s),(.24*s,.24*s,.18*s),PAR('#ffd24a'));[kF(F(x+q*.2*s,y-.72*s,z+.62*s),(.07*s,)*3,mat('#fff',.5),alt=1) for q in(-1,0,1)]
    cicekO(-.15,.75,1.3);cicekO(1.75,-1.05,.62,.3);cicekO(-1.75,-1.25,.55,.3)
# --- yemekler ve içecekler ---
@ik('imambayildi',-1.1)
def _():
    z=tabak(3.0)
    for x,y in((-1.15,-.35),(1.05,.55)):
        c=P(x,y,z+.55);kureP(c,(.88,1.5,.62),mat('#4b2270',.18,.08,parla=.9),.25,alt=4);kureP(c+Z*.32,(.66,1.2,.42),mat('#d9572c',.5,.14,3,kab=.4),.25);sap(c-ON*1.3+Z*.1,c-ON*1.75+Z*.45,.15,yes('#6f9a45'))
        for i in range(20):kure(c+Z*random.uniform(.62,.78)+YAN*random.uniform(-.42,.42)+ON*random.uniform(-.85,.85),(.17,.14,.1),mat(random.choice(['#e3342c','#fff0cf','#6cbb48','#f0a040']),.4,.05),Euler((0,0,random.uniform(0,3))),2)
    [yap(P(.1,1.9,z+.15),P(.1+a,2.3,z+.75),.24,yes(),.07) for a in(-.6,0,.6)]
ik('patlicanrecel',-2.0,1.05)(lambda:kavanoz('#4a1c4f','#8a5bc0',lambda p:(torna([(.03,-.55),(.26,-.42),(.32,-.1),(.18,.25),(.03,.35)],PAR('#5b2a86'),p,18),torna([(.03,.5),(.2,.35),(.24,.15)],yes(),p,14))))
ik('kavunsuyu',-2.2)(lambda:bardak('#ffab4d',lambda h:(kavunD(P(1.15,.8,h+.75),1.25,.35,.14),pipet('#1f8f8d'))))
@ik('kavundondurma',-2.75,.9)
def _():
    torna([(1.3,0),(1.35,.2),(.3,.5),(.28,1.0),(1.2,1.5),(2.05,2.5),(2.2,3.1),(2.05,3.1),(1.9,2.5)],mat('#dff1f6',.08,.02,parla=1))
    for x,y,z,k in((-.95,.2,3.35,'#ffa64f'),(.95,.2,3.35,'#fff3dc'),(0,.1,4.55,'#ffb566')):kure(P(x,y,z),1.15,mat(k,.6,.06,2,kab=.18),alt=4)
    kavunD(P(1.35,-.3,5.4),1.15,.5,.13);[yap(P(-.2,.6,5.45),P(-.2+a,.75,6.1),.22,yes(),.07) for a in(-.5,.1)]
@ik('turkkahvesi',-1.9,.9)
def _():cezve(P(-1.15,-1.1,0),1.25,-.3);fincanB(P(1.0,1.3,0),1.12);[boru([P(x,-1.2,3.4),P(x+.22,-1.2,3.9),P(x-.12,-1.2,4.4)],.09,mat('#ffffff',.9,0,isik=.25)) for x in(-1.4,-.7)]
@ik('sutlukahve',-2.2)
def _():
    torna([(1.15,0),(1.25,.2),(1.45,1.7)],CAM('#6a3a1c'));torna([(1.45,1.7),(1.6,3.0)],CAM('#c08a58'));torna([(1.6,3.0),(1.68,3.7)],CAM('#fff0dc'));torna([(1.68,3.6),(1.76,3.95),(1.66,3.95),(1.6,3.6)],mat('#eaf5fa',.08,0,parla=1));torna([(1.62,3.8),(1.4,4.2),(.7,4.45),(.02,4.5)],mat('#fff8ec',.6,.03,2,kab=.1))
    halka(P(1.85,0,2.1),.8,.17,mat('#e6f3f8',.1,.02,parla=1),yonM()@Matrix.Rotation(pi/2,3,'X'));serp(18,.9,4.45,['#6a3a1c','#8a5430'],.1);kure(P(-.95,1.05,2.2),(.1,.1,.8),mat('#fff',.2,0,isik=.5),alt=2);tane(P(0,.4,4.55),yonu(.5),.5)
@ik('kahvelikek',-1.2,1.03)
def _():
    z=tabak(2.95);torna([(1.0,z),(2.15,z),(2.4,.75),(2.3,1.5),(1.75,2.05),(1.1,2.0),(.65,1.5),(.6,z)],mat('#7a4524',.8,.12,3,kab=.4),n=80)
    torna([(2.22,1.55),(1.8,2.14),(1.1,2.1),(.62,1.5),(.62,1.4)],mat('#f3dcc0',.3,.04,parla=.6),n=64);[kure((cos(a)*2.24,sin(a)*2.24,1.45-.18*(i%3)),(.26,.26,.4+.1*(i%2)),mat('#f3dcc0',.3,.04,parla=.6)) for i,a in[(i,i*2*pi/14) for i in range(14)]]
    for i in range(7):a=i*2*pi/7+.3;tane((cos(a)*1.42,sin(a)*1.42,2.25),Matrix.Rotation(a,3,'Z'),.42)
@ik('sicaksalep',-1.9)
def _():
    m=mat(TUR,.3,.05,parla=.6);torna([(1.3,0),(1.6,.2),(1.75,1.2),(1.75,3.2),(1.62,3.25),(1.55,2.8)],m);halka((0,0,.75),1.74,.08,BE());halka((0,0,2.75),1.77,.08,BE());halka(P(1.95,0,1.7),.8,.23,m,yonM()@Matrix.Rotation(pi/2,3,'X'));torna([(1.6,2.9),(1.3,3.25),(.02,3.35)],mat('#fffaf0',.5,.02));serp(34,1.2,3.36,['#a8602a','#8a4a1c','#c98a4a'],.12);kalpM(P(-.1,1.78,1.7),.5,BE(),.08)
    for s in(-1,1):cubuk(P(-.45+s*.13,-.2,2.9),P(-1.35+s*.13,-.6,5.0),.15,mat('#9a5a2c',.7,.12))
    [boru([P(x,-.3,3.8),P(x+.25,-.3,4.4),P(x-.12,-.3,5.0)],.1,mat('#ffffff',.9,0,isik=.25)) for x in(.35,1.1)]
@ik('maras',-1.2)
def _():
    z=tabak(3.0,'#7fc4c2')
    for x,y,h,b in((-.95,-.3,.95,.0),(.95,.1,.95,.12),(0,-.1,2.45,-.1)):kutuP(P(x,y,z+h),(.95,.85,.78),mat('#fffaf0',.45,.03,2,kab=.12),.3,b)
    for x,y,h in((-.95,-.3,1.72),(.95,.1,1.72),(0,-.1,3.22)):[kure(P(x+random.uniform(-.7,.7),y+random.uniform(-.55,.7),z+h),(.15,.12,.1),mat(random.choice(['#7cb342','#9ccc55','#5f9632']),.7,.08),alt=1) for _ in range(20)]
    cubuk(P(2.0,1.6,z+.15),P(2.9,.2,z+1.0),.09,mat('#cfd8dc',.2,parla=1));[cubuk(P(1.55+i*.18,1.85+i*.1,z+.12),P(2.0,1.6,z+.15),.05,mat('#cfd8dc',.2,parla=1)) for i in(-1,0,1)]
@ik('keyiftepsi',-1.3,.88)
def _():
    torna([(2.7,0),(3.05,.15),(3.15,.5),(3.0,.52),(2.85,.25),(.02,.2)],BAK(),n=64);halka(Z*.5,3.08,.09,BAK('#e59a5e'),n=64);cezve(P(-1.05,-1.1,.22),.95,-2.0);fincanB(P(1.15,-.35,.22),.82);fincanB(P(-.55,1.3,.22),.72)
    for x,y,z,k in((1.0,1.35,0,'#ff9fbe'),(1.75,1.1,0,'#a5dc8a'),(1.35,1.25,.62,'#ffc95e')):kutuP(P(x,y,.55+z),(.36,.36,.32),mat(k,.4,.05),.08,.4)
# --- bina: dev fincan ---
@bina('kahveci',250)
def kahveci():
    yer();b=mat('#fff6e4',.28,.04,.8,parla=.6);t=mat(TUR,.35,.07,parla=.6);al=ALT()
    torna([(4.6,.02),(6.1,.35),(6.6,.95),(6.45,1.05),(5.6,.75),(3.2,.6)],b,n=80);halka(Z*.98,6.5,.13,t,n=80)
    govde=lambda z:4.95-1.75*max(0,1-(z-.6)/6.6)**2.6;torna([(govde(.6+i*.55),.6+i*.55) for i in range(14)]+[(5.12,7.9),(5.0,8.1),(4.75,8.05),(4.6,7.5)],b,n=88)
    # çini kuşaklar
    for z0,z1 in((6.55,7.45),):torna([(govde(z0)+.02,z0),(govde(z0)+.09,z0+.04),(govde(z1)+.09,z1-.04),(govde(z1)+.02,z1)],t,n=88)
    for i in range(22):
        a=i*2*pi/22;d=Vector((cos(a),sin(a),0));kure(d*(govde(7)+.1)+Z*7.0,(.12,.36,.3),mat('#ffc83d' if i%2 else '#fff6e4',.4,.05),Euler((0,0,a)),2)
    halka(Z*8.05,4.88,.13,al,n=80);torna([(4.7,7.62),(.02,7.75)],mat('#5b2f17',.35,.12,.8,kab=.1,parla=.5),n=64)
    for r,n0 in((4.15,30),(2.6,18)):[kure((cos(i*2*pi/n0)*r,sin(i*2*pi/n0)*r,7.8),(random.uniform(.25,.5),random.uniform(.25,.42),.12),mat(random.choice(['#b98252','#d3a374','#c08f60']),.6,.08),alt=2) for i in range(n0)]
    # kulp, kapı, pencereler, tabela
    halka(P(5.5,-.4,4.7),1.75,.46,b,yonM()@Matrix.Rotation(pi/2,3,'X'),40)
    kapi(govde(2)+.05,1.15,3.0,TUR,'#ffe2a8',z=.75)
    for q in(-1,1):a=-pi/4+q*.72;yuvPen((cos(a)*4.72,sin(a)*4.72,4.6),.8,yon=(cos(a),sin(a),-.12),cerceve='#ffe2a8')
    p=nisan(P(0,4.75,5.35),1.0,P(0,1,-.05));tane(p+ON*.12,yonM()@Matrix.Rotation(pi/2,3,'X')@Matrix.Rotation(.6,3,'Z'),.72)
    # kapı tentesi
    for i in range(9):
        a=-.44+i*.11;d=ON*cos(a)+YAN*sin(a);k=mat('#e4475c' if i%2 else '#fff6e4',.6,.05);cubuk(d*4.35+Z*4.25,d*5.75+Z*3.75,.27,k);kure(d*5.78+Z*3.62,(.27,.27,.3),k,alt=2)
    # köpüğün üstünde bakır cezve
    cezve(P(-1.1,-.6,7.75),1.12,.12)
    # çuval ve küçük masa
    for x,y,s in((-6.1,3.6,1),(-5.0,4.7,.8)):
        c=P(x,y,.02);torna([(r*s,z*s) for r,z in((.8,.05),(1.05,.4),(1.05,1.3),(.9,1.7),(1.0,1.95),(.75,1.95),(.7,1.75))],mat('#d8bd90',.9,.08,kab=.4),c,28);[tane(c+Vector((cos(i*2.4)*.17*math.sqrt(i),sin(i*2.4)*.17*math.sqrt(i),1.95+.02*(i%3)))*s,Matrix.Rotation(i*1.3,3,'Z'),.3*s) for i in range(12)]
    m=P(5.7,4.0,0);cubuk(m,m+Z*1.7,.16,tahta(KOYU));silindir(m+Z*1.65,m+Z*1.85,1.25,tahta('#c68a53'));fincanB(m+Z*1.87,.55);[torna([(.5,0),(.55,.1),(.5,.9),(.62,1.0),(.02,1.05)],tahta(),m+YAN*u+ON*v,20) for u,v in((-1.75,.5),(1.2,1.35))]
