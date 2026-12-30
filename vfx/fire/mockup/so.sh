#!/bin/bash
# so.sh: chụp kiểu 7 ở 4 thời điểm, ghép cạnh clip mẫu
S="$DVK/Luu_tu_nhap/tam"
i=0; for a in ${*:-ben:98 ben:112 sau:28 sau:60}; do i=$((i+1)); bash chup.sh ${a%:*} ${a#*:} s$i & done; wait
ffmpeg -v error -y -i "$S/m_s1.png" -i "$S/m_s2.png" -i "$S/m_s3.png" -i "$S/m_s4.png" -filter_complex "[0]crop=1122:630:30:94[a];[1]crop=1122:630:30:94[b];[2]crop=1122:630:30:94[c];[3]crop=1122:630:30:94[d];[a][b]hstack[e];[c][d]hstack[f];[e][f]vstack" "$S/so.png"
