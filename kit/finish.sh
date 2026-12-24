#!/bin/bash
# STORY_DIR=stories/x bash kit/finish.sh NAME  -> $STORY_DIR/NAME.mp4 and check.jpg (after render full + mix)
set -e
cd "$STORY_DIR"; n=$(python3 -c "import json;print(max(l['scene'] for l in json.load(open('t.json'))['lines']))")
rm -f l.txt; for i in $(seq 0 $n); do echo "file s$i.mp4" >> l.txt; done
ffmpeg -y -v error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 24 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$1.mp4"
ffprobe -v error -show_entries format=duration,size -of compact "$1.mp4"
ffmpeg -y -v error -i "$1.mp4" -vf "fps=1/3.6,scale=300:-1,tile=8x2" -frames:v 1 check.jpg
