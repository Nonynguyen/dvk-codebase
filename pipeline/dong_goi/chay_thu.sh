#!/bin/bash
# A23 buoc 5: mo ban dong goi hai lan tu ban chep sach, roi kiem log.  [ID=<build_id>] [CUA_SO=" "] bash chay_thu.sh [thu muc bao cao]
# Lan 1: khoi dong lan dau, chup o khung 2, 30, 120, 300, 900. Lan 2: mo lai, them nam goc cua DVKMode=shots.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
source $DVK/pipeline/dong_goi/hang_doi.sh; source $G/pipeline/dong_goi/game.sh; cd $G
R=${1:-kit/reports/A23/01}; O=$W/$R; mkdir -p $R/lan1 $R/lan2; chep_sach || exit 1; lay
SC="$NAY/Windows/DaoVongKiem/Saved/Screenshots"; rm -rf "$NAY/Windows/DaoVongKiem/Saved"
echo "nen: $(tai_nen | tr '\n' ' ')" | tee $R/tai_nen.txt
echo "== lan 1"; powershell.exe -NoProfile -ExecutionPolicy Bypass -File $DG/nghe_cong.ps1 "*chay_thu*$ID*" 170 $O/cong_nghe.txt & 
choi 150 $O/lan1/game.log -csvGpuStats -csvCaptureFrames=1500 -ExitAfterCsvProfiling -csvExecCmds="2:Shot,30:Shot,120:Shot,121:getall DVKKnight Name,122:getall StaticMeshComponent StaticMesh,300:Shot,301:r.Shadow.Virtual.ResolutionLodBiasDirectional,302:sg.ShadowQuality,900:Shot"
wait; cat $R/cong_nghe.txt; cp "$SC"/*/*.png $R/lan1/ 2>/dev/null; cp "$NAY/Windows/DaoVongKiem/Saved/Profiling/CSV/"*.csv $R/lan1/khoi_dong.csv 2>/dev/null
sleep 2; echo "== lan 2"; choi 150 $O/lan2/game.log -DVKTest -DVKMode=shots -DVKOut=$O/lan2 -ExecCmds="getall DVKKnight Name,getall StaticMeshComponent StaticMesh"
tra; sleep 3; lay; mkdir -p $R/dieu_khien $R/phim_F
echo "== combo, chong kiem (D-pad), chem manh, nhay, Esc"; choi 200 $O/dieu_khien/game.log -DVKTest -DVKMode=anim -DVKOut=$O/dieu_khien; tra; sleep 3; lay; rm -rf "$SC"
echo "== phim F trong DVKMode=clip, chup moi 45 khung"; choi 120 $O/phim_F/game.log -DVKTest -DVKMode=clip -DVKOut=$O/phim_F -csvCaptureFrames=30000 -csvExecCmds="r45:Shot"; cp "$SC"/*/*.png $R/phim_F/ 2>/dev/null
tra; sleep 3; lay; mkdir -p $R/may_quay; echo "== may quay tung khung, DVKMode=clip"; choi 120 $O/may_quay/game.log -DVKTest -DVKMode=clip -DVKOut=$O/may_quay -csvCaptureFrames=30000 -csvExecCmds="r1:getall SpringArmComponent TargetOffset,r1:getall PlayerCameraManager CameraCachePrivate"
tra; python $DG/kiem_may_quay.py $R/may_quay/game.log | tee $R/may_quay.txt; python $DG/kiem_dieu_khien.py $R/dieu_khien $R/phim_F | tee $R/kiem_dieu_khien.txt; python $DG/kiem_plugin.py ban $W/Build/$ID | tee $R/kiem_plugin.txt; python $DG/kiem_log.py $R/lan1/game.log $R/lan2/game.log $R/dieu_khien/game.log $R/phim_F/game.log --rieng | tee $R/kiem_log.txt; python $DG/chuan_hoa_csv.py khoi_dong $R/lan1/khoi_dong.csv | tee $R/khoi_dong_giat.txt
