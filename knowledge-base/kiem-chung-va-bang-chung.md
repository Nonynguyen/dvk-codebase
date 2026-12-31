---
name: kiem-chung-va-bang-chung
description: Dùng khi cần quyết một việc đã đạt hay chưa, đọc báo cáo của agent khác, đo FPS hoặc animation hoặc âm thanh, chạy A/B; từ khóa - thẻ việc, PASS, bằng chứng, kiểm độc lập, lỗi phép đo, đối chứng, lỗi giả, mốc gốc, nhiễu.
tools: Python 3.12 (numpy, scipy, Pillow), Blender 5.2.2 chạy nền, Unreal Engine 5.9 (`-game -RenderOffscreen`, CSV profiler, ProfileGPU), nvidia-smi. Máy RTX 3080, i5-14400F.
---
# Kiểm chứng và bằng chứng

## Dùng khi nào

Dùng trước khi ghi "đạt", trước khi nhận kết quả của agent khác, và mỗi khi một con số trông xấu bất ngờ hoặc tốt bất ngờ.

## Tóm tắt

- **Số xấu thì nghi phép đo trước, sửa sản phẩm sau.** Ở dự án mẫu, trượt chân 24 tới 40 cm, 8 FPS, texture cỡ 32, đất ca rô xám đều là lỗi phép đo.
- **Số đẹp cũng phải nghi.** Cài lỗi giả vào dữ liệu thật; phép đo không bắt được thì chưa phải phép đo.
- **Người làm không tự chấm.** Agent kiểm viết phép đo riêng, không gọi lại script của người làm. Rồi cho người làm phản biện, vì người kiểm cũng sai.
- **A/B cần mốc gốc trước và sau**, đổi một biến, và đọc giá trị thật từ log.
- **Ảnh và số bắt hai loại lỗi khác nhau.** Có lỗi chỉ thấy trong ảnh, có lỗi chỉ thấy ở nửa khung hình. Mở ảnh ra xem thật.
- **Ghi rõ từng mức:** đã biên dịch, đã xem ảnh, đã đo ở đâu, bao nhiêu lượt. "Chưa thử" là câu trả lời hợp lệ.
- **Nới ngưỡng cho khớp kết quả thì phép kiểm hết giá trị.** Đổi ngưỡng phải ghi ai quyết và vì sao.
- Đính chính ngay, ở đúng chỗ đã ghi sai. Đừng để số cũ sống cạnh số mới.

## Quy trình

### 1. Thẻ việc và trạng thái

1. Chia dự án thành thẻ (dự án mẫu: 26 thẻ, `kit/tasks`). Mỗi thẻ có: điều kiện bắt đầu, đầu vào, các bước, phải bàn giao, **điều kiện đạt**, khi không đạt.
2. Trạng thái: `TODO`, `ACTIVE`, `BLOCKED`, `REWORK`, `PASS`. Một tệp `kit/state/status.json`, một người ghi (người điều phối).
3. `PASS` cần tóm tắt, và danh sách tệp bằng chứng có thật nằm trong `reports/<mã thẻ>/`. Dùng `python kit/tools/next_task.py` để kiểm và xem thẻ kế.
4. **Script đó chỉ kiểm tệp có tồn tại, không chấm nội dung.** Người điều phối vẫn phải mở từng tệp.
5. Thẻ phụ thuộc thẻ chưa đạt thì để `TODO`, dù đã làm được phần lớn. Để `ACTIVE` là script báo `REVIEW`.
6. Mỗi lần thử một thư mục mới: `reports/A16/01`, `02`, `03`. Đừng ghi đè; so trước sau cần bản cũ.
7. Báo cáo theo `kit/templates/report.md`: bảng Phép thử, Mong đợi, Thực tế và đơn vị, Đạt hay lỗi, Đường dẫn. Thêm mục "chưa kiểm".

### 2. Đặt phép đo

1. Viết ngưỡng **trước** khi đo, kèm lý do. Ngưỡng lấy từ mức tự nhiên của dữ liệu tham chiếu tốt hơn hằng số: mũi kiếm nhảy 31,4 cm mỗi khung trông như lỗi, nhưng clip nguồn cũng nhảy 31,6 cm ở đúng khung đó.
2. Chạy phép đo lên một thứ biết chắc là tốt. Nó báo lỗi thì sửa phép đo.
3. Cài lỗi giả, mỗi loại một lỗi, đi qua đúng đường dữ liệu thật (ghi ra FBX rồi nhập lại, ghi vào bản thu rồi đọc lại). Đếm số bắt được. Dự án mẫu: bộ kiểm animation 12/12 lỗi, 6 đối chứng không báo nhầm.
4. Lấy đủ mẫu và ghi `n`. Số từ 6 tới 8 bước chân từng cho kết luận sai.
5. Với thứ quan trọng, đo hai cách độc lập. Trượt chân đi bộ: trung vị 0,50 và 0,49 cm, p90 0,57 và 0,57 cm từ hai cách; từ đó mới tin.
6. Ghi phiên bản của bộ kiểm vào báo cáo. Cùng clip từng cho 47 độ rồi 36 độ, tưởng do tập clip chạy chung; thật ra bộ kiểm được sửa giữa hai lượt.

### 3. Lỗi sản phẩm hay lỗi phép đo

Đi theo thứ tự này trước khi giao ai sửa:

1. **Máy có bận không?** Xem `nvidia-smi`, cửa sổ game khác, Blender đang dựng.
2. **Dữ liệu đã sẵn chưa?** Shader, texture, streaming đã xong chưa.
3. **Công cụ đo có chen vào không?** Chụp ảnh làm khựng khung, cờ hiển thị đổi hình, script tự xoay máy quay.
4. **Có so cùng thứ không?** Cùng khung, cùng góc, cùng bản tệp (`sha256`), cùng cấu hình (đọc từ log).
5. **Ca đối chứng có khác ca thử không?** Hai ca ra y hệt thì phép đo có thể đang hỏng.
6. **Ảnh thường có thấy lỗi không?** Không thấy thì đừng gọi là lỗi hình.
7. Tắt bản sửa rồi đo lại. Lỗi quay lại thì mới chắc nguyên nhân. Ví dụ tóc biến mất: có sửa 860/860 khung đủ tóc, tắt sửa mất 46/105 khung.

### 4. Kiểm độc lập

1. Giao cho agent không tham gia dựng. Đưa tiêu chuẩn và tệp, **đừng đưa kết luận mong muốn**.
2. Yêu cầu tự viết phép đo, không gọi lại script của người làm, đo trên bản chép.
3. Người làm khai "lỗi này báo nhầm" hoặc "cố ý" thì người kiểm vẫn phải tự kiểm từng mục, đồng ý hay không kèm số.
4. Kết luận từng món: Đạt, Đạt có cảnh báo, Phải sửa. Kèm khung hình, tên xương, ảnh khung xấu nhất.
5. Gửi kết luận cho người làm phản biện. Ở dự án mẫu cả hai phía đều từng đúng:
   - Người kiểm thấy kiếm đổi hướng 162 độ trong một khung (khung 21 của clip chém). Người làm không nêu.
   - Người làm chỉ ra người kiểm so sai khung nguồn: clip kéo giãn không đều, khung 14 ứng khung nguồn 49,0 chứ không phải 47,7. Số lệch tay từ "16 tới 38 độ" đúng ra là 5 tới 16 độ.
6. "Cố ý" chỉ giải thích nguyên nhân. Đẹp hay không là quyết định của chủ dự án.

### 5. A/B về tốc độ

1. Đổi **một** biến. Chạy A, B, A (tốt hơn: A, B, B, A). Hai mốc A lệch nhau bao nhiêu thì đó là mức nhiễu.
2. Cả chuỗi chạy trong một lần giữ khóa UE, và **khóa tệp cấu hình** cho tới khi xong.
3. Xác nhận trong log rằng biến đã nhận đúng giá trị.
4. Dùng thời gian GPU khi nghi luồng CPU bị giành; dùng khung p95 cho kết luận cuối.
5. Chênh dưới mức nhiễu thì ghi "chưa phân biệt được". Ở `kit/reports/U1/01/report.md`, mốc lệch gần 1 ms nên 9 trong 20 thay đổi (chênh dưới 1 ms cả khi đứng lẫn khi đi) không kết luận được.
6. Đo ở chỗ nặng nhất, tìm bằng cả lượt đi. Chỗ nặng ở dự án mẫu là P07 tới P08, không phải P06 như đoán.
7. Có ảnh cùng góc trước và sau, để biết nhanh hơn có phải vì mất hình không.
8. Một lượt thì ghi "một lượt". Kết quả tốt nhất ở báo cáo trên (9,8 ms, p95 11,9 ms) vẫn ghi rõ là chưa lặp lại.

### 6. Ảnh làm bằng chứng

1. Chụp từ điểm và góc ghi trong tệp (tuyến, tọa độ, FOV), không chụp tay.
2. Đặt cạnh concept, cùng góc, cùng khung cắt. Ghép một tấm.
3. Ảnh trước và sau phải cùng khung animation và cùng máy quay. Một cặp ảnh camera khác góc từng được duyệt nhầm.
4. Chỉ chụp sau khi shader và texture nạp xong.
5. Chạy quét số hai đầu trên ảnh: % điểm sáng trên 235 **và** % điểm tối dưới 12. Sửa một đầu dễ hỏng đầu kia.
6. Rồi vẫn phải mở ra xem.

### 7. Khi nào ghi đạt

Người điều phối chỉ chốt khi trả lời "có" cho cả sáu câu:

- Mọi dòng trong "Điều kiện đạt" của thẻ có số hoặc ảnh tương ứng?
- Tự mở bằng chứng, và tự đếm lại ít nhất một con số? (Ví dụ lưới: 66 mesh, 86.078 đỉnh, 168.690 tam giác, đếm lại từ tệp.)
- Bằng chứng mới hơn tệp sản phẩm?
- Kết quả đo ở đúng nơi sẽ dùng (trong game, bản đóng gói), không chỉ trong Blender?
- Khác đề bài thì ai quyết, đã ghi chưa? (Ví dụ kiếm 156 cm thay vì 100 cm.)
- Hạn chế còn lại đã ghi vào tóm tắt chưa?

Chưa đủ thì dùng câu đúng mức: "đã duyệt hình, còn kiểm trong UE", "đã biên dịch, chưa đo", "đạt có cảnh báo". Khi một luồng chờ chỉ vì việc thuộc thẻ khác, chốt phần đã đủ để mở khóa, ghi phần chuyển đi.

### 8. Việc thẩm mỹ: chốt trên mockup

1. Người dùng chê "giả", "yếu", "cong" thì đừng sửa mò trong game. Dựng trang so sánh có thanh kéo, trên nền chụp thật, kèm clip mẫu bên cạnh.
2. Có nút chép tham số thành một dòng chữ. Dòng đó là hợp đồng khi đưa vào game.
3. Đổi lời chê thành số trước khi sửa: "tay còn cong" thành phần trăm vươn tay; "yếu" thành quãng tiến, thời gian nén và khựng.
4. Thêm lựa chọn mới thì chứng minh bản mặc định không đổi: so ảnh trang mới với trang cũ (đã đo chênh tối đa 2/255).
5. Cho một người chấm độc lập so với clip mẫu ở mỗi vòng, giữ điểm để thấy tiến hay lùi (6/10 rồi 7,5/10).
6. Đạt trên mockup **chưa** phải đạt trong game. Ghi hai trạng thái riêng.

## Những lần kết luận sai ở dự án mẫu

| Kết luận ban đầu | Sự thật | Lộ ra nhờ | Bài học |
|---|---|---|---|
| Trượt chân p90 24 tới 40 cm | Tối đa 0,58 cm khi đi thẳng; khi quay hướng 2,4 tới 5,5 cm | Bài thử chụp ảnh giữa lúc đo làm khựng 0,13 s; TickGroup bị đặt lại ở dòng sau; chỉ 6 tới 8 bước | Đo xong mới chụp. In `n` và khung dài nhất |
| Game chỉ 8 FPS (125,6 ms, 720p) | Rừng khoảng 14,5 ms ở 1080p trước tối ưu | Cửa sổ game của chủ dự án đang ăn 95% GPU | Ghi tải GPU trước mỗi lượt |
| 5 texture chỉ cỡ 32 | 71/71 đúng cỡ | Hàm đọc trả 32 cho mọi texture khi nền chưa dựng xong | Mọi mục cùng một giá trị là dấu hiệu phép đo hỏng |
| "Xác nhận" đất rừng thiếu vật liệu (ca rô xám) | Do `ShowFlag.Collision 1` | Chụp ảnh thường cùng góc | Đừng nói "xác nhận" từ ảnh có cờ gỡ lỗi |
| "Kênh AO trong GBuffer trắng 255" là bằng chứng AO bị bỏ | Kết luận đúng nhưng bằng chứng hỏng: ca đối chứng cũng 255 | Chạy ca đối chứng | Kết luận phải đứng trên phép đo khác (ép AO 0 rồi 1, đọc mã shader) |
| Mốc gốc FPS dao động lớn | Lượt A2 đã nhận ini mới | Dòng log `Value remains '-0.5'` | Đọc giá trị thật từ log |
| AO đạt vì không mesh nào đen quá 95% | Khăn có 31,2% diện tích nhìn thấy bị đen | Đo diện tích nhìn thấy từ 36 góc | Đo thứ mắt thấy, không đo % texel |
| ORM vũ khí đạt | AO = 0 ở mọi mẫu | Người sau đo lại | Kiểm từng kênh, kể cả kênh tưởng không quan trọng |
| Chém đạt, tự chạy chỉ còn "báo nhầm" | Kiếm bật ngược 162 độ | Agent kiểm độc lập | Người làm đã quen mắt |
| Clip không có lỗi ở mọi khung | Chân tụt tới 4 cm ở **nửa** khung, hông quay 86 rồi 122 độ | Bên âm thanh đo ở 60 Hz | Lấy mẫu nửa khung cho clip 30 fps |
| Đã có số đo sau khi sửa cú nhảy | Tệp số trùng từng byte với bản cũ, chưa ai đo. Đo thật: lần sửa đầu vẫn chìm 9,3 cm, lần hai 0,04 cm trên 12 cú | So nội dung hai tệp | So giờ hoặc `sha256` của tệp kết quả |
| Tay cầm giáo sai, phải sửa tay (dự án giáo) | Thân bị xoay ngược ở 6 khung; tay đúng theo thân sai | Kiểm hướng ngực qua cả 3 góc máy | Lỗi ở ngọn có thể nằm ở gốc: kiểm hông, ngực trước |
| Dáng đòn đã ổn vì mọi số đo tay, giáo, va chạm đều đạt (giáo) | Chân bành, hông thấp hơn gối, do nhiều lần chỉnh tay cộng dồn | Người dùng nhìn; đặt lại cạnh clip, ẩn váy | Mỗi vòng sửa phải so lại **cả dáng** với mẫu, không chỉ thứ vừa sửa |
| Bàn chân đạt (giáo) | Lệch tới 180° so với gối | Chụp ẩn váy | Thứ che khuất thì phải gỡ ra mới soi được |
| Sửa cháy trắng xong | P12 thành đen | Đo thêm % tối, xem ảnh | Đo cả hai đầu |
| Camera bật 90 cm mỗi khung | 30 cm | Quay ở 30 fps cố định | Thước theo khung cần bước thời gian cố định |
| Kiếm bị nâu do vật liệu | Phản chiếu mặt đất | Dựng thẳng so nằm ngang: (38,43,60) và (23,23,27) | Đổi môi trường trước khi sửa vật liệu |
| Bản đóng gói lỗi vì `Canonical table chunk not found` | Dòng thông tin | Đọc mã nguồn dòng log | Cho qua đúng chuỗi, đừng tắt cả bộ lọc |
| Lệnh chạy thành công | Dừng giữa chừng | Mã thoát là của `tail` | `set -o pipefail`, hoặc kiểm tệp `.OK` do script tự ghi |
| Tay đã duỗi hết | Mới vươn 88 đến 91%, khuỷu cong khoảng 57° ở mức 88% | Chủ dự án nhìn thấy, rồi đo phần trăm vươn | Mắt người nhạy với khuỷu; đo góc, đừng đo khoảng cách |
| Clip đòn 4 mới đã vào game đủ | Capsule vẫn đi 50 cm theo bảng cũ, chân trượt khoảng 16 cm | Đo quãng tiến trong game | Kiểm cả dữ liệu đi kèm clip, không chỉ tệp FBX |
| Lửa vẽ lệch kiếm do sai phép chiếu | Phép chiếu đúng, ảnh trễ một khung | So vị trí kiếm với ảnh kề trước và sau | Hai nguồn dữ liệu theo khung thì thử lệch ±1 trước |
| Trang mockup chậm, 67–90 ms | 4,4 đến 4,7 ms khi mở một mình | Đóng các trang khác rồi đo lại | Đếm trang đang mở trước khi tối ưu |

## Công thức dùng lại

### Cài lỗi giả vào bản ghi thật

Từ `audio/_nguon/do_doi_chung.py`. `g.do` là hàm đo; `g0` là kết quả gốc. Mỗi dòng làm hỏng một thứ rồi đọc danh sách lỗi trả về. Kết quả: 7/7 bị bắt.

```python
def ham(e, i, n=1): return {k: np.concatenate([np.delete(v, i) if n == 0 else np.insert(v, i, v[i])]) for k, v in e.items()}
g0 = g.do(D, w, E, F); R['goc'] = dict(loi=g0['loi'], tre=g0['tre_ghi_am_ms'].get('trung_vi'))
r = g.do(D, np.roll(w, 4800, 0), E, F); R['dich_wav_100ms'] = dict(tre=r['tre_ghi_am_ms'].get('trung_vi'), vut_moc=r['lech_vut_moc_ms'].get('trung_vi'), vut_moc_goc=g0['lech_vut_moc_ms'].get('trung_vi'))
V = [i for i in range(len(E['am'])) if E['loai'][i] == 'am' and E['am'][i].startswith(g.VUT)]
R['bo_mot_vut'] = g.do(D, w, ham(E, V[0], 0), F)['loi']; R['vut_hai_lan'] = g.do(D, w, ham(E, V[0], 1), F)['loi']
e = copy.deepcopy(E); e['khung'] = E['khung'].copy(); yen = np.nonzero((F['toc_do'] < 5) & (F['montage'] == '') & (F['t_game'] > 5))[0][30]; b = [i for i in range(len(E['am'])) if E['am'][i].startswith('SFX_Buoc')][0]; e['khung'][b] = F['khung'][yen]; R['buoc_luc_dung_yen'] = g.do(D, w, e, F)['loi']
x = w.copy(); x[20*48000:21*48000] = 0; R['im_1s'] = g.do(D, x, E, F)['loi']; R['to_gap_6_lan'] = g.do(D, w*6, E, F)['loi']
f = dict(F); f['gio'] = F['gio'].copy(); q = (F['t_game'] > 48) & (F['t_game'] < 50); f['gio'][q] *= .5; R['gio_sut_nua'] = g.do(D, w, E, f)['loi']
```

Với animation: `anims/kiem/script/a10_qa_loi.py` ghi clip có lỗi cố ý ra FBX thật, để lỗi đi qua đúng đường xuất và nhập.

### PASS phải có bằng chứng thật

Từ `kit/tools/next_task.py`. Tệp phải nằm dưới đúng thư mục thẻ, tồn tại, không rỗng.

```python
    done=set();issues=[];active=[];ready=[];waiting=[]
    for key,t in tasks.items():
        rec=state[key];code=rec['status'];pending=[d for d in t['requires'] if d not in done]
        if code=='PASS':
            why=[]
            if pending:why.append('prerequisites '+','.join(pending))
            if not rec.get('summary','').strip():why.append('missing summary')
            if not rec.get('evidence'):why.append('no evidence')
            for ev in rec.get('evidence',[]):
                f=(root/ev).resolve()
                if (root/'reports'/key) not in f.parents or not f.is_file() or not f.stat().st_size:why.append('invalid evidence '+ev)
            if why:issues.append(key+' '+', '.join(why))
            else:done.add(key)
        elif code not in ['TODO','ACTIVE','BLOCKED','REWORK']:raise ValueError('unknown status '+key)
        elif code=='BLOCKED':waiting.append(key+' '+(rec.get('summary') or 'reason missing'))
        elif not pending:
            if code=='ACTIVE':active.append(key)
            else:ready.append(key)
        elif code=='ACTIVE':issues.append(key+' prerequisites '+','.join(pending))
```

### Ghi tải máy và chờ GPU rảnh

Từ `pipeline/dong_goi/game.sh`. Cùng tệp có `canh_khac()`: trong lúc đo, thấy bản game khác chạy thì đánh dấu bỏ kết quả.

```bash
tai_nen() { nvidia-smi --query-gpu=utilization.gpu,memory.used,clocks.sm,temperature.gpu --format=csv,noheader; powershell.exe -NoProfile -Command "'CPU '+[int](Get-CimInstance Win32_Processor).LoadPercentage+'%, RAM trong '+[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)+' GB'" | tr -d '\r'; }
gpu_ranh() { local s=0 i; for i in 1 2 3 4 5; do s=$((s+$(nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader,nounits | head -1))); sleep 1; done; GPU_TB=$((s/5)); [ $GPU_TB -le ${NGUONG_GPU:-12} ]; }
```

### FPS và p95 từ một cột mili giây

Từ `kit/tools/frame_stats.py`. FPS trung bình tính từ tổng thời gian, không phải trung bình của FPS từng khung. Cần ít nhất 30 giây.

```python
    count=len(vals);elapsed=math.fsum(vals);p95=sorted(vals)[math.ceil(count*.95)-1];meanfps=1000*count/elapsed
    return dict(frames=count,duration_seconds=round(elapsed/1000,4),mean_fps=round(meanfps,3),
                p95_ms=round(p95,4),max_ms=round(max(vals),4),sample_30s=elapsed>=30000,
                target_met=elapsed>=30000 and p95<=16.7 and meanfps>=60)
```

### Bỏ qua cảnh báo vô hại theo đúng chuỗi

Từ `pipeline/dong_goi/kiem_log.py`.

```python
    xau = [l for l in xau if not re.search(r'aqProf\.dll|VtuneApi(32e)?\.dll|WinPixGpuCapturer\.dll|Display: FShaderMaterializationTableRegistry: Canonical table chunk not found', l)]      # cong cu do khong cai tren may, engine luon thu nap
```

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Người làm tự chạy bộ kiểm và tự giải thích | Bỏ sót kiếm bật ngược | Thay bằng agent kiểm riêng | Để tự soát trước khi giao thì vẫn nên |
| Ngưỡng cứng cho độ giật (13 cm mỗi khung) | Bắt nhầm cú chém thật, và khung lỗi thật chỉ 1,03 lần ngưỡng nên lọt | Chuẩn theo clip nguồn | Khi không có nguồn tham chiếu |
| Ánh xạ thời gian đều giữa clip và nguồn | Lệch giả 16 tới 38 độ | Thay bằng tự căn theo hông, ngực, đầu, chân | Clip không kéo giãn |
| Miễn phép đo lơ lửng cho clip có pha bay | Lọt đoạn hai chân cách sàn 3,8 cm | Chỉ miễn đúng đoạn rời đất tới chạm đất đã khai | Không |
| A/B `r.AllowStaticLighting` theo số | B lần 1 và lần 2 lệch 15,2 và 23,8 ms | Nhiễu quá lớn, quyết theo hình | Khi máy rảnh hẳn |
| Dùng % điểm tối để chọn bản ánh sáng ở P15 | Gần 0 ở mọi bản | Số không phân biệt được | Không |

## Bẫy

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Lượt đo đầu chậm hơn hẳn | Dựng shader, texture lần đầu, hoặc hai bản game cùng nạp (khung đầu 46,8 s) | Chạy hâm một lượt rồi bỏ |
| Chênh lớn giữa hai lượt giống nhau | Blender chạy cùng, luồng CPU bị giành | Ghi CPU, lặp lại, dùng thời gian GPU |
| Số trong báo cáo lấy nhầm lượt | Nhiều thư mục lượt tên giống nhau (lượt tắt sương ghi thành mốc) | Tên thư mục có cấu hình, ghi đường dẫn cạnh số |
| Báo đạt nhưng map vẫn cũ | Tệp cấu hình đã sửa, map chưa dựng lại | So giờ lưu map với giờ sửa |
| Bộ lọc tên loại nhầm món | `.001` do Blender thêm; "body high" nằm trong tên món khác | In danh sách món bị loại, đếm lại |
| Script kiểm báo qua dù vượt đề bài | Giới hạn đã nới (`a19_check.py`, 70 lên 140) | So ngưỡng trong script với đề bài trước khi tin |
| Cùng một bài báo cáo có hai số | Bản cũ chưa đính chính | Thêm khối "Đính chính" ở đầu, sửa số trong bảng |
| Ảnh chụp bằng trình duyệt ẩn không đổi sau khi sửa | Lượt chụp hết giờ, tệp cũ còn đó | Xóa tệp ra trước mỗi lượt; đừng chạy nhiều trình duyệt ẩn cùng lúc |

## Cổng kiểm

| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Bộ kiểm bắt lỗi giả | Bắt đủ mọi loại, 0 báo nhầm trên đối chứng | Cài lỗi qua đường dữ liệu thật | Lỗi giả quá to thì dễ bắt; thử cả mức sát ngưỡng |
| Khung hình | p95 tối đa 16,7 ms, từ 30 giây | CSV, `frame_stats.py` | VSync, giới hạn FPS, độ nét tự đổi; tắt trước khi đo |
| Mốc A trước và A sau | Lệch nhau nhỏ hơn nửa mức chênh cần kết luận **(kiến thức chung)** | Cùng lượt khóa | Cấu hình đổi giữa chừng |
| Sửa cháy sáng ở nhân vật | Dưới 1% điểm trên 235, không có mảng dưới 12 | 8 hướng quay, đọc ảnh | Ngưỡng tối không thay được mắt |
| Rà thẻ | Mọi `PASS` qua `next_task.py`, và người đọc đã mở tệp | Script cộng người | Script chỉ biết tệp có tồn tại |

## Chưa giải quyết

- 14 bài hồi quy (`T01` tới `T14`, `kit/templates/test_log.csv`) chưa chạy trên bản đóng gói.
- Cấu hình FPS thắng cuộc mới đo một lượt, chưa có mốc gốc sạch đo sau nó.
- 13/26 thẻ đạt khi dừng. Phần lớn thẻ còn lại đã có sản phẩm trong game nhưng thiếu ảnh hoặc báo cáo. Nên thu bằng chứng ngay khi làm, để dồn cuối tốn thêm lượt UE.

## Bài học từ làng chợ cháy (31-12-2026)
- **Mốc đo phải chỉ đọc.** Kế hoạch chụp ảnh chép từ kế hoạch đo mang theo khóa `ket_qua` và đã ghi đè mốc ban đầu. Cất mốc ở tên khác và cho mỗi lượt đo một tệp ra riêng.
- **Đo lại mốc cùng lúc với bản mới.** Số đo cách nhau vài giờ không so thẳng được; xem bảng ở `ue-anh-sang-va-hieu-nang.md`.
- **Số 0 lỗi phải đi kèm lượng việc đã làm:** quãng đường, số điểm, số vật đã kiểm.

## Bài học từ lâu đài đổ nát (01-01-2027)

- **Máy bận làm số đo lệch tới 4 ms.** Đo khi Painter và Blender còn chạy đã khiến bản mới bị nghi oan. Tìm tiến trình bằng tên đầy đủ (`Adobe Substance 3D`); chuỗi `painter` không khớp vì tên bị cắt.
- **Máy thử tự chụp ảnh cũng làm sai số đo.** Chuỗi đòn đo ra chậm 0,2 giây mỗi đòn; thật ra mỗi ảnh 1080p làm khựng 0,25 giây. Chụp ở 640x360 thì hai bản bằng nhau.
- **Bài thử báo không đạt thì chạy nó trên bản cũ trước khi đi sửa.** Ba mục không đạt đều có sẵn từ trước, hai mục do luật kiểm đã cũ (đòi chuỗi 5 đòn, coi thư mục mới là đồ lạ).
- **Nhân vật đứng yên trong bài thử có thể do vật cản**, không phải lỗi di chuyển. Mở ảnh ra xem trước khi sửa mã.
- **Lỗi lúc có lúc không: đo tỉ lệ trước, rồi mới thử cách sửa.** Văng 4 trên 8 lần thì 6 lần sạch liên tiếp có ý nghĩa (cơ hội do may 1/64). Chưa biết tỉ lệ thì "chạy được 3 lần" chưa nói lên gì.

## Nguồn

- Thẻ, mẫu, công cụ: `kit/AGENTS.md`, `kit/templates/report.md`, `kit/tools/next_task.py`, `kit/tools/frame_stats.py`
- Rà 26 thẻ: `kit/reports/ra_soat_the.md`
- Kiểm animation độc lập: `kit/reports/A10/qa_v3/nhan_dinh.md`, `kit/reports/A10/qa_v3_sua1/nhan_dinh.md`, `kit/reports/A10/qa_v3_dot2/nhan_dinh.md`; script `anims/kiem/script/a10_qa_chay.py`
- Tối ưu FPS cụ thể: xem `ue-anh-sang-va-hieu-nang.md` cùng thư mục. A/B FPS: `kit/reports/U1/01/report.md`
- Đối chứng âm: `kit/reports/A22/02/vong1/am1/doi_chung.json`
- Ảnh đáng xem: `kit/reports/A18/03/kiem_mang_xam.jpg` (lỗi giả do cờ hiển thị), `kit/reports/U1/01/truoc_sau.jpg` (cặp trước sau đúng cách)
