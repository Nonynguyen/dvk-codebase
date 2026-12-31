---
name: dieu-phoi-nhieu-agent
description: Dùng khi một agent điều phối phải chia việc cho nhiều agent chạy song song trên MỘT máy có tài nguyên độc quyền (Unreal, Painter, GPU); từ khóa - hợp đồng giao diện, quyền sở hữu tệp, khóa UE, hàng đợi, READY.txt, lời giao việc, dừng agent, bảng tiến trình.
tools: Claude Code (agent nền), Git Bash trên Windows 11, Unreal Engine 5.9 (UnrealEditor-Cmd), Blender 5.2.2, Python 3.12, ffmpeg. Máy 16 luồng, 32 GB RAM, RTX 3080 10 GB.
---
# Điều phối nhiều agent trên một máy

## Dùng khi nào

Dùng khi việc chia được thành các mảng có tệp đầu ra riêng, và có ít nhất một công cụ chỉ chạy được một bản mỗi lúc (Unreal, Painter, trình biên dịch). Việc dưới một giờ hoặc chỉ đụng một tệp thì tự làm, đừng chia.

## Tóm tắt

- **Làm bản khối thô chơi được trước, rồi thay dần từng món cùng tên.** Ở dự án mẫu: viết hợp đồng và mở 5 mảng lúc 16:55, 17:44 đã đi hết tuyến 722 m và chém được. Từ đó luôn có bản chạy được để thử.
- **Viết hợp đồng giao diện trước khi mở agent**: tên tài nguyên, trục, đơn vị, pivot, định dạng tệp đặt vật, bảng ai sở hữu tệp nào. Sai trục phát hiện sau thì mọi mảng phải xuất lại.
- **Mỗi tệp một chủ.** C++, map, ini, `cau_hinh.json` có đúng một người sửa; người khác gửi đoạn mã đề xuất.
- **Bàn giao bằng tệp trên đĩa, không bằng lời.** `READY.txt` ghi SAU CÙNG. Ngữ cảnh của agent điều phối sẽ bị nén nhiều lần; hợp đồng, READY, BACKLOG, status mới là trí nhớ thật.
- **Unreal là nút cổ chai.** Dùng hàng đợi vào trước ra trước, mỗi lượt dưới 4 phút, gộp nhiều phép thử vào một lượt.
- **"Dừng" gồm bốn thứ:** agent, tiến trình con, chỗ đang xếp hàng, việc hẹn sẵn. Bỏ sót chỗ xếp hàng thì lượt cũ vẫn chạy và ghi đè.
- **Lời giao việc sai sinh việc sai.** Đối chiếu đề bài và số đo thật trước khi gửi. Nhiều việc phải làm lại ở dự án mẫu do lời giao, không do agent.
- **Đừng hỏi chủ dự án chuyện vặt.** Tự quyết, ghi quyết định vào hợp đồng, đưa ảnh cho xem, nêu lỗi còn lại trước khi khoe.

## Quy trình

### 1. Viết hợp đồng (30 dòng tới 1 trang, trước khi mở agent)

Mẫu đã chạy: `pipeline/MOCK_CONTRACT.md`. Bắt buộc có:

| Mục | Ví dụ đã dùng | Thiếu thì hỏng gì |
|---|---|---|
| Trục, đơn vị | Blender mét, Z lên. `ue_x = 100*bx`, `ue_y = -100*by`, `ue_z = 100*bz` | Cảnh bị lật gương, mỗi mảng lật một kiểu |
| Tham số xuất FBX, chép nguyên lời gọi | `apply_unit_scale=True, apply_scale_options='FBX_SCALE_NONE', global_scale=1.0, axis_forward='-Z', axis_up='Y'` | Tỉ lệ sai 100 lần |
| Pivot | Chân vật, ở giữa, z = 0; kiếm: chỗ tay phải nắm | Vật chìm hoặc bay |
| Tên slot vật liệu | Danh sách đóng, 21 tên `M_*` | Người dựng UE phải đoán |
| Tệp đặt vật | JSON `{"asset","x","y","z","yaw","pitch","roll","scale","group","collide"}`, tọa độ UE; `z: null` là UE tự thả xuống đất | Không dựng lại map tự động được |
| Kích thước chung | Bán kính nền phẳng, khoảng trống trước cổng, chiều cao người | Mảng này đè mảng kia |
| Bảng chủ sở hữu | Mảng, glob script, tệp nguồn, thư mục xuất | Hai agent đè tệp nhau |
| Luật an toàn | Nguồn chỉ đọc, không đóng ứng dụng người dùng đang mở, không tải mạng | |
| Cách báo cáo | "Đã kiểm gì bằng cách nào, điều chưa làm. Không nói đạt nếu chưa thử" | Báo cáo "đã xong" không dùng được |

Quyết định mới của chủ dự án ghi thêm vào cuối hợp đồng, rồi báo cho mọi mảng bị ảnh hưởng. Ví dụ: đổi kiếm từ 100 sang 156 cm phải báo ba mảng (vũ khí, animation, rig).

### 2. Bản khối thô, không chờ nhau

1. Mỗi mảng một agent, chạy cùng lúc: nhân vật, vũ khí, thành, đảo và rừng, UE.
2. Ghi rõ trong hợp đồng: cần món của mảng khác thì **tự tạm một bản thay thế**, đừng chờ.
3. Mảng UE viết script nhập và dựng map từ JSON ngay từ đầu, để thay món nào chỉ cần chạy lại.
4. Khi đi được hết tuyến mới sang bản đẹp. Bản mới ghi vào thư mục riêng (`Content/DVK/V2`), bản thô giữ nguyên để quay lại.
5. **Giữ tên asset cũ** khi thay. Bộ dựng map không phải sửa gì.

### 3. Bàn giao bằng READY.txt

1. Người làm xóa `READY.txt` cũ, chép xong mọi tệp, tự kiểm, rồi **ghi `READY.txt` cuối cùng**. Có tệp này nghĩa là thư mục đọc được.
2. Nội dung: phiên bản, danh sách tệp, bảng mesh sang vật liệu sang texture, điều đổi so với bản trước, **điều chưa thử**.
3. Người nhận so `mtime` của READY với lần nhập trước. Đổi thì nhập và thử một lần (`pipeline/ue_final/canh_clip.sh`).
4. Người nhận cẩn thận hơn thì so `sha256` của FBX với số ghi trong `anim_info.json`, lệch là đang xuất dở (`audio/_nguon/chon_clip.py`).
5. **Giao từng đợt, từng món.** Clip chia `dot1`, `dot2`, `dot3`; đợt 1 đủ để thông cả đường nhập. Chờ đủ bộ mới giao thì lỗi đường nhập lộ ra muộn nhất.
6. Khi chủ dự án giục: "xuất NGAY bản đang có, kiểm sau". Chuỗi 5 đòn yêu cầu lúc 22:00, bấm chơi được lúc 22:14, sau đó mới thay từng đòn bằng bản tốt.

### 4. Khóa Unreal

Dùng `pipeline/ue_final/khoa.sh` (mã ở dưới). Cách hoạt động:

- `khoa/<tên>`: người đang giữ. `khoa_cho/<tên>`: người chờ; nội dung tệp là giờ vào hàng, `mtime` là nhịp tim, chạm lại mỗi 2 giây.
- Chỉ **người đứng đầu hàng** được thử lấy khóa. Người mất nhịp quá 20 giây bị bỏ qua. Tên `BUILD` (biên dịch) luôn đứng đầu.
- `mkdir khoa_mutex` là bước nguyên tử, tránh hai người cùng thấy trống.
- Khóa sót tự dọn khi người giữ đã quá 60 giây và 5 lần kiểm liên tiếp (cách khoảng 10 giây) không thấy UE, UBT, game hay ffmpeg nào chạy.

Khuôn dùng, luôn có `trap` để lỗi cũng nhả:

```bash
export MSYS_NO_PATHCONV=1
until bash pipeline/ue_final/khoa.sh lay ten_rieng 540; do :; done
trap 'bash pipeline/ue_final/khoa.sh nha ten_rieng' EXIT
timeout 200 "<...>/UnrealEditor-Cmd.exe" ...
```
(Khuôn rút từ `audio/_nguon/chay_b7.sh`.)

Luật đi kèm:

1. **Mỗi luồng một tên khóa riêng.** Hai lượt cùng tên đều được cấp khóa, vì script coi đó là một người.
2. Mỗi lượt dưới 4 phút. Việc dài tách lượt. Ngoại lệ (A/B phải liền mạch, 12 phút) xin một lần, báo trước cho mọi người.
3. Trước khi mở UE kiểm ba thứ: không có cửa sổ game của chủ dự án, RAM trống từ 5 GB, ghi `nvidia-smi` vào log (`pipeline/ue_final/ue_canh.sh`).
4. Lấy hết kết quả ra khỏi thư mục dùng chung **trước khi nhả khóa**. `quay_phim.sh` chuyển khung hình sang thư mục có `$$` rồi mới nhả và ghép phim.
5. Gộp nhiều phép thử vào một lượt (`pipeline/ue_final/hang.sh` với `"[" ... "]"`).
6. Cook sau cùng, và có cổng bằng tệp: không có tệp `pipeline/dong_goi/DUOC_COOK` (tạo bằng `touch` khi cho phép, bình thường không tồn tại) thì script từ chối chạy.

### 5. C++ một người sửa

1. Agent cần đổi mã thì chép tệp gốc ra thư mục đề xuất của mình, sửa ở đó, kiểm cú pháp bằng MSVC `/Zs`.
2. Gửi: tệp nào, dòng nào, vì sao kèm số đo, đã kiểm gì. Thêm câu "nếu Source đã đổi sau giờ này thì chỉ ghép đoạn khác". Mẫu: `audio/_nguon/cpp_de_xuat/`.
3. Người điều phối gom vài đề xuất, sao lưu, ghép, biên dịch một lần bằng `pipeline/ue_final/bien_dich.sh` (khóa `BUILD`).
4. Người đề xuất canh DLL mới rồi tự xếp hàng đo lại. Không cần nhắn qua nhắn lại.
5. Cửa sổ game của chủ dự án đang mở thì DLL bị khóa, không biên dịch được. Đừng xin họ tắt: biên dịch và quay ở dự án tạm có `Content` là junction (`Luu_tu_nhap/dvk_tam`), hoặc cho máy canh cửa sổ đóng.

### 6. Tài nguyên máy

| Thứ | Mức đã chạy được | Ghi chú |
|---|---|---|
| UE | 1 | 32 GB RAM không đủ cho hai editor |
| Painter | 1, đúng một agent | |
| Blender nền | 1 mỗi agent, `-t 4`, khi có 5 tới 6 agent | Lúc CPU chỉ 24% từng nâng lên 3 tới 4 mỗi agent, với điều kiện RAM trống trên 5 GB |
| Ảnh thử | Độ phân giải thấp, chỉ ảnh nộp mới dựng đủ | CPU 85% thì dựng hình của mọi mảng chậm theo |
| Thư mục tạm | Mỗi mảng một thư mục con | Dùng chung là chạy nhầm script trùng tên |
| Trang mockup | 1 trang mở | Trang nhiều ảnh ngốn vài GB RAM và GPU; đóng bản cũ trước khi mở bản mới **(mức RAM chưa đo riêng)** |
| Đĩa | Xóa chuỗi ảnh sau khi ghép phim | Chuỗi ảnh còn sót ở `kit/reports/A22/02/clip/khung_hinh` là ví dụ quên dọn |

Máy canh nền nên báo ba thứ: agent không có bước mới, RAM hoặc đĩa cạn, READY mới. Báo "đứng" giả rất nhiều với phần đã xong, nên gỡ phần xong ra khỏi danh sách canh ngay.

### 6b. Làm song song khi chỉ có một Unreal

- Tách phần không cần UE ra chạy trước: dựng clip hai mức lực trong Blender chạy cùng lúc, UE chỉ xếp hàng ở bước nạp và chụp.
- Nối hàng bằng dấu hiệu trên đĩa (đếm dòng đã xong trong log), không bằng thời gian đoán.
- Phiên khác có thể cùng sửa dự án. Trước khi ghi `Source` hoặc `Content`, so giờ sửa của tệp và sao lưu bản đang có.
- Nhánh viết tài liệu chạy cạnh nhánh viết mã thì chia thư mục rõ, và để sẵn mục có tiêu đề cố định cho phần đang làm dở.

### 7. Dừng cho sạch

1. Chặn việc sắp khởi động trước: gỡ tệp cho phép (`DUOC_COOK`), tạo tệp `DUNG` cho hàng đóng gói.
2. Xem UE có đang lưu map không (`khoa.sh xem`). Đang lưu thì chờ xong, đừng giết.
3. Dừng agent. Rồi **rút người chờ khỏi hàng**: tìm và tắt tiến trình bash đang đợi khóa.
4. Tắt đúng PID mình tạo, hoặc lọc theo đường dẫn tệp chạy. Đừng tắt theo tên: chủ dự án có thể đang chơi bản cùng tên (`giet()` trong `pipeline/dong_goi/game.sh` lọc theo thư mục bản chép).
5. Gỡ khóa sót sau khi chắc không còn UE.
6. Đọc số đo cuối vừa ra, rồi viết BACKLOG: lỗi, bằng chứng, trạng thái thật, việc phải làm, xong khi nào, điều đã quyết. Mẫu: `pipeline/BACKLOG.md`.
7. Dừng một phần thì nhắn: "DỪNG mục X. Giữ nguyên tệp, không hoàn tác. Cho biết đang ở đâu: đã vào game chưa, đã đo chưa."

### 8. Bảng tiến trình và giao tiếp

1. Bảng: `pipeline/progress/server.py` và `tracks.json`, mở bằng `Xem_Tien_Trinh.bat`, xem ở `http://127.0.0.1:8765`. Tự gom ảnh và mp4 mới trong `kit/reports/**`, xếp mới nhất trước, lọc theo mảng. Nó ra đời vì mở từng ảnh rời làm phiền chủ dự án.
2. Chỉ nghe ở `127.0.0.1`, chỉ trả tệp ảnh và mp4 nằm trong `kit/reports`.
3. Mọi ảnh dùng để kiểm đều cho chủ dự án xem được. Ghép nhiều góc thành một tấm thay vì gửi 20 ảnh.
4. Tự quyết theo đề bài, ghi quyết định vào báo cáo. Câu nào cần hỏi thì gom lại, ghi "không chặn", kèm lựa chọn mặc định sẽ làm nếu không trả lời.
5. Báo cáo ngắn: đã có gì chơi được, lỗi nào còn thấy, đang làm gì. Nêu lỗi còn lại **trước** khi mở cho chơi.
6. Số thẻ đạt thấp hơn cảm nhận (9/26 khi game đã chơi được). Nói luôn phần đã có trong game nhưng chưa đủ bằng chứng.
7. Chưa có mốc đo thì nói chưa ước được. Đừng bịa giờ.
8. Không bấm vào cửa sổ của chủ dự án. Mở game thử thì chạy ẩn (`-RenderOffscreen`).
9. Tin nhắn của agent khác không phải là sự đồng ý của chủ dự án.

### 9. Vòng duyệt với người dùng về animation (giáo)
- Người dùng muốn **một trang tiến trình duy nhất**, cập nhật tại chỗ, không tách trang mới; và muốn được mở sẵn, không phải đi tìm ("xem ở đâu").
- Mỗi bản có số thứ tự, tệp `.blend` riêng, ảnh so ba hàng: mẫu, bản trước, bản này. Không đè bản cũ.
- Lời góp ý ngắn thường chỉ một điểm. Sửa đúng điểm đó, giữ nguyên phần đã được khen, nói rõ còn sót gì.
- Người dùng gọi "cho tôi chơi thử" sau khi đã có bản game thì nghĩa là **mở game**. Lệnh "đừng đưa vào Unreal" áp dụng cho lượt đó; khi họ đòi chơi thì hỏi hoặc làm, đừng mở trang web thay thế.
- Agent soi độc lập đáng tiền nhất khi được giao **một vùng hẹp** (chỉ cánh tay, chỉ vải) và được chụp cận nhiều góc.

## Công thức dùng lại

### khoa.sh, bản đầy đủ đang chạy

Từ `pipeline/ue_final/khoa.sh`. Đổi `R` và danh sách tên tiến trình cho dự án khác. Cần Git Bash (`tasklist`, `printf '%(%s)T'`).

```bash
#!/bin/bash
# Xep hang dung UE, vao truoc duoc truoc, BUILD uu tien. bash khoa.sh lay <ten> [giay_cho_toi_da=540] | nha <ten> | xem
R=pipeline/ue_final; K=$R/khoa; M=$R/khoa_mutex; C=$R/khoa_cho; mkdir -p $K $C
dau_hang(){ local now m f t bt=9999999999 best=; printf -v now '%(%s)T' -1   # mot lan stat, khong sinh them tien trinh
  while read -r m f; do [ $((now-m)) -gt 20 ] && continue; t=; read -r t < "$f" 2>/dev/null; [ -z "$t" ] && continue
    [ "${f##*/}" = BUILD ] && t=0; [ "$t" -lt $bt ] && { bt=$t; best=${f##*/}; }; done < <(stat -c '%Y %n' "$C"/* 2>/dev/null); DAU=$best; }
case "$1" in
 xem) echo "giu:"; ls -l --time-style=+%T $K | awk 'NR>1{print $(NF-1),$NF}'; echo "cho:"; for f in $C/*; do [ -f "$f" ] && [ $(( $(date +%s) - $(stat -c %Y $f) )) -le 20 ] && echo "$(basename $f) tu $(date -d @$(cat $f) +%T)"; done; true;;
 nha) rm -f "$K/$2";;
 lay) T=$(( $(date +%s) + ${3:-540} )); W="$C/$2"
      if [ ! -f "$W" ] || [ $(( $(date +%s) - $(stat -c %Y "$W") )) -gt 60 ]; then date +%s > "$W"; fi
      while [ $(date +%s) -lt $T ]; do if [ -s "$W" ]; then touch "$W"; else date +%s > "$W"; fi
        [ -d $M ] && [ $(( $(date +%s) - $(stat -c %Y $M 2>/dev/null || date +%s) )) -gt 30 ] && rmdir $M 2>/dev/null
        dau_hang
        if [ "$DAU" = "$2" ] && [ -z "$(ls $K | grep -vx "$2")" ]; then
          for z in 1 2 3 4 5 6 7 8 9 10; do if mkdir $M 2>/dev/null; then
            if [ -z "$(ls $K | grep -vx "$2")" ]; then touch "$K/$2"; rm -f "$W"; rmdir $M; echo "co khoa $2 $(date +%T)"; exit 0; fi; rmdir $M; break; fi; sleep 0.2; done; fi
        sleep 2
        # khoa sot: nguoi giu da qua 60 s ma 5 lan lien tiep (moi lan cach ~10 s) khong thay UE, UBT, game hay ffmpeg nao chay
        n=$((n+1)); if [ $((n%5)) = 0 ]; then H=$(ls $K | head -1)
          if [ -n "$H" ] && [ $(( $(date +%s) - $(stat -c %Y "$K/$H" 2>/dev/null || date +%s) )) -gt 60 ] && ! tasklist 2>/dev/null | grep -qiE "UnrealEditor-Cmd|UnrealBuildTool|UnrealPak|ShaderCompile|DaoVongKiem|dotnet|ffmpeg|^cl.exe|link.exe"; then
            if [ "$H" = "$HC" ]; then v=$((v+1)); else HC=$H; v=1; fi; [ $v -ge 5 ] && { echo "don khoa sot $H"; rm -f "$K/$H"; v=0; }
          else v=0; fi; fi; done
      echo "chua toi luot, dang giu: $(ls $K | tr '\n' ' ')"; exit 1;;
esac
```

### Khóa trong khóa: nhiều lượt chung một lần giữ

Từ `audio/_nguon/chay_loat.sh`. Quá 120 giây thì nhả rồi xếp hàng lại, để người khác chen được.

```bash
D=pipeline/ue_final; H=$(dirname "$0"); export GIU=1; T0=0
trap 'bash $D/khoa.sh nha a22' EXIT
for L in "$@"; do
  if [ $T0 = 0 ] || [ $(( $(date +%s)-T0 )) -gt 120 ]; then [ $T0 = 0 ] || { bash $D/khoa.sh nha a22; sleep 3; }; until bash $D/khoa.sh lay a22 540; do :; done; T0=$(date +%s); fi
  C=$(( 230-($(date +%s)-T0) )); set -- $L; N=$1; T=$2; shift 2; [ $T -lt $C ] || T=$C; PH=0; TH=0; case $N in PHIM:*) PH=1;; THUC:*) TH=1;; esac; PHIM=$PH THUC=$TH bash $H/chay_kiem.sh ${N#*:} $T "$@"
done
echo XONG_LOAT
```

### Xếp hàng có điều kiện: tệp chặn, cửa sổ game, C++ sửa dở

Từ `pipeline/dong_goi/hang_doi.sh`.

```bash
G=<gốc repo>; KHOA=$G/pipeline/ue_final/khoa.sh; DUNG=$G/pipeline/dong_goi/DUNG
game_mo() { powershell.exe -NoProfile -Command "@(Get-CimInstance Win32_Process | ? { \$_.Name -match '^(UnrealEditor|UnrealEditor-Cmd|DaoVongKiem.*)\.exe$' -and \$_.CommandLine -match 'DaoVongKiem' -and @(${BO_QUA_PID:-0}) -notcontains \$_.ProcessId }).Count" | tr -d '\r'; }
nguon_on() { local d=$G/Unreal/DaoVongKiem/Binaries/Win64/UnrealEditor-DaoVongKiem.dll; [ -f $d ] && [ -z "$(find $G/Unreal/DaoVongKiem/Source \( -name '*.cpp' -o -name '*.h' -o -name '*.inl' -o -name '*.cs' \) -newer $d)" ]; }   # C++ sua do thi chua dong goi
# xep_hang <ten> [toi da giay] [1 = can nguon C++ khop DLL]. Tao tep pipeline/dong_goi/DUNG de chan.
xep_hang() { local het=$(( $(date +%s) + ${2:-3600} ))
  while [ $(date +%s) -lt $het ]; do [ -e $DUNG ] && { echo "co tep DUNG"; return 1; }
    if [ "$3" = 1 ] && ! nguon_on; then sleep 5; continue; fi
    bash $KHOA lay $1 120 >/dev/null || continue
    [ ! -e $DUNG ] && [ "$(game_mo)" = 0 ] && { [ "$3" != 1 ] || nguon_on; } && { echo "co khoa $1 $(date +%T)"; return 0; }
    bash $KHOA nha $1; echo "tra khoa: con cua so DaoVongKiem hoac nguon C++ dang doi $(date +%T)"; sleep 20; done; return 1; }

```

### Chỉ phục vụ tệp trong thư mục báo cáo

Từ `pipeline/progress/server.py`. `resolve()` rồi `is_relative_to` chặn được đường dẫn `../`.

```python
def find(rel):
    p=(REP/rel).resolve()
    return p if p.is_relative_to(REP) and p.suffix.lower() in EXT and p.is_file() else None
```

## Mẫu lời giao việc

### Khung tốt

```
Mục tiêu: <một câu, kết quả nhìn thấy được>
Đọc trước: <3 tới 6 đường dẫn, kèm "xem ảnh trước khi dựng">
Bạn sở hữu: <glob tệp>. Không đụng tệp khác.
Đầu ra: <đúng đường dẫn, đúng tên>, READY.txt ghi sau cùng.
Đạt khi: <số và cách đo>. Ví dụ: tia từ mắt 165 cm và camera sau 3,5 m cao 2 m, dưới 3% cổng bị cây che.
Cấm: <UE, số Blender, nguồn chỉ đọc, C++>.
Ưu tiên: <món nào giao trước>. Xong món nào giao món đó.
Báo khi: <mốc>. Ngắn. Chưa thử thì ghi chưa thử.
```

Lời giao đã cho kết quả tốt:

- **Cây che cổng.** Cho điểm đứng, độ cao mắt, độ cao camera và ngưỡng phần trăm bị che. Agent tự viết phép đo tia, đưa về 0%.
- **FPS rừng.** "Thử TỪNG thay đổi, chạy A rồi B rồi A, kiểm tên biến trong mã nguồn engine trước khi dùng." Ra bảng 20 thay đổi, tìm đúng hai cái có tác dụng (`kit/reports/U1/01/report.md`).
- **Rà trạng thái thẻ.** "Mở tệp và ảnh ra xem, đừng tin tên tệp." Lúc đó chỉ đề xuất chốt đạt một thẻ và chỉ ra 5 việc đang chặn nhiều thẻ nhất (`kit/reports/ra_soat_the.md`).
- **Góp ý hình.** Nêu tên tệp ảnh, vị trí trong ảnh, mã màu hoặc số đo. "Trông chưa đẹp" không làm được gì.

### Lời giao đã gây lỗi

| Lời giao | Hậu quả | Viết lại thế nào |
|---|---|---|
| "Thêm cụm gươm giáo" vì trông thưa | Map có 131 vũ khí, đề bài ghi 40 tới 70; giới hạn trong script kiểm cũng bị nới lên 140 | Đọc đề bài trước, ghi trần số lượng vào lời giao |
| Góp ý mặt khi chưa mở đủ ảnh concept | Bảo bỏ chi tiết có trong concept, phải đính chính | Liệt kê ảnh nào là chuẩn, xem hết rồi mới góp ý |
| Đưa kích thước ước lượng (+121 / −35 cm) | Thật là +127,4 / −28,6 cm, script tính sai mũi kiếm | Trỏ tới tệp chứa số đo, đừng gõ số theo trí nhớ |
| Hai agent nhận hai lệnh trái nhau về một clip ("đã duyệt, không đổi" và "trải đều vòng xoay hông") | Agent sau dừng lại hỏi, mất một vòng | Nhắn cả hai bên cùng câu, nói rõ khung nào được đổi |
| Bảo agent đóng gói dùng luôn khóa `BUILD` | Trùng tên với lượt biên dịch, hai bên cùng có khóa. Agent từ chối là đúng | Mỗi luồng một tên |
| Mô tả nhầm bộ phận trong ảnh | Agent sửa sai món | Kèm ảnh cắt có khoanh |
| Không nói UE cấm dùng tới lúc nào | Agent thử script `.bat`, UE chạy 77 giây ngoài ý muốn, thêm 71 texture (374 MB) | Ghi rõ "chỉ soạn, thử trên UE giả" |

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Khóa bằng tệp `khoa/<tên>`, ai cũng tự dò lúc trống | Mọi người chờ cùng nhảy vào, có luồng mãi không tới lượt | Không có thứ tự | Khi chỉ có hai luồng |
| Hàng đợi bản đầu, tệp chờ có thể rỗng | Một luồng mất số thứ tự, chờ mãi không tới lượt | Bản hiện tại: tệp rỗng thì ghi lại giờ, `mtime` làm nhịp tim | Không |
| Chốt an toàn "không có editor thì chạy" trong `.bat` | Kiểm sai, UE vẫn mở | Đổi sang phải cho phép rõ ràng (`DVK_CHO_PHEP_UE=1`), và kiểm không được thì cũng dừng | Không |
| Chờ đủ bộ clip mới nhập UE | Lỗi đường nhập lộ muộn | Đổi sang từng đợt | Khi đường nhập đã ổn định |
| Mở từng ảnh kiểm cho chủ dự án | Phiền, trôi mất ảnh cũ | Thay bằng bảng tiến trình | Khi chỉ có 1 tới 2 ảnh |

## Bẫy

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Đã bảo dừng mà map vẫn bị lưu đè sau đó | Lượt đã xếp hàng trước lệnh dừng vẫn tới lượt | Rút người chờ khỏi hàng, xem lại `khoa.sh xem` |
| Lượt đo "mốc gốc" ra số lạ | Cấu hình bị sửa khi lượt đo còn chờ trong hàng | Khóa cấu hình trong lúc có phép đo chờ; ghi giá trị thật từ log |
| Agent treo nhiều phút, kết quả đã xong từ lâu | Một lệnh vừa `nohup` vừa chờ log của chính nó | Việc dài dùng chạy nền của công cụ; lệnh trước mặt dưới 100 giây; canh 8 phút không có bước mới thì xem |
| Khung hình của hai lượt lẫn nhau | Nhả khóa trước khi đọc xong thư mục chung | Chuyển sang thư mục riêng rồi mới nhả |
| Khóa còn mà không ai chạy | Dừng lượt giữa chừng, `trap` không chạy | Chờ tự dọn, hoặc kiểm không còn UE rồi xóa tệp trong `khoa/` |
| Tiến trình chờ khóa mồ côi | Lệnh cha bị ngắt, vòng `until` còn sống | Tìm PID bash đó, tắt đúng nó |
| Agent xuất nhầm bộ của mảng khác | Hai mảng dùng chung thư mục tạm, `go.sh` trùng tên | Thư mục tạm riêng, tên script có tiền tố mảng |
| `/Game/...` thành `C:/Program Files/Git/Game/...` | MSYS đổi đường dẫn | `export MSYS_NO_PATHCONV=1` |
| Script chạy hôm trước, hôm sau hỏng | Trỏ vào venv trong `%TEMP%` (có ở `pipeline/ue_final/chay.bat`) | Đặt venv trong dự án, hoặc có đường lùi về `python` |
| Script bỏ qua một PID ghi cứng | PID đổi sau khi khởi động lại máy **(suy ra)** | Lọc theo tiêu đề cửa sổ hoặc đường dẫn tệp chạy |
| Agent điều phối nhớ sai trạng thái | Ngữ cảnh đã bị nén | Đọc lại BACKLOG và status trên đĩa trước khi trả lời |
| Xóa thư mục dự án tạm làm mất tài nguyên thật | Bên trong có junction tới Content chính | Gỡ junction bằng `rmdir` trước, rồi mới xóa phần còn lại; kiểm bằng `fsutil reparsepoint query` |
| Script cũ ghi vào thư mục tạm của phiên trước | Đường dẫn tạm của phiên bị ghi cứng | Nhận thư mục ra bằng tham số, hoặc đặt trong `Luu_tu_nhap/` |

## Cổng kiểm

| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Quyền sở hữu không chồng | 0 tệp có hai chủ | So các glob trong hợp đồng | Tệp sinh tự động (map, ini) hay bị quên |
| Thư mục bàn giao đọc được | `READY.txt` mới hơn mọi tệp khác | So `mtime` | `cp -p` giữ giờ cũ, dùng `sha256` khi nghi |
| Một lượt UE mỗi lúc | 1 tiến trình | `khoa.sh xem` cùng `tasklist` | Tên tiến trình editor của chủ dự án trùng tên |
| Dừng sạch | 0 agent, 0 người chờ, 0 khóa, 0 UE | `khoa.sh xem`, danh sách tiến trình | Chỉ xem agent là sót hàng đợi |
| C++ khớp DLL | Không có tệp nguồn mới hơn DLL | `nguon_on` trong `hang_doi.sh` | Bản game (cook) dùng DLL riêng, phải kiểm riêng |

## Chưa giải quyết

- Dự án không dùng git; quay lại bản cũ dựa vào thư mục `sao_luu`. Với dự án mới nên có git cho script và C++ ngay từ đầu **(kiến thức chung)**.
- `khoa.sh` chưa chặn hai lượt cùng tên. Có thể ghi PID vào tệp khóa **(chưa kiểm)**.
- Chưa đo được lợi ích của từng số lượng agent. Lúc 6 luồng cùng cần UE thì phần lớn thời gian là chờ khóa.

## Bài học từ làng chợ cháy (31-12-2026)
Một phiên làm làng, một phiên làm thời tiết, cùng một thư mục làm việc và một Unreal.

- **Không dùng `git add -A` khi có phiên khác.** Mỗi bên gửi danh sách tệp của mình. Trước khi commit, tìm tên phần của bên kia trong `git diff --cached`.
- **Mã chung chạy được không có nghĩa nhánh chạy được.** Tạo `git worktree` sạch với `GIT_LFS_SKIP_SMUDGE=1` rồi biên dịch ở đó, mất khoảng một phút.
- **Đổi nhánh là đổi cho cả hai phiên.** Báo trước, và báo lại khi xong.
- **Tệp lạ bị sửa thì tra dấu vết trước khi hỏi người dùng.** Tệp màu tóc bị ghi lại hóa ra do chính bước nhập texture của mình; giờ sửa và nhật ký nhập khớp nhau.
- `khoa.sh` cho hai phiên cùng tên khóa vào một lúc. Mỗi phiên dùng một tên khóa.
- **Trang tiến trình bắt buộc có ảnh mới đóng được bước** (`tien_do.py xong` từ chối nếu thiếu) giúp người dùng tự xem mà không phải hỏi.

## Bài học từ lâu đài đổ nát (01-01-2027)

- **Chia agent theo tệp, không theo phòng.** Một người đồ vật (`d13_*`), một người nhân vật (`d14_*`); chung khung, không chung tệp. Painter vẫn một cửa sổ, có khóa riêng.
- **Mỗi lúc một việc nặng.** Máy bị màn hình xanh khi đang chạy dài; nguyên nhân chưa rõ, nghi RAM. Sau đó Painter, Blender, Unreal chạy lần lượt.
- **Tắt máy đột ngột làm hỏng tệp đang ghi.** Mất một `.spp` và tệp tiến độ. Tệp trạng thái phải ghi ra tệp tạm, `fsync`, rồi đổi tên.
- **Người dùng vắng mặt thì trang tiến trình phải tự cập nhật.** Dặn agent "nhớ ghi" là chưa đủ; cho một tiến trình đọc kết quả rồi ghi thay.

## Nguồn

- Hợp đồng: `pipeline/MOCK_CONTRACT.md`, `pipeline/PHASE2_CONTRACT.md`, `pipeline/PHASE2_ENV_CONTRACT.md`
- Luật chung cho agent: `pipeline/QUY_TAC_CHUNG.md`
- Khóa và hàng: `pipeline/ue_final/khoa.sh`, `pipeline/ue_final/hang.sh`, `pipeline/ue_final/ue_canh.sh`, `pipeline/dong_goi/hang_doi.sh`
- Bảng tiến trình: `pipeline/progress/server.py`, `pipeline/progress/index.html`
- READY mẫu: `anims/kiem/fbx/goc/dot1/READY.txt`
- BACKLOG mẫu: `pipeline/BACKLOG.md`
- Kiểm chứng kết quả agent: xem `kiem-chung-va-bang-chung.md` cùng thư mục.
