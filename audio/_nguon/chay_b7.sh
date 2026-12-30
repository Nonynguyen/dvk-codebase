#!/bin/bash
# Nhập lại âm vào /Game/DVK/V2/Audio dưới khóa a22 (b7 tự bỏ qua tệp không đổi).
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1 PYTHONDONTWRITEBYTECODE=1; until bash pipeline/ue_final/khoa.sh lay a22 540; do :; done; trap 'bash $DVK/pipeline/ue_final/khoa.sh nha a22' EXIT
timeout 200 "$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "$DVK/game/DaoVongKiem/DaoVongKiem.uproject" -ExecutePythonScript="$DVK/pipeline/ue_final/b7_am_thanh.py" -unattended -nosplash -nosound -RenderOffscreen -stdout > pipeline/ue_final/ket_qua/b7_am_thanh_ue.log 2>&1; echo "b7 thoat $? $(date +%T)"; tail -3 pipeline/ue_final/ket_qua/b7_am_thanh.log
