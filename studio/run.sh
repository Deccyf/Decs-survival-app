#!/bin/bash
# makes one share of the pictures, two at a time
i=$1; R=/home/claude/render5; mkdir -p $R/out $R/outc share; python studio/plan.py $i > /tmp/list.txt; wc -l < /tmp/list.txt
W=$(python -c "import json;print(json.load(open('jobs.json'))['width'])"); S=$(python -c "import json;print(json.load(open('jobs.json'))['samples'])"); export W S R THREADS=4
one(){ m=$1; k=$2; if [ "$m" = CLIP ]; then case "$k" in road/*) P="road5.py $R/outc 3 $S ${k#road/}";; *) P="mv.py $R/outc $W $S $k";; esac; (cd $R; timeout 5400 python $P 2>&1 | grep --line-buffered "FRAME\|FAIL\|Error" -A8 | cut -c1-900 | grep -v "INFO\|cloth\|^--"); return 0; fi; for t in 1 2; do (cd $R; timeout 1500 python make.py $R/out $W $S $m "$k" 2>&1 | grep --line-buffered "SHOT\|FAIL\|Error" -A6 | cut -c1-600 | grep -v "INFO\|cloth\|^--"); [ -f "$R/out/$k.png" ] && return 0; done; echo "MISSING $k"; }
export -f one; xargs -P 2 -L 1 bash -c 'one "$0" "$1"' < /tmp/list.txt
python - <<'PY'
import glob,os,shutil
from PIL import Image
for f in glob.glob('/home/claude/render5/out/*.png'):
    if f.endswith('.tmp.png'): continue
    k=os.path.basename(f)[:-4];Image.open(f).convert('RGB').save('share/'+k+'.webp','WEBP',quality=95,method=5);shutil.copy(f[:-4]+'.json','share/')
for f in glob.glob('/home/claude/render5/outc/*.png'):
    if '.t.png' in f or '.tmp.' in f: continue
    Image.open(f).save('share/'+os.path.basename(f)[:-4]+('.png' if Image.open(f).mode=='RGBA' else '.webp'),**({} if Image.open(f).mode=='RGBA' else dict(quality=95,method=5)))
PY
ls share | wc -l
