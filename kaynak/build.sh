# Oyunu derler: kaynak/ içindeki parçalardan ../index.html üretir
set -e
cd "$(dirname "$0")"
python3 - <<'PY'
o=lambda f:open(f,encoding='utf-8').read()
h=o('a.html')+'<script>\n{\n'+o('art.js')+o('game.js')+'}\n</script>\n</body></html>\n'
open('../index.html','w',encoding='utf-8').write(h.replace('<link rel="stylesheet"',o('head.html')+'<link rel="stylesheet"',1))
PY
