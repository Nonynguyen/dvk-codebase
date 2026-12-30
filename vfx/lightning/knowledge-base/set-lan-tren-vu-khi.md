---
name: set-lan-tren-vu-khi
description: Dùng khi làm sét hoặc năng lượng chạy trên vũ khí - tia lan từ viên đá ra lưỡi, tia bám mặt lưới, phân nhánh, quầng sáng, bản xem thử nhanh trong Blender. Từ khóa - lightning, aura, tia điện, emissive, ray cast, POLY curve, glow, Niagara.
---
# Sét lan trên vũ khí

Từ cây rìu ở ``. **Mới có bản xem thử dựng trong Blender, chưa có gì trong Unreal.** Lên module trong game: [THEM_NGUYEN_TO](../../chung/docs/THEM_NGUYEN_TO.md).

## Tóm tắt
- **Sét phải có gốc và có đường đi.** Bản đầu cho tia nảy ngẫu nhiên quanh rìu, người dùng muốn sét bò từ viên đá ra lưỡi.
- **Mảnh thì oai hơn dày.** Tia bám sát mặt lưới, lõi trắng mảnh, độ sáng nằm ở quầng.
- **Tách ba kênh rồi ghép sau**: R tia, G vùng phát sáng, B khoảng cách tới viên đá. Đổi màu, độ sáng, tốc độ lan của vùng sáng mà không phải render lại 3D.
- **Mask phát sáng lấy lại từ bước sơn màu** (viên đá, men lam, nền hoa văn, vân chìm).

## Quy trình
1. **Nền:** render vũ khí một lần (Cycles), thêm vài lượt đèn điểm riêng để sét hắt sáng (`Source/riu_09_aura.py -- nen`).
2. **Tia thân:** 10 đường cong Bezier bậc hai từ viên đá tới 10 điểm trên mép lưỡi. Mép lưỡi tìm bằng tia ngang; điểm trên thân tìm bằng tia bắn từ trước, đẩy ra 5 mm.
3. **Gấp khúc:** cộng nhiễu nhiều tầng, hai đầu bằng 0. Hai lớp: một lớp cố định theo hạt giống, một lớp nhỏ đổi mỗi 3 khung cho cảm giác giật.
4. **Lan:** đầu tia chạy theo thời gian, nhánh con mọc khi đầu tia đi qua. Tới mép thì bật tia ngắn ra ngoài và chạy dọc lưỡi. Cuối vòng, gốc tia rời viên đá, sét dồn ra lưỡi rồi tắt.
5. **Ghép** (`Source/riu_10_ghep.py`): ba lớp quầng bán kính khác nhau cộng lõi, nén vùng sáng trên 0,6 cho khỏi cháy.

Mốc đã dùng, 132 khung ở 24 khung/giây (5,5 giây): đá sáng 0–0,5 s; lan 0,5–3,3 s; phủ lưỡi 3,3–4,2 s; tắt 4,2–5,5 s.
Màu quầng (0,16; 0,42; 1,0), màu lõi (0,80; 0,92; 1,0), giá trị tuyến tính.
Bán kính tia thân 0,5 mm, nhánh 0,29 mm, tính trên rìu dài 2 m.

## Công thức dùng lại
Nhiễu gấp khúc nhiều tầng, hai đầu bằng 0 (`Source/riu_09_aura.py`):
```python
    def nhieu(n, r, amp):                                 # nhieu gay khuc nhieu tang, hai dau bang 0
        s_ = np.linspace(0, 1, n); o = np.zeros((n, 2)); k_ = 4
        while k_ < n: q = r.normal(size=(k_ + 1, 2)); o += np.c_[np.interp(s_, np.linspace(0, 1, k_ + 1), q[:, 0]), np.interp(s_, np.linspace(0, 1, k_ + 1), q[:, 1])] * amp; amp *= .56; k_ *= 2
        return o * np.minimum(1, np.minimum(s_, 1 - s_) * 9)[:, None]
```

## Trong đòn đánh (`Source/combo_08_fx.py`)
- Sét lan ra lúc lấy đà, mạnh nhất lúc quét, co lại lúc nghỉ. Vệt chém chỉ hiện trong hai cửa sổ: nhịp 18–25,2 và 36,2–41 trên 50.
- Điểm nổ khi trúng nằm **ở độ cao đầu rìu**, không nằm dưới đất, khi đòn là quét ngang ngực.
- Rung máy tắt dần theo hàm mũ sau đỉnh.

## Đã thử và bỏ
| Cách thử | Kết quả | Vì sao bỏ |
|---|---|---|
| Tia ngẫu nhiên nối hai điểm bất kỳ trên rìu | Rối, che hoa văn | Không kể được năng lượng đi từ đâu tới đâu. Vẫn hợp cho trạng thái nghỉ |
| Tia dày 1,15 mm | Nặng nề | Người dùng muốn mảnh hơn |
| Tia cong lơ lửng khỏi mặt | Như bay quanh rìu | Bám mặt trông như chảy trong rìu |

## Bẫy
| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Một vệt thẳng nối mũi lưỡi với mũi giáo | Tia ngang dò mép lưỡi vượt đỉnh lưỡi, trúng bộ phận khác | Bỏ đoạn có điểm mép nằm ngoài vùng lưỡi (x > −0,10 m) |
| Tia đứt ở lỗ hở | Tia bắn không trúng mặt | Nội suy độ sâu từ điểm hai bên |

## Chưa làm trong game
- Texture phát sáng `T_Riu_E` gộp từ các mask, và socket ở viên đá, hai đầu lưỡi, mũi giáo.
- Lớp nguyên tố theo `FDVKElementFX`: tham số lan 0–1 nên nối với thời gian tụ lực.
- Đo chi phí GPU.
- Người dùng chưa trả lời: tốc độ lan đã vừa chưa, cánh bên phải có cho sét không.
