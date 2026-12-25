# Ana ekran simgesi: python simge.py <png klasörü>  ->  simge.png (360x360)
import sys,pathlib
from PIL import Image
D=pathlib.Path(sys.argv[1]);N=1080
ac=lambda k:Image.open(D/(k+'.png')).convert('RGBA')
def koy(k,x,y,w):
    i=ac(k);i=i.crop(i.getchannel('A').point(lambda v:255*(v>12)).getbbox());i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS);z.alpha_composite(i,(x,y-i.height))
g=Image.linear_gradient('L').resize((N,560));z=Image.new('RGBA',(N,N),'#8cc45a');z.paste(Image.composite(Image.new('RGBA',(N,560),'#dcf4f4'),Image.new('RGBA',(N,560),'#6cc4ee'),g),(0,0))
u=ac('zufuk').crop((600,0,600+1700,520));z.alpha_composite(u.resize((N,round(520*N/1700))),(0,250));c=ac('zcim');z.alpha_composite(c.crop((0,0,N,N-560)),(0,560))
koy('zbulut0',60,250,360);koy('ambar',-20,1010,900);koy('daycicegi' if (D/'daycicegi.png').exists() else 'craycicegi3',640,1010,430);koy('dlale',60,1065,330)
z.convert('RGB').resize((360,360),Image.LANCZOS).save(pathlib.Path(__file__).resolve().parents[2]/'simge.png',optimize=True)
