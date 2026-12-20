# Notları GitHub'a yükler: uygulama açılınca indirir
set -e
cd "$(dirname "$0")"; python3 merge_kapak.py; python3 build_content.py >/dev/null
R=${REPO:-/home/claude/kardiyoloji-notlarim}; mkdir -p $R/img
cp assets/content.js assets/app.js $R/; cp assets/img/*.png $R/img/
# Kaynakları da depoya koy (imza anahtarı hariç): yeni sohbetler buradan başlar
rm -rf $R/kaynak; mkdir -p $R/kaynak
tar --exclude=./anahtar.jks --exclude=./out --exclude=__pycache__ --exclude='*.apk' -cf - . | tar -xf - -C $R/kaynak
cd $R; python3 - <<'P'
import json,os,re
v=int(re.match(r'var CVER=(\d+);',open('content.js',encoding='utf8').read()).group(1))
f=['content.js','app.js']+['img/'+x for x in sorted(os.listdir('img'))]
json.dump({'v':v,'files':f},open('version.json','w'))
print('sürüm',v,len(f),'dosya')
P
git add -A; git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "${1:-Notlar güncellendi}" || true
git -c push.negotiate=true push -q origin HEAD:main
