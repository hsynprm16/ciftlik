# 50 seviye: meyve tarifleri, yeni hayvan, ağaç ve binaların modelleri
from ikonlar import *
from binalar import bina
def damla(p,k,r=.4):kureP(p,(r,.12,r),PAR(k))
ik('elmasirke',-2.45)(lambda:sise('#d9a13a','#8a5a34',lambda p:(damla(p-Z*.05,'#d8241f'),yap(p+Z*.3,p+Z*.5+YAN*.35,.12,yes()))))
ik('zeytinezme',-2.0,1.05)(lambda:kavanoz('#4d4a30','#8d9a3c',lambda p:[kureP(p+YAN*x+Z*z,(.24,.1,.3),PAR(k)) for x,z,k in((-.32,0,'#3a2c48'),(.3,.05,'#7d8f35'))]))
ik('seftalirecel',-2.0,1.05)(lambda:kavanoz('#f0883a','#e4572e',lambda p:(damla(p-Z*.05,'#ff9a56',.42),yap(p+Z*.32,p+Z*.5+YAN*.38,.13,yes()))))
ik('limonrecel',-2.0,1.05)(lambda:kavanoz('#ffcf2e','#4f9e3a',lambda p:kureP(p,(.5,.12,.34),PAR('#ffd93a'))))
ik('elmasuyu',-2.2)(lambda:bardak('#e9bd45',lambda h:(limonD(P(1.2,.7,h+.2),.85,'#d8241f'),pipet('#4f9e3a'))))
ik('seftalisuyu',-2.2)(lambda:bardak('#ff9a56',lambda h:(limonD(P(1.2,.7,h+.2),.85,'#f2743a'),pipet('#e4475c'))))
ik('kirazsurup',-2.2)(lambda:bardak('#9c1230',lambda h:[(kure(P(x,.7,h+.25),.48,PAR('#c0152f')),boru([P(x,.7,h+.6),P(x*.9+.1,.6,h+1.2),P(.85,.5,h+1.75)],.06,yes())) for x in(.5,1.35)]))
ik('nareksisi',-2.45)(lambda:sise('#6d0f22','#3a2030',lambda p:(damla(p-Z*.05,'#c9263f'),torna([(.1,.3),(.2,.55),(.12,.42)],PAR('#a81c30'),p,10))))
@ik('kirazkek',-1.1)
def _():
    z=tabak(2.9);m=mat('#e0aa62',.85,.12,3,kab=.5);kutu((-1.5,-1.5,z),(1.5,1.5,z+1.3),m,.15);kutu((-1.54,-1.54,z+1.1),(1.54,1.54,z+1.5),mat('#fff0dc',.4,.05),.18)
    for x,y in((-.8,-.7),(.8,-.7),(0,.1),(-.8,.8),(.8,.8)):kure((x,y,z+1.7),.38,PAR('#c0152f'))
@ik('elmakurusu',-1.2)
def _():
    z=tabak(2.9)
    for x,y,a in((-1.35,.3,0),(1.35,.3,0),(0,1.3,0),(0,-.7,0),(0,.3,.5),(-.7,-.2,.75),(.8,.9,.7)):c=P(x,y,z+.25+a);halka(c,.62,.27,mat('#f2d79c',.8,.08,3,kab=.3));halka(c,.88,.07,mat('#c0392b',.7))
