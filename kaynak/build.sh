# Oyunu derler: kaynak/ içindeki parçalardan ../index.html üretir
set -e
cd "$(dirname "$0")"
python3 - "${1:-../index.html}" <<'PY'
import sys
o=lambda f:open(f,encoding='utf-8').read()
h=o('a.html')+'<script>\n{\n'+''.join(o(f) for f in('art.js','resimler.js','resim.js','art2.js','art3.js','erkek.js','yapilar.js','data.js','ses.js','efekt.js','notlar.js','birlestir.js','koy.js','kasaba.js','dag.js','restoran.js','mantik.js','muzik.js','yer.js','dunya.js','su.js','canli.js','koysahne.js','kasabasahne.js','restsahne.js','dagsahne.js','esitle.js','ortak.js','birlikte.js','duzen.js','ui.js','koyui.js','kasabaui.js','restui.js','basla.js'))+'}\n</script>\n</body></html>\n'
open(sys.argv[1],'w',encoding='utf-8',newline='\n').write(h.replace('<link rel="stylesheet"',o('head.html')+'<link rel="stylesheet"',1))
PY
