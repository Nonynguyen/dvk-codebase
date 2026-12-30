#!/bin/bash
# Ghep video chuoi danh thuong: ghep_light.sh <v4> <ten ra>. Tieng lay tu ban quay 30 fps Light_v1
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK/kit/reports/FX_HEAVY; V=$1; R=$2; t=_t$$; E="-c:v libx264 -crf 15 -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000"
for n in sau ben; do ffmpeg -v error -y -framerate 60 -start_number 383 -i Light_${V}_$n/khung/MovieFrame%05d.png -ss 6.42 -i Light_v1_$n/am_tong.wav -t 4.4 -map 0:v -map 1:a $E ${t}_$n.mp4 &
ffmpeg -v error -y -framerate 15 -start_number 412 -i Light_${V}_$n/khung/MovieFrame%05d.png -f lavfi -i anullsrc=r=48000:cl=stereo -t 10 -r 60 $E ${t}_c$n.mp4 & done; wait
printf "file ${t}_sau.mp4\nfile ${t}_ben.mp4\nfile ${t}_cben.mp4\nfile ${t}_csau.mp4\n" > $t.txt; ffmpeg -v error -y -f concat -safe 0 -i $t.txt -c copy $R.mp4; rm -f $t.txt ${t}_*.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 $R.mp4
