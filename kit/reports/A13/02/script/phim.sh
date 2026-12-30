#!/bin/bash
# phim.sh <che do quay|theo|do> <thu muc ra> <map> <giay toi da> [co UE them...]; PHIM=1 thi quay phim 30 khung/s roi ghep mp4 $TEN
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
R="$DVK/Luu_tu_nhap/tam/rig"; export DVK_Q=$1 DVK_Q_RA="$DVK/$2"; M=$3; S=$4; shift 4; mkdir -p "$DVK/$(echo "$DVK_Q_RA" | sed 's#$DVK/##')"
SS=$DVK/game/DaoVongKiem/Saved/Screenshots; F=(); [ -n "$PHIM" ] && F=(-benchmark -fps=30 -dumpmovie); export MOC="$R/k/moc_$TEN"; touch "$MOC"; D="$R/k/khung_$TEN"
# don khung hinh sang thu muc rieng TRUOC khi nha khoa, vi quay_phim.sh cua nguoi khac xoa MovieFrame*
[ -n "$PHIM" ] && { mkdir -p "$D"; rm -f "$D"/MovieFrame*; export SAU='find "'$SS'" -name "MovieFrame*" -newer "'$MOC'" -exec mv -t "'$D'" {} +'; }
bash "$R/k/ue2.sh" ${KHOA:-a13} $S "$R/k/ue_$DVK_Q.log" $M -game -windowed -ResX=${RX:-1280} -ResY=${RY:-720} -ForceRes -DisablePlugins=XInputDevice,GameInput,GameInputWindows -ForceEnablePython -dpcvars=Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0 "${F[@]}" -ExecCmds="py $DVK/kit/reports/A13/02/script/quay.py" "$@"
grep -aE "DVKQ|DVKTEST (DI|CHAY|LOI)|Toc co xuong|Fatal|LogPython: Error" "$R/k/ue_$DVK_Q.log" | sed 's/^.*\(DVKQ\|DVKTEST\|Toc co\)/\1/' | cut -c1-300 | head -40
if [ -n "$PHIM" ]; then n=$(ls "$D" | wc -l); echo "khung $n"; F=$(ls "$D" | grep "MovieFrame[0-9]" | head -1); [ -n "$F" ] && ffmpeg -y -loglevel error -framerate 30 -start_number $((10#$(echo "$F" | grep -oE '[0-9]+'))) -i "$(cygpath -m "$D")/MovieFrame%05d.${F##*.}" -c:v libx264 -crf 19 -pix_fmt yuv420p "$DVK_Q_RA/$TEN.mp4" && ls -l "$DVK_Q_RA/$TEN.mp4"; fi
