# iki.py ve guvenlik.py'nin ortak başlangıcı. İki oyunu WebKit'te sahte veritabanıyla yan yana dener: python test/iki.py [ekran görüntüsü klasörü]
import os,subprocess,sys,json,time,urllib.request,pathlib
from playwright.sync_api import sync_playwright
K=pathlib.Path(__file__).parent;KOD='testkod_ciftlik_1234567890';CIK=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else None
sun=subprocess.Popen(['node',str(K/'sunucu.js')],stdout=subprocess.PIPE,text=True);U=sun.stdout.readline().strip()
db=lambda:json.load(urllib.request.urlopen(U+'/_db'))
hatalar=[];gecen=[];sayfalar=[]
def bekle(sn):
    # time.sleep yakalanan yazı tipi isteklerini yanıtsız bırakır, sayfa donar: beklerken tarayıcıyla konuşulur
    s=next((s for s in reversed(sayfalar) if not s.is_closed()),None)
    s.wait_for_timeout(sn*1000) if s else time.sleep(sn)
def olana(f,ad,sn=6):
    son=time.time()+sn
    while time.time()<son:
        if f():gecen.append(ad);print('✔',ad);return
        bekle(.05)
    raise SystemExit('✖ '+ad)
def tamam(k,ad):
    if not k:raise SystemExit('✖ '+ad)
    gecen.append(ad);print('✔',ad)
def ac(b,yol,kayit=None,armagan=False):
    c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,locale='tr-TR',timezone_id='Europe/Istanbul')
    # OYUN_SAAT: açılış anına eklenecek saat (gündüz ya da yaz görüntüsü için)
    if os.environ.get('OYUN_SAAT'):c.add_init_script('{const F=%s*36e5,D=Date;window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+F)}static now(){return D.now()+F}}}'%os.environ['OYUN_SAAT'])
    c.route('**/fonts.g*/**',lambda r:r.abort())
    c.add_init_script("localStorage.setItem('ciftlik_yenilik','%s')"%('9' if os.environ.get('OYUN_ESKI') else '12'))
    if not armagan:c.add_init_script("localStorage.setItem('ciftlik_canli','canli5')");c.add_init_script("localStorage.setItem('ciftlik_armagan',%s)"%("document.cookie.includes('yeni=1')?'altin4':'altin3'" if os.environ.get('OYUN_ESKI') else "'altin4'"))
    if kayit is not None:c.add_init_script("if(!localStorage.getItem('ciftlik1'))localStorage.setItem('ciftlik1',%s)"%json.dumps(json.dumps(kayit)))
    s=c.new_page();sayfalar.append(s);s.on('pageerror',lambda e:hatalar.append(str(e)));s.on('console',lambda m:m.type=='error' and 'ERR_FAILED' not in m.text and 'fonts' not in m.text and '412' not in m.text and 'internal error' not in m.text and hatalar.append(m.text));s.istek=[]
    s.on('request',lambda r:'/c/' in r.url and s.istek.append(r.url));s.goto(U+yol)
    try:s.wait_for_function('window.__t&&__t.S',timeout=8000)
    except Exception:raise SystemExit('✖ oyun açılmadı: '+str(hatalar[:4]))
    return s
kapat=lambda s:s.evaluate("()=>{for(let i=0;i<9&&__t.acik();i++)__t.kapa()}")
S=lambda s,y:s.evaluate('()=>__t.S.'+y)
def kayitYap(b,lv,coin):
    s=ac(b,'/?db=yok');kapat(s);k=s.evaluate("([lv,coin])=>{const o=JSON.parse(JSON.stringify(__t.S));Object.assign(o,{lv,coin,yeni:0,gd:{e0:1,e1:1},gi:'e2',ts:Date.now()});return o}",[lv,coin]);s.context.close();return k
