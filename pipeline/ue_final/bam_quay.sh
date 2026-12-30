#!/bin/bash
# bam_quay.sh <hau to> [bai...]: quay cac bai mau co ma bam vao kit/reports/FX_HEAVY/bam/<bai>_<hau to>. Dung DLL dang co cua du an chinh.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; H=$1; shift; [ $# = 0 ] && set -- caps manh chay
for b in "$@"; do case $b in caps) T="-DVKLight -DVKCaps"; Y=25;; caps2) T="-DVKLight -DVKCaps"; Y=25;; manh) T=""; Y=25;; chay) T="-DVKDiChay"; Y=25;; esac
 GIAY=280 THEM="$T -DVKFXBam" bash pipeline/ue_final/quay_fx.sh bam/${b}_$H $Y test 30 | grep -aE "^thoat|^[0-9]+$|Fatal|Assert"; grep -ac "BAM " kit/reports/FX_HEAVY/bam/${b}_$H/log.txt; done
