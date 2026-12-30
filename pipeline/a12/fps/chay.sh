#!/bin/bash
# chay.sh kh <ke_hoach.json> | di <thu muc ra> <tu> <den> [JSON {lenh, nhom}]. Mot luot UE 1080p co khoa a12, kem ghi tai may.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1; UF=pipeline/ue_final; R=$DVK; L=pipeline/a12/fps/log; mkdir -p $L
UE="$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe"
bash $UF/khoa.sh lay a12 ${CHO:-540} || exit 9; trap 'bash $DVK/pipeline/ue_final/khoa.sh nha a12' EXIT
if powershell.exe -NoProfile -Command "Get-Process UnrealEditor,DaoVongKiem* -EA SilentlyContinue | ? {\$_.MainWindowTitle -match 'DaoVongKiem' -or \$_.Name -match 'DaoVongKiem'} | select -Expand Id" | grep -q '[0-9]' || tasklist.exe /FI "IMAGENAME eq UnrealEditor-Cmd.exe" 2>/dev/null | grep -q UnrealEditor-Cmd; then echo "UE KHAC DANG MO, DUNG"; exit 7; fi
echo "bat dau $(date +%T)"; X=()
if [ "$1" = di ]; then O="$R/$2"; mkdir -p "$2"; n=$(basename $2); echo "{\"ghi_tuyen\":true,\"ten\":\"$n\",\"ra\":\"$O\",\"ap\":${5:-{\}}}" > pipeline/a12/fps/kh_$n.json; KH=$R/pipeline/a12/fps/kh_$n.json; X=(-DVKTest -DVKMode=doan "-DVKOut=$O" -DVKFrom=$3 -DVKTo=$4)
else n=$(basename $2 .json); KH=$R/$2; fi
python pipeline/a12/fps/tai.py $L/tai_$n.csv 225 & TP=$!; touch $L/moc_$n
DVK_KE_HOACH="$KH" timeout 230 "$UE" "$R/game/DaoVongKiem/DaoVongKiem.uproject" /Game/DVK/V2/Maps/LV_DaoVongKiem_V2 -game -RenderOffscreen -windowed -ResX=1920 -ResY=1080 -nosplash -nosound -unattended -DisablePlugins=XInputDevice,GameInput,GameInputWindows -ForceEnablePython -dpcvars=Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0 "${X[@]}" "-ExecCmds=py $R/pipeline/a12/fps/do_game.py" -stdout > $L/$n.log 2>&1; echo "thoat $? $(date +%T)"; kill $TP 2>/dev/null
grep -aE "DVKFPS|DVKTEST|Fatal|LogPython: Error|overflow" $L/$n.log | sed -E 's/^.*(DVKFPS|DVKTEST)/\1/' | cut -c1-${RONG:-420}
