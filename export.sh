#!/usr/bin/env bash
set -euo pipefail
src=$(realpath "$1")
out=$(realpath -m "$2")
cd "$(dirname "$0")"
py=${PYTHON:-../video-env/bin/python}
"$py" design.py
placement=$("$py" icons.py placement)
"$py" icons.py | ffmpeg -v error -n -threads 4 -i "$src" -f rawvideo -pix_fmt rgba -s 860x270 -r 30 -i - -i notes.wav -filter_complex_threads 3 -filter_complex "[0:v]scale=1080:1920:flags=bicubic,ass=motion.ass[v];[v][1:v]overlay=110:'$placement':shortest=1[o];[0:a][2:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.97:level=false:latency=1[a]" -map '[o]' -map '[a]' -c:v libx264 -preset veryfast -threads 4 -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 192k -movflags +faststart -progress progress.log "$out"
