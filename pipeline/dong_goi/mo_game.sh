#!/bin/bash
# Do thoi gian mo game, hai lan lien tiep, chi mot ban chay.  [ID=<build_id>] bash mo_game.sh [thu muc]
# Lan 1: ban chep xoa Saved. Cache shader cua driver NVIDIA KHONG xoa (dung chung moi ung dung), nen khong phai trang thai nguoi hoan toan.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
source $DVK/pipeline/dong_goi/hang_doi.sh; source $G/pipeline/dong_goi/game.sh; cd $G
R=${1:-kit/reports/A23/01/mo_game}; mkdir -p $R; chep_sach > /dev/null || exit 1; lay; rm -rf "$NAY/Windows/DaoVongKiem/Saved"; SV="$NAY/Windows/DaoVongKiem/Saved"
for i in 1 2; do mkdir -p $R/lan$i; rm -rf "$SV/Profiling" "$SV/Screenshots"; echo "== lan $i, nen: $(tai_nen | tr '\n' ' ')"
  powershell.exe -NoProfile -ExecutionPolicy Bypass -File $DG/nghe_cong.ps1 "*chay_thu*$ID*" 80 $W/$R/lan$i/cong_nghe.txt &
  date +%T.%N | cut -c1-12 > $R/lan$i/bat_dau.txt; choi 100 $W/$R/lan$i/game.log -csvGpuStats -csvCaptureFrames=1500 -ExitAfterCsvProfiling -csvExecCmds="2:Shot,10:Shot,30:Shot,60:Shot,120:Shot,600:Shot"; wait
  cp "$SV"/Screenshots/*/*.png $R/lan$i/; cp "$SV"/Profiling/CSV/*.csv $R/lan$i/khoi_dong.csv; sleep 3; done; tra
python - $R <<'P'
import sys, csv, re, datetime as d
csv.field_size_limit(10**9); R = sys.argv[1]
for i in (1, 2):
    b = d.datetime.strptime(open(f'{R}/lan{i}/bat_dau.txt').read().strip(), '%H:%M:%S.%f'); s = open(f'{R}/lan{i}/game.log', encoding='utf-8', errors='replace').read()
    gio = lambda m: (d.datetime.strptime(m.group(1), '%H.%M.%S:%f') - b.replace(hour=b.hour)).total_seconds() % 3600 if m else None
    T = {n: gio(re.search(r'\[\d+\.\d+\.\d+-(\d+\.\d+\.\d+:\d+)\]\[\s*%s' % p, s)) for n, p in (('LoadMap xong', r'\d+\][^\n]*Load map complete'), ('khung 1', r'1\]'), ('khung 30', r'(?:29|30|31)\]'), ('khung 120', r'(?:119|120|121)\]'), ('khung 600', r'(?:599|600|601)\]'))}
    F = []; H = None
    for r in csv.reader(open(f'{R}/lan{i}/khoi_dong.csv', encoding='utf-8-sig', errors='replace')):
        if 'FrameTime' in r: H = H or r.index('FrameTime'); continue
        try: F.append(float(r[H]))
        except (ValueError, IndexError, TypeError): pass
    print('lan', i, '| giay tu luc bam:', {k: v and round(v, 1) for k, v in T.items()}, '| khung dai nhat (ms):', [(k, round(x)) for x, k in sorted(((x, k) for k, x in enumerate(F)), reverse=True)[:6]], '| khung tren 50 ms: %d' % sum(x > 50 for x in F))
P
cat $R/lan*/cong_nghe.txt
