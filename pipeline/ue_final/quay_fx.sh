#!/bin/bash
# THEM="-DVKLight -DVKNhat=4": quay chuoi danh thuong. Mac dinh: quay mot cu chem manh co HeavyFX, kem tieng. quay_fx.sh <ten> <goc camera> [test|<moc dao 1-18>] [fps=30]. KHONG_FX=1: ban doi chung
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1; N=$1; Y=$2; W=${3:-test}; FPS=${4:-30}; O="$DVK/kit/reports/FX_HEAVY/$N"; P="$DVK/game/DaoVongKiem"; S="$P/Saved/Screenshots/WindowsEditor"; mkdir -p "$O" "$S"
P=${DVK_PJ:-$P}; S="$P/Saved/Screenshots/WindowsEditor"; mkdir -p "$S"
MAP=LV_TestAnim; X=(); [ "$W" != test ] && { MAP=LV_DaoVongKiem_V2; X=(-DVKFrom=$W); }; [ "$KHONG_FX" = 1 ] && X+=(-DVKKhongFX) || X+=(-DVKHeavyFX)
until bash pipeline/ue_final/khoa.sh lay quay_fx 600; do :; done; trap 'bash pipeline/ue_final/khoa.sh nha quay_fx' EXIT
rm -f "$S"/MovieFrame*
timeout ${GIAY:-200} "$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "$P/DaoVongKiem.uproject" /Game/DVK/V2/Maps/$MAP -game -RenderOffscreen -windowed -ResX=${RX:-1280} -ResY=${RY:-720} -nosplash -unattended -Deterministic -fps=$FPS -DeterministicAudio -dumpmovie -DisablePlugins=XInputDevice,GameInput,GameInputWindows -dpcvars=${CV:+$CV,}Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0 -DVKTest -DVKMode=fx -DVKYaw=$Y $THEM -DVKRecord -DVKOut="$O" "${X[@]}" -stdout > "$O/log.txt" 2>&1; echo "thoat $? $(date +%T)"
rm -rf "$O/khung"; mkdir -p "$O/khung"; find "$S" -maxdepth 1 -name 'MovieFrame*' -exec mv -t "$O/khung" {} +; ls "$O/khung" | wc -l
grep -aE "HeavyFX|LightFX|Dong tac|Fatal|Assert|Error:|GHI AM" "$O/log.txt" | sed 's/^\[[^]]*\]//' | cut -c1-240 | head -18
