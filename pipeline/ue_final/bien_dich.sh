#!/bin/bash
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1; until bash pipeline/ue_final/khoa.sh lay BUILD 600; do :; done; trap 'bash pipeline/ue_final/khoa.sh nha BUILD' EXIT
cmd /c "$DVK/pipeline/ue_build.bat" > pipeline/ue_final/ket_qua/build.log 2>&1; grep -nE "error |error:|Result|LNK" pipeline/ue_final/ket_qua/build.log | cut -c1-240 | sort -u | head -12; date +%T
