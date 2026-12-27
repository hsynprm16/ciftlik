# Seviye hatıraları: 5, 10, 15 ... 40. seviyelerde armağan edilen süsler. Satın alınmazlar.
from susler import *
def altin(n0):
    """n0'dan sonra eklenen her şeyi altına çevirir"""
    g=mat('#ffbf2b',.24,.05,parla=1);g.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.3
    for o in list(S.objects)[n0:]:
        if o.type=='MESH':o.material_slots[0].material=g
        else:o.data.materials.clear();o.data.materials.append(g)
def heykel(ad,k,z):
    n0=len(S.objects);T[ad][0]();altin(n0);kaydir(n0,Matrix.Translation(Z*z)@Matrix.Scale(k,4));ZEMIN[0]=1
def cevreCicek(r,n,z=.3,C=('#e4475c','#ff8fa8','#ffd24a','#fff')):
    for i in range(n):
        a=i*2*pi/n;p=Vector((cos(a)*r,sin(a)*r,z));kure(p-Z*.12,(.45,.45,.3),yes(),alt=2);cicek(p+Z*.18,.34,C[i%len(C)])
def kaide(r,h):
    m=mat('#f3e7cf',.6,.06,kab=.1);torna([(r+.35,0),(r+.35,.4),(r,.6),(r-.1,h-.45),(r+.2,h-.25),(r+.2,h)],m);halka(Z*(h-.12),r+.22,.1,ALT())
@sus('s_horoz',1,120,140)
def _():
    kaide(1.9,2.6);heykel('antavuk0',1.55,2.55);cevreCicek(2.75,12);kalpM(P(0,1.95,1.35),.62,KIR('#e4475c'),.14)
@sus('s_taht',1,130,140)
def _():
    g=ALT()
    for x in(-1.9,1.9):
        for y in(-.7,1.1):cubuk(P(x,y,0),P(x,y,1.5),.2,g);kure(P(x,y,.12),.3,g)
        cubuk(P(x,-.7,1.5),P(x,-.7,3.0),.18,g);cubuk(P(x,-.7,2.8),P(x,1.1,2.8),.2,g);cubuk(P(x,1.1,1.5),P(x,1.1,2.8),.16,g);kure(P(x,1.2,2.85),.32,g)
    kP(-2.1,2.1,-.9,1.3,1.35,1.65,g,.1);kP(-1.8,1.8,-.7,1.15,1.6,2.2,mat('#f06a8c',.7,.05),.28)
    c=P(0,-.8,4.9);kalpM(c,2.45,g,.22);kalpM(c+ON*.18,2.15,mat('#ff9db8',.7,.05),.22)
    for i in range(30):
        t=2*pi*i/30;gulcuk(c+ON*.3+YAN*(16*sin(t)**3/17*2.5)+Z*((13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)+2)/17*2.5),.36,['#e4475c','#ff8fb0','#fff3f6'][i%3])
        if i%2:kure(c+ON*.15+YAN*(16*sin(t+.1)**3/17*2.75)+Z*((13*cos(t+.1)-5*cos(2*t+.2)-2*cos(3*t+.3)-cos(4*t+.4)+2)/17*2.75),(.34,.3,.24),yes(),alt=2)
@sus('s_kugu',1,150,120)
def _():
    KAR[1]=0;su((0,0,.5),4.1,'#2fb4dc');KAR[1]=1;torna([(4.35,0),(4.35,.45),(4.0,.5),(4.0,.2)],mat('#cdbfa8',.85,.08))
    for i in range(24):a=i*2*pi/24;tas((cos(a)*4.2,sin(a)*4.2,.5),(.55,.48,.36),mat(random.choice(['#efe5d2','#d9ccb4','#c9bca6']),.8,.1,kab=.25))
    b=mat('#ffffff',.5,.02);t=mat('#ff8a2c',.4)
    for s in(-1,1):
        q=lambda x,y,z:P(s*(2.15-x),y+.3,z+.5);kureP(q(0,0,.45),(1.05,.68,.62),b);kureP(q(-.95,0,.85),(.45,.3,.3),b,0,(0,s*.7,0))
        for k in(-1,1):kureP(q(-.15,k*.5,.72),(.85,.22,.5),b,0,(0,s*.25,0))
        boru([q(.75,0,.6),q(1.25,0,1.3),q(1.0,0,2.1),q(.95,0,2.75),q(1.45,0,3.0),q(1.7,0,2.75)],.25,b);kureP(q(1.55,0,2.85),(.42,.33,.33),b);kureP(q(2.0,0,2.65),(.3,.17,.13),t,0,(0,s*-.35,0));kure(q(1.62,.31,2.95),.08,mat('#1d1512',.2))
    kalpM(P(0,.3,4.6),.62,KIR('#ff5f86'),.2)
    for x,y in((-2.6,2.3),(2.4,2.5),(.2,3.1)):kureP(P(x,y,.56),(.7,.5,.05),mat('#4fa544',.6,.08));cicek(P(x+.1,y,.75),.34,'#ff9fc0')
@sus('s_agacev',1,150,170)
def _():
    m=mat('#8a5a34',.85,.15,kab=.6);silindir((0,0,0),(0,0,8.5),.95,m,.6)
    for i in range(6):a=i*pi/3+.2;boru([(cos(a)*1.9,sin(a)*1.9,.05),(cos(a)*1.0,sin(a)*1.0,.4),(0,0,1.8)],.3,m)
    for c,r in(((0,0,10.6),2.6),(P(-2.5,-.6,8.9),2.0),(P(2.6,-.6,9.1),2.0),(P(0,-2.0,9.3),2.2)):cali(c,(r,r,r*.85),110,('#4aa83a','#6cc64a','#3c9434'),0)
    kP(-2.9,2.9,-1.4,2.3,4.0,4.3,tahta(),.08)
    for x in(-2.7,2.7):cubuk(P(x*.9,1.5,4.0),P(0,.4,2.0),.17,tahta(KOYU))
    kP(-1.9,1.9,-1.1,1.3,4.3,6.8,tahta('#d99a5a'),.08);[kP(-1.95,1.95,1.28,1.38,4.55+i*.5,4.6+i*.5,mat('#a5683a',.8),.02) for i in range(5)]
    for s in(-1,1):kutuP(P(s*1.25,.15,7.35),(1.6,1.75,.16),KIR('#e2553f'),.08,0,(0,s*.62,0))
    kP(-.5,.5,1.35,1.5,4.3,6.0,mat('#1f8f96',.5,.05),.1);kure(P(.3,1.55,5.1),.09,ALT())
    for x in(-1.25,1.25):kP(x-.38,x+.38,1.35,1.48,5.2,6.0,mat('#ffe9a0',.3,isik=.7),.05)
    for i in range(12):x=-2.8+i*5.6/11;cubuk(P(x,2.2,4.3),P(x,2.2,5.0),.07,BE())
    cubuk(P(-2.8,2.2,5.0),P(2.8,2.2,5.0),.09,BE())
    for x in(1.7,2.5):cubuk(P(x,2.9,0),P(x,2.35,4.3),.1,tahta(KOYU))
    for i in range(7):t=(i+.6)/7.4;cubuk(P(1.7,2.9-.55*t,4.3*t),P(2.5,2.9-.55*t,4.3*t),.09,tahta())
    bayrak(P(-2.8,2.3,4.1),P(1.4,2.3,4.1),['#e4475c','#ffc32e','#49b4cf','#5bab4d'],7,.3,.4)
    for x in(-2.6,-1.3):cubuk(P(x,1.6,4.0),P(x,1.6,1.2),.05,mat('#e3cda0'))
    kP(-2.8,-1.1,1.3,1.9,1.05,1.22,tahta('#c98d4e'),.05)
@sus('s_donme',1,150,170)
def _():
    c=P(0,0,6.6);M=Matrix((YAN,Z,ON)).transposed();R=4.6;b=mat('#fff7ea',.4,.03,parla=.6);C=['#e4475c','#ffc32e','#49b4cf','#5bab4d','#ff8fb0','#8a5bd0','#f5872a','#2fb8a4']
    for y in(-.75,.75):
        halka(c+ON*y,R,.16,KIR('#e4475c'),M,48);halka(c+ON*y,R*.55,.1,b,M,36)
        for i in range(8):a=i*pi/4+.2;cubuk(c+ON*y,c+ON*y+(YAN*cos(a)+Z*sin(a))*R,.09,b)
        for x in(-2.7,2.7):cubuk(P(x,y*1.7,0),c+ON*y*1.4,.24,mat('#2a8f9c',.45,.05,parla=.5))
        for i in range(16):a=i*pi/8;kure(c+ON*(y*1.25)+(YAN*cos(a)+Z*sin(a))*R,.17,mat('#ffe27a',.3,isik=.9),alt=2)
    cubuk(c-ON*1.3,c+ON*1.3,.35,ALT());yildizM(c+ON*1.35,1.05,ALT(),.18)
    for i in range(8):
        a=i*pi/4+.2;p=c+(YAN*cos(a)+Z*sin(a))*R;m=mat(C[i],.45,.05,parla=.5);cubuk(p-ON*.8,p+ON*.8,.08,b);torna([(.3,-1.55),(.72,-1.3),(.8,-.75),(.7,-.7)],m,p,24);torna([(.85,-.05),(.6,.25),(.1,.42)],m,p,24)
        for q in(-1,1):cubuk(p+YAN*q*.65-Z*.8,p+YAN*q*.65,.05,b)
    kP(-3.6,3.6,-1.8,1.8,0,.45,mat('#f3e7cf',.6,.05),.15);[cicek(P(-3.1+i*.88,1.9,.55),.32,C[i]) for i in range(8)]
@sus('s_gokkusagi',1,150,130)
def _():
    M=Matrix((YAN,Z,ON)).transposed();c=P(0,0,.6)
    for i,k in enumerate(['#ef3f4f','#ff8f2e','#ffd52e','#4fc255','#35a5e8','#9257d6']):halka(c,5.6-i*.5,.29,mat(k,.35,.03,parla=.7),M,60,0,pi)
    b=mat('#ffffff',.9,.0,isik=.12)
    for s in(-1,1):
        for x,y,z,r in((0,.2,.7,1.15),(-1.1,.3,.5,.85),(1.1,.3,.5,.85),(.4,.9,.45,.7),(-.5,.9,.45,.72)):kure(P(s*4.35+x,y,z),(r,r,r*.85),b)
        cicek(P(s*4.35-.7,1.8,.3),.4,'#ff8fb0');cicek(P(s*4.35+.6,1.85,.3),.36,'#ffd24a')
    for x,z,r in((-2.0,2.3,.42),(0,3.1,.5),(1.9,2.1,.42)):yildizM(P(x,.1,z),r,mat('#ffd84a',.3,isik=.35),.12);cubuk(P(x,.1,z+r),P(x,.1,4.0-abs(x)*.45),.03,b)
@sus('s_inek',1,140,150)
def _():
    m=mat('#f3e7cf',.6,.06,kab=.1);kP(-3.0,3.0,-1.7,1.7,0,.5,m,.12);kP(-2.6,2.6,-1.4,1.4,.5,2.2,m,.1);kP(-2.85,2.85,-1.6,1.6,2.2,2.6,ALT(),.1);heykel('aninek0',1.12,2.6)
    yildizM(P(0,1.45,1.35),.6,ALT(),.12);[cicek(P(-2.6+i*.65,1.9,.45),.34,['#e4475c','#ffd24a','#fff'][i%3]) for i in range(9)];[kure(P(-2.6+i*.65,1.85,.18),(.4,.35,.25),yes(),alt=2) for i in range(9)]
@sus('s_saat',1,130,180)
def _():
    R=['#efe2c8','#e2d3b5','#f7ecd6'];kP(-2.4,2.4,-2.4,2.4,0,.9,mat('#c9bca6',.85,.1,kab=.3),.15)
    kP(-1.75,1.75,-1.75,1.75,.8,9.6,mat('#f6ead2',.65,.05),.12)
    for x in(-1.75,1.75):
        for i in range(9):kP(x-.22,x+.22,1.55,1.88,.95+i*.95,1.78+i*.95,mat(R[i%3],.8,.08,kab=.2),.07)
    kP(-2.1,2.1,-2.1,2.1,6.3,6.6,ALT(),.08);kP(-2.2,2.2,-2.2,2.2,9.5,9.95,mat('#fff7ea',.5),.1)
    n0=len(S.objects);torna([(3.3,9.9),(1.6,11.7),(.12,13.6)],mat('#1f8f96',.5,.08),n=4,M=Matrix.Rotation(0,3,'Z'));cubuk(Z*13.5,Z*14.3,.09,ALT());kure(Z*14.4,.26,ALT())
    c=P(0,1.85,8.05);silindir(c-ON*.2,c+ON*.05,1.3,mat('#fffdf5',.4,.02));halka(c+ON*.06,1.3,.16,ALT(),Matrix((YAN,Z,ON)).transposed())
    for i in range(12):a=i*pi/6;kure(c+ON*.1+(YAN*cos(a)+Z*sin(a))*1.02,.1 if i%3 else .15,mat('#33424a'),alt=2)
    cubuk(c+ON*.14,c+ON*.14+Z*.8,.07,mat('#33424a'));cubuk(c+ON*.14,c+ON*.14+YAN*.5+Z*.18,.08,mat('#33424a'));kure(c+ON*.18,.14,KIR())
    kP(-.7,.7,1.75,1.95,.9,3.3,mat('#a0522d',.6,.08),.3);kure(P(.42,2.0,2.0),.1,ALT());kP(-.55,.55,1.75,1.9,4.2,5.5,mat('#ffe9a0',.3,isik=.6),.12)
    for i in range(26):t=i/25;p=P(-1.95+.35*sin(t*14),1.95,1.0+t*6.8);kure(p,(.32,.28,.26),yes(),alt=2);i%3==0 and cicek(p+ON*.2,.3,['#e4475c','#ff8fb0','#fff'][i//3%3])
    for i in range(9):p=P(-2.4+i*.6,2.6,.25);kure(p,(.42,.36,.3),yes(),alt=2);cicek(p+Z*.28,.32,['#ffd24a','#ff8fb0','#c9a6f5'][i%3])
