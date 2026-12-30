#!/bin/bash
# ue.sh chup <ke_hoach.json> [giay] | py <script.py>. Mot luot UE co khoa chung (khoa.sh, ten a12).
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1; UF=pipeline/ue_final; K=pipeline/a12/log; mkdir -p $K
UE="$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe"; PJ="$DVK/game/DaoVongKiem/DaoVongKiem.uproject"
[ -n "$GIU_KHOA" ] || { bash $UF/khoa.sh lay a12 ${CHO:-540} || exit 9; trap 'bash $DVK/pipeline/ue_final/khoa.sh nha a12' EXIT; }
if powershell.exe -NoProfile -Command "Get-Process UnrealEditor -EA SilentlyContinue | ? {\$_.MainWindowTitle -match 'DaoVongKiem'} | select -Expand Id" | grep -q '[0-9]' || tasklist.exe /FI "IMAGENAME eq UnrealEditor-Cmd.exe" 2>/dev/null | grep -q UnrealEditor-Cmd; then echo "CUA SO DU AN HOAC UE KHAC DANG MO, DUNG"; exit 7; fi
echo "bat dau $(date +%T)"
if [ "$1" = py ]; then timeout 230 "$UE" "$PJ" -ExecutePythonScript="$2" -unattended -nosplash -nosound -RenderOffscreen -stdout > $K/$(basename $2 .py).log 2>&1; echo "thoat $? $(date +%T)"; grep -aE "A12|DVKV2|LogPython: Error|Fatal" $K/$(basename $2 .py).log | cut -c1-300 | tail -40
else export DVK_KE_HOACH="$2"; n=$(basename $2 .json); timeout ${3:-220} "$UE" "$PJ" /Game/DVK/V2/Maps/${DVK_TEN_MAP:-LV_DaoVongKiem_V2} -game -RenderOffscreen -windowed -ResX=${RX:-1400} -ResY=${RY:-1400} -nosplash -nosound -unattended ${THEM:+"$THEM"} -DisablePlugins=XInputDevice,GameInput,GameInputWindows -ForceEnablePython -dpcvars=Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0 -ExecCmds="py $DVK/pipeline/a12/chup_nhan_vat.py" -stdout > $K/$n.log 2>&1; echo "thoat $? $(date +%T)"; grep -aE "DVKCHUP|Fatal|LogPython: Error" $K/$n.log | sed 's/^.*DVKCHUP/DVKCHUP/' | cut -c1-500; fi
