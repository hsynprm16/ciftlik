# Gübrelik: üç gözlü ahşap kompost yeri, arkasında sundurma; hayvan gübresi ve saman burada gübreye dönüşür
from susler import *
from tarla import sap,yap,yes,don
from binalar import bina
def yigin(x,y,r,h,k,saman=14,filiz=0):
    """taze ya da olgun gübre yığını"""
    kureP(P(x,y,.25),(r,r*.86,h),mat(k,.95,.22,2.2,kab=.7),alt=4)
    for i in range(26):
        a=i*2.4;t=math.sqrt((i+.5)/26);z=.25+h*math.sqrt(max(0,1-t*t));kureP(P(x+cos(a)*r*t,y+sin(a)*r*.86*t,z),(.3,.26,.2),mat(k,.95,.3,2,kab=.6),random.uniform(-1,1),alt=2)
    for i in range(saman):
        a=random.uniform(0,2*pi);t=random.uniform(.1,.9);p=P(x+cos(a)*r*t,y+sin(a)*r*.8*t,.32+h*math.sqrt(1-t*t));q=random.uniform(0,pi);cubuk(p,p+P(cos(q)*.55,sin(q)*.4,.12),.055,mat(random.choice(['#f0cf6a','#e2b94e']),.7,.1))
    for i in range(filiz):
        p=P(x+(i-(filiz-1)/2)*.75,y+.35+(i%2)*.3,.2+h*.93);sap(p,p+Z*.75,.09,yes('#6cc04a'));[yap(p+Z*.65,p+YAN*s*.62+Z*1.05+ON*.1,.3,yes('#6cc04a')) for s in(-1,1)]
def bolme(x):
    for z in(.55,1.25,1.95):kP(x-.13,x+.13,-1.75,2.35,z-.28,z+.28,tahta())
    for y in(-1.75,2.35):kP(x-.27,x+.27,y-.27,y+.27,0,2.65 if y>0 else 5.2,tahta(KOYU,'#855231'),.09)
@bina('gubrelik',210)
def gubrelik():
    yer(8.2);n0=len(S.objects)
    for x in(-5.1,-1.7,1.7,5.1):bolme(x)
    for i,x in enumerate((-3.4,0,3.4)):
        for z in(.55,1.25,1.95):kP(x-1.62,x+1.62,-1.95,-1.7,z-.29,z+.29,tahta())
        kP(x-1.55,x+1.55,2.25,2.45,.02,.55,tahta('#c08a50','#b57d44'))
    yigin(-3.4,.3,1.45,1.55,'#8a6233',20);yigin(0,.3,1.45,1.95,'#6b4526',9);yigin(3.4,.3,1.45,1.75,'#46301d',2,3)
    # sundurma
    for x in(-5.1,5.1):cubuk(P(x,-1.75,5.1),P(x,1.0,4.35),.17,tahta(KOYU))
    for i in range(15):
        x=-5.6+i*.8
        for j,(y0,y1) in enumerate(((-2.75,-1.25),(-1.5,.05),(-.2,1.4))):kutuP(P(x,(y0+y1)/2,5.62-(y0+y1)/2*.27-.16+j*.05),(.37,(y1-y0)/2+.05,.1),mat(random.choice(['#1f8f96','#27a3a6','#1a8288']),.55,.12),.06,0,(.265,0,0))
    # tabela: filizli levha
    p=P(0,1.35,4.55);kutuP(p,(1.35,.14,.72),tahta('#c68a53'),.14);kutuP(p+ON*.12,(1.17,.08,.55),mat('#fff3dc',.6,.04),.1);sap(p+ON*.24-Z*.4,p+ON*.24+Z*.12,.08,yes('#58ae3c'));[yap(p+ON*.26,p+ON*.3+YAN*s*.62+Z*.36,.26,yes('#58ae3c')) for s in(-1,1)]
    # yaba, çuval ve kova
    d=mat('#5b6a72',.35,.05,parla=.7);a=P(-5.95,3.0,.1);b=P(-5.2,2.55,4.9);cubuk(a+(b-a)*.0+Z*.2,b,.13,tahta('#c99a5c'));u=b
    cubuk(u-YAN*.5,u+YAN*.5,.09,d);[cubuk(u+YAN*q*.5,u+YAN*q*.5+Z*1.05,.07,d) for q in(-1,0,1)]
    c=P(5.6,3.5,0);torna([(.95,0),(1.15,.25),(1.2,1.4),(.95,2.0),(.72,2.2)],mat('#c79a63',.9,.08,3,kab=.4),c,30);halka(c+Z*2.2,.72,.1,mat('#a86c3a'));torna([(.7,2.2),(1.0,2.65),(.9,2.7),(.6,2.3)],mat('#c79a63',.9,.08,3,kab=.4),c,30)
    q=c+ON*1.12+Z*1.0;kureP(q-Z*.15,(.13,.08,.38),yes('#58ae3c'));[kureP(q+YAN*s*.28+Z*.25,(.32,.08,.18),yes('#6cc04a'),0,(0,-s*.6,0)) for s in(-1,1)]
    # öteki binaların boyuna getir
    bpy.context.view_layer.update()
    for o in list(S.objects)[n0:]:o.matrix_world=Matrix.Translation(P(0,-.9,0))@Matrix.Scale(1.34,4)@o.matrix_world
    for x,y in((-7.9,.6),(-5.0,4.6),(4.6,4.9),(8.0,.4)):
        for i in range(6):b0=P(x+random.uniform(-.35,.35),y+random.uniform(-.2,.2),0);yap(b0,b0+don(.5,1.1),.13,yes())
        cicek(P(x+.2,y+.2,.8),.24,random.choice(['#fff','#ffd24a','#ff8fa8']))
