# Çarşıdaki dükkânlar: önü bize dönük, vitrinli, çatısında dükkânın simgesi durur
from temel import *
from susler import kP,tahta,KOYU,BE,KIR,ALT,yildizM
from tarla import yap,yes
def simge(k,p,s,a=0):
    """ürün resmini küçültüp yerine koyar"""
    n0=len(S.objects);z=ZEMIN[0];e=KAR[1];T['ic'+k][0]();ZEMIN[0]=z;kaydir(n0,Matrix.Translation(p)@Matrix.Rotation(a,4,'Z')@Matrix.Scale(s,4))
def tente(x0,x1,y,z,k,n,d=1.9):
    w=(x1-x0)/n
    for i in range(n):
        m=mat(k if i%2==0 else '#fff8ee',.75,.05,kab=.08);x=x0+(i+.5)*w;v=[]
        for yy,zz in((0,0),(d*.35,-.22),(d*.75,-.62),(d,-1.0)):v+=[P(x-w/2,y+yy,z+zz),P(x,y+yy,z+zz+.08),P(x+w/2,y+yy,z+zz)]
        v+=[P(x-w/2*.98,y+d+.05,z-1.5),P(x,y+d+.09,z-1.8),P(x+w/2*.98,y+d+.05,z-1.5)];me=bpy.data.meshes.new('t');me.from_pydata(v,[],[(j*3+q,j*3+q+1,j*3+q+4,j*3+q+3) for j in range(4) for q in(0,1)]);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];o=koy(me,Matrix(),m);o.modifiers.new('s','SOLIDIFY').thickness=.12
def bitki(x,y,s=1):
    torna([(.5*s,0),(.7*s,1.0*s),(.8*s,1.05*s),(.8*s,1.25*s),(.6*s,1.25*s)],mat('#c9683f',.75,.1),P(x,y,0),24);cali(P(x,y,1.6*s),(.85*s,.85*s,.8*s),26)
    for i in range(6):a=i*2.4;cicek(P(x+cos(a)*.5*s,y+.4*s+sin(a)*.25*s,2.0*s+(i%3)*.2*s),.22*s,['#ff8fa8','#fff','#ffd24a'][i%3])
def dukkan(ad,cati,duvar,ten,kapi_,vitrin,ust,H=6.2,W=7.0):
    """cati: kiremit renkleri; vitrin(x,z): bir vitrinin içi; ust(): çatıdaki simge"""
    @model('duk'+ad,276,250,120,165,ek=(0,43),kar=1)
    def f():
        e=KAR[1];KAR[1]=0;kP(-W-1.6,W+1.6,-4.6,6.6,0,.18,mat('#d9ccb0',.9,.08,.8,kab=.2),.1);KAR[1]=e
        kP(-W-.2,W+.2,-3.6,3.6,0,.6,mat('#b9a58c',.85,.1,kab=.25),.12);kP(-W,W,-3.4,3.4,.5,H,mat(duvar,.75,.05,.6,kab=.1),.06);b=BE()
        for x in(-W,W):kP(x-.22,x+.22,3.2,3.62,.5,H,b,.08)
        kP(-W-.25,W+.25,3.3,3.7,H-.35,H+.05,b,.08)
        # çatı: öne ve arkaya inen kiremitler
        d0,d1=4.5,0.0;h=2.9;u=math.hypot(d0,h);a=math.atan2(h,d0);n=6;m=13;g=(2*W+1.4)/m
        for s in(1,-1):
            for i in range(n):
                t=(i+.5)/n
                for j in range(m+(i%2)):
                    x=-W-.7+(j+.5-(i%2)*.5)*g;q=g/2-.02
                    if i%2 and j in(0,m):q/=2;x+=q if j==0 else -q
                    kutuP(P(x,s*(d0*(1-t)),H-.05+h*t),(q,u/n*.62,.12),mat(random.choice(cati),.6,.1,.8,kab=.12),.08,0,(-s*a*-1 if False else (s*-1)*a*-1,0,0))
        for s in(-1,1):
            v=[P(s*(W-.1),y,z) for y,z in((-3.5,H-.2),(3.5,H-.2),(0,H+h*.85))];me=bpy.data.meshes.new('u');me.from_pydata(v,[],[(0,1,2)]);o=koy(me,Matrix(),mat(duvar));o.modifiers.new('s','SOLIDIFY').thickness=.1
        silindir(P(-W-.8,0,H+h+.05),P(W+.8,0,H+h+.05),.3,mat(cati[0],.6,.08))
        # kapı ve vitrinler
        kP(-1.45,1.45,3.4,3.62,.5,4.75,b,.08);kP(-1.15,1.15,3.5,3.72,.55,4.45,mat(kapi_,.45,.06),.06);kP(-.8,.8,3.65,3.78,1.7,4.1,mat('#a8dcec',.12,.03,parla=1),.08);kure(P(.9,3.85,2.3),.15,ALT());kP(-1.5,1.5,3.6,4.7,0,.35,mat('#cfc3ae',.8,.1,kab=.2),.1)
        for x in(-4.15,4.15):
            kP(x-2.3,x+2.3,3.4,3.66,1.25,4.75,b,.08);kP(x-2.05,x+2.05,3.5,3.7,1.5,4.5,mat('#bfe6ee',.2,.03,parla=.8,isik=.12),.03);kP(x-2.35,x+2.35,3.5,4.35,1.05,1.4,tahta('#b47a41'),.08);vitrin(x,1.42)
            tente(x-2.5,x+2.5,3.65,5.55,ten,7)
        tente(-1.45,1.45,3.65,5.75,ten,4,1.4);bitki(-7.1,5.2);bitki(7.1,5.2);n0=len(S.objects);ust();kaydir(n0,Matrix.Translation(Z*(H+h)))
    return f
def elbise(p,k,s=1):
    p=Vector(p);torna([(.32*s,1.75*s),(.42*s,1.35*s),(.27*s,1.0*s),(.45*s,.6*s),(.85*s,0),(.7*s,.02)],mat(k,.7,.06),p,24);cubuk(p+Z*1.75*s,p+Z*2.05*s,.09*s,tahta());[kureP(p+YAN*q*.38*s+Z*1.55*s,(.2*s,.2*s,.24*s),mat(k,.7)) for q in(-1,1)];halka(p+Z*1.0*s,.27*s,.06*s,ALT(),n=18)
def v_butik(x,z):[elbise(P(x+q,4.0,z),k,.95) for q,k in((-1.25,'#c0304c'),(0,'#17735c'),(1.25,'#e0a92e'))]
def u_butik():torna([(1.5,0),(1.5,.4),(.02,.45)],BE());elbise(Z*.4,'#d8344a',2.7);kureP(P(0,.9,3.1),(.75,.3,.4),ALT())
dukkan('butik',['#b5476b','#a53d60','#c45a7e'],'#f7e4e6','#b5304a','#93304f',v_butik,u_butik)
def sal(p,k,s=1,k2='#fff4e6'):
    p=Vector(p);v=[];n=12;f=[]
    for i in range(n+1):
        a=(i/n-.5);w=abs(sin(i*pi/2.0))*.1
        for z,g in((0,1),(1.0,.95),(2.0,.9)):v.append(p+YAN*a*g*1.0*s+Z*z*s+ON*(w+.05)*s)
    f=[(i*3+q,i*3+3+q,i*3+4+q,i*3+1+q) for i in range(n) for q in(0,1)];me=bpy.data.meshes.new('s');me.from_pydata(v,[],f);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];o=koy(me,Matrix(),mat(k,.6,.07,parla=.4));o.modifiers.new('s','SOLIDIFY').thickness=.08*s;kP_=[cubuk(p+YAN*(-.45+i*.18)*s+ON*.1*s,p+YAN*(-.45+i*.18)*s+ON*.1*s-Z*.25*s,.04*s,mat(k2)) for i in range(6)];kutuP(p+ON*.12*s+Z*.35*s,(.48*s,.05*s,.07*s),mat(k2),.02)
def v_esarp(x,z):cubuk(P(x-1.9,3.95,z+2.35),P(x+1.9,3.95,z+2.35),.07,ALT());[sal(P(x+q,3.95,z+.35),k,.95) for q,k in((-1.35,'#7b2440'),(-.45,'#1590a0'),(.45,'#e88fa4'),(1.35,'#e0a92e'))]
def u_esarp():
    for x in(-2.6,2.6):cubuk(P(x,0,-.4),P(x,0,4.3),.16,tahta());kure(P(x,0,4.4),.28,ALT())
    cubuk(P(-2.6,0,4.0),P(2.6,0,4.0),.13,tahta());[sal(P(x,.1,.5),k,1.75) for x,k in((-1.65,'#8a5bd0'),(0,'#d8344a'),(1.65,'#1f9a90'))]
dukkan('esarp',['#7d63b8','#6f56a8','#8d74c6'],'#ece5f7','#8a5bd0','#614a97',v_esarp,u_esarp)
def v_market(x,z):[(simge(k,P(x+q,4.05,z+.72),.3)) for q,k in(((-1.3,'elma'),(0,'havuc'),(1.3,'ekmek')) if x<0 else((-1.3,'sut'),(0,'domates'),(1.3,'peynir')))];[simge(k,P(x+q,3.95,z+2.15),.26) for q,k in(((-1.0,'kabak'),(.6,'limon')) if x<0 else((-.8,'bal'),(.8,'recel')))]
def u_market():simge('sepet',Z*2.0,1.05)
dukkan('market',['#3a9a6a','#328a5e','#48aa7a'],'#eef5e2','#d8344a','#2a7a51',v_market,u_market)
def v_kafe(x,z):[simge(k,P(x+q,4.0,z+.95),.42) for q,k in(((-1.0,'kahve'),(1.0,'pasta')) if x<0 else((-1.0,'turta'),(1.0,'demlicay')))]
def u_kafe():simge('kahve',Z*1.9,1.15)
dukkan('kafe',['#a5683a','#955c32','#b5784a'],'#f7e6c8','#8a5a2e','#80502b',v_kafe,u_kafe)
def sapkaS(p,k,b,s):p=Vector(p);torna([(1.0*s,.05*s),(1.0*s,.14*s),(.55*s,.18*s),(.5*s,.7*s),(.02,.75*s)],mat(k,.8,.08,2,kab=.2),p,28);torna([(.57*s,.18*s),(.55*s,.36*s)],mat(b),p,28)
def gozluk(c,s,k='#d8344a'):
    c=Vector(c);M=yonM()@Matrix.Rotation(pi/2,3,'X')
    for q in(-1,1):silindir(c+YAN*q*1.05*s-ON*.05*s,c+YAN*q*1.05*s+ON*.05*s,.8*s,mat('#33505a',.08,.04,parla=1));halka(c+YAN*q*1.05*s,.85*s,.16*s,mat(k,.35,.04,parla=.6),M);cubuk(c+YAN*q*1.95*s+Z*.2*s,c+YAN*q*2.15*s-ON*1.2*s+Z*.2*s,.12*s,mat(k,.35))
    boru([c-YAN*.25*s+Z*.15*s,c+Z*.32*s,c+YAN*.25*s+Z*.15*s],.13*s,mat(k,.35))
def v_aks(x,z):
    for q,k,b in((-1.15,'#eec46a','#d8344a'),(1.15,'#d8344a','#ffc32e')) if x<0 else((-1.15,'#1f9a90','#fff4e6'),(1.15,'#8a5a34','#ffc32e')):torna([(.35,0),(.12,.15),(.12,1.0)],tahta(),P(x+q,4.0,z),16);sapkaS(P(x+q,4.0,z+1.0),k,b,.85)
    gozluk(P(x,4.15,z+.4),.3)
def u_aks():n0=len(S.objects);simge('sapka',P(0,-.2,2.3),1.15);gozluk(P(0,2.0,.35),1.0,'#1f8f8d')
dukkan('aksesuar',['#d89a2e','#c98c24','#e6ab44'],'#f6ead0','#0f8b8d','#b27a18',v_aks,u_aks)
def pati(c,s,m):
    c=Vector(c);kureP(c-Z*.35*s,(1.05*s,.35*s,.85*s),m);[kureP(c+YAN*x*s+Z*z*s,(.36*s,.28*s,.46*s),m,0,(0,x*.3,0)) for x,z in((-1.15,.55),(-.42,1.1),(.42,1.1),(1.15,.55))]
def hayvanS(k,p,s,a=0):
    n0=len(S.objects);T[k][0]();kaydir(n0,Matrix.Translation(p)@Matrix.Rotation(a,4,'Z')@Matrix.Scale(s,4))
def v_evcil(x,z):hayvanS('ankedi0' if x<0 else 'antavsan0',P(x-.9,4.0,z),.62);torna([(.42,0),(.55,.35),(.45,.35)],KIR(),P(x+1.1,4.0,z),20);kure(P(x+1.1,4.0,z+.32),(.42,.42,.18),mat('#a86c3a',.9,.12,4,kab=.6));pati(P(x+1.0,3.8,z+1.9),.42,mat('#ffb03a',.6))
def u_evcil():silindir(P(0,-.2,2.2),P(0,.25,2.2),2.5,BE(),None,.12);halka(P(0,.25,2.2),2.4,.22,mat('#3d8fb8'),yonM()@Matrix.Rotation(pi/2,3,'X'),56);pati(P(0,.4,2.0),1.25,mat('#e8922e',.55,.05))
dukkan('evcil',['#3d8fb8','#3482a9','#4c9dc6'],'#e2eff5','#ffc32e','#2c7093',v_evcil,u_evcil)
