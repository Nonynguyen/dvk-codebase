# Phân việc dựng làng

Người điều phối giữ `pipeline/ue_final/*`, map, `game/**` (trừ tệp nêu dưới) và mọi lượt Unreal. Mỗi nhánh chỉ tạo, sửa tệp trong cột "Được ghi".

| Nhánh | Bước | Được ghi |
|---|---|---|
| vật liệu | L03, L06 | `models/moi-truong/script/l03_*`, `l06_*`, `models/moi-truong/textures/Village/`, `models/moi-truong/nguon/Village/`, `models/moi-truong/fbx/Village/SM_Pho_*` |
| nhà | L04, L05 | `models/moi-truong/script/l04_*`, `models/moi-truong/blender/Village*.blend`, `models/moi-truong/fbx/VillageHouse/` |
| đồ vật | L07, L08 | `models/moi-truong/script/l07_*`, `l08_*`, `models/moi-truong/fbx/VillageProps/`, `models/moi-truong/textures/Village/T_LangDo_*`, `models/moi-truong/bo-tri/de-xuat/placements_lang_do.json`, `placements_lang_tran.json` |
| động vật, tiếng | L09, L10 | `models/moi-truong/script/l09_*`, `models/moi-truong/fbx/Fauna/`, `models/moi-truong/textures/Village/T_Fauna_*`, `game/DaoVongKiem/Source/DaoVongKiem/DVKFauna.h`, `DVKFauna.cpp`, `audio/lang/` |

Tất cả: báo cáo ở `kit/reports/LANG/<bước>/`.

## Luật chung

1. Không mở Unreal, không biên dịch C++, không commit, không push. Không sửa tệp ngoài cột của mình; cần đổi thì ghi đề nghị vào báo cáo.
2. **Không render khi có tệp `canh` hoặc `BUILD` trong `pipeline/ue_final/khoa/`**: đang đo tốc độ, card bận sẽ làm sai số. Dựng hình không render thì được. Blender chạy với `-t 6`.
3. Bố cục lấy từ `pipeline/lang/bo_cuc.py`, hình khối và va chạm từ `models/moi-truong/script/l02_khoi_tho.py`: **import, đừng chép**, vì hai tệp còn có thể đổi sau khi đi thử.
4. Không ghi cứng ổ đĩa. Tìm gốc repo qua `.dvk_root`; Blender ở biến `DVK_BLENDER` trong `moi_truong.sh`.
5. Tài nguyên tải về chỉ lấy CC0 (ambientCG, Poly Haven). Ghi tên, địa chỉ, giấy phép vào `NGUON.md` cạnh tệp. Không gửi tên người, tên dự án ra ngoài.
6. Không chép công trình, hoa văn, tài nguyên của ELDEN RING, Dark Souls, The Witcher 3.
7. Báo tiến độ để chủ dự án xem ở cổng 4046: `python pipeline/lang/tien_do.py lam L03 "đang làm gì"`, `ghi`, `viec L03 1`, `anh L03 tệp "chú thích"`. Câu tiếng Việt ngắn, dễ hiểu. Không tự gọi `xong`; người điều phối kiểm trong Unreal rồi mới đóng bước.
   **Bước nào cũng phải có ảnh trên trang, chủ dự án theo dõi bằng ảnh.** Mỗi việc con xong thì gửi ít nhất một ảnh chụp đúng thứ vừa làm, và ảnh giữa chừng khi có hình đáng xem; chú thích ghi rõ là Blender hay Unreal. Việc không có hình (tiếng, mã) thì gửi ảnh dạng sóng, sơ đồ hoặc cảnh liên quan. Lệnh `xong` từ chối bước chưa có ảnh.
8. Phải tự xem ảnh render của mình và sửa trước khi báo. Ghi thẳng cái gì chưa đạt.

## Quy ước dữ liệu

- Blender: mét, Z lên. Xuất FBX đúng tham số trong `l02_khoi_tho.py` (đã nhập được vào UE). Trục lưới công trình: X = mặt tiền, gốc ở tâm nhà trên mặt sàn. Va chạm: `UCX_<tên>_NNN`, khối lồi. Lưới Nanite, không cần LOD; tối đa 80.000 tam giác mỗi lưới.
- UV0: 1 đơn vị UV = 2 m, cho mọi texture lặp.
- Màu đỉnh (tuyến tính): **R rêu, G cháy (0 nguyên, 1 thành than), B che khuất (1 sáng), A ngẫu nhiên theo mảnh**.
- Texture: `T_Lang<Bộ>_BC`, `_N`, `_ORM`, PNG 2048, normal DirectX, ORM = AO, Roughness, Metallic.
- Tên slot trong FBX = `M_Lang<Bộ>`. Các bộ: `Da` (đá xây), `Gach`, `Vach` (vữa trên khung gỗ), `GoDam` (dầm), `VanGo` (ván), `GoChay` (than nứt), `Ngoi`, `NgoiDa` (đá phiến), `Rom` (rơm, cỏ mái), `Sat` (sắt gỉ), `DaLat` (đường đá), `BunTro` (bùn lẫn tro). Riêng đồ vật có thêm atlas `Do` (gốm, vải, bánh, giấy); động vật có `T_Fauna_*`, slot `M_Fauna`.
- Cháy đã nhiều năm: than nguội, xám, có rêu và cỏ. Không lửa, không khói.
- Bảng màu theo thành và rừng hiện có: xem ảnh trong `kit/reports/A17`, `A18` và `kit/reference/images`.
