#!/bin/bash
# A23: dong goi ban Windows. Mot lenh cho ca chuoi:
#   bash pipeline/dong_goi/dong_goi.sh [Development|Shipping] [build_id]
# LUOT=1 chi sua cau hinh va bien dich | LUOT=2 chi cook va dong goi | bo trong: ca hai
# Bien: COOK_SACH=1 cook lai tu dau (mac dinh cook tang dan) | BO_COOK=1 dung lai ban cook truoc | CHO=giay xep hang toi da (3600)
# Ra: Build/<build_id>/Windows, Build/<build_id>/build_manifest.json, Build/<build_id>/log/
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
export MSYS_NO_PATHCONV=1 PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1
# KHO=1: chay kho, khong khoa, khong ghi cau hinh, khong goi UBT/UAT
source $DVK/pipeline/dong_goi/hang_doi.sh; cd $G; DG=$DVK/pipeline/dong_goi; W=$DVK
CH=${1:-Development}; ID=${2:-dvk_$(date +%Y%m%d_%H%M)_$(echo $CH | cut -c1-4 | tr A-Z a-z)}; B=$G/Build/$ID; PJ=$W/game/DaoVongKiem
[ -e $B ] && { echo "DA CO $B, khong ghi de"; exit 2; }
T=$(df -BG --output=avail "$G" | tail -1 | tr -dc 0-9); [ "$T" -ge 12 ] || { echo "O DIA CON $T GB, DUNG"; exit 8; }
[ "$LUOT" = 1 ] || [ "$KHO" = 1 ] || [ -e $G/pipeline/dong_goi/DUOC_COOK ] || { echo "CHUA DUOC COOK: cho tep pipeline/dong_goi/DUOC_COOK"; exit 4; }
mkdir -p $B/log; L=$B/log; CO=""; tra() { [ -n "$CO" ] && bash $KHOA nha dong_goi; CO=""; }; trap "tra; rmdir $L $B 2>/dev/null" EXIT   # thu muc rong thi don
lay() { xep_hang dong_goi ${CHO:-3600} 1 && CO=1 || { echo "KHONG LAY DUOC KHOA"; exit 9; }; }
gio() { date +%s; }; GHI=--ghi
if [ "$KHO" = 1 ]; then lay() { :; }; GHI=; cmd() { echo "[kho] cmd $*" >&2; echo "BUILD SUCCESSFUL"; }; fi
# --- Luot 1: cau hinh va bien dich ban game (ngan)
t0=0; t1=0
if [ "$LUOT" != 2 ]; then lay; t0=$(gio)
python $DG/cau_hinh.py $GHI || exit 1
cmd /c "$DVK/pipeline/dong_goi/ubt_game.bat" $CH > $L/bien_dich.log 2>&1; r=$?; t1=$(gio); echo "bien dich ma $r, $((t1-t0)) s"
[ $r = 0 ] || { grep -nE "error|Error" $L/bien_dich.log | cut -c1-300 | head -20; exit 1; }
[ "$LUOT" = 1 ] && { tra; mkdir -p $DG/log; mv $L/bien_dich.log $DG/log/bien_dich_$CH.log; rmdir $L $B; echo "XONG LUOT 1"; exit 0; }; fi
# --- Luot 2: cook, stage, luu tru (dai)
[ -n "$CO" ] || lay; t2=$(gio)      # chay ca hai luot thi giu khoa lien, tranh C++ doi xen giua
DLL=game/DaoVongKiem/Binaries/Win64/UnrealEditor-DaoVongKiem.dll; [ -f $DLL ] || { echo "CHUA CO DLL EDITOR, cook khong chay duoc"; exit 1; }
MOI=$(find game/DaoVongKiem/Source -name "*.cpp" -newer $DLL -o -name "*.h" -newer $DLL | head -3); [ -z "$MOI" ] || echo "CANH BAO: nguon moi hon DLL editor: $MOI"
python $DG/ban_ke.py van_tay $W/Build/$ID/log/van_tay.json
C="-cook -cookincremental"; [ "$COOK_SACH" = 1 ] && C="-cook -clean"; [ "$BO_COOK" = 1 ] && C="-skipcook"
cmd /c "$DVK/pipeline/dong_goi/uat.bat" BuildCookRun -project=$PJ/DaoVongKiem.uproject -noP4 -utf8output -unattended -platform=Win64 -clientconfig=$CH -skipbuild -skipbuildeditor $C -stage -pak -iostore -compressed -prereqs -nodebuginfo -package -archive -archivedirectory=$W/Build/$ID > $L/dong_goi.log 2>&1; r=$?; t3=$(gio)
tra; echo "cook va dong goi ma $r, $((t3-t2)) s"
grep -aE "LogCook.*(Error|Warning)|: Error:|Fatal|BUILD (SUCCESSFUL|FAILED)|AutomationTool exiting|Packages Cooked|FULL COOK|INCREMENTAL" $L/dong_goi.log | cut -c1-300 | sort | uniq -c | sort -rn | head -40
[ $r = 0 ] || exit 1
python $DG/ban_ke.py viet $W/Build/$ID $CH $((t1-t0)) $((t3-t2)) && echo $ID > $G/Build/MOI_NHAT.txt && echo "XONG $B"
