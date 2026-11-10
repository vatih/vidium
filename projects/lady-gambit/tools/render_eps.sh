#!/bin/bash
# Render Lady Gambit episodes to renders/lady-gambit-NN-<title-slug>.mp4. Usage: render_eps.sh 03 04 05
cd "$(dirname "$0")/../episodes"
for e in "$@"; do
  d=$(ls -d $e-*); slug=$(python -c "import json,re;t=json.load(open('$d/tools/episode.json',encoding='utf-8'))['head']['title'];print(re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-'))")
  echo "[$(date +%T)] start $d"
  (cd "$d" && npx --yes hyperframes@0.9.10 render -o "renders/lady-gambit-$e-$slug.mp4" 2>&1 | tail -3)
  echo "[$(date +%T)] end $d"
done
echo ALL-DONE
