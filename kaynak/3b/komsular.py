# Komşular: haritada gezen kisi<no><adım> ve menüdeki yüzleri icyz<no>. Oyuncuların karakterleri burada değil (art3.js, erkek.js)
from temel import *
#      ten       saç       tür     giysi
YZ=[('#f3c7a2','#8b9aa3','esarp','#d8344a'),('#e3a67a','#dfe3e4','sapka','#5d8a34'),('#f3c5a0','#5b3418','uzun','#ffb92e'),('#dc9f70','#74797e','biyik','#2b6f8f'),('#f1bf98','#a5522a','gozluk','#1590a0'),('#d08d60','#eef0f1','bere','#28587a'),('#eab58c','#4b3325','asci','#f6f4ee'),('#f1bf98','#3b2a22','topuz','#8a5bd0'),
# iş kasabası çalışanları: çiftçi, bakıcı, aşçı, madenci, garson; ünlü misafirler: şarkıcı, gurme, film yıldızı
('#e0a273','#5b3a22','sapka','#c98a2e'),('#f3c5a0','#8a3f22','gozluk','#5aa34a'),('#f1c39c','#2b1f1a','asci','#d8344a'),('#d99b6c','#4a3326','kask','#2f6fa8'),('#f3c7a2','#2b1f1a','topuz','#22303a'),
('#f6cfae','#f0c04a','uzun','#e0408a'),('#eab58c','#5a5f66','biyik','#6a3f9a'),('#c98a5c','#1d1614','gozluk','#c9252f')]
def bas(i,c,r,e):
    """c: başın ortası, r: yarıçapı, e: yüzün yukarı bakma açısı"""
    ten,sac,tur,giy=YZ[i];f=ON*cos(e)+Z*sin(e);u=Z*cos(e)-ON*sin(e);c=Vector(c);M=Matrix((YAN,-f,u)).transposed();R=M.to_euler()
    p=lambda x,y,z:c+(YAN*x+u*y+f*z)*r
    def k(x,y,z,s,m,alt=3,don=0):return kure(p(x,y,z),[q*r for q in(s[0],s[2],s[1])],m,(M@Matrix.Rotation(don,3,'Y')).to_euler(),alt)
    yz=lambda x,y:.96*math.sqrt(max(0,1-x*x-y*y));T_=mat(ten,.55,.02,parla=.2);H=mat(sac,.6,.08,3,kab=.25)
    k(0,0,0,(1,1,.96),T_,4)
    for q in(-1,1):
        if tur not in('esarp','uzun'):k(q*.98,-.05,-.05,(.2,.26,.14),T_)
        k(q*.35,.02,yz(.35,.02)-.02,(.125,.18,.07),mat('#2b1d18',.12,0,parla=.9));k(q*.35+.045,.1,yz(.35,.1)+.045,(.042,.05,.03),mat('#ffffff',.3,0,isik=.6),2)
        k(q*.6,-.26,yz(.6,.26)-.035,(.19,.12,.05),mat('#f08d7c',.8,0))
        if tur!='bere':boru([p(q*.2,.33,yz(.2,.33)+.01),p(q*.36,.4,yz(.36,.4)+.02),p(q*.52,.33,yz(.52,.33)+.01)],(.055 if tur in('biyik','bere','sapka') else .035)*r,H if tur!='esarp' else mat('#6b4a36'))
    k(0,-.13,.97,(.12,.1,.1),T_)
    if tur!='biyik':boru([p(-.28,-.31,yz(.28,.31)+.01),p(-.12,-.47,yz(.12,.47)+.015),p(.12,-.47,yz(.12,.47)+.015),p(.28,-.31,yz(.28,.31)+.01)],.045*r,mat('#a8433a',.5,0))
    if tur in('uzun','gozluk','topuz','biyik','asci','kask'):k(0,.2,-.17,(1.1,1.0,1.02),H,4)
    if tur in('uzun','gozluk'):
        k(0,-.45,-.42,(1.12,1.0,.72),H,4)
        for q in(-1,1):k(q*.92,-.35,.02,(.27,.75,.34),H)
        k(-.38,.62,.62,(.62,.26,.36),H,3,-.45);k(.5,.6,.55,(.5,.24,.36),H,3,.6)
    if tur=='uzun':
        for a in range(5):q=a*1.257;k(.86+cos(q)*.15,.62+sin(q)*.15,.55,(.12,.12,.08),mat('#ff7d9c',.5,.05),2)
        k(.86,.62,.62,(.1,.1,.08),mat('#ffd24a',.4),2)
    if tur=='gozluk':
        for q in(-1,1):halka(p(q*.36,.02,1.02),.27*r,.032*r,mat('#c0392b',.3,0,parla=.8),Matrix((YAN,u,f)).transposed())
        cubuk(p(-.09,.05,1.04),p(.09,.05,1.04),.032*r,mat('#c0392b',.3,0))
    if tur=='topuz':k(0,1.28,-.1,(.48,.42,.46),H);k(-.35,.63,.6,(.62,.24,.34),H,3,-.4);k(.4,.63,.58,(.55,.24,.34),H,3,.45);halka(p(0,1.02,-.1),.32*r,.07*r,mat('#ff7fa5',.5),Matrix((YAN,f,u)).transposed());[k(q*1.03,-.33,.05,(.09,.09,.09),mat('#ffc83d',.2,0,parla=.9),2) for q in(-1,1)]
    if tur=='esarp':
        S_=mat(giy,.7,.06,2);k(0,.02,-.2,(1.2,1.2,1.06),S_,4)
        halka(p(0,-.02,.52),.86*r,.13*r,S_,Matrix((YAN,u,f)).transposed(),40);k(0,-1.0,.35,(.62,.32,.5),S_);k(.16,-1.18,.62,(.3,.2,.2),mat('#b92439',.7,.06))
        for a in range(9):q=a*.698+.3;k(cos(q)*1.03,sin(q)*1.03,.36,(.075,.075,.05),mat('#ffe2b8',.6),2)
    if tur=='sapka':
        k(0,.12,-.2,(1.07,.86,.96),H);S_=mat('#d9b565',.85,.14,2.5,kab=.7);torna([(1.75*r,-.06*r),(1.8*r,0),(1.15*r,.1*r),(.98*r,.18*r),(.9*r,.75*r),(.6*r,.95*r),(.05*r,1.0*r)],S_,p(0,.45,-.06),48,Matrix((YAN,-f,u)).transposed()@Matrix.Rotation(-.12,3,'X'));torna([(1.02*r,.14*r),(1.0*r,.38*r)],mat(giy,.6,.05),p(0,.45,-.06),48,Matrix((YAN,-f,u)).transposed()@Matrix.Rotation(-.12,3,'X'))
        [k(q*.2,-.33,.93,(.25,.1,.12),H,3,-q*.3) for q in(-1,1)]
    if tur=='biyik':[k(q*.25,-.36,.93,(.32,.13,.15),H,3,-q*.32) for q in(-1,1)]
    if tur=='kask':
        S_=mat('#ffc32e',.3,.03,parla=.9);k(0,.55,-.08,(1.1,.86,1.06),S_,4);torna([(1.2*r,-.06*r),(1.42*r,0),(1.4*r,.08*r),(1.1*r,.12*r)],S_,p(0,.56,-.02),48,M@Matrix.Rotation(-.12,3,'X'));cubuk(p(0,.92,.76),p(0,.92,1.0),.2*r,mat('#59636b',.4));k(0,.92,1.08,(.24,.24,.08),mat('#fffbe0',.2,0,isik=1.4));[k(q*.24,-.34,.94,(.26,.1,.12),H,3,-q*.3) for q in(-1,1)]
    if tur=='bere':
        S_=mat('#2f79a3',.85,.08,4,kab=.5);k(0,.42,-.08,(1.08,.92,1.04),S_,4);torna([(1.06*r,-.16*r),(1.15*r,-.1*r),(1.17*r,.06*r),(1.08*r,.16*r)],mat('#1f5877',.85,.06,4,kab=.5),p(0,.42,-.03),48,M@Matrix.Rotation(-.12,3,'X'));k(0,1.42,-.1,(.27,.27,.27),mat('#f3f6f7',.9,.05))
        for a in range(13):q=pi*(a/12)+pi;k(cos(q)*.8,sin(q)*.68-.12,.36+.32*abs(sin(q)),(.27,.27,.26),H)
        for a in(-.32,0,.32):k(a,-.7,.72,(.25,.24,.2),H)
        [k(q*.2,-.3,.95,(.22,.09,.1),H,3,-q*.3) for q in(-1,1)]
    if tur=='asci':
        B=mat('#ffffff',.7,.03);torna([(.86*r,0),(.9*r,.05*r),(.92*r,.62*r),(.8*r,.68*r)],B,p(0,.55,-.1),40,M@Matrix.Rotation(-.1,3,'X'))
        for a in range(6):q=a*1.047;k(cos(q)*.58,1.36,sin(q)*.5-.18,(.5,.42,.5),B)
        k(0,1.55,-.16,(.6,.42,.55),B)
def govde(i,c,g,h,f=0):
    """gövdenin üstü: omuz, kol ve süs; c: boyun kökü"""
    ten,sac,tur,giy=YZ[i];c=Vector(c);m=mat(giy,.75,.07,1.6)
    if tur=='sapka':
        for q in(-1,1):cubuk(c+YAN*q*g*.5+ON*g*.62-Z*h*.12,c+YAN*q*g*.55+ON*g*.95-Z*h*.95,.11,mat('#7b4a26',.6))
    if tur=='asci':kutuP(c+ON*g*.86-Z*h*.75,(g*.55,.1,h*.45),mat('#ffd9d2',.8,.04),.08);[kure(c+YAN*q*.22+ON*g*.93-Z*(h*.35),.08,mat('#d8344a',.4)) for q in(-1,1)]
    if tur=='bere':[halka(c-Z*h*(.35+.25*j),g*(.93+.07*j),.07,mat('#f3f6f7',.8),Matrix.Diagonal((1,1,1))) for j in range(3)]
    if tur=='biyik':
        for q in(-1,1):kutuP(c+YAN*q*g*.52+ON*g*.72-Z*h*.55,(g*.3,.16,h*.42),mat('#6a4a34',.8,.08),.1)
    if tur=='uzun':[kure(c+YAN*a*.32+ON*g*.95-Z*h*.3,.12,mat('#fff3dc',.5)) for a in(-1,0,1)]
    if tur=='topuz':[kure(c+YAN*sin(a*.42)*g*.75+ON*g*(.55+.4*cos(a*.42))-Z*(.1+.16*cos(a*.42)),.11,mat('#fff7ea',.2,0,parla=.9)) for a in range(-3,4)]
def kisi(i,f):
    ten,sac,tur,giy=YZ[i];et=tur in('esarp','uzun','gozluk','topuz');m=mat(giy,.75,.07,1.6);T_=mat(ten,.55,.03);ay=mat('#4b3325',.5,.06)
    for q in(-1,1):
        b=.62*q if f else 0
        if et:cubuk(P(q*.36+b*.5,0,1.1),P(q*.36+b,0,.35),.24,mat('#54433c' if tur!='uzun' else ten,.7))
        else:cubuk(P(q*.36,0,2.0),P(q*.4+b,0,.4),.34,mat('#41566b' if tur!='asci' else '#59616b',.8,.08))
        kureP(P(q*.38+b,.14,.24),(.34,.48,.25),ay)
    if et:torna([(1.28,.95),(1.34,1.05),(1.02,2.2),(.72,3.05),(.8,3.7),(.62,4.15),(.3,4.35)],m,yivli=.09);halka((0,0,1.08),1.3,.07,mat('#fff3dc' if tur!='esarp' else '#ffd9a0',.7));halka((0,0,3.02),.74,.1,mat({'esarp':'#8f1d30','uzun':'#e4475c','gozluk':'#0c6370','topuz':'#ffc83d'}[tur],.6))
    else:torna([(.86,1.75),(.95,2.0),(.9,3.0),(.84,3.7),(.62,4.15),(.3,4.35)],m);halka((0,0,1.95),.95,.09,mat('#5b3a22',.5))
    if tur=='asci':kutuP(P(0,1.04,2.25),(.66,.07,1.0),mat('#ffffff',.8,.03),.06,ek=(-.03,0,0))
    if tur!='esarp':torna([(.36,4.1),(.34,4.7)],T_)
    govde(i,(0,0,4.2),.9,1.9)
    for q in(-1,1):
        s=(.5*q if f else 0);o=P(q*.78,.1,3.85);e=P(q*1.18+s*.5,.35-s*.3,2.45);cubuk(o,e,.25,m);kure(e+(e-o).normalized()*.28,.26,T_)
    if tur=='topuz':
        e=P(1.4,.5,1.75);torna([(.42,0),(.6,.1),(.66,.55)],mat('#c98a4a',.8,.15,3,kab=.6),e-Z*.5,24);halka(e+Z*.05,.5,.06,mat('#a86c33'),Matrix((YAN,Z,-ON)).transposed(),20,0,pi);[kure(e+YAN*a*.3+ON*b*.2+Z*.12,.22,mat(k_,.4)) for a,b,k_ in((-1,0,'#e5352f'),(1,0,'#ff9a3c'),(0,1,'#7cc95a'))]
    if tur=='gozluk':kutuP(P(-1.12,.72,2.45),(.42,.14,.55),mat('#e4475c',.6,.04),.05,.2);kutuP(P(-1.12,.72,2.45),(.38,.17,.5),mat('#fff7ea'),.03,.2)
    bas(i,(0,0,5.55),1.22,.42)
for _i in range(len(YZ)):
    for _f in(0,1):model(f'kisi{_i}{_f}',40,84,20,76)(lambda i=_i,f=_f:kisi(i,f))
def yuz(i):
    ZEMIN[0]=0;e=radians(30);u=Z*cos(e)-ON*sin(e);ten,sac,tur,giy=YZ[i]
    o=u*-2.15;kure(o-u*1.3,(2.25,1.5,1.55),mat(giy,.75,.06),Matrix((YAN,-(ON*cos(e)+Z*sin(e)),u)).transposed().to_euler(),4)
    if tur!='esarp':silindir(o-u*.5,o+u*.9,.52,mat(ten,.55,.02))
    if tur=='asci':[kure(o-u*(.45+.5*j)+(ON*cos(e)+Z*sin(e))*(1.42+.06*j)+YAN*q*.3,.1,mat('#d8344a',.4)) for j in range(2) for q in(-1,1)]
    if tur=='sapka':[cubuk(o+YAN*q*.85+(ON*cos(e)+Z*sin(e))*1.0-u*.05,o+YAN*q*.95+(ON*cos(e)+Z*sin(e))*1.55-u*1.4,.17,mat('#7b4a26',.6)) for q in(-1,1)]
    if tur=='topuz':[kure(o+YAN*sin(a*.36)*1.0-u*(.0+.42*cos(a*.36))+(ON*cos(e)+Z*sin(e))*(1.25+.1*cos(a*.36)),.14,mat('#fff7ea',.2,0,parla=.9)) for a in range(-3,4)]
    bas(i,u*-.25,1.62,e)
for _i in range(len(YZ)):T[f'icyz{_i}']=(lambda i=_i:yuz(i),64,64,32,32,1,(0,0),0)
