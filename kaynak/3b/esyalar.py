# Müze parçaları (icm_), yeni yemek ve menü simgeleri, hatıra süsleri (dk_), konak odaları (oda_) ve eşyaları (es_), şenlik parçaları (sn_)
from temel import *
from ikonlar import ik,F,kF,kutF,levha,PAR,CAM,tabak,parilti,serp,K
from susler import kP,tahta,KOYU,BE,KIR,ALT,kalpM,bayrak,yildizM,su,sus,gulcuk
from tarla import yes,yap
DIK=lambda:yonM()@Matrix.Rotation(pi/2,3,'X')
TOP=lambda k='#c8703f':mat(k,.65,.12,kab=.2)
# ---- müze ----
@ik('m_amfora')
def _():torna([(.55,0),(.7,.2),(1.5,1.6),(1.75,2.9),(1.3,4.0),(.6,4.5),(.55,5.1),(.95,5.4),(.8,5.5)],TOP());[halka(Z*z,r,.09,mat('#4a2a1c',.6)) for z,r in((1.7,1.55),(2.5,1.74),(3.3,1.66))];[boru([P(q*.6,0,4.9),P(q*1.7,0,4.8),P(q*1.8,0,3.9),P(q*1.45,0,3.5)],.2,TOP('#b5613a')) for q in(-1,1)]
@ik('m_kandil',-1.6,.88)
def _():torna([(.9,0),(1.0,.25),(1.9,.8),(2.0,1.4),(1.5,1.9),(.5,2.0)],TOP('#b86a3c'));boru([P(1.4,.2,1.2),P(2.3,.2,1.5),P(2.9,.2,2.1)],.45,TOP('#b86a3c'));halka(P(-2.1,0,1.4),.7,.2,TOP('#a55a30'),DIK());kure(P(2.95,.2,2.75),(.3,.3,.65),mat('#ffb52e',.3,isik=1.6));kure(P(2.95,.2,2.6),(.16,.16,.35),mat('#fff3c0',.3,isik=2))
@ik('m_kase',-1.3)
def _():
    torna([(.8,0),(.9,.3),(2.3,1.6),(2.7,2.8),(2.5,2.8),(2.1,1.7),(.02,.7)],mat('#e7c79a',.5,.08));[halka(Z*z,r,.12,mat(k,.5)) for z,r,k in((1.35,2.08,'#b5432e'),(2.45,2.62,'#2b5f6f'))]
    for i in range(14):a=i*2*pi/14;kure((cos(a)*2.42,sin(a)*2.42,1.9),.2,mat('#b5432e',.5),alt=2)
@ik('m_testi')
def _():torna([(.9,0),(1.0,.2),(1.8,1.7),(1.7,2.9),(.8,3.9),(.6,4.6),(.9,5.0),(.75,5.05)],TOP('#cf8a55'));boru([P(.6,0,4.7),P(2.0,0,4.6),P(2.2,0,3.4),P(1.6,0,2.6)],.24,TOP('#b97243'));halka(Z*2.3,1.82,.1,mat('#fff0d8',.6));halka(Z*2.7,1.77,.07,mat('#7d3f22',.6))
@ik('m_tabak',0)
def _():
    M=K;torna([(1.6,0),(2.7,.35),(2.75,.5),(1.7,.25),(.02,.22)],mat('#f4f8f6',.15,.02,parla=.9),n=56,M=M)
    for i in range(8):a=i*pi/4;kF(F(cos(a)*2.15,sin(a)*2.15,.5),(.3,.3,.08),mat('#1f7fa5' if i%2 else '#d8344a',.3));kF(F(cos(a)*.95,sin(a)*.95,.35),(.52,.2,.08),mat('#1f7fa5',.3),(0,0,a))
    kF(F(0,0,.4),(.42,.42,.12),mat('#d8344a',.3))
def sikke(k,k2,s):
    torna([(2.4,-.2),(2.5,0),(2.4,.2),(.02,.2)],mat(k,.25,.06,parla=1),n=56,M=K);torna([(2.0,.18),(2.05,.3),(1.95,.32),(1.9,.2)],mat(k2,.25,.04,parla=1),n=56,M=K)
    if s:
        kF(F(-.1,.35,.4),(.75,.9,.3),mat(k2,.3,.05,parla=1));kF(F(.6,.2,.45),(.3,.22,.2),mat(k2,.3));kF(F(0,-1.0,.35),(1.0,.5,.25),mat(k2,.3));[kF(F(-.7+i*.35,1.2-abs(i-2)*.08,.45),(.22,.18,.14),mat(k,.3)) for i in range(5)]
    else:levha([(cos(pi/2+i*pi/8)*(1.4 if i%2==0 else .75),sin(pi/2+i*pi/8)*(1.4 if i%2==0 else .75)) for i in range(16)],mat(k2,.3,parla=1),.15,.42,.06)
    parilti(F(-1.4,1.5,.6))
@ik('m_altinsikke',0)
def _():sikke('#f2b52c','#ffd766',1)
@ik('m_gumussikke',0)
def _():sikke('#aebbc4','#dde6ea',0)
@ik('m_yuzuk',0)
def _():halka(F(0,-.8),1.75,.36,ALT(),K,48);[kF(F(x,y,.1),(r,r,.4),ALT()) for x,y,r in((-.65,1.0,.4),(.65,1.0,.4))];torna([(.02,-1.0),(1.15,.25),(.8,.75),(.02,.8)],mat('#e0284a',.05,.05,parla=1,isik=.15),F(0,1.75),8,K@Matrix.Rotation(-pi/2,3,'X'));parilti(F(.5,2.4,1.0))
@ik('m_kolye',0)
def _():
    for i in range(19):t=i/18*2-1;x=t*2.5;y=2.4-3.7*(1-t*t)**.6;kF(F(x,y),(.34 if i%3 else .44,)*3,mat(['#1f9aa0','#ffc32e','#e4475c'][i%3],.15,.04,parla=1))
    kF(F(0,-2.1,.2),(.62,.78,.3),mat('#1f6fa5',.1,parla=1));halka(F(0,-2.1,.3),.68,.12,ALT(),K)
@ik('m_tac',-1.4)
def _():
    torna([(2.0,0),(2.1,.05),(2.15,1.1),(2.05,1.1)],ALT())
    for i in range(8):a=i*pi/4+.39;p=Vector((cos(a)*2.12,sin(a)*2.12,1.0));silindir(p,p+Z*1.6+Vector((cos(a),sin(a),0))*.3,.55,ALT(),.05);kure(p+Z*1.8+Vector((cos(a),sin(a),0))*.33,.26,mat(['#e0284a','#1f9aa0'][i%2],.1,parla=1));kure(p-Z*.45+Vector((cos(a),sin(a),0))*.08,.24,mat(['#5fc4ec','#e0284a'][i%2],.1,parla=1))
    kure((0,0,.9),(1.95,1.95,.9),mat('#a02c4a',.9,.08,kab=.3))
TAS=lambda k='#c9b795':mat(k,.9,.14,kab=.35)
@ik('m_ammonit',0,.9)
def _():
    for i in range(64):t=i/63;a=t*5.5*pi;r=2.45*math.exp(-1.9*t);kure(F(cos(a)*r,sin(a)*r,.1),(r*.34+.05,)*3,mat('#c9a77c' if i%2 else '#9c7a52',.6,.1,kab=.2),alt=2)
def tasLevha():levha([(-2.5,-1.7),(-1.2,-2.4),(1.4,-2.3),(2.6,-1.0),(2.4,1.3),(1.0,2.4),(-1.3,2.3),(-2.6,.9)],TAS(),-.5,0,.2)
@ik('m_trilobit',0)
def _():
    tasLevha();m=mat('#6d5a48',.5,.1,kab=.2);kF(F(0,1.35,.1),(1.35,.75,.45),m);[kF(F(q*.8,1.45,.42),(.24,.2,.2),mat('#33281f',.3)) for q in(-1,1)]
    for i in range(8):y=.75-i*.35;w=1.25-i*.1;kF(F(0,y,.2),(.38,.21,.34),m,alt=2);[kF(F(q*w*.62,y-.05,.08),(w*.55,.17,.24),m,(0,0,-q*.18),2) for q in(-1,1)]
@ik('m_yaprakfosil',0)
def _():
    tasLevha();m=mat('#5f6b45',.7,.12);cubuk(F(-.9,-1.9,.1),F(.7,1.8,.1),.09,m)
    for i in range(8):
        t=i/7;p=F(-.7+t*1.3,-1.4+t*3.0,.08)
        for q in(-1,1):L=1.35*(1-t*.75);a=1.17+q*.85;c=p+F(cos(a)*L*.5,sin(a)*L*.5);kF(c,(L*.52,.17,.07),m,(0,0,a),2)
@ik('m_balikfosil',0)
def _():
    tasLevha();m=mat('#f2e8d3',.7,.08);cubuk(F(-1.5,0,.1),F(1.0,0,.1),.12,m);[cubuk(F(-1.1+i*.36,0,.1),F(-1.35+i*.36,q*(1.0-abs(i-3)*.17),.08),.07,m) for i in range(6) for q in(-1,1)];kF(F(1.4,0,.1),(.72,.62,.25),m);kF(F(1.6,.14,.32),(.15,.15,.1),mat('#5d5040',.8));[cubuk(F(-1.5,0,.1),F(-2.2,q*.75,.08),.1,m) for q in(-1,1)];cubuk(F(-2.2,-.75,.08),F(-2.2,.75,.08),.06,m)
@ik('m_dinodis',0)
def _():
    n=20
    for i in range(n):t=i/(n-1);r=.95*(1-t)**.8+.08;x=-1.0+1.9*sin(t*1.5);y=1.6-3.7*t;kF(F(x,y),(r,r*.9,r*.8),mat('#f4ead2' if t>.24 else '#8a6b4a',.3,.06,parla=.6))
    parilti(F(-.6,.2,.9),.16)
@ik('m_cepsaati',0)
def _():
    torna([(2.0,-.3),(2.1,0),(2.0,.3),(.02,.3)],ALT(),F(0,-.5),52,K);torna([(1.7,.28),(.02,.34)],BE(),F(0,-.5),48,K);halka(F(0,1.95),.42,.12,ALT(),K);kF(F(0,1.6),(.26,.26,.26),ALT())
    for i in range(12):a=i*pi/6;kF(F(cos(a)*1.4,-.5+sin(a)*1.4,.36),(.08,.08,.05),mat('#33281f'),alt=2)
    cubuk(F(0,-.5,.42),F(0,.55,.42),.08,mat('#26211f'));cubuk(F(0,-.5,.42),F(.7,-.2,.42),.09,mat('#26211f'));[halka(F(.5+i*.45,2.35+sin(i)*.18),.26,.07,ALT(),K,14) for i in range(5)]
def gramofon(s=1):
    kP(-1.7*s,1.7*s,-1.5*s,1.5*s,0,1.2*s,tahta('#8a4a2c'),.12*s);kP(-1.85*s,1.85*s,-1.65*s,1.65*s,0,.25*s,tahta('#6d3820'),.06*s);silindir(P(0,.1*s,1.2*s),P(0,.1*s,1.38*s),1.3*s,mat('#26211f',.2,parla=.9));silindir(P(0,.1*s,1.38*s),P(0,.1*s,1.42*s),.42*s,KIR())
    b=P(-1.1*s,-1.1*s,1.2*s);c=P(.5*s,-.6*s,4.3*s);y=(ON*.62+Z*.42+YAN*.35).normalized();boru([b,b+Z*1.5*s,b+Z*2.6*s+YAN*.4*s,c-y*1.5*s],.17*s,ALT());torna([(.16*s,-1.6*s),(.4*s,-.8*s),(.95*s,-.1*s),(2.0*s,.55*s),(2.05*s,.62*s),(.85*s,-.05*s),(.2*s,-.7*s)],mat('#e0a02c',.25,.05,parla=.9),c,40,y.to_track_quat('Z','Y').to_matrix(),0)
@ik('m_gramofon',-3.0,.8)
def _():gramofon(1)
@ik('m_radyo',-1.9)
def _():
    kP(-2.5,2.5,-.9,.9,0,3.4,tahta('#a5623a'),.5);kP(-2.1,.4,.85,.98,.5,2.9,mat('#e9cf9c',.8),.1);[kP(-1.95,.25,.95,1.05,.7+i*.42,.88+i*.42,tahta('#7a4426'),.03) for i in range(5)];kP(.75,2.1,.85,1.0,1.9,2.9,CAM('#ffe08a'),.08);cubuk(P(1.2,1.05,2.0),P(1.6,1.05,2.8),.05,KIR());[silindir(P(x,.8,1.0),P(x,1.25,1.0),.34,ALT()) for x in(1.0,1.9)]
@ik('m_anahtar',0)
def _():
    R=Matrix.Rotation(-.6,3,'Z');q=lambda x,y:F(*(R@Vector((x,y,0))));m=mat('#6f6a63',.45,.12,3,parla=.7,kab=.25)
    for i in range(3):a=pi/2+i*2*pi/3;halka(q(cos(a)*.68,1.6+sin(a)*.68),.62,.2,m,K)
    cubuk(q(0,.8),q(0,-2.5),.24,m);[cubuk(q(0,y),q(.95,y),.2,m) for y in(-1.5,-2.35)];cubuk(q(.95,-1.5),q(.95,-1.8),.18,m);halka(q(0,.7),.34,.12,m,K@R@Matrix.Rotation(pi/2,3,'X'))
@ik('m_dikis',-2.0)
def _():
    d=mat('#26292d',.2,.04,parla=.9);kP(-2.6,2.6,-1,1,0,.5,tahta('#9a5c34'),.1);kP(-2.2,2.2,-.7,.7,.5,.75,d,.08);kP(1.0,2.0,-.55,.55,.7,3.2,d,.3);kP(-2.0,1.8,-.5,.5,2.6,3.5,d,.34);kP(-2.05,-1.3,-.45,.45,1.5,3.3,d,.24);cubuk(P(-1.68,0,1.5),P(-1.68,0,.8),.07,mat('#d8dee2',.2));halka(P(2.35,0,2.9),.7,.14,ALT(),yonM()@Matrix.Rotation(pi/2,3,'Y'));[kP(-.9+i*.55,-.55+i*.55,.48,.56,2.9,3.2,ALT(),.05) for i in range(3)];silindir(P(.6,0,3.5),P(.6,0,4.1),.24,KIR())
# ---- yemekler ----
def corbaK(k,ust):
    tabak(2.8,'#e8f2ef');torna([(.9,.3),(1.9,.9),(2.3,1.9),(2.15,1.95),(.02,1.6)],mat('#17938f',.3,.05,parla=.7),n=48);silindir(Z*1.6,Z*1.84,2.1,mat(k,.35,.08,3,parla=.6));ust(1.88)
@ik('tarhana',-1.2)
def _():corbaK('#d9672e',lambda z:(serp(16,1.7,z,['#b5281c','#e8432c'],.1),[yap(P(-.3,.1,z),P(-.3+q*.5,.5,z+.3),.22,yes()) for q in(-1,1)],boru([P(-1.3,.9,z),P(-.3,1.3,z+.05),P(.9,.8,z)],.12,mat('#ffb35c',.3))))
@ik('keskek',-1.2)
def _():corbaK('#e8cf94',lambda z:(kure(Z*z,(1.7,1.7,.45),mat('#e9d29c',.7,.1,4,kab=.6)),serp(26,1.6,z+.35,['#f7e6bb','#d3b06a'],.13),kure(P(.1,.3,z+.42),(.75,.6,.14),mat('#e8862c',.2,parla=.9)),serp(7,.8,z+.52,['#b5281c'],.08)))
@ik('gozleme',-.9)
def _():
    tabak(2.9,'#fff6ea')
    for i in range(3):
        n0=len(S.objects);v=[(0,0)]+[(cos(a*pi/2/8)*2.7,sin(a*pi/2/8)*2.7) for a in range(9)];cokgen(v,'z',0,.34,mat('#ecc887',.7,.14,3,kab=.3),.12);[kure((random.uniform(.4,1.7),random.uniform(.4,1.7),.35),(random.uniform(.15,.35),random.uniform(.12,.25),.04),mat('#a8683a',.8),alt=2) for _ in range(12)];kaydir(n0,Matrix.Translation(P(-.2+i*.25,-1.1+i*.35,.35+i*.38))@Matrix.Rotation(-pi/4-1.57+.25*i-.0+pi/2*0+.0,4,'Z')@Matrix.Translation((-.2,-.2,0)))
    [yap(P(1.7,1.0,.6),P(1.7+q*.5,1.4,1.2),.24,yes()) for q in(-1,0,1)];kure(P(-1.9,.9,.75),.5,PAR('#e3342c'))
@ik('meyvesalata',-1.6)
def _():
    torna([(.9,0),(1.0,.25),(.4,.7),(1.7,1.6),(2.5,3.0),(2.35,3.0),(1.5,1.7)],CAM('#cfeef5'),n=48)
    for i in range(34):a=i*2.4;r=math.sqrt(i/34)*2.0;k=['#ff5a4e','#ffb84a','#ffe08a','#8fd06a','#ff8f6a','#a85bd0'][i%6];kure((cos(a)*r,sin(a)*r,2.7+.75*(1-r/2.1)+random.uniform(0,.2)),(.44,.4,.36),PAR(k,.08),alt=2)
    kure(P(0,.6,3.9),(.42,.42,.55),PAR('#e3263a'));[yap(P(0,.4,4.3),P(q*.7,.5,4.7),.24,yes()) for q in(-1,1)]
@ik('pankek',-1.5)
def _():
    tabak(2.8,'#fff');[torna([(1.9,.32+i*.55),(2.05,.5+i*.55),(1.95,.78+i*.55),(.02,.82+i*.55)],mat('#dc9a4c' if i%2 else '#e8ad5e',.6,.1,2,kab=.15),(random.uniform(-.1,.1),random.uniform(-.1,.1),0),44) for i in range(5)];b=mat('#f2a21c',.08,.05,parla=1);kure(Z*3.15,(1.55,1.5,.14),b);[boru([P(cos(a)*1.4,sin(a)*1.4,3.15),P(cos(a)*2.05,sin(a)*2.05,3.0),P(cos(a)*2.1,sin(a)*2.1,2.9-h)],.17,b) for a,h in((.5,1.2),(1.3,1.9),(2.2,.9),(2.8,1.5))];kP(-.45,.45,-.4,.4,3.2,3.65,mat('#fff0a5',.35),.12);[kure(P(x,y,3.4),.28,PAR('#3f6fc0')) for x,y in((1.0,.5),(-.95,.6))]
@ik('balikekmek',-.9)
def _():
    n0=len(S.objects);kure((0,0,.8),(3.0,1.35,.8),mat('#dca050',.6,.1,2,kab=.15));[kure((x,-.9+abs(x)*.05,1.35),(.75,.5,.12),mat('#7fc552',.6,.12),Euler((.4,0,x))) for x in(-1.8,-.7,.5,1.6)];kure((0,-.45,1.55),(2.5,.85,.32),mat('#e9b98a',.5,.12,3,kab=.3));[kP(-1.7+i*.8,-1.5+i*.8,.2,1.0,1.78,1.86,mat('#8a4e28',.7),.03) for i in range(0)];[kure((x,-.95,1.7),(.42,.42,.09),PAR('#e3342c')) for x in(-1.2,0,1.2)];kure((0,.25,2.05),(2.9,1.2,.75),mat('#e3a857',.6,.1,2,kab=.15));[kutu((x-.12,-.35,2.68),(x+.12,.85,2.78),mat('#f2d096',.8),.05,Euler((0,0,.5))) for x in(-1.3,0,1.3)];kaydir(n0,Matrix.Rotation(pi/4+.12,4,'Z'));kure(P(2.2,1.6,.6),(.5,.5,.35),PAR('#ffd83a'))
@ik('kandil',-1.0)
def _():
    tabak(2.8,'#f0e6f7')
    for i,(x,y,z) in enumerate(((-1.0,-.5,.75),(1.0,-.4,.75),(0,.9,.75),(0,0,1.45))):
        halka(P(x,y,z),.82,.36,mat('#cf8534',.45,.1,parla=.5),n=30)
        for j in range(26):a=random.uniform(0,6.28);kure(P(x+cos(a)*random.uniform(.65,.98),y+sin(a)*random.uniform(.65,.98),z+.34),(.1,.07,.05),mat('#fff0cf',.6),Euler((0,0,a)),2)
@ik('kolonya',-2.4)
def _():torna([(1.3,0),(1.45,.15),(1.5,2.6),(1.1,3.3),(.5,3.6),(.5,4.0)],mat('#c9a6f5',.05,.04,parla=1,isik=.12),n=40);torna([(.62,3.95),(.66,4.7),(.5,4.8)],ALT());kP(-1.05,1.05,1.42,1.56,.8,2.4,BE(),.08);cubuk(P(0,1.62,.95),P(0,1.62,1.6),.05,yes());[kure(P(x,1.62,z),.14,mat('#8a5bd0',.6),alt=2) for x,z in((0,2.2),(-.15,2.0),(.15,2.0),(-.17,1.8),(.17,1.8),(0,1.65))];kalpM(P(0,.62,4.35),.0001,KIR(),.0001)
# ---- menü simgeleri ----
def evcik(x,y,s,k,d='#fff3dc',kp='#17938f',n=4,pen=1):
    """üçgen alnı karşıya bakan, kiremit basamaklı küçük ev"""
    from koy3 import prizma
    W,H,h=1.1*s,1.45*s,1.05*s;y0,y1=y-.9*s,y+.9*s;prizma([(-W,0),(W,0),(W,H),(0,H+h),(-W,H)],y0,y1,mat(d,.7,.04),.05*s,x);A=W+.34*s;e=.34*s*h/W
    for q in(-1,1):
        for i in range(n):
            a,b=i/n,(i+1.15)/n;z=lambda t:H-e+(h+e)*t;prizma([(q*A*(1-a),z(a)+.04*s),(q*A*(1-b),z(b)),(q*A*(1-b),z(b)+.2*s),(q*A*(1-a),z(a)+.27*s)],y0-.22*s,y1+.24*s,mat([k,canliK(k)][i%2],.55,.05),.05*s,x)
    cubuk(P(x,y0-.22*s,H+h+.2*s),P(x,y1+.24*s,H+h+.2*s),.11*s,mat(canliK(k),.5))
    prizma([(-.34*s,0),(.34*s,0),(.34*s,.75*s)]+[(cos(pi*i/8)*.34*s,.75*s+sin(pi*i/8)*.34*s) for i in range(1,8)]+[(-.34*s,.75*s)],y1-.02,y1+.1*s,mat(kp,.5),.04*s,x)
    silindir(P(x,y1-.02,H+.3*s),P(x,y1+.09*s,H+.3*s),.27*s,mat('#ffe2a0',.3,isik=.45));halka(P(x,y1+.1*s,H+.3*s),.28*s,.055*s,BE(),yonM()@Matrix.Rotation(pi/2,3,'X'),24)
    if pen:
        for q in(-1,1):kP(x+q*.72*s-.17*s,x+q*.72*s+.17*s,y1,y1+.07*s,.55*s,1.05*s,mat('#ffe2a0',.3,isik=.4),.03)
def canliK(k):return '#%02x%02x%02x'%tuple(int(int(k[i:i+2],16)*.86) for i in(1,3,5))
@ik('koy',-1.6)
def _():silindir(Z*-.3,Z*0,3.0,mat('#7cbf4e',.8,.1),2.9);evcik(-1.4,-.75,1.0,'#e4563f');evcik(1.4,-.5,.98,'#2f86ad');evcik(-.05,1.2,.92,'#8a5bd0');cali(P(2.25,1.15,.5),(.5,.5,.55),18);cali(P(-2.2,1.05,.5),(.52,.52,.58),18);cali(P(0,-2.1,1.5),(.75,.75,1.1),22);[cicek(P(x,2.35,.12),.22,k) for x,k in((-1.1,'#ffd24a'),(1.0,'#ff8fa8'))]
@ik('tren',-3.6,.35)
def _():
    import koy;koy.loko();ZEMIN[0]=0
@ik('pazar',-2.8,.47)
def _():
    import koy;e=KAR[1];koy.pazar_();KAR[1]=e
@ik('muze',-2.2,.95)
def _():
    m=mat('#fff3e4',.6,.05);[kP(-2.6+i*.2,2.6-i*.2,-1.4,1.4-i*.2,i*.25,(i+1)*.25,m,.05) for i in range(3)];[torna([(.36,.75),(.26,1.0),(.24,2.9),(.38,3.1)],m,P(x,.7,0),20) for x in(-1.8,-.6,.6,1.8)];kP(-2.1,2.1,-1.1,.3,.75,3.1,mat('#d9c9ec',.8),.05);kP(-2.4,2.4,-1.2,1.1,3.1,3.5,m,.06);v=[P(a,b,c) for b in(-1.2,1.15) for a,c in((-2.5,3.5),(2.5,3.5),(0,4.9))];me=bpy.data.meshes.new('e');me.from_pydata(v,[],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]);koy(me,Matrix(),mat('#8a5bb0',.6),.08);yildizM(P(0,1.25,4.0),.4,ALT(),.08)
@ik('konak',-2.5,.95)
def _():
    evcik(0,0,1.72,'#e4563f','#a9d8cf','#8a3b2a',6,0);kP(1.05,1.6,-.6,-.05,3.4,5.0,mat('#c98a6a'),.06);kP(.97,1.68,-.68,.03,4.9,5.12,BE(),.05)
    for q in(-1,1):kP(q*1.22-.34,q*1.22+.34,1.5,1.68,.9,1.95,BE(),.05);kP(q*1.22-.25,q*1.22+.25,1.6,1.74,.98,1.87,mat('#ffe2a0',.3,isik=.4),.03)
    kalpM(P(0,1.9,2.98),.01,KIR(),.01);[kure(P(-2.1+i*.6,2.15,.2),(.36,.3,.26),yes(),alt=2) for i in range(8) if i not in(3,4)];[cicek(P(x,2.35,.42),.34,k) for x,k in((-2.0,'#ff8fa8'),(2.0,'#ffd24a'),(-1.2,'#fff'),(1.2,'#ef4d63'))]
@ik('onar',0)
def _():
    m=tahta('#c98a48');R=lambda a:K@Matrix.Rotation(a,3,'Z')
    for a,b in((.78,0),(-.78,1)):
        u=R(a)@Vector((0,1,0));o=F(0,0,b*.5);cubuk(o-u*2.5,o+u*1.4,.3,m if not b else KIR('#1590a0'))
        if b:c=o+u*1.9;w=R(a)@Vector((1,0,0));cubuk(c-w*.75,c+w*.8,.55,mat('#8b98a0',.3,.05,parla=.9));kure(c+w*1.2,.34,mat('#8b98a0',.3))
        else:c=o+u*2.0;halka(c,.62,.27,mat('#aebac1',.25,.04,parla=1),R(a),24,-.9,4.95)
@ik('senlik',-2.7,.88)
def _():
    for x,z,r,k in((-1.3,3.6,1.15,'#e4475c'),(1.25,3.7,1.15,'#1590a0'),(0,4.5,1.25,'#ffc32e')):kure(P(x,.1*x,z),(r,r,r*1.15),mat(k,.15,.04,parla=.9));silindir(P(x,.1*x,z-r*1.32),P(x,.1*x,z-r*1.1),.2,mat(k,.3),.05);boru([P(x,.1*x,z-r*1.3),P(x*.5,.1,1.6),P(0,0,.4)],.045,mat('#fff'))
    kP(-.7,.7,-.6,.6,-.4,.8,KIR('#8a5bd0'),.1);kP(-.75,.75,-.14,.14,-.42,.85,ALT(),.03)
@ik('dost',-1.4)
def _():kalpM(P(-.75,0,1.6),1.75,KIR('#ff8fa8'),.45);kalpM(P(.95,.8,1.2),1.45,KIR('#e01f44'),.45);kF(P(-1.3,.6,2.3),(.3,.18,.1),mat('#fff',.2,isik=.5),(0,0,.6))
@ik('muzik',0)
def _():
    m=mat('#8a5bd0',.25,.05,parla=.8);[kF(F(x,y),(.95,.72,.5),m,(0,0,.4)) for x,y in((-1.5,-1.7),(1.5,-1.1))];cubuk(F(-.7,-1.5),F(-.7,1.7),.2,m);cubuk(F(2.3,-.9),F(2.3,2.3),.2,m);levha([(-.9,1.2),(2.5,1.8),(2.5,2.7),(-.9,2.1)],m,-.25,.25,.1)
# ---- hatıra süsleri ----
@sus('k_sardunya',1)
def _():
    kP(-2.3,2.3,-1.0,-.6,0,2.2,tahta(),.08);kP(-2.3,2.3,-1.0,.2,2.1,2.35,tahta('#dba768'),.06);kP(-2.3,2.3,.1,1.1,1.0,1.2,tahta('#dba768'),.06);[kP(x-.1,x+.1,-1,1.1,0,2.1 if False else 1.0,tahta(),.03) for x in(-2.2,2.2)]
    for i,(x,y,z) in enumerate(((-1.5,-.4,2.35),(0,-.4,2.35),(1.5,-.4,2.35),(-.8,.6,1.2),(.8,.6,1.2))):
        torna([(.38,0),(.55,.8),(.62,.85),(.6,1.0)],TOP('#c9683f'),P(x,y,z),20);[kure(P(x+random.uniform(-.5,.5),y+random.uniform(-.2,.4),z+1.1+random.uniform(0,.4)),(.32,.3,.12),yes(),alt=2) for _ in range(12)];[gulcuk(P(x+q*.38,y+.3,z+1.65+abs(q)*-.15),.27,['#e4475c','#ff8fa8','#ff5f7a'][i%3]) for q in(-1,0,1)]
@sus('k_kagni')
def _():
    for q in(-1,1):silindir(P(-.4,q*1.35-.1,1.5),P(-.4,q*1.35+.1,1.5),1.5,tahta('#8a5a34'));halka(P(-.4,q*1.35,1.5),1.5,.13,mat('#5f5a52',.5),DIK());[kP(-.55,-.25,q*1.35-.17,q*1.35+.17,.2,2.8,tahta('#a86c3a'),.04)]
    kP(-2.5,1.9,-1.1,1.1,1.6,1.85,tahta('#c98a48'),.06);[cubuk(P(-2.4+i*.85,y,1.8),P(-2.5+i*.85,y*1.15,3.0),.09,tahta()) for i in range(6) for y in(-1.05,1.05)];[cubuk(P(-2.6,y*1.13,2.9),P(1.9,y*1.13,2.9),.09,tahta()) for y in(-1.05,1.05)];cubuk(P(1.6,0,1.7),P(4.0,0,1.0),.16,tahta('#8a5a34'))
    for i in range(40):p=P(random.uniform(-2.2,1.6),random.uniform(-.9,.9),2.0+random.uniform(0,1.1));kureP(p,(.5,.12,.12),mat(random.choice(['#f2c040','#e3ad2e','#ffd65c']),.8,.1),random.uniform(0,3),alt=2)
    [cicek(P(x,.95,2.95),.3,k) for x,k in((-1.8,'#e4475c'),(-.4,'#fff'),(1.0,'#ff8fa8'))]
@sus('k_bisiklet')
def _():
    m=KIR('#17a09a');g=mat('#33424a',.4)
    for x in(-1.6,1.7):halka(P(x,0,1.25),1.2,.12,g,DIK(),40);halka(P(x,0,1.25),1.05,.05,mat('#dfe6e8',.3),DIK(),40);[cubuk(P(x,0,1.25),P(x+cos(a)*1.05,0,1.25+sin(a)*1.05),.025,mat('#cfd8dc')) for a in[i*pi/5 for i in range(10)]]
    for a,b in(((-1.6,1.25),(-.2,1.2)),((-1.6,1.25),(-.6,2.7)),((-.2,1.2),(-.7,3.0)),((-.6,2.7),(1.2,2.8)),((-.2,1.2),(1.2,2.7)),((1.7,1.25),(1.05,3.5))):cubuk(P(a[0],0,a[1]),P(b[0],0,b[1]),.12,m)
    kureP(P(-.75,0,3.1),(.55,.3,.14),mat('#8a4a2c',.5));cubuk(P(1.05,-.7,3.55),P(1.05,.7,3.55),.09,g);kP(1.3,2.5,-.55,.55,2.5,3.3,mat('#c98a48',.9,.1,4,kab=.6),.15);[(kure(P(1.9+random.uniform(-.6,.6),random.uniform(-.5,.5),3.4),.3,yes(),alt=2)) for _ in range(8)];[cicek(P(1.4+i*.27,.35-(i%2)*.5,3.75),.3,['#ff8fa8','#ffd24a','#fff','#e4475c'][i%4]) for i in range(5)];kP(-2.3,-1.0,-.4,.4,2.4,3.0,tahta('#dba768'),.06);[cicek(P(-2.1+i*.4,.2-(i%2)*.4,3.3),.3,['#c9a6f5','#ffd24a','#ff8fa8'][i%3]) for i in range(4)]
@sus('k_cinar',1,130,150)
def _():
    m=mat('#a58c6c',.85,.16,kab=.6);silindir((0,0,0),(0,0,4.6),1.0,m,.6);[cubuk(Z*4,P(x,y,6.6),.35,m) for x,y in((-1.8,.2),(1.8,.1),(0,-1))];[cali(P(x,y,z),(r,r,r*.8),54,('#5a9e3a','#7dbb48','#4a8a35'),0) for x,y,z,r in((-2.0,.2,7.0,2.1),(2.0,.1,7.2,2.1),(0,.3,8.8,2.4))]
    for i in range(12):a=i*pi/6;kutu(Vector((1.95,-.45,0)),Vector((2.5,.45,.75)),mat(['#c9bca6','#b8ab95'][i%2],.8,.1,kab=.25),.1).matrix_world=Matrix.Rotation(a,4,'Z')@Matrix.Translation((2.22,0,.375))
    halka(Z*.85,2.2,.2,tahta('#c98a48'))
@sus('k_tahta',1)
def _():
    [cubuk(P(x,-.3,0),P(x*.86,.1,4.6),.14,tahta()) for x in(-2.0,2.0)];cubuk(P(0,-1.3,0),P(0,0,4.6),.12,tahta());kP(-2.3,2.3,.05,.25,1.5,4.5,mat('#1f5f4c',.8,.06),.05);[kP(a,b,.0,.36,c,d,tahta('#dba768'),.05) for a,b,c,d in((-2.45,2.45,1.35,1.6),(-2.45,2.45,4.35,4.6),(-2.45,-2.2,1.35,4.6),(2.2,2.45,1.35,4.6))]
    halka(P(1.2,.3,3.6),.4,.05,mat('#ffd84d'),DIK());[cubuk(P(1.2+cos(a)*.52,.3,3.6+sin(a)*.52),P(1.2+cos(a)*.72,.3,3.6+sin(a)*.72),.04,mat('#ffd84d')) for a in[i*pi/4 for i in range(8)]];kalpM(P(-1.1,.3,3.3),.55,mat('#ff9fb6',.8),.04);[boru([P(-1.7+i*.02,.3,2.2-i*.35),P(-.8,.3,2.35-i*.35),P(0,.3,2.15-i*.35),P(1.5-i*.6,.3,2.25-i*.35)],.05,mat('#fff')) for i in(0,1)];kure(P(.4,.42,1.72),(.3,.12,.12),mat('#fff'))
@sus('k_sandal')
def _():
    import koy;koy.kayik(P(0,0,.1),['#2c86a8','#fff3d6']);[kure(P(random.uniform(-3,3),random.uniform(-.7,.7),1.1),(.5,.45,.35),mat('#6b4a2e',.9)) for _ in range(12)]
    for i in range(34):x=random.uniform(-3.2,3.2);y=random.uniform(-.9,.9)*(1-abs(x)/5);kure(P(x,y,1.45+random.uniform(0,.3)),(.35,.32,.2),yes(),alt=2);i%2 and cicek(P(x,y+.2,1.85+random.uniform(0,.35)),.32,random.choice(['#e4475c','#ff8fa8','#ffd24a','#fff','#c9a6f5']))
@sus('k_tasfirin',1)
def _():
    for i in range(12):a=i*pi/6;kure((cos(a)*1.9,sin(a)*1.9,.5),(.62,.62,.55),mat(['#b8ab95','#c9bca6','#a99d8a'][i%3],.85,.12,kab=.3),alt=2)
    silindir((0,0,0),(0,0,1.1),1.95,mat('#b8ab95',.85,.1));kure((0,0,1.1),(1.95,1.95,1.85),mat('#e2b48a',.85,.1,2,kab=.3),alt=4);kureP(P(0,1.6,1.65),(.78,.5,.72),mat('#2a1a12',.9));kureP(P(0,1.8,1.3),(.55,.3,.3),mat('#ff8a2c',.4,isik=2.2));[kutuP(P(cos(a)*.98,1.75-.1*sin(a),1.6+sin(a)*.95),(.24,.3,.17),mat('#b5583a',.8,.1),.05,0,(0,-a+pi/2,0)) for a in[i*pi/6 for i in range(7)]];kP(-1.0,1.0,1.5,2.4,.9,1.1,mat('#cfc3ae',.8),.06);torna([(.38,2.6),(.36,4.1),(.5,4.15),(.5,4.35)],mat('#b5583a',.8),P(-.5,-.7,0),18);[kureP(P(x,2.0,1.28),(.42,.3,.24),mat('#d98f3f',.6,.1)) for x in(-.5,.45)]
@sus('k_kelebek')
def _():
    kure((0,0,.02),(2.6,2.6,.25),mat('#5a9c36',.8,.12))
    for i in range(26):
        a=i*2.4;r=.47*math.sqrt(i);b=Vector((cos(a)*r,sin(a)*r,.1));t=b+Z*random.uniform(1.4,2.6);cubuk(b,t,.05,yes());cicek(t,.36,['#c9a6f5','#8a5bd0','#ff8fa8','#ffd24a'][i%4]);yap(b,b+Vector((cos(a)*.6,sin(a)*.6,1.0)),.16,yes())
    for x,y,z,k,d in((-1.5,1.2,3.5,'#ff9a2e',.5),(1.4,.9,4.1,'#3fa9e0',-.5),(.1,1.0,4.9,'#ffd83a',.15),(1.9,1.4,2.5,'#ff7fa5',.3)):
        c=P(x,y,z);kureP(c,(.07,.1,.34),mat('#33281f'));[(kureP(c+YAN*q*.4+Z*.2,(.42,.05,.36),mat(k,.5,.05),d),kureP(c+YAN*q*.3-Z*.24,(.3,.05,.26),mat(k,.5,.1),d)) for q in(-1,1)]
@sus('k_amfora',1)
def _():
    n0=len(S.objects);T['icm_amfora'][0]();ZEMIN[0]=1;kaydir(n0,Matrix.Translation(Z*(2.4*1.25+.9))@Matrix.Scale(1.25,4));torna([(1.7,0),(1.7,.5),(1.4,.65),(1.4,.95)],mat('#d9ccb0',.8,.08,kab=.2));[cicek(P(x,1.7,.35),.34,k) for x,k in((-1.5,'#ff8fa8'),(1.5,'#ffd24a'),(-.5,'#fff'))];cicek(P(.4,.2,7.9),.5,'#e4475c');cicek(P(-.4,.1,7.8),.45,'#ffd24a')
@sus('k_sandik',1)
def _():
    kP(-2.0,2.0,-1.2,1.2,0,1.7,tahta('#a5623a'),.12);[kP(x-.18,x+.18,-1.27,1.27,0,1.76,ALT(),.05) for x in(-1.6,1.6)];kP(-.35,.35,1.15,1.35,1.0,1.75,ALT(),.06)
    n0=len(S.objects);v=[(1.2*cos(a),1.2*sin(a)) for a in[i*pi/12 for i in range(13)]];me=bpy.data.meshes.new('k');q=[P(x,b,c) for x in(-2,2) for b,c in v];me.from_pydata(q,[],[tuple(range(13)),tuple(range(25,12,-1))]+[(i,i+13,(i+1)%13+13,(i+1)%13) for i in range(13)]);koy(me,Matrix(),tahta('#a5623a'),.08);kaydir(n0,Matrix.Translation(P(0,-1.1,1.75))@Matrix.Rotation(1.15,4,YAN)@Matrix.Translation(P(0,1.1,0)))
    for i in range(54):a=i*2.4;r=.24*math.sqrt(i);n1=silindir(P(cos(a)*r,sin(a)*r*.6,1.75+.6*(1-r/1.8)),P(cos(a)*r,sin(a)*r*.6,1.86+.6*(1-r/1.8)),.27,ALT())
    [kure(P(x,y,z),.27,mat(k,.08,parla=1)) for x,y,z,k in((-.9,.5,2.3,'#e0284a'),(.8,.4,2.35,'#1f9aa0'),(.1,.7,2.3,'#8a5bd0'))]
@sus('k_ammonit',1)
def _():
    kP(-1.9,1.9,-.9,.9,0,.8,mat('#c9bca6',.85,.1,kab=.3),.14)
    for i in range(64):t=i/63;a=t*5.5*pi-pi/2;r=1.95*math.exp(-1.9*t);kure(P(cos(a)*r,0,3.2+sin(a)*r),(r*.34+.05,)*3,mat('#c9a77c' if i%2 else '#a07e56',.7,.1,kab=.25),alt=2)
    [kure(P(x,1.0,.3),(.4,.3,.3),yes(),alt=2) for x in(-1.6,-1.0,1.3)]
@sus('k_gramofon')
def _():torna([(1.9,0),(1.9,.35),(.5,.6),(.5,1.3),(1.6,1.6),(1.6,1.75)],tahta('#8a4a2c'));n0=len(S.objects);gramofon(1.0);kaydir(n0,Z*1.75);[cicek(P(x,1.9,.4),.34,k) for x,k in((-1.4,'#ff8fa8'),(1.4,'#ffd24a'))]
# ---- konak odaları: 600x450, yerin ortası (300,320) ----
def oda(ad):
    def k(f):
        def g():ZEMIN[0]=0;KAR[1]=0;f()
        T['oda_'+ad]=(g,600,450,300,320,1,(0,0),0);return f
    return k
W,D,Y=27,23,20
def kabuk(duvar,yer_,alt=None,pencere_=((0,5),)):
    kP(-W,W,-D,D,-1,0,mat('#8a5a34'),.05);yer_();kP(-W-1,W+1,-D-1,-D,-1,Y,mat(duvar,.9,.04,.6,kab=.05),.05);[kP(s*W,s*(W+1),-D-1,D,-1,Y*.0+1.2,BE(),.1) for s in(-1,1)]
    if alt:kP(-W,W,-D,-D+.25,0,5.4,mat(alt,.7,.05),.05);kP(-W,W,-D,-D+.5,5.2,5.8,BE(),.08);[kP(-W+i*3-.08,-W+i*3+.08,-D+.2,-D+.38,.8,5.2,mat(alt,.5,.03),.02) for i in range(19)]
    kP(-W,W,-D,-D+.5,0,.9,BE(),.08);kP(-W-1,W+1,-D-1,-D+.6,Y-.9,Y,BE(),.12)
    for x,g in pencere_:
        kP(x-g-.5,x+g+.5,-D,-D+.45,7.5,17,BE(),.1);kP(x-g,x+g,-D+.1,-D+.5,8,16.5,mat('#bfe9f7',.3,.04,isik=.55),.03);[kure(P(x+random.uniform(-g+.8,g-.8),-D+.52,8.5+random.uniform(0,1.5)),(1.3,.06,1.0),mat('#8fcf6a',.8,isik=.2),alt=2) for _ in range(6)];kP(x-.15,x+.15,-D,-D+.6,8,16.5,BE(),.04);kP(x-g,x+g,-D,-D+.6,12.1,12.4,BE(),.04);kP(x-g-.8,x+g+.8,-D,-D+1.2,7.1,7.6,BE(),.1)
def perde(x,g,k):
    cubuk(P(x-g-1.6,-D+.9,17.8),P(x+g+1.6,-D+.9,17.8),.2,ALT())
    for s in(-1,1):[silindir(P(x+s*(g+.9-i*.55),-D+.9+(i%2)*.25,17.7),P(x+s*(g+1.1-i*.3),-D+.9+(i%2)*.25,6.6),.42,mat(k,.85,.06)) for i in range(5)];halka(P(x+s*(g+.6),-D+1.0,10.4),1.1,.2,ALT(),n=20)
def parke(k):
    for j in range(16):
        x=-W-random.uniform(0,6);z=-D+j*2*D/16
        while x<W:g=random.uniform(7,12);a,b=max(-W,x),min(W,x+g);b-a>.4 and kP(a+.04,b-.04,z+.03,z+2*D/16-.03,0,.12,tahta(*k),.03);x+=g
def karo(k1,k2,n=14):
    g=2*W/n;m=round(2*D/g)
    for i in range(n):
        for j in range(m):kP(-W+i*g+.05,-W+(i+1)*g-.05,-D+j*2*D/m+.05,-D+(j+1)*2*D/m-.05,0,.12,mat(k1 if(i+j)%2 else k2,.25,.06,parla=.7),.05)
def cerceve(x,z,g,h,k,f=None):kP(x-g-.35,x+g+.35,-D,-D+.45,z-h-.35,z+h+.35,ALT() if k[0]!='#' or k=='#' else tahta('#8a5a34'),.08);kP(x-g,x+g,-D+.3,-D+.55,z-h,z+h,mat(k if len(k)>1 else '#fff',.8),.03);f and f(P(x,-D+.6,z))
@oda('salon')
def _():kabuk('#f6dcc0',lambda:parke(['#c98d52','#be8149','#d49a5e']),'#e9f1ea',((0,5.5),));perde(0,5.5,'#d8344a');cerceve(-16,13,2.6,2.0,'#fff0e6',lambda p:kalpM(p,1.2,KIR(),.05));cerceve(16.5,13.4,2.0,2.6,'#dff0f5',lambda p:(evcik_(p)));cerceve(-10.4,14.2,1.4,1.4,'#fff',lambda p:cicek(p+ON*.1,.8,'#ffb02e'))
def evcik_(p):kutuP(p-Z*.6,(.9,.05,.7),mat('#fff3dc'));me=bpy.data.meshes.new('e');me.from_pydata([p+YAN*a+Z*b+ON*c for c in(-.05,.08) for a,b in((-1.2,.1),(1.2,.1),(0,1.2))],[],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]);koy(me,Matrix(),KIR('#d8543f'))
@oda('yatak')
def _():
    kabuk('#d8e3f4',lambda:parke(['#d9b58a','#cfa97c','#e2c199']),None,((9,4.6),));perde(9,4.6,'#f7f3ff')
    for i in range(60):x=random.uniform(-W+1,W-1);z=random.uniform(2,Y-2);(abs(x-9)>8 or z>18.5) and yildizM(P(x,-D+.05,z),.28,mat('#ffffff',.8),.03)
@oda('mutfak')
def _():
    kabuk('#fdf0cf',lambda:karo('#e6dccb','#6fb3b0'),None,((0,5),));[kP(-W+i*2.7+.06,-W+(i+1)*2.7-.06,-D,-D+.22,1+j*2.2+.06,1+(j+1)*2.2-.06,mat(['#fffdf7','#cfeae6','#fffdf7','#ffe0a8'][(i*3+j*2)%4],.15,.03,parla=.8),.05) for i in range(20) for j in range(3) ]
@oda('teras')
def _():
    ZEMIN[0]=0;kP(-W,W,-D,D,-1,0,mat('#8a5a34'),.05);karo('#e9c39a','#d9a878',12)
    for i in range(23):x=-W+i*2.45;torna([(.3,0),(.45,.6),(.22,1.6),(.42,2.6),(.3,3.2)],BE(),P(x,-D+.6,.4),16)
    kP(-W,W,-D+.1,-D+1.1,3.5,4.1,BE(),.12);kP(-W,W,-D+.1,-D+1.1,0,.45,BE(),.08)
    [cubuk(P(x,-D+.6,0),P(x,-D+.6,16.5),.45,tahta('#a86c3a')) for x in(-W+.8,W-.8)];cubuk(P(-W+.5,-D+.6,16.5),P(W-.5,-D+.6,16.5),.4,tahta('#a86c3a'))
    for i in range(46):x=-W+1+random.random()*(2*W-2);kure(P(x,-D+.8,16.6+random.uniform(-1.4,.7)*abs(sin(x*.35))),(.8,.7,.6),yes(),alt=2);i%2 and gulcuk(P(x,-D+1.4,16.3+random.uniform(-1.6,.4)),.4,random.choice(['#c03c8c','#e05aa5','#ff8fc0']))
    for s in(-1,1):[kure(P(s*(W-.9)+random.uniform(-.8,.8),-D+1.0,z*1.1),(.8,.7,.8),yes(),alt=2) for z in range(15)]
# ---- eşyalar: es_<yer>_<a|b|c> ----
def es(ad,w,h,ox,oy):
    def k(f):
        for i,v in enumerate('abc'):model(f'es_{ad}_{v}',w,h,ox,oy)(lambda i=i:(KAR.__setitem__(1,0),f(i)))
        return f
    return k
AH=lambda:tahta('#a86c3a','#b5763f','#9c6234')
def halim(k,b,c,bic):
    if bic=='yuv':
        for r,q in((9,k),(7.6,b),(6.6,k),(3.4,c)):silindir(Z*(.02+(9-r)*.012),Z*(.14+(9-r)*.012),r,mat(q,.95,.07,3,kab=.4))
    else:
        kP(-10.5,10.5,-7,7,.02,.18,mat(k,.95,.07,3,kab=.4),.08);kP(-9.6,9.6,-6.1,6.1,.1,.22,mat(b,.95,.05,3,kab=.4),.05);kP(-8.6,8.6,-5.1,5.1,.12,.26,mat(k,.95,.07,3,kab=.4),.05)
        for i in range(5):x=-6.4+i*3.2;kutu(P(x,0,.28)-Vector((1.25,1.25,.05)),P(x,0,.28)+Vector((1.25,1.25,.03)),mat(c if i%2 else b,.95),.03)
        for i in range(27):[cubuk(P(s*10.5,-6.7+i*.515,.1),P(s*11.2,-6.7+i*.515,.05),.07,BE()) for s in(-1,1)]
@es('s_hali',260,170,130,85)
def _(v):v<2 and halim(*[('#b5382c','#f0d9a0','#1f5f6f','d'),('#2c6f9f','#f4f1e4','#8fc6e0','d')][v]) or v==2 and (halim('#ff9fb6','#fff3f0','#ffd66a','yuv'),[cicek(P(cos(a)*5,sin(a)*5,.4),1.0,'#fff') for a in[i*pi/4 for i in range(8)]])
@es('y_hali',260,170,130,85)
def _(v):
    if v==0:kureP(Z*.2,(9,6,.4),mat('#f7efe0',1,.06,5,kab=1));[kureP(P(cos(a)*8.4,sin(a)*5.4,.25),(1.5,1.3,.45),mat('#fff8ec',1,.05,5,kab=1),alt=2) for a in[i*2*pi/22 for i in range(22)]]
    elif v==1:halim('#22386f','#ffe08a','#4a68b5','yuv');[yildizM_(P(cos(a)*5,sin(a)*5,.32)) for a in[i*pi/3 for i in range(6)]]
    else:[kureP(P(cos(a)*6,sin(a)*6,.14),(3.2,3.2,.2),mat('#fff',.95,.04,3,kab=.4)) for a in[i*2*pi/10 for i in range(10)]];silindir(Z*.1,Z*.42,3.6,mat('#ffcf3f',.95,.06,3,kab=.4))
def yildizM_(p):v=[(cos(i*pi/5)*(1.2 if i%2 else .55),sin(i*pi/5)*(1.2 if i%2 else .55)) for i in range(10)];cokgen([(p.x+a,p.y+b) for a,b in v],'z',.22,.34,mat('#ffe08a',.9),.03)
@es('s_koltuk',220,160,110,105)
def _(v):
    k,y=[('#c9553d','#f0d9a0'),('#1f9a9f','#ffe08a'),('#ef8fa9','#fff3f0')][v];m=mat(k,.85,.06,2,kab=.12);w=8.2
    if v==0:kP(-w,w,-3,2.8,1.4,2.2,AH(),.12);[kP(s*w-.35,s*w+.35,-3,2.8,0,5.2,AH(),.12) for s in(-1,1)];kP(-w,w,-3.2,-2.6,2,7.2,AH(),.12);kP(-w+.5,w-.5,-2.4,2.6,2.2,3.5,m,.5);[kP(-w+.6+i*5.1,-w+5.4+i*5.1,-2.6,-1.4,3.5,7.0,mat([k,y,k][i],.85,.05,2),.5) for i in range(3)]
    else:
        [torna([(.35,0),(.2,1.2)],ALT(),P(x,z,0),12) for x in(-7.2,7.2) for z in(-2,2.2)];kP(-w,w,-2.8,3,1.1,3.0,m,.6)
        [kP(-w+1.4+i*5.6*.93,-w+1.4+(i+1)*5.6*.93-.1,-1.8,3.2,2.8,4.2,m,.55) for i in range(3)];kP(-w,w,-3.4,-1.7,2.4,8.0,m,.8);[kP(s*w-1.1,s*w+1.1,-3.2,3.1,1.2,5.4,m,.9) for s in(-1,1)]
        if v==2:[kureP(P(x,-2.6,8.0),(2.9,1.0,1.4),m) for x in(-5,0,5)]
        [kureP(P(x,-.6,5.4),(1.5,.6,1.4),mat(y,.85,.05,2),0,(-.3,r,0)) for x,r in((-5.4,.3),(5.4,-.3))];kalpM(P(5.4,.15,5.3),.6,KIR(),.05)
@es('s_masa',110,90,55,62)
def _(v):
    if v==0:silindir((0,0,0),(0,0,2.6),2.8,mat('#8a5f3c',.9,.16,2,kab=.7));silindir((0,0,2.6),(0,0,2.75),2.7,mat('#e0b67e',.7,.1));[halka(Z*2.77,r,.05,mat('#b98550')) for r in(.7,1.4,2.1)]
    elif v==1:silindir((0,0,2.6),(0,0,2.85),3.2,CAM('#cfeef5'));halka(Z*2.75,3.2,.2,ALT());[cubuk(Vector((cos(a)*2.8,sin(a)*2.8,2.6)),Vector((cos(a+1)*2.2,sin(a+1)*2.2,0)),.14,ALT()) for a in[i*pi/2 for i in range(4)]]
    else:n=40;q=[];[q.append((16*sin(t)**3/17*3.3,(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)+2)/17*3.3)) for t in[2*pi*i/n for i in range(n)]];[koyK(q,2.4,2.9,KIR('#ff7f9a'))];[cubuk(P(x,y,2.4),P(x*1.1,y*1.1,0),.2,BE()) for x,y in((-1.9,-1.2),(1.9,-1.2),(0,1.8))]
    torna([(.35,2.85),(.5,3.4),(.25,3.9),(.35,4.1)],mat('#17938f',.2,parla=.8),P(-.8,0,0),18);[cicek(P(-.8+a,b,4.7+c),.42,k) for a,b,c,k in((-.4,.1,0,'#ff8fa8'),(.4,.1,.1,'#ffd24a'),(0,-.1,.5,'#fff'))];torna([(.5,2.86),(.55,2.95)],BE(),P(1.1,.5,0));torna([(.22,2.95),(.34,3.5)],KIR(),P(1.1,.5,0),18)
def koyK(p,a,b,m):
    v=[P(x,-y,z) for z in(a,b) for x,y in p];n=len(p);me=bpy.data.meshes.new('l');me.from_pydata(v,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);me.update();import bmesh;q=bmesh.new();q.from_mesh(me);bmesh.ops.recalc_face_normals(q,faces=q.faces);q.to_mesh(me);q.free();return koy(me,Matrix(),m,.12)
@es('s_lamba',80,170,40,152)
def _(v):
    I=mat('#ffe6a5',.5,.05,isik=.8)
    if v==0:[cubuk(P(x,y,0),P(0,0,8.5),.16,AH()) for x,y in((-1.8,-.8),(1.8,-.8),(0,1.6))];torna([(2.3,8.2),(1.4,11.6)],I);[halka(Z*(8.2+i*.68),2.3-i*.18,.1,mat('#c98a48',.8)) for i in range(6)]
    elif v==1:torna([(1.5,0),(1.5,.3),(.2,.6),(.16,9)],ALT());torna([(2.3,8.6),(1.3,11.4)],mat('#8fd6da',.5,isik=.55));halka(Z*8.6,2.3,.12,ALT());halka(Z*11.4,1.3,.1,ALT())
    else:
        boru([Vector((0,0,0)),P(.6,0,4),P(-.3,0,8),P(.5,0,9.6)],.2,yes());silindir((0,0,0),(0,0,.3),1.5,yes());[kureP(P(.5+cos(a)*1.4,.3,10.4+sin(a)*1.4),(.95,.45,.95),mat('#ff9fb6',.5,isik=.35)) for a in[i*pi/3 for i in range(6)]];kure(P(.5,.7,10.4),.85,I);[kureP(P(s*1.0,.2,3.4+s),(1.1,.4,.25),yes(),0,(0,-s*.5,0)) for s in(-1,1)]
@es('y_yatak',220,230,110,160)
def _(v):
    k,b=[('#c9553d','#f7efe0'),('#8fb5e0','#fff'),('#f7b6c9','#fff')][v];m=AH() if v==0 else BE();w=7
    kP(-w,w,-7,7,1,2.6,m,.2);kP(-w+.3,w-.3,-6.6,6.8,2.4,4.2,mat('#fff',.9,.03),.5);kP(-w-.05,w+.05,-2.2,7.05,2.7,4.7,mat(k,.9,.06,1.5,kab=.15),.6);kP(-w,w,-3.0,-1.6,4.2,4.95,mat(b,.9),.3);[kP(s*3.4-2.6,s*3.4+2.6,-6.2,-3.4,4.0,5.6,mat('#fffdf5',.9,.03),.7) for s in(-1,1)]
    if v==0:kP(-w-.3,w+.3,-7.5,-6.9,0,9,AH(),.2);kP(-w-.3,w+.3,6.9,7.4,0,4.2,AH(),.2);[kutuP(P(-4.6+i*3.1,2.6,4.75),(1.1,1.4,.05),mat('#f0d9a0',.9),.03,.78) for i in range(4)]
    if v==1:
        [torna([(.35,0),(.25,1),(.22,14)],BE(),P(x,y,0),16) for x in(-w,w) for y in(-7,7)];[cubuk(P(*a,14),P(*c,14),.2,BE()) for a,c in(((-w,-7),(w,-7)),((-w,7),(w,7)),((-w,-7),(-w,7)),((w,-7),(w,7)))];[silindir(P(-w+i*1.0,-7,14),P(-w+i*1.0,-7,4),.36,mat('#f4f7ff',.9)) for i in range(15)];[silindir(P(s*(w-i*.5),7,14),P(s*(w-i*.12),7,1.2),.3,mat('#f4f7ff',.9)) for s in(-1,1) for i in range(4)];[yildizM(P(-4+i*4,7.1,3.4),.8,mat('#ffe08a',.8),.05) for i in range(3)]
    if v==2:[kureP(P(x,-7-abs(x)*.03,z),(r,1.15,r*.92),mat(k,.9,.02),alt=4) for x,z,r,k in((-6.0,6.0,2.3,'#f4ecff'),(6.0,6.0,2.3,'#f4ecff'),(-3.2,7.7,2.7,'#fffaff'),(3.2,7.7,2.7,'#fffaff'),(0,8.8,3.1,'#ffffff'),(0,6.0,3.2,'#fff3fa'))];yildizM(P(0,-5.7,8.9),1.15,mat('#ffd24a',.35,isik=.25),.18);[kure(P(x,-5.9,z),.24,mat('#ffe27a',.4,isik=.3),alt=2) for x,z in((-3.6,8.0),(3.6,8.0),(-6,6.2),(6,6.2))];[kureP(P(x*5.6,7.0,z),(r,.8,r*.8),mat('#fffaff',.9,.02)) for x in(-1,1) for z,r in((1.6,1.5),(2.3,1.0))];[cicek(P(x,y,4.72),.85,k) for x,y,k in((-4.3,3.4,'#ffffff'),(0,1.4,'#ffffff'),(4.3,3.4,'#ffffff'),(-2.2,5.4,'#fff0b8'),(2.2,5.4,'#fff0b8'))]
@es('y_dolap',150,230,75,185)
def _(v):
    k=['#8f5a34','#a9d8cf','#fff3ea'][v];m=mat(k,.6,.09 if v==0 else .04,1.5,kab=.1);kP(-5,5,-2,2,.8,15,m,.2);kP(-5.4,5.4,-2.3,2.4,15,15.8,m,.25);[kP(x-.5,x+.5,y-.4,y+.4,0,.9,m,.1) for x in(-4.4,4.4) for y in(-1.5,1.5)];[kP(s*2.5-2.25,s*2.5+2.25,1.95,2.3,1.5,14.5,m,.15) for s in(-1,1)];[kure(P(s*.55,2.55,7.6),.28,ALT()) for s in(-1,1)]
    if v==0:[kP(s*2.5-1.6,s*2.5+1.6,2.25,2.42,a,b,mat('#a86c3a',.6,.1),.15) for s in(-1,1) for a,b in((2.3,7),(8.4,13.8))]
    if v==1:[(cicek(P(s*2.5+x,2.4,z),.6,c),kure(P(s*2.5+x+.5,2.35,z-.5),(.5,.1,.25),yes())) for s in(-1,1) for x,z,c in((0,11.5,'#e4475c'),(-.8,9.8,'#ffd24a'),(.8,5,'#ff8fa8'),(0,3.6,'#fff'))]
    if v==2:[kP(s*2.5-1.7,s*2.5+1.7,2.25,2.4,2.4,13.6,mat('#d4ecf5',.03,.02,parla=1,isik=.12),.1) for s in(-1,1)];kalpM(P(0,2.2,16.4),1.1,KIR('#ff8fa8'),.2)
@es('y_ayna',90,130,45,98)
def _(v):
    m=[AH(),mat('#eef1f2',.15,.06,3,parla=.9),mat('#ffb3c6',.5,.04)][v];kP(-2.6,2.6,-1.8,1.8,1,4.8,m,.2);kP(-2.9,2.9,-2,2.1,4.8,5.2,m if v else AH(),.12);[cubuk(P(x,y,1.1),P(x*1.05,y,0),.2,ALT() if v else AH()) for x in(-2.2,2.2) for y in(-1.4,1.4)];[(kP(-2.2,2.2,1.75,1.95,a,b,m,.1),kure(P(0,2.1,(a+b)/2),.2,ALT())) for a,b in((1.4,2.9),(3.1,4.5))];torna([(.7,5.2),(.3,5.6),(.8,6.6),(.3,7.4)],mat(['#c9683f','#2c6f9f','#fff'][v],.3),P(-1.1,0,0));torna([(1.5,7.2),(.8,9.0)],mat('#ffe6a5',.5,isik=.9),P(-1.1,0,0));kP(.7,2.0,-.2,.0,5.2,7.0,ALT(),.06);kP(.85,1.85,0,.06,5.4,6.8,mat('#ffd9e2'),.02);kalpM(P(1.35,.12,6.1),.35,KIR(),.03)
@es('m_ocak',130,200,65,140)
def _(v):
    k=['#3a4145','#2aa0a6','#d8344a'][v];m=mat(k,.3,.05,parla=.7);kP(-4.4,4.4,-3,3,.8,8,m,.3);kP(-4.7,4.7,-3.2,3.3,8,8.6,mat('#d8dee2' if v else '#2b3033',.25,parla=.8),.12);[torna([(.4,0),(.3,.9)],mat('#2b3033'),P(x,y,0),12) for x in(-3.6,3.6) for y in(-2.2,2.4)];kP(-3.2,3.2,2.95,3.25,1.8,5.8,m,.15);kP(-2.4,2.4,3.2,3.35,2.6,4.9,mat('#ff9a3c' if v==0 else '#33281f',.2,isik=.9 if v==0 else .1,parla=1),.1);cubuk(P(-2.8,3.7,6.2),P(2.8,3.7,6.2),.16,ALT() if v!=0 else mat('#aab4b8',.3));[silindir(P(-3+i*2,3,7.1),P(-3+i*2,3.35,7.1),.42,BE()) for i in range(4)]
    if v==0:silindir(P(-2.4,-1.6,8.6),P(-2.4,-1.6,17),.7,mat('#2b3033',.4))
    torna([(1.5,8.7),(1.6,10.6),(1.7,10.7)],KIR(['#c9683f','#fff3d6','#17938f'][v]),P(1.9,.2,0),28);torna([(1.7,10.7),(.4,11.3),(.4,11.7)],KIR(['#c9683f','#fff3d6','#17938f'][v]),P(1.9,.2,0),28);torna([(1.1,8.7),(1.3,9.6),(.5,10.4)],mat('#d8dee2',.2,parla=.9),P(-2,1,0),24);boru([P(-3.0,1,9.6),P(-3.8,1,10.2)],.2,mat('#d8dee2',.2))
@es('m_masa',200,140,100,88)
def _(v):
    if v==0:kP(-7,7,-3.4,3.4,4.6,5.2,AH(),.15);[kP(x-.4,x+.4,y-.4,y+.4,0,4.6,AH(),.1) for x in(-6.2,6.2) for y in(-2.6,2.6)];kP(-7.1,7.1,-1.3,1.3,5.2,5.27,mat('#d8344a',.9),.02);[kP(-6,6,s*5-.8,s*5+.8,2.4,2.9,AH(),.1) for s in(-1,1)];[kP(x-.3,x+.3,s*5-.6,s*5+.6,0,2.4,AH(),.06) for x in(-5,5) for s in(-1,1)]
    else:
        c=['#fff','#2aa0a6','#fff3f0'][v];silindir((0,0,0),(0,0,4.6),.5,BE());silindir((0,0,0),(0,0,.3),2.2,BE());silindir((0,0,4.6),(0,0,5.1),4.6 if v==1 else 3.6,mat(c,.4,.04,parla=.5));v==1 and halka(Z*5.0,4.6,.2,ALT())
        for s in(-1,1):
            q=KIR('#ffd66a' if v==1 else '#e4475c');x=s*(6.2 if v==1 else 5.4);silindir(P(x,0,2.6),P(x,0,3.0),1.5,q);[cubuk(P(x+a,b,2.6),P(x+a*1.1,b*1.1,0),.13,BE()) for a in(-1,1) for b in(-1,1)];[boru([P(x+s*1.3,-1.2,2.9),P(x+s*1.7,-1.2,5.6),P(x+s*1.8,0,6.4),P(x+s*1.7,1.2,5.6),P(x+s*1.3,1.2,2.9)],.15,q)]
    [(torna([(1.0,5.2),(1.3,5.4)],BE(),P(x,.4,0),24)) for x in(-2.6,2.6)];torna([(.4,5.2),(.7,6),(.35,6.8)],mat('#17938f',.2),Z*0,18);[cicek(P(a,0,7.3+b),.5,k) for a,b,k in((-.5,0,'#ffd24a'),(.5,.1,'#fff'),(0,.6,'#ff8fa8'))]
@es('m_raf',150,150,75,40)
def _(v):
    ZEMIN[0]=0;m=[AH(),BE(),mat('#a9d8cf',.6,.04)][v];[kP(-5.6,5.6,-.2,1.6,-5+z,-4.6+z,m,.08) for z in(0,4.6)];[kP(s*5.5-.2,s*5.5+.2,-.2,1.6,-6,4,m,.08) for s in(-1,1)]
    for j in(0,1):
        for i in range(5):
            x=-4.2+i*2.1;z=-4.6+j*4.6
            if v==0:silindir(P(x,.2,z+1.35),P(x,.45,z+1.35),1.0,mat(['#fff','#2c86a8','#fff','#e4475c'][(i+j)%4],.15,parla=.8));halka(P(x,.5,z+1.35),.65,.08,mat('#1f6fa5'),DIK())
            elif v==1:torna([(.6,0),(.62,1.4),(.45,1.6)],CAM(['#ffb84a','#c9553d','#8fc26a','#f2e0a5','#8a5a34'][(i+j*2)%5]),P(x,.7,z),18);torna([(.52,1.6),(.52,1.95)],AH(),P(x,.7,z),18)
            else:torna([(.45,0),(.65,1.0)],TOP(['#c9683f','#fff'][i%2]),P(x,.7,z),16);[kure(P(x+a,.8,z+1.3),.4,yes(),alt=2) for a in(-.4,.4,0)];cicek(P(x,1.0,z+1.9),.42,['#ff8fa8','#ffd24a','#c9a6f5'][(i+j)%3])
@es('m_saksi',110,90,55,66)
def _(v):
    if v==0:
        for x in(-2.6,0,2.6):torna([(.7,0),(1.0,1.6),(1.1,1.7)],TOP(),P(x,0,0),20);cali(P(x,0,2.7),(1.2,1.2,1.2),40,('#5fb045','#7dc95a','#4f9e3a'),0)
    elif v==1:torna([(1.1,0),(1.5,2.2),(1.65,2.3)],mat('#2c86a8',.2,parla=.8));cubuk(Z*2,Z*3.6,.22,mat('#8a6b4e'));cali((0,0,4.9),(1.9,1.9,1.7),54,('#4f9e3a','#6cbb48','#3f8a35'),0);[kureP(P(x,1.7-abs(x)*.3,z),(.38,.38,.5),PAR('#ffd83a')) for x,z in((-1.1,4.6),(.2,5.3),(1.2,4.4),(0,3.9))]
    else:kP(-4,4,-.9,.9,0,1.5,AH(),.12);[kure(P(x,random.uniform(-.5,.5),1.8+random.random()*.5),(.55,.5,.35),yes(),alt=2) for x in[-3.6+i*.36 for i in range(21)]];[gulcuk(P(-3.4+i*.85,.5-(i%2)*.4,2.7+(i%3)*.2),.45,['#e4475c','#ff8fa8','#ff5f7a'][i%3]) for i in range(9)]
@es('t_salincak',200,230,100,185)
def _(v):
    k=[AH,lambda:mat('#c9985c',.9,.1,4,kab=.6),BE][v]
    for s in(-1,1):[cubuk(P(s*7.5,y,0),P(s*7,0,15),.32,k() if v!=1 else AH()) for y in(-3,3)]
    cubuk(P(-7.4,0,15),P(7.4,0,15),.35,k() if v!=1 else AH());[cubuk(P(s*5,0,14.8),P(s*5,.4,4.4),.09,mat('#8b98a0')) for s in(-1,1)];kP(-5.3,5.3,-1.8,2.2,3.6,4.1,k(),.15);kP(-5.3,5.3,-2.2,-1.7,4,8.4,k(),.2);[kP(s*5.2-.25,s*5.2+.25,-1.9,2.1,4,6,k(),.12) for s in(-1,1)];kP(-5,5,-1.5,2.1,4.1,4.9,mat(['#c9553d','#2aa0a6','#ffb3c6'][v],.9,.05),.4);[kureP(P(x,-.9,6.3),(1.4,.6,1.3),mat(c,.9),0,(-.3,0,0)) for x,c in((-3,'#fff3d6'),(3,'#ffe08a'))]
    if v==2:[(kure(P(-7+i*.7,.3,15+random.uniform(-.4,.5)),.6,yes(),alt=2),i%2 or gulcuk(P(-7+i*.7,.8,15.2),.42,['#ff8fa8','#fff'][i%4//2])) for i in range(21)]
@es('t_masa',130,120,65,80)
def _(v):
    if v==0:torna([(1.6,0),(2.1,2.2),(1.7,4.6),(1.8,4.8)],AH());[halka(Z*z,r,.12,mat('#5f6a70',.4)) for z,r in((1.0,1.95),(3.8,1.92))]
    else:silindir((0,0,0),(0,0,4.6),.4,mat('#33505a') if v==1 else BE());silindir((0,0,0),(0,0,.25),1.7,mat('#33505a') if v==1 else BE());silindir((0,0,4.6),(0,0,4.95),3.2,mat('#fff',.2,parla=.8))
    if v==1:[silindir(P(cos(a)*2.3,sin(a)*2.3,4.9),P(cos(a)*2.3,sin(a)*2.3,5.0),.5,mat(['#1f6fa5','#d8344a'][i%2],.2)) for i,a in enumerate([j*pi/5 for j in range(10)])]
    import koy;koy.semaver(P(-.3,-.4,4.9),.72);[torna([(.24,0),(.17,.3),(.25,.58)],mat('#b5381c',.1,parla=1),P(x,1.0,4.98),14) for x in(-1.0,1.0)]
    for s in(-1,1):silindir(P(s*4.6,.4,2.4),P(s*4.6,.4,2.9),1.3,[AH(),KIR('#2c86a8'),BE()][v]);[cubuk(P(s*4.6+a,.4+b,2.4),P(s*4.6+a*1.2,.4+b*1.2,0),.14,[AH(),mat('#33505a'),BE()][v]) for a in(-.8,.8) for b in(-.8,.8)]
@es('t_cicek',130,150,65,115)
def _(v):
    kP(-4.4,4.4,-1.5,1.5,0,2.2,[AH(),BE(),mat('#2c86a8',.5)][v],.15);kP(-4.1,4.1,-1.2,1.2,2.0,2.3,mat('#5a3a22',.95),.03)
    if v==0:[(cubuk(P(x,y,2.2),P(x*1.1,y*1.1,h-1),.06,yes()),[kure(P(x*1.1,y*1.1,h-1+j*.3),(.2,.2,.22),mat(['#8a5bd0','#a57be0'][j%2],.7),alt=2) for j in range(6)]) for x,y,h in[(-3.8+i*.33,((i*7)%5-2)*.4,5.6+(i*5)%4*.4) for i in range(24)]]
    elif v==1:[(kure(P(x,y,3.4+q),(.7,.7,.6),yes(),alt=2)) for x,y,q in[(-3.6+i*.4,((i*3)%3-1)*.7,(i%4)*.4) for i in range(19)]];[gulcuk(P(-3.5+i*.88,.8-(i%2)*.6,4.6+(i*3)%4*.4),.6,['#e4475c','#ff8fa8','#fff3e0'][i%3]) for i in range(9)]
    else:[cubuk(P(x,-1,2),P(x,-1,9.6),.14,AH()) for x in(-3.6,-1.2,1.2,3.6)];[cubuk(P(-3.8,-1,z),P(3.8,-1,z),.12,AH()) for z in(4.6,7,9.4)];[kure(P(random.uniform(-3.8,3.8),-.6,3+random.random()*7),(.6,.4,.5),yes(),alt=2) for _ in range(44)];[gulcuk(P(random.uniform(-3.6,3.6),-.1,3.2+random.random()*6.6),.45,random.choice(['#c03c8c','#e05aa5','#ff8fc0'])) for _ in range(30)]
def gemici(p,k):
    m=mat(k,.35,.05,parla=.7);p=Vector(p);halka(p-Z*.45,.42,.09,mat('#4b545b',.4),yonM()@Matrix.Rotation(pi/2,3,'X'),20);torna([(.15,-.75),(.85,-1.15),(.95,-1.35),(.6,-1.4)],m,p,22);torna([(.62,-1.4),(.82,-2.1),(.62,-2.85)],mat('#ffe39a',.2,isik=1.3),p,22);torna([(.7,-2.8),(1.0,-2.95),(1.05,-3.5),(.8,-3.6)],m,p,22);[boru([p+YAN*(s*.62)-Z*1.35,p+YAN*(s*1.02)-Z*2.1,p+YAN*(s*.72)-Z*2.9],.07,mat('#4b545b',.4)) for s in(-1,1)];halka(p+ON*.15-Z*2.1,.84,.06,mat('#4b545b',.4))
@es('t_fener',420,90,210,24)
def _(v):
    ZEMIN[0]=0;L=[P(-19+i*19/6*1.0,0,-abs(sin(i*pi/4))*2.0) for i in range(13)];boru(L,.13 if v==0 else .1,mat('#b98a54' if v==0 else '#33424a',.9,.1))
    if v==0:[gemici(p,['#c9553d','#1f8f96','#e0a92e'][i%3]) for i,p in enumerate(L[1::2])]
    elif v==1:[(silindir(p-Z*.6,p,.22,mat('#33424a')),kure(p-Z*1.2,(.62,.62,.78),mat(['#ffd66a','#ff9f7a','#9fe0e6','#ffb3d0'][i%4],.2,isik=1.3))) for i,p in enumerate(L)]
    else:[(cubuk(p,p-Z*(.8+i%2),.05,mat('#33424a')),yildizM(p-Z*(1.9+i%2),1.05,mat('#ffe27a',.4,isik=1.0),.2)) for i,p in enumerate(L) if 0<i<12]
# ---- şenlik ----
@model('sn_hedef',90,110,45,96)
def _():T['dkardan'][0]()
@model('sn_tepe',220,90,110,70)
def _():ZEMIN[0]=0;k=mat('#f4fafe',.9,.03,1,kab=.25);[kure(P(x,y,0),(a,a*.8,b),k,alt=4) for x,y,a,b in((-5,0,5,3.2),(0,.6,5.6,4),(5.4,.2,4.8,3))]
@ik('sn_kartopu',0)
def _():kure((0,0,0),2.3,mat('#f4fafe',.9,.04,3,kab=.5),alt=4)
@model('sn_ucurtma',130,150,65,60)
def _():
    ZEMIN[0]=0
    for p,k in(([(0,4),(-3,0),(0,0)],'#e4475c'),([(0,4),(3,0),(0,0)],'#ffc32e'),([(0,-5),(-3,0),(0,0)],'#1590a0'),([(0,-5),(3,0),(0,0)],'#8a5bd0')):me=bpy.data.meshes.new('u');me.from_pydata([P(x,.35 if x==0 else 0,z) for x,z in p],[],[(0,1,2)]);o=koy(me,Matrix(),mat(k,.7,.04));o.modifiers.new('s','SOLIDIFY').thickness=.14
    cubuk(P(0,-.1,-5),P(0,-.1,4),.1,AH());cubuk(P(-3,-.1,0),P(3,-.1,0),.1,AH());L=[P(sin(i*.9)*.9,0,-5-i*.85) for i in range(8)];boru(L,.07,BE());[(kureP(L[i]+YAN*q*.45,(.45,.1,.26),KIR(['#e4475c','#ffc32e','#1590a0'][i%3])) ) for i in(2,4,6) for q in(-1,1)]
@ik('sn_cizme',-1.8)
def _():
    m=mat('#2f9c88',.25,.05,parla=.8);c=mat('#ffd24a',.4,.04);u=-.75;torna([(1.02,.55),(1.06,2.2),(1.16,3.7),(1.3,4.45),(1.12,4.5),(1.02,3.9)],m,P(u,0,0),40);silindir(P(u,0,4.0),P(u,0,4.2),1.08,mat('#1d4f4a',.9));torna([(1.3,3.75),(1.4,3.85),(1.42,4.4),(1.3,4.5)],c,P(u,0,0),40);silindir(P(u,0,4.46),P(u,0,4.53),1.14,mat('#17423e',.95))
    kureP(P(.55,.05,.95),(1.75,1.0,.92),m,alt=4);kureP(P(.55,.05,.28),(1.9,1.12,.3),c,alt=4);kP(u-1.05,u+.6,-.85,.95,-.1,.5,mat('#e8b53a',.5),.16);kureP(P(u+.75,.1,1.5),(.95,.95,.9),m,alt=4)
    kureP(P(u-.35,1.02,2.7),(.12,.05,.7),mat('#d9fff6',.2,isik=.35),alt=2);kureP(P(1.25,.82,1.35),(.42,.1,.12),mat('#d9fff6',.2,isik=.35),0,(0,.35,0),2)
@ik('lunapark',-3.1,.92)
def _():
    import koy3
    c=P(0,0,3.3);M=Matrix((YAN,Z,ON)).transposed();[cubuk(P(q*1.7,0,0),c-ON*.3,.2,mat('#2a8f9c',.45,parla=.5)) for q in(-1,1)];halka(c,2.35,.17,KIR('#e4475c'),M,48);halka(c,1.2,.09,BE(),M,32);kP(-2.1,2.1,-.6,.7,-.1,.25,mat('#fff1d8',.6),.08)
    for i in range(8):
        a=i*pi/4;u=YAN*cos(a)+Z*sin(a);cubuk(c,c+u*2.35,.08,BE());n0=len(S.objects);koy3.kabinI((0,0,0),i);kaydir(n0,Matrix.Translation(c+u*2.35+ON*.3)@Matrix.Scale(.46,4))
    yildizM(c+ON*.45,.62,ALT(),.14)
