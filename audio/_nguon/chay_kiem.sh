#!/bin/bash
# GIU=1: người gọi đã giữ khóa.
# Một lượt game có ghi âm. chay_kiem.sh <tên lượt> <giây tối đa> <tham số game...>
# Mặc định dựng ngoài tuyến: -Deterministic -fps=30 -DeterministicAudio (-benchmark làm engine tắt hẳn âm; âm theo đúng khung hình, không phát ra loa). THUC=1: thời gian thực, thiết bị âm thật. PHIM=1: thêm chuỗi ảnh và ghép mp4 có tiếng.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1; N=$1; T=$2; shift 2; [ "$T" -le 225 ] || T=225
P="$DVK/game/DaoVongKiem"; O="$DVK/kit/reports/A22/02/$N"; S="$P/Saved/Screenshots/WindowsEditor"; mkdir -p "$O"
C=(-Deterministic -fps=30 -DeterministicAudio); [ "$THUC" = 1 ] && C=("-ini:Engine:[Audio]:UnfocusedVolumeMultiplier=1.0")
TH=-DVKTest; [ "$KHONG_THU" = 1 ] && TH=; RX=640; RY=360; [ "$PHIM" = 1 ] && { C+=(-dumpmovie); RX=1280; RY=720; }
ok=0; [ "$GIU" = 1 ] && ok=1; [ $ok = 1 ] || for i in 1 2 3 4 5 6; do bash pipeline/ue_final/khoa.sh lay a22 540 && { ok=1; break; }; done; [ $ok = 1 ] || { echo "HET GIO CHO KHOA"; exit 9; }
[ "$GIU" = 1 ] || trap 'bash $DVK/pipeline/ue_final/khoa.sh nha a22' EXIT
W=$(powershell.exe -NoProfile -Command "@(Get-Process UnrealEditor,UnrealEditor-Cmd,DaoVongKiem* -EA SilentlyContinue | Where-Object { \$_.Id -ne 27568 -and \$_.MainWindowTitle -like '*DaoVongKiem*' }).Count" | tr -d '\r'); [ "$W" = 0 ] || { echo "CO CUA SO GAME DANG MO, DUNG"; exit 7; }
[ "$PHIM" = 1 ] && { mkdir -p "$S"; rm -f "$S"/MovieFrame*; }
rm -f "$O"/am_*; date +%T
timeout $T "$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "$P/DaoVongKiem.uproject" /Game/DVK/V2/Maps/LV_DaoVongKiem_V2 -game -RenderOffscreen -windowed -ResX=$RX -ResY=$RY -nosplash -unattended "${C[@]}" -DisablePlugins=XInputDevice,GameInput,GameInputWindows -dpcvars=Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0 $TH -DVKRecord -DVKOut="$O" "$@" -stdout > "$O/ue.log" 2>&1; echo "thoat $? $(date +%T)"
if [ "$PHIM" = 1 ]; then D="$O/khung_hinh"; rm -rf "$D"; mkdir -p "$D"; mv "$S"/MovieFrame* "$D"/; echo "$(ls "$D" | wc -l) khung hinh"; fi
[ "$GIU" = 1 ] || bash pipeline/ue_final/khoa.sh nha a22
grep -aE "DVKTEST (AM|GHI|KET|THAT|LOI|TONG|Pawn)|Am thanh|Fatal|Assert|muted" "$O/ue.log" | sed 's/^.*Display: //' | cut -c1-260; ls -l "$O"
