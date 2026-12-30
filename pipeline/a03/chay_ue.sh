#!/bin/bash
# Một lượt UE cho A03, có khóa khoa/a03.  chay_ue.sh 1 | chay_ue.sh 2.  Cấu hình editor ghi vào Saved_a03 riêng; xóa tay khi không cần. Bước 3 chạy với UNAT= PH=True
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1 A03_BUOC=$1; LOG=kit/reports/A03/$([ $1 = 4 ] && echo 03 || echo 02)/log; mkdir -p $LOG
UE="$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe"; PJ="$DVK/game/DaoVongKiem/DaoVongKiem.uproject"
cua_so() { powershell.exe -NoProfile -Command "if (Get-CimInstance Win32_Process -Filter \"Name='UnrealEditor.exe'\" | ? { \$_.CommandLine -match 'DaoVongKiem' }) { exit 0 } else { exit 1 }"; }   # game hoặc editor của dự án đang mở
trap 'bash $DVK/pipeline/ue_final/khoa.sh nha a03' EXIT
co=0; for i in $(seq 1 ${LAN:-6}); do bash pipeline/ue_final/khoa.sh lay a03 540 || continue; if cua_so || tasklist.exe | grep -q "UnrealEditor-Cmd"; then echo "UE dang mo, nha khoa, doi 30 s"; bash pipeline/ue_final/khoa.sh nha a03; sleep 30; else co=1; break; fi; done
[ $co = 1 ] || { echo "HET GIO CHO KHOA"; exit 9; }
echo "chay $(date +%T)"; TD=False
if [ $1 = 2 ] || [ $1 = 3 ]; then TD=True; S=game/DaoVongKiem/Saved_a03/Config/WindowsEditor; rm -rf game/DaoVongKiem/Saved_a03; mkdir -p $S; cat > $S/EditorPerProjectUserSettings.ini <<I
;METADATA=(Diff=true, UseCommands=true)
[/Script/UnrealEd.EditorLoadingSavingSettings]
bMonitorContentDirectories=True
bAutoCreateAssets=False
bAutoDeleteAssets=False
bDetectChangesOnStartup=${PH:-False}
bPromptBeforeAutoImporting=False
!AutoReimportDirectorySettings=ClearArray
+AutoReimportDirectorySettings=(SourceDirectory="$DVK/models/moi-truong/textures/Test/",MountPoint="/Game/DVK/Test/")
I
fi
timeout 118 "$UE" "$PJ" -ExecutePythonScript="$DVK/pipeline/a03/3_ue.py" -saveddirsuffix=a03 -ini:EditorPerProjectUserSettings:[/Script/UnrealEd.EditorLoadingSavingSettings]:bMonitorContentDirectories=$TD ${UNAT--unattended} -nosplash -nosound -RenderOffscreen -LogCmds="LogAutoReimportManager VeryVerbose, LogDirectoryWatcher VeryVerbose, LogFileCache VeryVerbose" -stdout > pipeline/ue_final/ket_qua/a03_buoc$1_ue.log 2>&1; echo "thoat $? $(date +%T)"
tail -4 $LOG/ue_buoc$1.log | cut -c1-900; grep -aE "Fatal|Assert|LogPython: Error|LogAutoReimport" pipeline/ue_final/ket_qua/a03_buoc$1_ue.log | cut -c1-300 | head -20
