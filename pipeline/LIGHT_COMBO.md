# Chuỗi đánh thường mới AS_Light1..4 (25-12-2026)
- Nguồn: Sword_-_light_combo.glb, Universal Animation Library 2, Quaternius, CC0. Bản chép: anims/mocap/user_anim_light/.
- Dựng: `bash pipeline/light_dung.sh` (a10_glb_light.py, a10_light.py), xuất a10_export.py, vải a09_clips.py, kết quả anims/kiem/fbx/V4_light.
- Bốn đòn: chéo phải sang trái; ngang trái sang phải; xoay một vòng rồi hất lên; lao tới ngang phải sang trái.
- Hiệu ứng: DVKHeavyFX.cpp, bảng `Strikes`, chỉ bật với cờ -DVKHeavyFX (Thu_Heavy_FX.bat). Theo video slash-effect: `PathOf` đọc quỹ đạo lưỡi từ clip và làm mượt (không phụ thuộc FPS), `DrawStroke` vẽ nét mảnh, gió, hai hàng lưỡi lửa. Vật liệu M_FX_Net, M_FX_Gio, M_FX_Lua: b9_net_chem.py; ảnh nhiễu: vfx/nguon/tao_anh.py.
- Chỉnh: bề dày nét = tham số In của `Ring(Net, ...)`; độ thưa = `Ero` ban đầu; chiều cao lửa = `High`; thời gian cháy = `Burn`.
- Đòn 4 duỗi tay thẳng: `duoi_thang` và REACH_F (a10_light.py, a10_clips.py). Xuất lại: light_dung.sh 0, light_xuat.sh AS_Light4, chép FBX sang V3/Anim, chạy b4.
- Quay và ghép video: quay_fx.sh, ghep_light.sh. Bản trước khi thêm lửa: pipeline/ue_final/sao_luu_light_v1.
- Chuỗi mới đang là mặc định trong game, kể cả khi không có cờ hiệu ứng.
- Quay lại bộ cũ: `python pipeline/ue_final/doi_chuoi.py cu`, rồi `bash pipeline/ue_final/ue_canh.sh py b4_nhan_vat`. Hai bộ clip cùng nằm trong dự án.
- Sao lưu đầy đủ trước khi đổi: pipeline/ue_final/sao_luu_light_20261225 (SHA256.txt).
- Còn lại: bàn chân lệch 1 đến 5 cm/khung ở nửa khung trong lúc vung nhanh nhất; mũi chân phải đòn 4 lún khoảng 4 cm ở một nửa khung lúc đặt chân.

## Lửa đã chốt trên mockup (25-12-2026), CHƯA đưa vào game
- Mockup: `kit/reports/FX_HEAVY/mockup_lua/index.html`. Chủ dự án chốt: **Kiểu 7 (Quét lửa rộng), màu Cam thật, độ dày 0.33, lượng lửa 2.00, cỡ 0.85, cháy lâu 0.50**.
- Đòn 2: lửa là vòng tròn quanh người, bán kính 162 cm, cao hơn tâm capsule 26 cm, quét 352 độ (`VONG` trong `dong_goi2.py`). Đòn 4: mũi lao thẳng theo lưỡi kiếm, dài 720 cm từ tay kiếm (`DAM`), lửa phải nằm sau mặt khi nhìn bên hông (trong UE dùng depth test là đủ).
- Tính lại đường lửa: `python dong_goi2.py nhanh`; đóng gói lại cả nền: `python dong_goi2.py`. Nền chụp bằng `-DVKFXPlate`, lượt không người thêm `-DVKFXMatte`.
- Lửa gốc CC0: `vfx/nguon/lua_cc0`. Cách tô: các ngọn ghi "nhiệt" (MAX) vào lớp chung rồi tô theo dải màu, không cộng màu trực tiếp.

## Kiếm nung, aura và tay duỗi thẳng (25-12-2026)
- Chủ dự án chốt thêm: **kiếm nung + aura, độ nung 1.00, aura 0.80, cỡ aura 0.65** (cùng bộ Kiểu 7 ở trên). Mới có trên mockup, CHƯA đưa vào game.
- Tay thẳng ở cuối đòn 2 và cuối đòn 3: hàm `thang` trong `a10_light.py`, cửa sổ (a, b, c, d) tính bằng khung 30/giây; đòn 3 và 4 mở đầu bằng cửa sổ (-2, -1, ...) để giữ tay thẳng qua khung nối. Đo bằng dòng `DUOI TAY %` trong log: phải 99,8 trở lên, 88 % là khuỷu cong khoảng 57 độ.
- `them=.04` chỉ lên 91 % vì đích là chuôi kiếm, không phải cổ tay; `.20` mới khóa thẳng.
- Bản trước khi sửa: `pipeline/ue_final/sao_luu_light_v2_tay` (script, blend, FBX, uasset).
- Ảnh MovieFrame N là khung game N-1: vị trí kiếm trong log của khung N khớp với ảnh N+1 (đo: lệch 0,8 px sau khi bù, trước đó tới 300 px lúc vung nhanh).
- Mặt nạ lưỡi kiếm: cờ `-DVKFXKiem` (phủ xanh lá, tắt bloom), đi kèm `-DVKFXPlate`.

## Đòn 4 đâm mạnh hơn (25-12-2026)
- Chủ dự án duyệt anim đòn 1, 2, 3; yêu cầu đòn 4 lực hơn một chút.
- Clip: hàm `lao` trong `a10_light.py` thêm vặn vai lấy đà, dồn hông 16 cm, hạ hông, chúi thân 18 độ, vọt qua ở khung 16 rồi yên. Quãng tiến 50 → 65,7 cm, chân phải đặt xa thêm 15,7 cm. Độ dời hông phải nhân `wo(i)`, nếu không khung cuối lệch Idle 15,7 cm.
- Nhịp (chỉ khi có -DVKHeavyFX): `LightBeat` nhánh `bStomp` 0,52 → 1,75 → 0,5; khựng 0,120 s; Power 1,08.
- Bản trước: `pipeline/ue_final/sao_luu_light_v3_dam`. Dựng, nạp, biên dịch, chụp, đóng gói một lượt: `Luu_tu_nhap/nap_va_chup4.sh`.
- **Sửa sau đó:** phải chép cả mục AS_Light4 của `V4_light/than/anim_info.json` vào `V3/anim_info.json` rồi chạy b4, không thì capsule vẫn đi quãng cũ (50 cm) và chân trượt. `nap_va_chup4.sh` CHƯA làm bước này. Sau khi sửa đo trong game: 66,2 cm.
- **Mức lực trong mockup:** `DVK_LUC=vua|manh|rat_manh` cho `a10_light.py`; `Luu_tu_nhap/luc_dung.sh` dựng, `luc_hang.sh` nạp vào project riêng `Luu_tu_nhap/dvk_luc` (Content là bản chép, không phải junction) và chụp Nen/Trong/Kiem 5, 6. Đóng gói: `dong_goi2.py 3:cu|5:manh|6:rat`. Quãng đi đo được: 51,7 / 66,2 / 73,7 / 81,2 cm. Game dùng mức manh từ 25-12-2026 (xem mục cuối).
- Trang co giãn thời gian bằng ánh xạ khung: đoạn nén 523–535, đoạn khựng 541–548. "Rung thêm" là rung 2D của trang, game chưa có số tương ứng.

## Lửa kiểu 7 vào game (25-12-2026)

Chủ dự án chốt: kiểu 7, cam thật, dày 0.33, lượng 2.00, cỡ 0.85, cháy lâu 0.50, nung 1.00, aura 0.80, cỡ aura 0.65; đòn 4 mức Mạnh, nén 1.20, khựng 0.15 giây, rung thêm 2.00.
Đã chuyển nguyên bộ vẽ của mockup vào game (module `DVKFire`, `DVKFireSim`). Hiệu ứng của chuỗi thường bật sẵn, `-DVKKhongFX` để tắt; chém mạnh vẫn cần `-DVKHeavyFX`, `dvk.Lua 0` để xem lại hiệu ứng cũ. Chi tiết: `docs/06_HIEU_UNG_VA_COMBO.md`. Bản trước đó: `pipeline/ue_final/sao_luu_truoc_lua_kieu7/`.

Caps Lock bật, tắt lửa vũ khí; vào game là tắt, chỉ còn vệt chém trơn. Bản trước khi thêm: `pipeline/ue_final/sao_luu_truoc_capslock/`.
