# Çizilmiş bina resimlerindeki tabela yazısını yeniden yazar (Blender gerekmez), resim paketini ve resimler.js'i tazeler:
# python tabela.py <yazı tipi.otf>. Modellerdeki yazı da aynıdır; yeniden çizilirse bu betiğe gerek kalmaz.
import sys,io,re,json,hashlib,pathlib
from PIL import Image,ImageDraw,ImageFont
K=pathlib.Path(__file__).resolve().parents[1];p=K/'resimler.js';s=p.read_text(encoding='utf-8');F=sys.argv[1]
eski,boy=re.search(r'RESIM_D="([^"]+)",RESIM_B=(\d+)',s).groups();B=(K.parent/eski).read_bytes();bas,kuy=s.split('RES={',1);R=json.loads('{'+kuy.rsplit('}',1)[0]+'}')
def yaz(i,kutu,zemin,L):
    """kutu içini zemin rengiyle boyar, yazıları 8 kat büyük çizip küçültür: L=[yazı, orta y, harf boyu, en çok en, renk]"""
    n=8;x0,y0,x1,y1=kutu;w,h=x1-x0,y1-y0;t=Image.new('RGBA',(round(w*n),round(h*n)),zemin);d=ImageDraw.Draw(t)
    for yz,y,b,en,renk in L:
        f=ImageFont.truetype(F,round(b*n));q=min(1,en*n/d.textlength(yz,font=f));f=ImageFont.truetype(F,round(b*n*q));d.text((w*n/2+n*.5,(y-y0)*n+n*.6),yz,font=f,fill='#00000038',anchor='mm');d.text((w*n/2,(y-y0)*n),yz,font=f,fill=renk,anchor='mm')
    i.paste(t.resize((round(w),round(h)),Image.LANCZOS),(round(x0),round(y0)))
KR='#a83a40'
IS={'rstbina':((225,205,352,224),'#fbe8bd',[['MARKETİN',215.8,19,112,KR]]),'rstarsa':((172,21,381,72),'#246a62',[['MARKETİN',37,31,190,'#f3dfae'],['ARSASI',59,21,120,'#f4f4f2']]),'icrestoran_y':((99,122,151,130),'#f0f4c8',[['MARKETİN',126.4,8.4,48,KR]])}
Y={}
for ad in[a+k for a in IS for k in('','+')]:
    o=R[ad];i=Image.open(io.BytesIO(B[o[0]:o[0]+o[1]])).convert('RGBA');yaz(i,*IS[ad.rstrip('+')]);b=io.BytesIO();i.save(b,'WEBP',quality=90,alpha_quality=95,method=6);Y[ad]=b.getvalue()
C=b''
for ad,o in R.items():
    if len(o)>6 and o[6]:continue # köy dosyasındakiler yerinde kalır
    b=Y.get(ad) or B[o[0]:o[0]+o[1]];o[0],o[1]=len(C),len(b);C+=b
yol=f'resim/ciftlik-{hashlib.sha256(C).hexdigest()[:10]}.bin';(K.parent/eski).unlink();(K.parent/yol).write_bytes(C)
p.write_text(bas.replace(eski,yol).replace('RESIM_B='+boy,f'RESIM_B={len(C)}')+'RES={'+',\n'.join(f"{json.dumps(k)}:{json.dumps(v,separators=(',',':'))}" for k,v in R.items())+'};\n',encoding='utf-8',newline='\n');print(yol,len(C))
