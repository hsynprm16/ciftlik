# Çiftlikteki restoran: bina ve arsa (rst), menü simgeleri (mn_), geliştirme simgeleri (yg_), yeni dekorlar (ks_hali, ks_bahce)
from temel import *
from ikonlar import ik,F,kF,kutF,levha,PAR,CAM,tabak,parilti,serp,K,bardak,caybardak,ahuduI,cilekI,uzumI,limonD,kase,duman
from susler import kP,tahta,KOYU,BE,KIR,ALT,kalpM,bayrak,yildizM,gulcuk
from tarla import yes,yap
from dukkanlar import bitki
from koy import taban,yabani
from kasaba import DEM,DIK,yazi,yigin,cuval,TS
CL=['#ff8fa8','#ffffff','#ffd24a','#d8344a']
def tk(x,y,r=1.0,k='#ffffff',z=0):torna([(r*.6,z),(r,z+.16),(r*.97,z+.24),(r*.7,z+.12),(.02,z+.1)],mat(k,.25,.02,parla=.7),P(x,y,0),36);return z+.14
def mum_(p):silindir(p,p+Z*.6,.14,mat('#fff3dc',.6));kure(p+Z*.8,(.1,.1,.2),mat('#ffb52e',.3,isik=1.6))
# ---- çiftlikteki bina ----
@model('rstbina',300,300,148,214,ol=.8,kar=1)
def _():
    T['ks_restoran'][0]();D=4.4
    # bahçe direkleri arasında ışık dizisi
    L=[P(s*12.4,D+6.2,0) for s in(-1,1)]
    for p in L:cubuk(p,p+Z*6.6,.16,tahta('#8a5a34'));kure(p+Z*6.8,.3,ALT())
    for a,b in((P(-12.4,D+6.2,6.4),P(12.4,D+6.2,6.4)),(P(-12.4,D+6.2,6.4),P(-9.8,D+.4,7.4)),(P(12.4,D+6.2,6.4),P(9.8,D+.4,7.4))):
        n=12 if (a-b).length>15 else 5;f=lambda t:a+(b-a)*t-Z*sin(pi*t)*(1.3 if n>5 else .5);boru([f(i/10) for i in range(11)],.05,mat('#5b3a22'))
        for i in range(1,n):kure(f(i/n)-Z*.28,.24,mat(['#ffd66a','#ff9fb6','#fff3c4','#8fdcec'][i%4],.3,isik=1.1),alt=2)
    # menü tahtası
    x,y=4.6,D+5.0;kP(x-1.0,x+1.0,y-.15,y+.15,.3,3.0,tahta('#a86c3a'),.08);kP(x-.8,x+.8,y+.1,y+.24,.55,2.75,mat('#27433d',.8),.03);[kP(x-.55,x-.55+w,y+.22,y+.27,z,z+.12,mat('#fff',.7),.01) for w,z in((1.1,2.35),(.8,1.95),(1.0,1.6),(.7,1.25))];kalpM(P(x+.3,y+.27,.9),.22,KIR(),.03);[cubuk(P(x+s*.8,y-.1,.4),P(x+s*.9,y-.7,0),.08,tahta()) for s in(-1,1)]
    for x in(-4.6,):
        silindir(P(x,D+5,0),P(x,D+5,1.3),.8,tahta('#8a5a34'));halka(P(x,D+5,.4),.82,.06,DEM());halka(P(x,D+5,1.0),.82,.06,DEM());cali(P(x,D+5,1.7),(.9,.9,.6),24);[gulcuk(P(x+cos(i*1.3)*.6,D+5.2+sin(i*1.3)*.4,2.1),.24,CL[i%4]) for i in range(6)]
@model('rstarsa',300,190,148,112,ol=.8,kar=1)
def _():
    D=4.4;taban(12.6,4.6,9.8,'#c4b083');yabani([(-9,-3),(8,-3),(9.5,3),(-10,3)],44)
    for y,z0 in((-3.6,0),):
        for i in range(8):x=-10.5+i*3;cubuk(P(x,y,0),P(x,y,2.1),.18,tahta())
        for z in(.8,1.6):cubuk(P(-10.5,y,z),P(10.5,y,z),.1,tahta())
    # temel çizgisi ve ip
    for x0,x1,a,b in((-8,8,-2.4,-2.1),(-8,8,5.2,5.5)):kP(x0,x1,a,b,.02,.22,mat('#fff7e6',.8),.05)
    for x in(-8,7.7):kP(x,x+.3,-2.4,5.5,.02,.22,mat('#fff7e6',.8),.05)
    for x in(-3.6,3.6):cubuk(P(x,1.4,0),P(x,1.4,5.6),.24,tahta('#a86c3a'))
    kP(-5.4,5.4,1.5,1.9,2.9,6.4,tahta('#c98a48'),.14);kP(-5.0,5.0,1.85,2.0,3.25,6.05,mat('#17635f',.6),.06);yazi('RESTORAN',P(0,2.12,5.1),1.6,mat('#ffe6b0',.5));yazi('ARSASI',P(0,2.12,3.95),1.1,mat('#ffffff',.5));bayrak(P(-3.6,1.6,6.9),P(3.6,1.6,6.9),['#ffc32e','#17938f','#ff8fb0','#fff6ea'],9,.34,.4)
    yigin(8.2,2.0);cuval(-9.0,2.6)
    [kP(x-1,x+1,6.4,7.3,.1+i*.45,.5+i*.45,mat('#b8573c',.85,.12,kab=.2),.06) for i in range(2) for x in(-5.6+i*.5,-3.4+i*.5)]
# ---- dekor: halılar (yerde yatık) ----
def hali(W,D,k,f):kP(-W,W,-D,D,.0,.22,mat(k,.95,.06,3,kab=.25),.1);f(.24)
@model('ks_hali_a',230,190,115,95)
def _():
    def f(z):
        for i,k in enumerate(('#e0a92e','#17635f','#f3e4cb','#17635f','#e0a92e')):y=-10+i*5;kP(-8.6,8.6,y-.8,y+.8,z-.05,z+.05,mat(k,.95,.05,3),.03)
        for j in range(-1,2,2):
            for i in range(5):c=P(-6.8+i*3.4,j*2.5*3,z);kutuP(c,(.9,1.7,.04),mat('#f3e4cb',.95),.02,.785)
        [cubuk(P(-8.6+i*.72,s*13.2,.1),P(-8.6+i*.72,s*14.4,.05),.09,mat('#f3e4cb',.9)) for i in range(25) for s in(-1,1)]
    hali(9,13,'#b8323e',f)
@model('ks_hali_b',230,190,115,95)
def _():
    m=lambda k:mat(k,.95,.05,3,kab=.2);n=0
    for r,k,z in((1.0,'#1f3f73',.16),(.9,'#e0b04a',.2),(.84,'#27539a',.24),(.5,'#e0b04a',.28),(.45,'#a8323e',.32),(.2,'#f3e4cb',.36)):
        o=silindir(P(0,0,0),P(0,0,z),1,m(k));o.matrix_world=yonM().to_4x4()@Matrix.Translation((0,0,z/2))@Matrix.Diagonal((9.6*r,15*r,z,1))
    for i in range(16):a=i*pi/8;c=P(cos(a)*6.5,sin(a)*10,.28);kureP(c,(.6,.9,.06),m('#f3e4cb' if i%2 else '#ff9fb6'));
    for i in range(8):a=i*pi/4+.2;kureP(P(cos(a)*3.1,sin(a)*4.8,.36),(.45,.7,.06),m('#e0b04a'))
@model('ks_hali_c',230,190,115,95)
def _():
    m=lambda k:mat(k,.97,.05,3,kab=.35)
    for i in range(8):a=i*pi/4;kureP(P(cos(a)*5.6,sin(a)*8.6,.1),(4.0,6.2,.18),m('#ffb3c6' if i%2 else '#ff9fb6'))
    kureP(P(0,0,.2),(6.4,9.8,.2),m('#ffe3ea'));kureP(P(0,0,.34),(2.6,4,.16),m('#ffd24a'))
    for i in range(8):a=i*pi/4+.39;kureP(P(cos(a)*4.4,sin(a)*6.8,.38),(.5,.8,.08),m('#ffffff'))
# ---- dekor: bahçe süsleri ----
@model('ks_bahce_a',150,170,75,140)
def _():
    ZEMIN[0]=0;b=lambda:mat('#fff7ea',.6,.05)
    for x in(-4.2,4.2):
        for y in(-1,1):cubuk(P(x,y,0),P(x,y,8.4),.2,b())
        for z in range(1,8):cubuk(P(x,-1,z),P(x,1,z),.09,b())
    boru([P(-4.2,0,8.2),P(-3.4,0,10.6),P(0,0,11.8),P(3.4,0,10.6),P(4.2,0,8.2)],.22,b())
    for i in range(46):
        t=i/45;x=-4.2+8.4*t;z=8.2+3.4*sin(pi*t);kure(P(x+random.uniform(-.3,.3),random.uniform(-.9,.9),z+random.uniform(-.4,.4)),(.6,.6,.45),yes(),alt=2);i%2 and gulcuk(P(x,.9+random.uniform(0,.3),z+random.uniform(-.4,.4)),.42,CL[i//2%4])
    for s in(-1,1):
        for i in range(12):z=.6+i*.65;kure(P(s*4.2+random.uniform(-.4,.4),random.uniform(-.8,1),z),(.55,.55,.42),yes(),alt=2);i%2 and gulcuk(P(s*4.2+random.uniform(-.3,.3),1.2,z),.38,CL[i%4])
    kP(-2.6,2.6,-.8,.8,1.6,1.95,tahta('#c98a48'),.1);kP(-2.6,2.6,-.9,-.6,2.2,4.2,tahta('#c98a48'),.1);[cubuk(P(x,y,0),P(x,y,1.7),.16,tahta()) for x in(-2.2,2.2) for y in(-.6,.6)]
@model('ks_bahce_b',190,130,95,80)
def _():
    ZEMIN[0]=0;o=silindir(P(0,0,0),P(0,0,.3),1,mat('#3b9cc0',.06,.12,parla=1));o.matrix_world=yonM().to_4x4()@Matrix.Translation((0,0,.2))@Matrix.Diagonal((7.2,8.4,.4,1))
    for i in range(22):a=i*pi/11;tas=random.uniform(.8,1.15);kure(P(cos(a)*7.4,sin(a)*8.6,.4),(tas,tas,tas*.7),TS(),alt=2)
    for x,y in((-3,-2),(2.6,2.8),(3.6,-3),(-2.2,3.6)):kureP(P(x,y,.45),(1.2,1.4,.08),yes('#4f9e3a','#6cbb48'));gulcuk(P(x+.2,y,.7),.42,random.choice(['#ff9fb6','#fff']))
    for x,y,s in((0,1,1),(-4.2,.8,-1)):kureP(P(x,y,.5),(.9,.4,.16),mat('#ff8a3a',.3,isik=.2));kutuP(P(x-1.0*s,y,.5),(.35,.3,.1),mat('#ffd24a',.3),.03)
    for i in range(7):x=-6+random.uniform(-.8,.8);boru([P(x,-6+i*.5,.3),P(x+.2,-6+i*.5,3),P(x+random.uniform(-.3,.6),-6+i*.5,5.4)],.12,yes());i%2 and silindir(P(x+.2,-6+i*.5,4.6),P(x+.3,-6+i*.5,5.8),.26,mat('#7a4a30',.9))
    boru([P(5.2,-5,.3),P(5.2,-5,3.8),P(4.4,-4.4,4.2)],.3,tahta('#8fa85a'));[boru([P(4.4,-4.4,4.1),P(3.8,-4,3.2),P(3.5,-3.8,.5)],.12,mat('#d9f3fa',.05,parla=1,isik=.3))]
@model('ks_bahce_c',170,200,85,166)
def _():
    ZEMIN[0]=0;t=tahta('#7a4d2b');boru([P(0,0,0),P(.3,0,3),P(-.2,0,6),P(0,0,8)],.75,t);[boru([P(0,0,5.5),P(s*2,.2,7.2),P(s*3.6,.2,8.4)],.3,t) for s in(-1,1)]
    for x,y,z,r in((0,0,11,3.8),(-3.6,.4,9.2,2.7),(3.6,.4,9.4,2.7),(0,1.6,9.0,2.6)):cali(P(x,y,z),(r,r,r*.78),70,('#ffb3c9','#ff9ab8','#ffd3df'))
    for x,z,k in((-4.6,5.6,'#ffd66a'),(-2.3,4.6,'#ff9fb6'),(2.5,4.4,'#8fdcec'),(4.8,5.8,'#ffd66a')):cubuk(P(x,1.8,8.2),P(x,1.8,z+.8),.04,mat(KOYU));torna([(.35,-.8),(.75,-.4),(.75,.4),(.35,.8)],mat(k,.4,isik=.9),P(x,1.8,z),20);[halka(P(x,1.8,z+q),.38,.07,ALT()) for q in(-.8,.8)]
    for i in range(16):a=i*pi/8;kure(P(cos(a)*2.4,sin(a)*2.8,.35),(.6,.6,.4),TS(),alt=2)
    for i in range(14):a=random.uniform(0,6.3);r=random.uniform(2.8,5.6);kureP(P(cos(a)*r,sin(a)*r,.05),(.3,.22,.05),mat('#ffc2d3',.7))
# ---- menü simgeleri: tepside hazır sofralar ----
def tepsi(k='#c98a48'):torna([(3.0,0),(3.2,.12),(3.25,.42),(3.1,.42),(3.0,.2),(.02,.2)],mat(k,.55,.1,3,kab=.2),n=60);return .2
def yum(x,y,z,s=1):kureP(P(x,y,z),(.72*s,.66*s,.09),mat('#fffaf0',.3));kureP(P(x,y,z+.1),(.32*s,.32*s,.2*s),PAR('#ffb31a'))
def dom(x,y,z,r=.34):kure(P(x,y,z+r*.7),r,PAR('#e3342c'))
def ekm(x,y,z,a=0,s=1):kureP(P(x,y,z+.4*s),(1.0*s,.55*s,.48*s),mat('#d08a3a',.6,.12,.8,kab=.15),a);[kureP(P(x+q*s,y,z+.78*s),(.08*s,.4*s,.08*s),mat('#f6d49a',.7),a) for q in(-.45,0,.45)]
def cayb(x,y,z,s=.62):n0=len(S.objects);caybardak('#c23a1c');kaydir(n0,Matrix.Translation(P(x,y,z))@Matrix.Scale(s,4))
def kuc(f,x,y,z,s):n0=len(S.objects);f();kaydir(n0,Matrix.Translation(P(x,y,z))@Matrix.Scale(s,4))
@ik('mn_serpme',-.8,.92)
def _():
    z=tepsi();a=tk(-1.3,-1.1,1.1,z=z);yum(-1.3,-1.1,a+.1);a=tk(1.35,-1.2,1.05,'#8fd3ea',z);[kutuP(P(1.05+i*.55,-1.2,a+.25),(.24,.5,.26),mat('#fff6dc',.5),.06) for i in(0,1)];a=tk(-1.7,1.2,.9,'#ffd3df',z);[dom(-1.95+i*.5,1.2+(i%2)*.4,a) for i in(0,1,2)];a=tk(.1,1.5,.85,'#ffe08a',z);torna([(.5,0),(.55,.25),(.02,.28)],PAR('#f0a51e'),P(.1,1.5,a),20);a=tk(1.95,.8,.8,z=z);[kure(P(1.75+i*.3,.8+(i%2)*.4,a+.2),.2,PAR('#3a2c48')) for i in range(3)];cayb(0,.0,z,.6)
@ik('mn_esnaf',-1.3,.95)
def _():
    z=tepsi();n0=len(S.objects);kase('#b5482f','#d9762e',lambda q:(serp(12,1.7,q,['#ffcf45','#ffcf45','#f5872a','#6cbb48'],.32),duman()),r=2.2);kaydir(n0,Matrix.Translation(P(-.8,-.6,z))@Matrix.Scale(.86,4));ekm(1.7,1.1,z,.5,.95);ekm(.5,2.0,z,.2,.8)
@ik('mn_balik',-.9,.92)
def _():
    z=tabak(3.1,'#dff0f5');n0=len(S.objects);kureP(P(-.2,0,z+.4),(1.9,.75,.5),mat('#c98a4a',.4,.14,2,kab=.3));levha([(-.1,.0),(1.0,.8),(1.0,-.8)],mat('#b8783a',.5),-.1,.12,.05,P(1.5,0,z+.45));[kureP(P(-1+i*.55,.05,z+.82),(.07,.55,.07),mat('#6e4020',.6),0,(0,0,.3)) for i in range(5)];kure(P(-1.65,.45,z+.65),.11,mat('#222'))
    kuc(lambda:limonD(F(0,0,0),1.0),-1.6,1.6,z+.35,.8);[kure(P(.5+i*.4,1.7+(i%2)*.3,z+.2),(.4,.3,.24),yes(),alt=2) for i in range(4)];[dom(1.9+i*.35,1.0-i*.3,z,.28) for i in(0,1)];[kutuP(P(-.4+i*.45,-1.6,z+.2),(.14,.75,.14),mat('#ffcf45',.5),.04,.3*i) for i in range(4)]
@ik('mn_koysofra',-.9,.95)
def _():
    z=tabak(3.1,'#c98a48')
    for x,k in((-1.7,'#4f9e3a'),(0,'#d8342a'),(1.7,'#e8a52a')):torna([(.55,0),(.8,.5),(.8,1.3),(.55,1.6)],PAR(k),P(x,-.3,z),24);kure(P(x,-.3,z+1.6),(.55,.55,.3),mat('#f4e3b2',.7,.14,4,kab=.6));kure(P(x+.1,-.3,z+1.95),(.16,.16,.1),yes(),alt=2)
    torna([(.6,0),(1.0,.6),(.95,.7),(.8,.5)],mat(BEY),P(0,1.6,z),28);torna([(.85,.5),(.02,.62)],mat('#fffdf6',.4),P(0,1.6,z),28);kure(P(0,1.7,z+.75),(.2,.2,.06),PAR('#e3342c'))
@ik('mn_cocuk',-1.2,.92)
def _():
    z=tepsi('#ffcf45');kutuP(P(-1.3,.2,z+.7),(.85,.6,.7),KIR('#e4475c'),.1);kalpM(P(-1.3,.95,z+.75),.35,mat('#fff'),.06);[kutuP(P(-1.95+i*.26,.2+(i%3-1)*.25,z+1.6+(i*7%5)*.12),(.11,.11,.65),mat('#ffd04a',.5),.03,0,((i%3-1)*.1,(i%2-.5)*.2,0)) for i in range(6)];kuc(lambda:bardak('#ffb3c6',r0=.9,r1=1.2,h=3.2),1.4,-.9,z,.78);cubuk(P(1.6,-.9,z+2.2),P(2.0,-.9,z+3.9),.1,KIR());[kuc(lambda:cilekI(),.8+i*1.1,1.7,z+.45,.33) for i in(0,1)]
@ik('mn_piknik',-1.5,.95)
def _():
    m=mat('#c98a48',.85,.12,5,kab=.7);torna([(2.0,0),(2.5,1.7),(2.6,1.85),(2.4,1.85),(1.9,.3)],m,n=48);halka(Z*1.85,2.52,.16,tahta('#a86c3a'));halka(P(0,0,1.8),2.45,.16,tahta('#a86c3a'),DIK(),30,0,pi)
    kP(-2.3,2.3,1.3,2.55,1.1,1.95,KIR('#e4475c'),.08);[kP(-2.3+i*.92,-1.84+i*.92,1.32,2.6,1.1,1.97,mat('#fff',.8),.05) for i in range(5)];ekm(-1.0,-.2,1.7,.3,1.1);torna([(.02,-1.1),(1.1,0),(.02,.12)],mat('#3f9a3a',.4),P(1.1,.1,2.5),24);kureP(P(1.1,.35,2.65),(1.0,.3,.75),PAR('#ef3f3a'));[kureP(P(.75+i*.3,.68,2.6+(i%2)*.25),(.06,.04,.1),mat('#222')) for i in range(3)];kutuP(P(.1,-1,2.3),(.6,.5,.4),mat('#ffd65c',.5),.08,.4)
@ik('mn_bescay',-1.6,.95)
def _():
    for r,q in((2.6,.2),(1.8,1.9)):torna([(r*.6,q),(r,q+.18),(r,q+.26),(.02,q+.14)],mat('#fff',.25,parla=.8),n=48);halka(Z*(q+.24),r,.06,ALT())
    cubuk(Z*.1,Z*4.2,.1,ALT());halka(Z*4.5,.35,.09,ALT(),DIK())
    for i in range(7):a=i*pi*2/7;c=P(cos(a)*1.9,sin(a)*1.9,.5);kure(c+Z*.08,(.5,.5,.24),mat(['#dba052','#8a4a2c'][i%2],.7,.12,3,kab=.4));kure(c+Z*.32,.14,KIR())
    for i in range(5):a=i*pi*2/5+.3;c=P(cos(a)*1.15,sin(a)*1.15,2.2);torna([(.3,0),(.42,.4)],mat('#ff9fb6',.6),c,18);kure(c+Z*.55,(.42,.42,.35),mat('#fff3f6',.6));kure(c+Z*.95,.13,KIR())
@ik('mn_ege',-.8,.92)
def _():
    z=tabak(3.1,'#2f86b0');[kure(P(-1.5+cos(i*2.4)*.12*i,-.6+sin(i*2.4)*.1*i,z+.25),(.3,.3,.36),PAR(['#6b8f3a','#3a2c48'][i%2])) for i in range(9)];[kutuP(P(1.0+i*.5,-.8+(i%2)*.5,z+.35),(.3,.42,.34),mat('#fffdf6',.5),.06,.2*i) for i in range(3)];[dom(-.3+i*.55,1.3+(i%2)*.4,z,.36) for i in range(4)];kuc(lambda:limonD(F(0,0,0),1.0),-1.8,1.4,z+.4,.75);[kure(P(.2+i*.3,.3,z+.3),(.4,.3,.14),yes('#6cbb48','#8fd35f'),alt=2) for i in range(4)];torna([(.3,0),(.36,1.3),(.16,1.8),(.16,2.3)],CAM('#c9b52e'),P(1.9,1.1,z),20)
@ik('mn_kup',-2.4,.98)
def _():
    torna([(1.2,0),(1.1,.18),(.25,.4),(.22,1.2),(1.3,2.0),(1.9,3.2)],CAM('#cfeef7'),n=40);halka(Z*3.2,1.9,.08,mat('#fff',.1))
    for x,y,k in((-.8,.3,'#ff9fb6'),(.8,.3,'#fff3d6'),(0,-.6,'#8a4a2c')):kure(P(x,y,3.6),(.95,.95,.9),mat(k,.7,.08,3,kab=.35))
    [kure(P(-.9+i*.45,1.0,3.9+(i%2)*.2),.2,PAR('#c9234f')) for i in range(5)];kuc(lambda:ahuduI(),0,.1,4.3,.38);cubuk(P(1.0,-.4,3.6),P(1.9,-.6,5.8),.16,mat('#e0a052',.7));parilti(P(-1.0,1.3,2.6),.2)
@ik('mn_saray',-1.2,.95)
def _():
    torna([(2.9,.0),(3.0,.25),(2.6,.35),(.02,.35)],ALT(),n=56);halka(Z*.3,2.75,.12,KIR('#8a2a4e'));torna([(2.0,.35),(2.0,.9),(1.5,1.7),(.8,2.2),(.02,2.35)],mat('#f3c44a',.8,.14,4,kab=.8))
    for i in range(60):a=random.uniform(0,6.3);t=random.uniform(0,1.4);kure(Vector((cos(a)*cos(t)*1.95,sin(a)*cos(t)*1.95,.5+sin(t)*1.8)),(.2,.1,.09),mat(random.choice(['#c9302a','#6cbb48','#fff4d8','#e8641e'])),Euler((0,0,a)),2)
    for i in range(6):a=i*pi/3;kure(P(cos(a)*2.3,sin(a)*2.3,.65),(.36,.36,.32),mat('#d9a86a',.7,.12,4,kab=.6))
    kuc(lambda:uzumI(),1.9,1.5,.4,.36);kP(-.35,.35,-.1,.1,2.3,2.7,ALT(),.05)
@ik('mn_gurme',-.8,.95)
def _():
    z=tabak(3.1,'#22292e');torna([(1.0,0),(1.5,.5),(1.4,.9),(.9,.7)],mat('#8fc95a',.5,.12),P(-.2,-.2,z),12);[kureP(P(-.2+cos(a)*1.25,-.2+sin(a)*1.25,z+.8),(.35,.5,.75),yes('#7cb84e','#5a9a3a'),a) for a in[i*pi/4 for i in range(8)]];kure(P(-.2,-.2,z+1.1),(.9,.9,.5),mat('#fff3d0',.6,.1,3,kab=.3));[kure(P(-.2+cos(i*2)*.5,-.2+sin(i*2)*.5,z+1.5),.16,PAR(['#f5872a','#e3342c','#6cbb48'][i%3])) for i in range(7)];[kureP(P(1.4+i*.33,1.5-i*.28,z+.08),(.2-i*.02,.2-i*.02,.07),PAR('#d8344a')) for i in range(5)];gulcuk(P(-1.9,1.5,z+.3),.36,'#ffd24a');kuc(lambda:limonD(F(0,0,0),1.0),1.9,-1.0,z+.3,.55)
@ik('mn_ziyafet',-2.0,.98)
def _():
    torna([(1.9,0),(1.8,.2),(.4,.5),(.35,.9)],ALT(),n=48)
    for r,z,k in((2.4,.9,'#fff6ea'),(1.75,2.0,'#ffd3df'),(1.1,3.05,'#fff6ea')):torna([(r,z),(r,z+1.05),(r-.12,z+1.12),(.02,z+1.12)],mat(k,.5,.03),n=56);[kure(P(cos(i*2*pi/14)*r,sin(i*2*pi/14)*r,z+1.02),(.2,.2,.16),mat('#ff9fb6' if k=='#fff6ea' else '#fff',.5),alt=2) for i in range(14)]
    for i in range(9):a=i*2.1;r=[2.1,1.5,.9][i%3];gulcuk(P(cos(a)*r,sin(a)*r,[2.1,3.2,4.25][i%3]),.3,CL[i%4])
    kalpM(P(0,.2,5.0),.7,KIR(),.14)
# ---- geliştirme simgeleri ----
@ik('yg_masa',-1.9,.88)
def _():
    torna([(1.0,0),(.9,.2),(.25,.4),(.22,2.1)],tahta('#8a5a34'),n=24);torna([(2.0,1.3),(1.95,2.2),(1.85,2.3),(.02,2.32)],KIR('#e4475c'),n=40,yivli=.05);torna([(1.4,2.32),(.02,2.36)],mat('#fff',.8),n=40);[tk(s*.95,.3,.5,z=2.34) for s in(-1,1)];mum_(P(0,-.3,2.36))
    for s in(-1,1):kP(s*2.6-.55,s*2.6+.55,-.55,.55,1.1,1.35,tahta('#c98a48'),.08);kP(s*3.1-.12,s*3.1+.12,-.55,.55,1.3,3.4,tahta('#c98a48'),.1);[cubuk(P(s*2.6+a,b,0),P(s*2.6+a,b,1.1),.1,tahta()) for a in(-.4,.4) for b in(-.4,.4)]
@ik('yg_dolap',-2.8,.86)
def _():
    m=mat('#8fdcec',.3,.03,parla=.8);kP(-1.7,1.7,-1.3,1.3,.25,6.3,m,.35);kP(-1.6,1.6,1.25,1.5,.45,3.9,mat('#a9e8f4',.25,parla=.9),.16);kP(-1.6,1.6,1.25,1.5,4.1,6.1,mat('#a9e8f4',.25,parla=.9),.16);[kP(-1.25,-1.05,1.5,1.75,a,b,DEM('#e8eef2'),.06) for a,b in((2.4,3.6),(4.4,5.4))];[kP(x-.2,x+.2,-1,1,0,.3,mat(KOYU),.05) for x in(-1.3,1.3)];kP(.2,1.1,1.48,1.56,4.6,5.5,mat('#fff',.8),.02);kalpM(P(.65,1.6,5.05),.28,KIR(),.05);[gulcuk(P(.4+i*.5,1.6,2.6+(i%2)*.5),.18,CL[i]) for i in(0,1)]
@ik('yg_ekip',-2.2)
def _():
    b=mat('#ffffff',.7,.02);torna([(1.45,0),(1.4,1.5),(1.45,1.6)],b,n=40);halka(Z*.35,1.46,.12,KIR('#d8344a'))
    for i in range(7):a=i*2*pi/7;kure(P(cos(a)*1.25,sin(a)*1.25,2.6),(1.05,1.05,1.15),b)
    kure(Z*3.3,(1.6,1.6,1.1),b);[kureP(P(-.9+i*.6,1.42,.95),(.06,.04,.5),mat('#dfe7ea',.8)) for i in range(4)];parilti(P(.9,1.9,3.4),.2)
@ik('yg_kasa',-1.7,.95)
def _():
    k=mat('#d8344a',.3,.03,parla=.8);kP(-2.3,2.3,-1.4,1.5,0,1.2,k,.22);kP(-2.0,2.0,-1.3,.6,1.1,2.5,k,.25);kP(-1.6,1.6,1.45,1.6,.3,.95,mat('#b5283a',.4),.05);kP(-.3,.3,1.55,1.75,.55,.75,ALT(),.05)
    for i in range(4):
        for j in range(2):kP(-1.55+i*.8,-1.0+i*.8,.75+j*.0,1.25,1.25+j*.0,1.42,mat(['#fff','#ffd24a','#8fdcec','#fff'][i],.4),.05) if j==0 else None
    kP(-1.4,1.4,-1.0,-.4,2.5,3.7,mat('#2a3a40',.4,parla=.6),.12);yazi('₺ 99',P(0,-.35,3.1),.95,mat('#8fffb0',.4,isik=.7));[silindir(P(1.6,2.1,.05+i*.22),P(1.6,2.1,.23+i*.22),.55,ALT()) for i in range(3)];silindir(P(.5,2.4,.05),P(.5,2.4,.25),.55,ALT())
@ik('yg_tabela',-2.6,.92)
def _():
    cubuk(P(-2.2,0,0),P(-2.2,0,6.2),.22,tahta('#8a5a34'));cubuk(P(-2.4,0,5.7),P(2.2,0,5.7),.18,tahta('#8a5a34'));[cubuk(P(x,.1,5.6),P(x,.1,4.8),.05,DEM()) for x in(-1.2,1.6)];kP(-1.9,2.3,-.1,.35,1.9,4.9,tahta('#c98a48'),.2);kP(-1.6,2.0,.3,.45,2.2,4.6,mat('#17635f',.6),.12);yildizM(P(.2,.55,3.45),.85,ALT(),.1);[kure(P(-1.7+i*.63,.5,q),.13,mat('#ffe08a',.3,isik=1.4)) for i in range(7) for q in(2.05,4.75)]
@ik('yg_konfor',-1.9,.95)
def _():
    m=mat('#17938f',.9,.05,2,kab=.15);y=mat('#1fa9a4',.9,.05,2,kab=.15);kP(-2.0,2.0,-1.3,1.4,.5,1.6,m,.35);kP(-2.0,2.0,-1.6,-.7,1.2,4.4,m,.5);[kP(s*2.2-.45,s*2.2+.45,-1.3,1.5,.5,2.5,m,.4) for s in(-1,1)];kP(-1.6,1.6,-.7,1.3,1.5,2.2,y,.32);kutuP(P(.2,-.1,2.9),(.85,.35,.85),mat('#ffd24a',.85,.04),.3,.0,(-.3,.3,0));kalpM(P(.2,.42,2.95),.32,KIR(),.05);[cubuk(P(x,y_,0),P(x,y_,.6),.16,ALT()) for x in(-1.8,1.8) for y_ in(-1,1.1)]
