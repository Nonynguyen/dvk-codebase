#!/bin/bash
# bang_fx.sh <ten> [so khung truoc dinh=14] [so khung=24]: bang anh quanh dinh don
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK/kit/reports/FX_HEAVY/$1 || exit 1
P=$(grep -a "HeavyFX dinh: khung" log.txt | head -1 | grep -oE "khung [0-9]+" | cut -d' ' -f2); [ -z "$P" ] && P=${DINH:-241}; A=$((P-${2:-14})); N=${3:-24}
ffmpeg -v error -y -start_number $A -i khung/MovieFrame%05d.png -vf "trim=end_frame=$N,scale=640:-1,drawtext=fontfile='C\:/Windows/Fonts/arial.ttf':text='%{eif\:n-($P-$A)\:d}':x=8:y=8:fontsize=30:fontcolor=yellow,tile=4x$((N/4))" -frames:v 1 -update 1 bang.png; echo "dinh $P"
