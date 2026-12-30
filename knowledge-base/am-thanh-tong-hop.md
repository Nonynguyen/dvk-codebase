---
name: am-thanh-tong-hop
description: Dùng khi cần làm âm thanh game không có mẫu thu, bằng Python - gió, sóng, lá, giọt nước, bước chân theo mặt đất, giáp xích, vút kiếm; từ khóa - vòng lặp liền mạch, LUFS, SoundWave, bước chân theo phase, bản đồ mặt đất, ghi âm trong game, -benchmark mất tiếng.
tools: Python 3.12 (numpy 2.5.5, scipy 1.18.1), Unreal Engine 5.9 (C++ và Python editor), Blender 5.2.2 chạy nền (chỉ đọc FBX), MSVC 14.44, ffmpeg.
---
# Âm thanh tổng hợp bằng mã và gắn vào UE

## Dùng khi nào

Dùng khi demo cần đủ tiếng mà không muốn vướng bản quyền, hoặc khi cần tiếng khớp từng khung với animation còn đổi liên tục. Cần giọng người thì đừng tổng hợp. C++ gameplay và nhập UE nói chung: xem `ue-gameplay-cpp.md`, `ue-nhap-va-dung-map.md`.

## Tóm tắt

- 38 WAV sinh từ một script 259 dòng, hạt giống cố định theo tên tệp: chạy lại ra đúng từng byte. Không cần kho mẫu, không vướng quyền.
- **Vòng lặp liền là do cách dựng**: mọi thứ tuần hoàn (nhiễu, đường biến thiên, STFT chập vòng). Không cần cắt nối hay crossfade.
- **Đỉnh của tiếng vút nằm ở giây biết trước trong tệp** (0,120 s nhẹ, 0,170 s mạnh). Gọi phát sớm đúng chừng đó để đỉnh âm rơi vào đỉnh chém.
- **Bước chân đếm theo phase của node di chuyển, không theo AnimNotify.** Node tự lấy tư thế thì notify trong clip không kêu.
- **Kiểm tệp WAV là chưa đủ.** Ghi âm ngay trong game lộ ba lỗi: bước trễ 47 tới 59 ms, sai mặt đất, nhỏ hơn mức đặt 3 tới 6 dB.
- **`-benchmark` tắt hẳn âm.** Muốn dựng phim có tiếng: `-Deterministic -fps=30 -DeterministicAudio`, không kèm `-nosound`.
- Số đo đạt, nhưng **chưa có người nghe duyệt chính thức**. Đo không thay được tai.

## Quy trình

Gốc: `audio`, script ở `_nguon`.

### 1. Tổng hợp: `python tao_am.py [tên lọc]`

Ra 48 kHz, 16 bit. Nền lặp stereo, đỉnh −4 dBTP; tiếng đơn mono, đỉnh −3 dBTP. Cách dựng từng nhóm:

| Nhóm | Số tệp, dài | Thành phần | Trọng tâm phổ đo được |
|---|---|---|---|
| Sóng bờ đá | 1, 36 s | 7 con sóng: dâng 95 Hz, vỡ 700 Hz rơi xuống, bọt 5200 Hz, sỏi lăn theo nước rút | 2390 Hz |
| Gió đồng | 1, 40 s | Dải 330 Hz đổi theo cơn, cỏ khô 4300 Hz, rít 610 Hz hẹp ở đỉnh cơn | 967 Hz |
| Lá rừng | 1, 32 s | Hai dải 2900 và 6400 Hz cùng 170 chiếc lá chạm nhau mỗi giây, dày theo cơn gió | 5548 Hz |
| Giọt sau mưa | 1, 32 s | 4,6 giọt mỗi giây: 40% trên lá, 35% xuống vũng (tách rồi bọt khí), 25% đất mềm; vang ngắn | 1915 Hz |
| Bước đất ẩm | 5, 0,46 s | Thân trầm 170 xuống 72 Hz, nhiễu dưới 1700 Hz, tiếng nhép quét lên, bọt | 680 tới 765 Hz |
| Bước đá | 5, 0,42 s | Cú gõ rất ngắn 900 tới 9000 Hz, cộng hưởng tấm 820 Hz, hạt sỏi | 1910 tới 2066 Hz |
| Bước cỏ | 5, 0,46 s | Thân trầm nhẹ, 90 tới 150 hạt cọng cỏ 1400 tới 7500 Hz | 1961 tới 3111 Hz |
| Giáp và xích | 5, 0,5 tới 0,68 s | 2 tới 4 tấm mỏng, 45 tới 80 mắt xích | 2429 tới 3273 Hz |
| Váy | 3, 0,46 tới 0,56 s | Nhiễu dải 1700 Hz có đường bao lên xuống | 4107 tới 4627 Hz |
| Vút kiếm | 3 nhẹ, 2 mạnh | Nhiễu có tần số chạy theo tốc độ mũi kiếm | nhẹ khoảng 2650, mạnh 1113 tới 1359 Hz |
| Chống kiếm, nhấc kiếm | 1, 1 | Cú cắm, lưỡi ngân ngắn; sột, đất rơi | 1149 và 2708 Hz |
| Nhảy, chạm đất | 2, 2 | Nghiến đế, váy phần phật; hai chân lệch 12 tới 34 ms, giáp dồn xuống | 1306 tới 1958 Hz |

Mẹo khiến tiếng nghe thật hơn (đã dùng trong mã):

1. **Kim loại không hài.** Tấm mỏng dùng tỉ lệ 1; 1,59; 2,14; 2,30; 2,65; 2,92... Vòng xích dùng 1; 2,83; 5,42. Dùng bội số nguyên nghe như chuông **(kiến thức chung)**.
2. **Đồ mặc trên người tắt nhanh.** Tấm giáp tắt trong 20 tới 60 ms vì có quai da giữ.
3. **Thời gian tiếp xúc quyết định độ cứng.** Tham số `tx` trong `mode()`: càng ngắn càng chói.
4. **Bước chân có hai cú**: gót trước, mũi giày sau 55 tới 95 ms. Âm chính bắt đầu ngay mẫu đầu để canh được.
5. **Mỗi bước kèm một chút giáp.** Đá nhiều nhất (0,95), đất và cỏ ít hơn (0,42 và 0,34).
6. Vút kiếm: cao độ đi theo tốc độ, thêm rung 24 tới 38 Hz như lưỡi nghiêng khi bay.
7. Stereo: hai kênh có phần nhiễu chung và phần riêng, cơn gió lệch nhau 0,16 tới 0,22 s.

### 2. Kiểm tệp và tính âm lượng: `python kiem_am.py`

1. Đọc lại từ WAV, đo đỉnh thật, DC, mép nối, phổ, độ khác nhau giữa các biến thể.
2. Âm lượng gợi ý = mức muốn có trừ mức đo được. Nền đo bằng LUFS, tiếng ngắn đo mức K-weighted cao nhất trong 100 ms (LUFS cả tệp vô nghĩa với tiếng 0,4 s).
3. Mức muốn có, chọn trên giấy:

| Nhóm | Mức | Nhóm | Mức |
|---|---|---|---|
| Sóng, gió, lá, giọt | −27, −31, −32, −35 LUFS | Vút nhẹ, vút mạnh | −20, −16,5 |
| Bước đất, đá, cỏ | −25, −23, −27 | Chống, nhấc kiếm | −21, −25 |
| Giáp, váy | −30, −35 | Nhảy, chạm đất | −23, −18 |

4. Nhân thêm phần bù đo trong game: nền +3,1 dB, tiếng có vị trí +6,4 dB (`BU` trong script).
5. Ra `audio.json` (âm lượng, sha256, phổ), `audio_sources.csv` (xuất xứ).

### 3. Mốc phát theo clip: `do_clip.py` rồi `tao_su_kien.py`

1. `do_clip.py` chạy trong Blender nền, đo độ cao bàn chân và vị trí mũi kiếm mỗi **nửa khung** của mọi FBX:
```bash
blender.exe -b -t 4 --factory-startup --python-exit-code 1 -P do_clip.py -- audio/_nguon/do_clip.json
```
2. `python tao_su_kien.py` gộp số đo với `anim_info.json` của người làm animation, ghi `events.json` và bảng C++ `cpp_de_xuat/DVKAudioTable.inl`. Kết quả hiện tại: 99 sự kiện, 15 clip, 19 mốc khai sẵn, 80 mốc suy từ đo.
3. Dòng cuối `LOI` phải là `[]`. FBX đổi sau khi đo là báo lỗi (so `sha256`), để không phát tiếng theo clip cũ.
4. Quy tắc đặt mốc: chân chạm khi xương mũi bàn chân xuống dưới 2,4 cm sau khi đã nhấc trên 3 cm; giáp kêu lúc tay **hãm** (sau nhát tối đa 3 khung); váy 2 khung trước nhát; tiếng vút và tiếng giáp hãm tay phải phát trước `khung_noi`, để nối đòn sớm vẫn nghe đủ.
5. Trừ thời gian sớm: vút nhẹ 0,120 s, vút mạnh 0,170 s, nhấc kiếm 0,140 s, váy 0,200 s.

### 4. Bản đồ mặt đất: `tao_mat_dat.py`

1. Đọc màu đỉnh địa hình từ FBX, tính trọng số lớp **đúng công thức của vật liệu**, lấy lớp mạnh nhất cho mỗi ô 1 m.
2. Gộp thành ba loại: đất, cỏ, đá. Nén dạng `a153d2a57`, ra `DVKGroundMap.inl` (508 m mỗi hàng, 13,8 KB).
3. Trong game: dò tia ngắn dưới bàn chân. Có Physical Material thì dùng. Trúng địa hình thì tra bản đồ. Trúng rễ, cây thì đất. Còn lại là đá.
4. Địa hình đổi thì phải chạy lại script này và biên dịch lại.

### 5. Nhập UE: `pipeline/ue_final/b7_am_thanh.py`

1. Gán `factory=unreal.SoundFactory()` trong `AssetImportTask` để không đi qua Interchange.
2. Âm lượng ghi vào `SoundWave.volume`. Nền: `looping`, không attenuation, `VirtualizationMode.PLAY_WHEN_SILENT` để âm lượng về 0 rồi lên lại không quay về đầu tệp.
3. Tiếng có vị trí: `SoundAttenuation` hình cầu, nghe đủ trong 600 cm, tắt dần thêm 2500 cm, kiểu `NATURAL_SOUND` (camera cách nhân vật khoảng 3 m).
4. `SoundConcurrency`, `STOP_OLDEST`: bước 3, kiếm 2, giáp và váy 5, nhảy 2.
5. Script so `sha256` với `audio.json`, lệch là dừng; đọc lại thuộc tính sau khi ghi. Chạy trong 2 giây cho 38 tệp.

### 6. Phát trong C++

Mã: `game/DaoVongKiem/Source/DaoVongKiem/DVKAudio.cpp`. Một lớp thường (`FGCObject`), nhân vật giữ và gọi `Tick`.

- **Đòn, nhảy, chống kiếm**: mỗi khung đọc vị trí montage, phát mọi mốc nằm trong `(From, To]`, cộng thêm `Lead` 0,03 s. Dùng cách này thay AnimNotify vì tiếng phải bắt đầu trước đỉnh chém.
- **Ngắt trước đỉnh** thì `FadeOut(0.03)` tiếng vút. Qua đỉnh rồi thì để tự hết.
- **Đi, chạy**: node tự tăng `StepCount` mỗi nửa pha (trái ở 0, phải ở 0,5), đẩy ra qua `FAnimInstanceProxy::PostUpdate`. Đếm sớm 0,06 pha.
- **Chống bước kép**: hai bước cách dưới 0,15 s thì bỏ một; tốc độ dưới 40 cm/s thì không bước.
- **Chống lặp**: không phát lại biến thể vừa phát; cao độ 0,96 tới 1,04; âm lượng 0,88 tới 1,0.
- **Nền theo vùng**: bốn nền chạy suốt, hệ số nội suy từ 18 điểm tuyến theo `1/(d² + 300²)²`, `FInterpTo` tốc độ 1,2 (hàm `TickBeds`). Mỗi nền vào ở một giây ngẫu nhiên. Trọng số vùng tính từ khoảng cách tới biển và số cây trong 22 m.
- `PublicDependencyModuleNames` cần thêm `"PhysicsCore"` để đọc Physical Material.

### 7. Ghi âm trong game rồi đo

1. Cờ `-DVKRecord -DVKOut=<thư mục>` (chỉ có ở bản không phải Shipping). Ra `am_tong.wav` 32 bit float, `am_su_kien.csv` (mỗi tiếng đã gọi), `am_khung.csv` (mỗi khung: chân, mũi kiếm, montage, hệ số nền).
2. Lệnh chuẩn: `audio/_nguon/chay_kiem.sh`. Dựng ngoài tuyến nên âm theo đúng khung hình, không phụ thuộc máy bận.
3. `python do_game.py <lượt>` ra `do.json`: đếm tiếng vút mỗi đòn, lệch so với mũi kiếm, bước so với lúc chân đặt, tiếng lúc đứng yên, khoảng im, nhảy bậc của nền.
4. `python do_muc.py <lượt>` tính mức thật từng nhóm; `do_nen.py` tính hệ số từng nền thẳng từ WAV.
5. `python do_doi_chung.py <lượt>` làm hỏng bản ghi để chắc phép đo còn bắt lỗi.
6. Sửa, chạy lại cả vòng.

### 8. Lớp tiếng cho hiệu ứng chém (thử nghiệm)

`audio/fx_heavy/tao_fx.py` dùng lại các khối của `tao_am.py`, ra 8 tệp `SFX_FX_*`, nhập bằng `pipeline/ue_final/b8_heavy_fx.py`:

| Nhóm | Số bản | Cách dựng |
|---|---|---|
| Gầm (`Gam`) | 1 | Dâng 0,58 s từ 46 lên 98 Hz, thêm hài 2 và 3 để loa nhỏ nghe được, cắt gọn trước cú vút |
| Xé (`Xe`) | 3 | Nổ gọn, dải cao quét xuống, thân trầm rơi, thép ngân; đỉnh khoảng 0,03 s sau đầu tệp |
| Dập (`Dap`) | 2 | Thân trầm và sỏi, chồng lên tiếng chạm đất |
| Tàn (`Tan`) | 2 | 64 tiếng lách tách thưa dần |

- Phát sớm hơn đỉnh hình. Montage đang chạy nhanh thì đổi giờ thật ra giờ clip: 0,03 s thật × 1,8 = 0,054 s trong clip.
- Nhóm này do `DVKHeavyFX.cpp` gọi, **không** qua `DVKAudioTable.inl`, nên bài đếm "một đòn một tiếng vút" không bị ảnh hưởng.
- Mỗi đòn một cao độ (`Pitch` trong `Strikes`: 1,28 / 1,22 / 1,12 / 0,94) để ba bản tiếng xé đủ dùng cho cả chuỗi.
- **Đừng làm tiếng lửa "gắt" bằng dải 2,5 tới 8 kHz**: chủ dự án nghe là chói. Tiếng chém lửa phải là "vù": lấy tiếng lửa CC0, san phẳng phổ, rồi cho dải trầm 150 tới 650 Hz dâng và hạ theo tốc độ kiếm, đỉnh trùng nhát chém, cắt trên 2,6 kHz (`audio/fx_lua/tao_lua2.py`).
- **Tiếng phép bật lửa: không dùng `tam()` hay sin tắt dần trên 400 Hz**, nghe thành tiếng chuông "keng". Chất fantasy lấy từ cú dập trầm, lửa qua cộng hưởng dưới 320 Hz, hợp xướng mờ và vang. `audio/fx_lua/do_keng.py` tìm đỉnh phổ hẹp kéo dài: bản bị chê 19 tới 27 dB, bản sửa dưới 7 dB, ngang tiếng lửa thuần.

### Đổi gì thì chạy lại gì

| Đổi | Chạy lại, đúng thứ tự |
|---|---|
| WAV | `tao_am.py`, `kiem_am.py`, `tao_su_kien.py`, `b7_am_thanh.py` |
| Clip FBX | `do_clip.py` (Blender), `tao_su_kien.py`, chép tay `DVKAudioTable.inl` vào Source, biên dịch |
| Địa hình | `tao_mat_dat.py` (Blender), chép tay `DVKGroundMap.inl`, biên dịch |
| Mức âm | Sửa `DICH` hoặc `BU` trong `kiem_am.py`, chạy nó, `tao_su_kien.py`, `b7_am_thanh.py` |

## Công thức dùng lại

### Vòng lặp liền theo cấu tạo

Từ `audio/_nguon/tao_am.py`. `SR=48000, W=1024, H=256`. Độ dài phải chia hết cho `H`. Các đoạn dưới gọi vài hàm nhỏ ở đầu tệp (`rg`, `giay`, `loc`, `chuong`, `PHI`, `VONG`): chép kèm. `cham()` cho đường biến thiên tuần hoàn (cơn gió), `to_mau(..., True)` tô phổ theo thời gian rồi chập vòng.

```python
def cham(r, n, lo, hi, buoc=1):
    """Đường biến thiên chậm, tuần hoàn, trung bình 0, độ lệch chuẩn 1; mỗi mẫu cách nhau buoc/SR."""
    f = np.fft.rfftfreq(n, buoc/SR); X = np.where((f >= lo) & (f <= hi), 1/np.sqrt(np.maximum(f, 1e-6)), 0)*np.exp(2j*np.pi*r.random(f.size))
    y = np.fft.irfft(X, n); return y/y.std()
def to_mau(nhieu, G, vong):
    """Tô phổ biến thiên theo thời gian: nhieu (n), G(f, khung). vong=True: mọi thứ tuần hoàn nên mép nối khít tuyệt đối."""
    n = nhieu.size
    if vong:
        assert n % H == 0
        m = 8; x = np.concatenate([nhieu[-m*H:], nhieu, nhieu[:m*H]])
        _, _, Z = stft(x, SR, nperseg=W, noverlap=W-H, boundary=None, padded=False)
        k = (np.arange(Z.shape[1])-m+W//(2*H)) % (n//H)
        _, y = istft(Z*G[:, k], SR, nperseg=W, noverlap=W-H, boundary=False)
        return y[m*H:m*H+n]
    x = np.concatenate([nhieu, np.zeros((-n) % H)]); _, _, Z = stft(x, SR, nperseg=W, noverlap=W-H)
    _, y = istft(Z*G[:, np.minimum(np.arange(Z.shape[1]), G.shape[1]-1)], SR, nperseg=W, noverlap=W-H)
    return y[:n]
F = np.fft.rfftfreq(W, 1/SR); LF = np.log2(np.maximum(F, 20))[:, None]
def dai(tam_hz, rong_oct): return np.exp(-0.5*((LF-np.log2(np.atleast_1d(tam_hz))[None, :])/rong_oct)**2)*(F[:, None] > 25)
```

### Kim loại bị gõ

Cùng tệp. `f` tần số riêng, `d` thời gian tắt, `tx` thời gian tiếp xúc.

```python
def mode(n, t0, f, d, a, r, tx=2e-4):
    """Tổng dao động tắt dần. f Hz, d giây (tắt 1/e), a biên độ; tx: thời gian tiếp xúc, càng cứng càng ngắn."""
    y = np.zeros(n); i0 = giay(t0)
    if i0 >= n: return y
    f, d, a = map(np.atleast_1d, (f, d, a)); L = min(n-i0, giay(float(d.max())*8)+64); t = np.arange(L)/SR
    ok = f < 20000; f, d, a = f[ok], d[ok], a[ok]
    a = a/(1+(f*tx*2.2)**2)
    s = (a[:, None]*np.exp(-t/d[:, None])*np.sin(2*np.pi*f[:, None]*t+r.uniform(0, .6, f.size)[:, None])).sum(0)
    s *= 1-np.exp(-t/max(tx, 5e-5)); y[i0:i0+L] = s; return y
def tam(n, t0, f0, tat, r, k=9, tx=2e-4, a=1.):
    """Tấm giáp bị gõ; quai da giữ nên tắt nhanh."""
    q = np.array(PHI[:k])*r.normal(1, .025, k); f = f0*q; return a*mode(n, t0, f, tat/q**.8*r.uniform(.7, 1.3, k), r.uniform(.35, 1, k)/q**.35, r, tx)
def mat_xich(n, t0, r, a=1., f=None):
    f0 = f or r.uniform(2300, 4600); q = np.array(VONG)*r.normal(1, .02, 3); return a*mode(n, t0, f0*q, r.uniform(.006, .028)/q**.5, [1, r.uniform(.4, .9), r.uniform(.1, .4)], r, 6e-5)
```

### Vút kiếm có đỉnh ở giây biết trước

```python
def vut(k, manh):
    """Vút kiếm: xoáy khí sau lưỡi, tần số tỉ lệ tốc độ mũi. Đỉnh đặt đúng 0,120 s (nhẹ) và 0,170 s (mạnh) sau đầu tệp."""
    r = rg('vut_%s_%d' % ('manh' if manh else 'nhe', k)); d0 = .170 if manh else .120; T = .62 if manh else .42; n = giay(T); t = np.arange(n//H+3)*H/SR
    len_, ha = (.052*r.uniform(.92, 1.1), .082*r.uniform(.9, 1.2)) if manh else (.036*r.uniform(.9, 1.12), .056*r.uniform(.88, 1.2)); v = np.exp(-0.5*((t-d0)/np.where(t < d0, len_, ha))**2); v2 = np.exp(-0.5*((t-d0)/np.where(t < d0, len_*1.5, ha*1.6))**2)
    c0 = (760 if manh else 1250)*r.uniform(.88, 1.14); f = 170+(c0-170)*v2
    G = dai(f, .42)*v+.55*dai(f*2.1, .50)*v**1.4+.22*dai(np.minimum(f*4.6, 9500), .75)*v**1.8+(1.0 if manh else .35)*dai(f*.42, .55)*v**.9
    y = to_mau(r.standard_normal(n), G, False); y /= np.abs(y).max(); tt = np.arange(n)/SR
    y *= 1+.16*np.sin(2*np.pi*r.uniform(24, 38)*tt+r.uniform(0, 6))      # lưỡi nghiêng nhẹ trong đường chém
    fr = np.interp(tt, t, f); y += .10*np.sin(2*np.pi*np.cumsum(fr*1.02)/SR+3*loc(r.standard_normal(n), 5, 60))*np.interp(tt, t, v**1.6)
    q = np.array(PHI[:5])*r.normal(1, .01, 5); y += .016*np.interp(tt, t, v2)*np.sin(2*np.pi*2350*q[:, None]*tt).sum(0)/3      # ánh thép rất nhẹ
    if manh: y += .30*loc(r.standard_normal(n), 50, 190)*np.interp(tt, t, v2)*2.2
    return y
```

### Đo LUFS và mức tiếng ngắn

Từ `audio/_nguon/kiem_am.py`. Hệ số chỉ đúng ở 48 kHz.

```python
def K(x):
    """Bộ lọc K theo ITU-R BS.1770, hệ số cho 48 kHz."""
    y = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x); return lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], y)
def khoi(x, cua, buoc): c = np.cumsum(np.concatenate([[0], (K(x)**2).sum(0)])); i = np.arange(0, max(c.size-1-cua, 0)+1, buoc); return (c[np.minimum(i+cua, c.size-1)]-c[i])/cua
def lufs(x):
    p = khoi(x, int(.4*SR), int(.1*SR)); L = -.691+10*np.log10(p+1e-12); p = p[L > -70]; g = -.691+10*np.log10(p.mean())-10; return float(-.691+10*np.log10(p[(-.691+10*np.log10(p)) > g].mean()))
def to100(x): return float(-.691+10*np.log10(khoi(np.pad(x, ((0, 0), (0, 4800))), 4800, 240).max()+1e-12))      # độ to K cao nhất trong cửa sổ 100 ms: thước đo cho tiếng ngắn
```

### Tìm click ở mép vòng lặp

Cùng tệp. Học AR(48) trên thân tệp, xem sai số dự báo ở chỗ nối có vọt lên không. `n_cat > 0` là đối chứng: cắt lệch rồi đo cùng cách.

```python
def mep(x, n_cat=0):
    """Mép nối bằng dự báo tuyến tính: AR(48) học trên thân tệp, đo sai số dự báo ở 48 mẫu ngay sau chỗ nối, chia cho cỡ sai số quanh đó (100 ms).
    Tiếng click là chỗ sóng gãy khỏi quy luật của chính nó nên sai số vọt lên. Trả (tỉ số lớn nhất, bách phân vị so với 3000 chỗ ngẫu nhiên trong thân tệp).
    n_cat>0: đối chứng, cắt lệch vòng ở n_cat chỗ rồi đo cùng cách."""
    P = 48; r = np.random.default_rng(7); kq = []
    for c in x:
        a = np.fft.irfft(np.abs(np.fft.rfft(c))**2)[:P+1]; h = solve_toeplitz(a[:P]*np.r_[1+1e-9, np.ones(P-1)], a[1:P+1]); fir = np.r_[1, -h]
        def ti(u, i): e = np.abs(np.convolve(u, fir, 'valid')); k = i-P; return e[k:k+P].max()/np.sqrt((np.r_[e[k-2400:k], e[k+P:k+P+2400]]**2).mean())
        n = c.size; than = np.sort([ti(c[i-3000:i+3000], 3000) for i in r.integers(3000, n-3000, 3000)])
        if n_cat: kq.append([ti(np.r_[c[j-3000:j], c[i:i+3000]], 3000) for i, j in zip(r.integers(3000, n//3, n_cat), r.integers(n//2, n-3000, n_cat))])
        else: v = ti(np.r_[c[-3000:], c[:3000]], 3000); kq.append([v, 100*float((than < v).mean()), np.percentile(than, 99.5)])
    kq = np.array(kq)
    if n_cat: return kq.max(0)
    q = 2400; e = lambda u: 10*np.log10((u**2).mean()); return dict(sai_so_du_bao=round(float(kq[:, 0].max()), 2), bach_phan_vi=round(float(kq[:, 1].max()), 2), nguong_p99_5=round(float(kq[:, 2].min()), 2), chenh_rms50_db=round(float(max(abs(e(c[:q])-e(c[-q:])) for c in x)), 2))
```

### Đếm bước theo phase, đẩy ra game thread

Từ `DVKAnimInstance.cpp`.

```cpp
	const float Next = Phase + Dt * Rate;
	constexpr float Early = 0.06f; // đếm sớm 40 đến 50 ms: đo trong game thấy tiếng bước ra sau lúc gót chạm 47 ms (đi), 59 ms (chạy)
	StepCount += FMath::FloorToInt((Next + Early) * 2.f) - FMath::FloorToInt((Phase + Early) * 2.f); // trái ở pha 0, phải ở 0,5
	Phase = FMath::Frac(Next);
	if (MoveAlpha <= 0.f) { Phase = 0.f; }
...
void FDVKAnimProxy::PostUpdate(UAnimInstance* InAnimInstance) const
{
	FAnimInstanceProxy::PostUpdate(InAnimInstance);
	CastChecked<UDVKAnimInstance>(InAnimInstance)->StepCount = Loco.StepCount;
}
```

### Phát mốc theo vị trí montage và cắt tiếng khi bị ngắt

Từ `DVKAudio.cpp`.

```cpp
void FDVKAudio::TickClip(FName Clip, float From, float To, bool bUpperOnly)
{
	for (const FDVKCue& Q : GDVKCues)
	{
		if (Q.Start <= From || Q.Start > To || (bUpperOnly && Q.bLegs) || Clip != Q.Clip) { continue; }
		const FName G(Q.Group);
		Src = Clip;
		if (G == TEXT("buoc")) { Step(Q.Volume); continue; }
		const bool bSword = G.ToString().StartsWith(TEXT("kiem_"));
		UAudioComponent* C = Play(G, bSword ? K->GetSword()->GetComponentLocation() : K->GetMesh()->GetComponentLocation() + FVector(0, 0, Q.bLegs ? 10.f : 110.f), Q.Volume, bSword ? K->GetSword() : nullptr);
		if (IsWhoosh(G)) { ++Whooshes; Whoosh = C; WhooshPeak = Q.Peak; }
	}
	if (Whoosh && To - Lead >= WhooshPeak) { Whoosh = nullptr; } // đã qua đỉnh chém: để tiếng tự hết
}

void FDVKAudio::CutWhoosh()
{
	if (IsValid(Whoosh))
	{
		if (Log) { Log->Event(TEXT("cat_vut"), GetNameSafe(Whoosh->Sound), Src, K->GetSword()->GetComponentLocation(), 0.f, 1.f, FString(), Zone(K->GetActorLocation())); }
		Whoosh->FadeOut(0.03f, 0.f); --Whooshes;
	}
	Whoosh = nullptr;
}
```

### Dòng lệnh chạy game có tiếng, không phát ra loa

Từ `audio/_nguon/chay_kiem.sh`. `PHIM=1` thêm `-dumpmovie`; `THUC=1` là thời gian thực.

```bash
C=(-Deterministic -fps=30 -DeterministicAudio); [ "$THUC" = 1 ] && C=("-ini:Engine:[Audio]:UnfocusedVolumeMultiplier=1.0")
TH=-DVKTest; [ "$KHONG_THU" = 1 ] && TH=; RX=640; RY=360; [ "$PHIM" = 1 ] && { C+=(-dumpmovie); RX=1280; RY=720; }
```

Ghi: `FAudioDevice::StartRecording(nullptr, 240.f)` lúc đầu, `StopRecording(nullptr, Ch, Rate)` lúc `EndPlay`. Tự ghi WAV float, vì hàm có sẵn của engine ép về 16 bit và cắt mất phần vượt 0 dBFS (`DVKAudioLog.cpp`).

### Tìm đúng chỗ một tiếng trong bản ghi

Từ `audio/_nguon/do_game.py`. Tương quan với chính tệp nguồn đã chỉnh cao độ, sau lọc 300 Hz. Khớp trên 0,35 mới tin.

```python
SOS = butter(3, 300, 'high', fs=SR, output='sos')
def tim(m, t, ten, cao, truoc=.06, sau=.25):
    """Lệch (s) giữa lúc ghi nhật ký và lúc tệp thật sự bắt đầu trong bản ghi, kèm độ khớp 0..1."""
    s = nguon(ten); n = int(len(s)/cao); s = np.interp(np.arange(n)*cao, np.arange(len(s)), s); s = sosfiltfilt(SOS, s)
    k = np.nonzero(np.cumsum(s**2) > .98*np.sum(s**2))[0][0]+1; s = s[:max(k, 2400)]
    a = int((t-truoc)*SR); b = int((t+sau)*SR)+len(s)
    if a < 0 or b > len(m): return None
    x = m[a:b]; c = fftconvolve(x, s[::-1], 'valid'); e = np.sqrt(np.maximum(fftconvolve(x**2, np.ones(len(s)), 'valid'), 1e-12)*np.sum(s**2)); r = np.abs(c)/e; i = int(np.argmax(r))
    return i/SR-truoc, float(r[i])
```

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Tổng hợp tiếng gắng sức của nhân vật | Nghe giả | Bỏ hẳn theo yêu cầu | Khi có người thu giọng |
| AnimNotify bước chân trong clip đi, chạy | Không kêu | Node di chuyển tự lấy tư thế | Khi dùng AnimGraph và Sequence Player chuẩn |
| Chọn mặt đất theo vùng của 18 điểm tuyến | P01, P17, P18 ra đá, P14 tới P16 ra cỏ, trong khi dưới chân là bùn | Vùng quá thô | Khi địa hình chỉ có một mặt mỗi vùng |
| Đặt âm lượng theo mức tính từ tệp | Trong game nhỏ hơn 3,1 dB (nền) và 6,4 dB (có vị trí) | Bù bằng số đo | Không; engine khác thì đo lại |
| Quay phim bằng `-benchmark -dumpmovie` | Phim câm | Engine tắt âm | Khi chỉ cần hình |
| Tiếng đâm dùng bậc vút nhẹ | Đổi sang bậc mạnh | Chủ dự án muốn đòn đâm có lực, dù mũi kiếm chỉ 15 m/s so với 39 tới 56 m/s khi chém | Nếu người nghe thấy quá đà |

## Bẫy

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Bước nghe trễ 47 ms (đi), 59 ms (chạy) | Tư thế đọc được là của khung trước, mốc chỉ bắt ở đầu khung | Đếm sớm 0,06 pha, mốc clip sớm 0,03 s. Đo lại ở FPS của game |
| Tiếng vút vang dù đòn đã bị ngắt | Tiếng gọi sớm hơn đỉnh 0,12 tới 0,17 s | Giữ con trỏ tới tiếng vút, tắt trong 0,03 s. Phần đầu vẫn nghe được, chỉ nhỏ hơn tiếng trọn 3,5 tới 4,3 dB |
| Phát dồn nhiều tiếng một lúc | Montage phủ thân trên bị đẩy thẳng tới cuối | Bước nhảy vị trí từ 0,25 s thì không phát |
| Bốn nền cùng nhịp lúc vào game | Cùng bắt đầu từ giây 0 | `Play(FRandRange(0, 20))` |
| Âm có thể bị dọn rác giữa chừng (phòng trước, chưa gặp) | Lớp thường giữ `USoundBase` mà không khai | Kế thừa `FGCObject`, `AddReferencedObjects` |
| Chạy ẩn không có tiếng khi thời gian thực | Cửa sổ mất tiêu điểm **(suy ra từ cờ trong script)** | `-ini:Engine:[Audio]:UnfocusedVolumeMultiplier=1.0` |
| Bảng `.inl` mới mà game vẫn phát mốc cũ | Script chỉ ghi vào `cpp_de_xuat` | Chép tay sang Source rồi biên dịch; `cmp` hai tệp |
| Phim 60 hình/giây có tiếng dài gấp đôi, lệch nhịp | Ghi âm tất định chỉ khớp ở 30 khung/giây | Quay hai lượt: hình ở 60, tiếng ở 30, rồi ghép bằng ffmpeg (`pipeline/ue_final/ghep_light.sh`) |

## Cổng kiểm

| Phép thử | Ngưỡng | Kết quả đo | Bẫy của chính phép đo |
|---|---|---|---|
| Đỉnh thật của tệp | Dưới −1 dBTP | Cao nhất −3,0 | Phải nội suy 4 lần, đỉnh mẫu thấp hơn đỉnh thật |
| Mép vòng lặp | Dưới p99,5 của thân tệp | Sóng 2,85/4,29; gió 1,45/4,39; lá 3,63/7,47; giọt 3,14/4,99 | Cắt lệch 100 chỗ: bắt 92, 100, 63, 87. Yếu nhất với lá |
| Biến thể khác nhau | Tương quan dưới 0,85, phổ lệch trên 2 dB | 0,44 và 3,35 dB | Khác trên số, tai vẫn có thể nghe giống |
| Một đòn một tiếng vút | Đúng 100%, kể cả đòn bị ngắt | 26/26 vòng 1, 26/26 vòng 2 | Chỉ đếm lúc gọi; phải tìm tiếng thật trong WAV |
| Vút so với đỉnh chém | **(chưa đặt ngưỡng)** | Trung vị −5,5 và −11,3 ms, xa nhất −43,9 ms | Ở 30 khung mỗi giây, một khung là 33 ms |
| Bước so với chân đặt | **(chưa đặt ngưỡng)** | Vòng 1: 47 tới 59 ms. Vòng 2: đi −1 ms, chạy 16 tới 19 ms (8 tới 36 bước) | Gót không có xương, phải suy từ cổ chân; một bước lệch 154 ms chưa giải thích |
| Đứng yên | 0 tiếng bước, giáp, váy | 0 trong 53,6 s và 13,1 s | |
| Khoảng im, méo | Không quá 0,3 s dưới −60 dB; dưới 0 dBFS | 0 s; đỉnh −5,1 dBFS | |
| Nền chuyển vùng | Dưới 3 dB trong 0,5 s | Tổng 0,5 và 0,6 dB, đo từ WAV, hai chiều, vòng 1 | Bài thử dịch chuyển nhân vật thì bỏ 4 s sau đó |
| Tai người | Người nghe duyệt | **(chưa kiểm)** | Không có số nào thay được |

Điều kiện đo trong game: dựng ngoài tuyến, 30 khung mỗi giây, editor `-game`. Vòng 2 chưa đo lại cả tuyến hai chiều sau khi sửa.

## Chưa giải quyết

- Chưa ai nghe duyệt. Nên nghe trước: tiếng nhép của bước đất, vòng xích có giống chuông nhỏ, nhịp sóng có lộ vòng lặp, mức chung (vòng 2 đo −28,3 LUFS).
- Vì sao game nhỏ hơn 3,1 và 6,4 dB chưa tách được nguyên nhân; có thể do luật pan và attenuation **(suy ra)**. Chỉ bù bằng số.
- Mốc sớm 0,06 pha đo ở 30 khung mỗi giây. Ở 60 tới 100 khung có thể thành hơi sớm **(chưa kiểm)**.
- Sóng là nền 2D nên không nghe được hướng biển khi xoay camera.
- 8 tiếng hiệu ứng chém chưa ai nghe duyệt, chưa đo mức tổng khi chồng với tiếng đòn.
- Bản đóng gói nạp đủ 38 âm, nhưng chưa ghi âm trên bản đó (cờ ghi không có trong Shipping).

## Bài học từ làng chợ cháy (31-12-2026)
Chủ dự án nghe 34 tiếng của làng, chia 10 nhóm: **chín nhóm tổng hợp bằng mã được chấm là thật**, gồm quạ, mòng biển, vỗ cánh, chuột, xích cọt kẹt, bước chân gỗ và đá, gió lùa.

- **Sóng nhỏ vỗ cọc gỗ tổng hợp thì nghe giả**, dù mọi số đo đều đạt. Đã thay bằng bản thu CC0. Số đo không thay được tai người.
- **Biến bản thu thành vòng lặp:** chọn đoạn đều, cắt dưới 75 Hz để bỏ ù gió, chồng 2 giây đầu và cuối theo đường cong công suất đều (`song_cau` trong `audio/lang/tao_am_lang.py`).
- **Lấy giấy phép từ chính trang tải.** Kết quả tìm kiếm thường thiếu hoặc sai giấy phép. Giữ đoạn gốc và địa chỉ trong `NGUON.md`.
- **Trang nghe thử có nút Thật, Giả và nút sao chép nhận xét** cho câu trả lời đủ mọi nhóm trong một lần: `tien_do.py am`.

## Nguồn

- Script: `audio/_nguon/tao_am.py`, `audio/_nguon/kiem_am.py`, `audio/_nguon/tao_su_kien.py`, `audio/_nguon/tao_mat_dat.py`, `audio/_nguon/do_game.py`
- Dữ liệu: `audio/audio.json`, `audio/events.json`, `audio/audio_sources.csv`
- C++: `game/DaoVongKiem/Source/DaoVongKiem/DVKAudio.cpp`, `game/DaoVongKiem/Source/DaoVongKiem/DVKAudioLog.cpp`
- Báo cáo vòng 1: `kit/reports/A22/01/report.md`. Vòng 2 chỉ có số: `kit/reports/A22/02/am/do.json`, `kit/reports/A22/02/clip/do.json`
- Nghe và xem: `kit/reports/A22/02/A22_clip_co_tieng.mp4`, `kit/reports/A22/02/pho_tong_hop.png`, `kit/reports/A22/02/mat_nen_ban_do.png`
