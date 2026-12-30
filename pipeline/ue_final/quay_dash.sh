#!/bin/bash
# Bai thu luot ne: do so lieu va quay phim cung mot luot. quay_dash.sh <ten> <goc camera so voi lung> [fps=30]
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1; N=$1; Y=${2:-0}; FPS=${3:-30}; O="$DVK/kit/reports/DASH"; P="$DVK/game/DaoVongKiem"; S="$P/Saved/Screenshots/WindowsEditor"; mkdir -p "$O" "$S"
until bash pipeline/ue_final/khoa.sh lay quay_dash 100; do :; done; trap 'bash pipeline/ue_final/khoa.sh nha quay_dash' EXIT
rm -f "$S"/MovieFrame*
timeout 200 "$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "$P/DaoVongKiem.uproject" /Game/DVK/V2/Maps/LV_TestAnim -game -RenderOffscreen -windowed -ResX=1280 -ResY=720 -nosplash -nosound -unattended -Deterministic -fps=$FPS -dumpmovie -DisablePlugins=XInputDevice,GameInput,GameInputWindows -dpcvars=Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0 -DVKTest -DVKMode=dash -DVKYaw=$Y -DVKOut="$O/$N" -stdout > "$O/$N.log" 2>&1; echo "thoat $? $(date +%T)"
K="$P/Saved/Dash_$N"; mkdir -p "$K"; find "$S" -maxdepth 1 -name 'MovieFrame*' -exec mv -t "$K" {} +
bash pipeline/ue_final/khoa.sh nha quay_dash; trap - EXIT; F=$(ls "$K" | grep -E '^MovieFrame[0-9]+' | head -1); echo "khung: $(ls "$K" | wc -l)"
[ -n "$F" ] && ffmpeg -y -loglevel error -framerate $FPS -start_number $((10#$(echo "$F" | grep -oE '[0-9]+' | head -1))) -i "$K/MovieFrame%05d.${F##*.}" -c:v libx264 -crf 18 -pix_fmt yuv420p "$O/$N.mp4" && rm -f "$K"/MovieFrame* && rmdir "$K"
grep -aE "DASH|TAY |CHEM noi|Luot ne|Thieu AS_Dash|Fatal|Assert|TIMEOUT" "$O/$N.log" | sed 's/^.*Display: //' | cut -c1-230
