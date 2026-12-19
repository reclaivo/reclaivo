#!/bin/bash
cd /tmp/vid
for v in "$@"; do
 python3 audio2.py $v >/dev/null
 N=$(python3 -c "import json;print(int(json.load(open('work/v$v/spec.json'))['dur']*30)+1)")
 rm -rf work/v$v/fr; python3 render2.py $v 0 $N 1
 ffmpeg -v error -y -framerate 30 -i work/v$v/fr/f_%05d.jpg -i work/v$v/mix.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest work/v$v.mp4
 echo done $v >> /tmp/vid/progress.txt
done
