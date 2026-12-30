#!/bin/bash
# chon.sh <tệp lúc bật: Phep_A, Phep_B, Phep_C, Cui_A...> <kiểu vù A|B|C>: lấy phương án từ thu/ làm tiếng chính
cd "$(dirname "$0")"; cp thu/$1.wav SFX_Lua_Chay_01.wav; for d in 1 2 3 4; do cp thu/Vu${d}_$2.wav SFX_Lua_Vu_0$d.wav; done; echo "bat $1 vu $2" > dang_dung.txt
