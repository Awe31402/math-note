#!/bin/bash
# usage: grab_frames.sh NN sec [sec ...]   -> _work/img/NN/<sec>.jpg
W=$(cd "$(dirname "$0")/.." && pwd)
N=$1; shift
ID=$(awk -F'|' -v n="$N" '$1==n{print $2}' "$W/lectures.txt")
mkdir -p "$W/img/$N"
U=$(yt-dlp --no-update -g -f "bv*[vcodec^=avc1][protocol^=m3u8][height<=720]" "https://youtu.be/$ID" 2>/dev/null)
cd /tmp && python3 "$W/scripts/grab.py" "$U" "$W/img/$N" "$@" 2>&1 | grep -E "True|False" | tr '\n' ' '
