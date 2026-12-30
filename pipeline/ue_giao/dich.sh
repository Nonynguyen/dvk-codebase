_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
export MSYS_NO_PATHCONV=1; cd $DVK
"$DVK_UE/Engine/Build/BatchFiles/Build.bat" DaoVongKiemEditor Win64 Development -Project="$DVK/game/DaoVongKiem/DaoVongKiem.uproject" -WaitMutex -NoHotReloadFromIDE -MaxParallelActions=6 > Luu_tu_nhap/giao_ue/build.log 2>&1; grep -E "error|Result" Luu_tu_nhap/giao_ue/build.log | head
