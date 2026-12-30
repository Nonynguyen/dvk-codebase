#!/bin/bash
# Doi cua so thu dong va agent khac nha khoa, bien dich, nhap am thanh + clip, chay bai thu. $1: thu muc anh trong kit/reports/A10
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1; K=pipeline/ue_final/ket_qua; L=pipeline/ue_final/khoa; OUT="$DVK/kit/reports/A10/$1"; mkdir -p "$OUT" $L
UE="$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe"; PJ="$DVK/game/DaoVongKiem/DaoVongKiem.uproject"; DLL=game/DaoVongKiem/Binaries/Win64/UnrealEditor-DaoVongKiem.dll
touch $L/BUILD; trap 'rm -f $DVK/pipeline/ue_final/khoa/BUILD' EXIT
dang_mo(){ ! ( exec 3>>"$DLL" ) 2>/dev/null; }          # DLL con bi tien trinh nao giu
until ! dang_mo && [ -z "$(ls $L | grep -v '^BUILD$')" ]; do
  # cua so thu con mo: nha khoa cho agent khac chay tiep
  if tasklist.exe /V /FI "IMAGENAME eq UnrealEditor.exe" 2>/dev/null | grep -q "DaoVongKiem"; then rm -f $L/BUILD; else touch $L/BUILD; fi; sleep 2; done
touch $L/BUILD; echo "bat dau $(date +%T)"
cmd /c "$DVK/pipeline/ue_build.bat" > $K/build.log 2>&1; grep -nE "error |error:|Result" $K/build.log | cut -c1-260 | head; grep -q "Result: Succeeded" $K/build.log || exit 1
chay(){ "$UE" "$PJ" -ExecutePythonScript="$DVK/pipeline/ue_final/$1.py" -unattended -nosplash -nosound -RenderOffscreen -stdout > $K/$1_ue.log 2>&1; grep -E "LOI|CANH|XONG|combo|Combo" $K/$1.log | cut -c1-240; }
[ "$(ls game/DaoVongKiem/Content/DVK/V2/Audio 2>/dev/null | wc -l)" -ge 38 ] || chay b7_am_thanh
chay b1_texture
chay b4_nhan_vat
timeout 110 "$UE" "$PJ" /Game/DVK/V2/Maps/LV_TestAnim -game -RenderOffscreen -windowed -ResX=1280 -ResY=720 -nosplash -unattended -DVKTest -DVKMode=anim -DVKOut="$OUT" -stdout > $K/test_anim_$1.log 2>&1; echo "test $? $(date +%T)"
grep -aE "DVKTEST|Am thanh|Fatal|Assert" $K/test_anim_$1.log | cut -c30-260
