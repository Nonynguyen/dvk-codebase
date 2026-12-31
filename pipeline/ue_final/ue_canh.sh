#!/bin/bash
# ue_canh.sh chup <ke_hoach.json> [giay]: chay trong_game.py. THEM="-co them" de them tham so
# Mot luot UE cho phan canh, co khoa.  ue_canh.sh py b3_luoi [bien=gia_tri...]   |   ue_canh.sh game <che do> <thu muc anh> <giay toi da> [co them...]
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1; K=pipeline/ue_final/ket_qua; PYTHONDONTWRITEBYTECODE=1; export PYTHONDONTWRITEBYTECODE
UE="$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe"; PJ="${DVK_TEP_PJ:-$DVK/game/DaoVongKiem/DaoVongKiem.uproject}"
cua_so() { powershell.exe -NoProfile -Command "@(Get-Process UnrealEditor,UnrealEditor-Cmd,DaoVongKiem* -EA SilentlyContinue | Where-Object { \$_.Id -ne 27568 -and \$_.MainWindowTitle -like '*DaoVongKiem*' }).Count" | tr -d '\r'; }
if [ -n "$KHOA_SAN" ]; then ok=1; else ok=0; for i in $(seq 1 ${CHO:-8}); do bash pipeline/ue_final/khoa.sh lay canh 540 && { ok=1; break; }; done; [ $ok = 1 ] || { echo "HET GIO CHO KHOA"; exit 9; }; fi
[ -n "$KHOA_SAN" ] || trap 'bash $DVK/pipeline/ue_final/khoa.sh nha canh' EXIT
[ "$(cua_so)" = 0 ] || { echo "CO CUA SO GAME DANG MO, DUNG"; exit 7; }
R=$(powershell.exe -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB)" | tr -d '\r'); echo "RAM trong $R GB, $(date +%T)"; echo "GPU truoc khi chay: $(nvidia-smi --query-gpu=utilization.gpu,memory.used,clocks.sm --format=csv,noheader)"; [ "$R" -ge 5 ] || { echo "RAM DUOI 5 GB, DUNG"; exit 8; }
if [ "$1" = py ]; then n=$2; shift 2; for v in "$@"; do export "$v"; done; rm -f $K/$n.OK
  "$UE" "$PJ" -ExecutePythonScript="$DVK/pipeline/ue_final/$n.py" -unattended -nosplash -nosound -RenderOffscreen -stdout > $K/${n}_ue.log 2>&1; echo "thoat $? $(date +%T)"; [ -f $K/$n.log ] && tail -1 $K/$n.log
elif [ "$1" = chup ]; then export DVK_KE_HOACH="$2"; t=${3:-170}
  timeout $t "$UE" "$PJ" ${DVK_MAP:-/Game/DVK/V2/Maps/LV_DaoVongKiem_V2} -game -RenderOffscreen -windowed -ResX=${RX:-1280} -ResY=${RY:-720} -nosplash -nosound -unattended -DisablePlugins=XInputDevice,GameInput,GameInputWindows -ForceEnablePython -csvGpuStats $THEM -dpcvars=Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0 -ExecCmds="py $DVK/pipeline/ue_final/trong_game.py" -stdout > $K/game_chup.log 2>&1; echo "thoat $? $(date +%T)"
  grep -aE "DVKCHUP|Fatal|Assert|LogPython: Error" $K/game_chup.log | sed 's/^.*DVKCHUP/DVKCHUP/' | cut -c1-400
else m=$2; O="$DVK/$3"; t=$4; shift 4; mkdir -p "$O"
  timeout $t "$UE" "$PJ" ${DVK_MAP:-/Game/DVK/V2/Maps/LV_DaoVongKiem_V2} -game -RenderOffscreen -windowed -ResX=${RX:-1280} -ResY=${RY:-720} -nosplash -nosound -unattended -DisablePlugins=XInputDevice,GameInput,GameInputWindows -dpcvars=${CV:+$CV,}Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0 -DVKTest -DVKMode=$m -DVKOut="$O" "$@" -stdout > $K/game_$m.log 2>&1; echo "thoat $? $(date +%T)"
  grep -aE "DVKTEST|Bo nhan vat|Fatal|Assert" $K/game_$m.log | sed 's/^.*Display: //' | cut -c1-230; fi
