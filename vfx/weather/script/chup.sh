#!/bin/bash
# Chụp lớp cho mockup thời tiết. Một lượt Unreal qua khoa.sh, không ghi vào map.   bash chup.sh ["thanh rung bia_rung"]
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd "$DVK"; export MSYS_NO_PATHCONV=1 PYTHONDONTWRITEBYTECODE=1; export DVK_TT_OUT="$DVK/Luu_tu_nhap/thoi_tiet"; mkdir -p "$DVK_TT_OUT"; [ -n "$1" ] && export DVK_TT_CANH="$1"
for i in 1 2 3 4 5 6; do bash pipeline/ue_final/khoa.sh lay thoi_tiet 540 && ok=1 && break; done; [ -n "$ok" ] || { echo "chua toi luot"; exit 9; }
trap 'bash "$DVK/pipeline/ue_final/khoa.sh" nha thoi_tiet' EXIT
N=$(powershell.exe -NoProfile -Command "@(Get-Process UnrealEditor,UnrealEditor-Cmd,DaoVongKiem* -EA SilentlyContinue).Count" | tr -d '\r'); [ "$N" = 0 ] || { echo "co Unreal dang mo, dung"; exit 7; }
R=$(powershell.exe -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB)" | tr -d '\r'); echo "RAM trong $R GB"; [ "$R" -ge 5 ] || exit 8
L="$DVK_TT_OUT/chup.log"; echo "bat dau $(date +%T)"
timeout 235 "$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "$DVK/game/DaoVongKiem/DaoVongKiem.uproject" /Game/DVK/V2/Maps/LV_DaoVongKiem_V2 -game -RenderOffscreen -windowed -ResX=1920 -ResY=1080 -nosplash -nosound -unattended -DVKNoAuto -DisablePlugins=XInputDevice,GameInput,GameInputWindows -ForceEnablePython -dpcvars=Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0 -ExecCmds="py $DVK/vfx/weather/script/chup_lop.py" -stdout > "$L" 2>&1; echo "thoat $? $(date +%T)"
grep -aE "DVKTT|Fatal|Assert|LogPython: Error" "$L" | sed 's/^.*DVKTT/DVKTT/' | cut -c1-600
