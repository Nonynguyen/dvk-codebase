# dich.sh: bien dich, chay duoc trong WSL va Git Bash
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
export MSYS_NO_PATHCONV=1; cd "$DVK"; W="$(wslpath -w "$DVK" 2>/dev/null || cygpath -w "$DVK")"; L="$DVK/pipeline/ue_final/ket_qua/build.log"
bash pipeline/ue_final/khoa.sh lay BUILD 60 || exit 1; trap 'bash "$DVK/pipeline/ue_final/khoa.sh" nha BUILD' EXIT
(cd "$(wslpath 'C:\' 2>/dev/null || echo /c)"; cmd.exe /c "$W\\pipeline\\ue_build.bat" </dev/null > "$L" 2>&1); grep -nE "error|Result:" "$L" | cut -c1-240 | sort -u | head -12; grep -q "Result: Succeeded" "$L"
