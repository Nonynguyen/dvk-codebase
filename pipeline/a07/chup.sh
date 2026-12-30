#!/bin/bash
# chup.sh <kế hoạch.json> [tên script=trong_game.py]: một lượt UE -game không cửa sổ, có khóa a03. Xem pipeline/QUY_TAC_CHUNG.md
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1 DVK_KE_HOACH="$DVK/$1"
UE="$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe"; PJ="$DVK/game/DaoVongKiem/DaoVongKiem.uproject"
cua_so() { powershell.exe -NoProfile -Command "if (Get-CimInstance Win32_Process -Filter \"Name='UnrealEditor.exe'\" | ? { \$_.CommandLine -match 'DaoVongKiem' }) { exit 0 } else { exit 1 }"; }
trap 'bash $DVK/pipeline/ue_final/khoa.sh nha a03' EXIT
co=0; for i in $(seq 1 8); do bash pipeline/ue_final/khoa.sh lay a03 540 || continue; if cua_so || tasklist.exe | grep -q "UnrealEditor-Cmd"; then echo "UE dang mo, nha khoa"; bash pipeline/ue_final/khoa.sh nha a03; sleep 30; else co=1; break; fi; done
[ $co = 1 ] || exit 9
timeout 200 "$UE" "$PJ" /Game/DVK/V2/Maps/LV_DaoVongKiem_V2 -game -RenderOffscreen -windowed -ResX=1280 -ResY=720 -nosplash -nosound -unattended -DisablePlugins=XInputDevice,GameInput,GameInputWindows -ForceEnablePython -dpcvars=Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0 -ExecCmds="py $DVK/pipeline/ue_final/${2:-trong_game.py}" -stdout > pipeline/ue_final/ket_qua/a07_chup.log 2>&1; echo "thoat $? $(date +%T)"
grep -aE "DVKCHUP|Fatal|Assert|LogPython: Error" pipeline/ue_final/ket_qua/a07_chup.log | sed 's/^.*DVKCHUP/DVKCHUP/' | cut -c1-300
