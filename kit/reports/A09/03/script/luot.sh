#!/bin/bash
# Mot luot giu khoa a10, duoi 4 phut. luot.sh chup <thu muc ra>  |  luot.sh nhap
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1 PYTHONDONTWRITEBYTECODE=1; U=kit/reports/A09/03/ue; UE="$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe"; PJ="$DVK/game/DaoVongKiem/DaoVongKiem.uproject"; SC=$DVK/kit/reports/A09/03/script
until bash pipeline/ue_final/khoa.sh lay a10 540; do :; done; trap 'bash $DVK/pipeline/ue_final/khoa.sh nha a10' EXIT
n=$(powershell.exe -NoProfile -Command "@(Get-Process UnrealEditor,UnrealEditor-Cmd,DaoVongKiem* -EA SilentlyContinue | Where-Object { \$_.Id -ne 27568 }).Count" | tr -d '\r'); [ "$n" = 0 ] || { echo "CO UE KHAC DANG CHAY ($n), DUNG"; exit 7; }
for v in "$@"; do case $v in
 nhap) A=models/nhan-vat/fbx; [ -f $A/Anim_v3_vay/sao_luu/AS_Jump.fbx ] || exit 5; cp $A/Anim_v3_vay/AS_{SlashHeavy,Jump}.fbx $A/V3/Anim/; timeout 170 "$UE" "$PJ" -ExecutePythonScript="$SC/nhap_vay.py" -unattended -nosplash -nosound -RenderOffscreen -stdout > $U/nhap.log 2>&1; echo "nhap thoat $? $(date +%T)"; grep -aE "DVKVAY|LogPython: Error" $U/nhap.log | cut -c1-700; cat pipeline/ue_final/ket_qua/b4_nhan_vat.log | grep -E "LOI|CANH|clip|XONG";;
 *) export DVK_RA="$DVK/$U/$v"; timeout 165 "$UE" "$PJ" /Game/DVK/V2/Maps/LV_TestAnim -game -RenderOffscreen -windowed -ResX=960 -ResY=720 -nosplash -nosound -unattended -DisablePlugins=XInputDevice,GameInput,GameInputWindows -ForceEnablePython -dpcvars=Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0 -ExecCmds="py $SC/chup_vay.py" -stdout > $U/chup_$v.log 2>&1; echo "chup thoat $? $(date +%T)"; grep -aE "DVKVAY|Bo nhan vat|Fatal|Assert|LogPython: Error" $U/chup_$v.log | sed 's/^.*Warning: //' | cut -c1-300;;
esac; done
