#!/bin/bash
# dựng lại map: từng bước một lượt khóa. bash re_map.sh [b3_luoi b5_canh b6_kiem_sau ...]
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK/pipeline/ue_final; for n in "${@:-b5_canh}"; do bash ue_canh.sh py $n; grep -aE "LOI|LỖI|CANH" ket_qua/$n.log | cut -c1-300 | tail -8; [ -f ket_qua/$n.OK ] || { echo "$n KHONG OK"; exit 1; }; done
