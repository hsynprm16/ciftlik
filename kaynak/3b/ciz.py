# Kullanım: blender -b -P kaynak/3b/ciz.py -- çıkış ad[,ad] [örnek]; adın sonuna + gelirse karlı çizilir; ad yerine 'liste' bütün adları yazar
import sys,os,time,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.dont_write_bytecode=True
from temel import *
import binalar,canlilar,tarla,susler,su,ikonlar,dukkanlar,komsular,zemin,esyalar,koy,koy3,kasaba,odul,restoran,gubrelik,kahveci,elli,dag
A=sys.argv[sys.argv.index('--')+1:]
if A[1]=='liste':json.dump({k:list(v[1:]) for k,v in T.items()},open(A[0],'w'))
else:
    for ad in A[1].split(','):t=time.time();kur(ad,A[0],int(A[2]) if len(A)>2 else 128);print('CIZILDI',ad,round(time.time()-t,1),flush=True)
