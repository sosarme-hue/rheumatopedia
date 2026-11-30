#!/bin/bash
# Reconstruye Gastroenteropedia, copia dist al repo de despliegue, reaplica el examen y hace push a main.
# Uso: tools/publicar.sh "mensaje"   (solo tras el sí de Alex)
set -e
G=/home/user/work/gastro
cd $G
python3 build.py > /tmp/build-gastro.log 2>&1 || { tail -5 /tmp/build-gastro.log; exit 1; }
W=/home/user/gastroenteropedia
cd $W
find . -mindepth 1 -maxdepth 1 ! -name .git ! -name README.md ! -name .htaccess ! -name _img -exec rm -rf {} +
cp -r $G/dist/. .
mkdir -p _img && cp $G/extra/_img/traer.php $G/extra/_img/enlaces.php $G/extra/_img/enlaces.json _img/ && { [ -f $G/tools/remoto.json ] && cp $G/tools/remoto.json _img/lista.json || echo "{}" > _img/lista.json; }
# Examen de 5 preguntas (motor en /mnt/project-files/examenes-pedias)
E=/mnt/project-files/examenes-pedias
cp $E/examenes.js $E/examenes.css $W/assets/
python3 $E/build.py $E/gastroenteropedia/gastroenteropedia-5.json
python3 $E/patch_site.py $W
python3 $E/gastroenteropedia/portada_sitemap_buscador.py $W
for d in examenes examenes/banco en/exams en/exams/question-bank; do [ -d "$d" ] || { echo "FALTA $d"; exit 1; }; done
grep -q "id=\"examenes\"" index.html || { echo "FALTA bloque examen en portada"; exit 1; }
git add -A
git commit -qm "${1:-Actualización}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01MaQ7ShT5GfgLLpyWZE6186" || echo "sin cambios"
git -c push.negotiate=true push -q origin main 2>&1 | tail -2
