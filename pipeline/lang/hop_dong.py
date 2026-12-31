# -*- coding: utf-8 -*-
"""Sinh docs/lang/HOP_DONG.md từ bo_cuc.py, để số trong tài liệu luôn khớp dữ liệu."""
import bo_cuc as L
k = L.kiem(); c = k['cau_tau']; VAO = {0: 'chỉ nhìn vào', 1: 'tầng trệt', 2: 'tầng trệt và lên cao'}
VAO_ = lambda r: 'lên sàn chòi' if r['ma'] == 'thapcanh' else VAO[r['vao']]
s = '''# Hợp đồng bố cục làng

Chủ dự án chốt ngày 31-12-2026. Bảng sinh từ `pipeline/lang/bo_cuc.py`; đổi vị trí thì sửa ở đó rồi chạy `python pipeline/lang/bo_cuc.py ghi` và `python pipeline/lang/hop_dong.py`. Kế hoạch có hình: [ke_hoach_lang.html](ke_hoach_lang.html).

## Đã chốt

- Làng cháy **đã nhiều năm**: than nguội, rêu, cỏ mọc lại. Không khói, không tàn lửa đỏ.
- **Vào tầng trệt 7 nơi, lên cao ngắm cảnh ở 4 nơi.** Nhà dân, lò bánh, tiệm thảo dược, nhà gác cổng chỉ nhìn vào.
- **Cầu tàu làm luôn đợt này**, đi được tới đầu cầu. Tường biển vô hình dời ra quanh cầu.
- Hiệp hội, lò rèn, nhà nguyện ở khu riêng. Giếng ở góc rừng cạnh quán rượu, không nằm trên đường.
- Đồ vật khoảng 300 món. Không có chó hoang.
- Chỉ mượn nguyên tắc thiết kế từ ELDEN RING, Dark Souls, The Witcher 3; không chép công trình, hoa văn hay tài nguyên.

Hai mục trên mở rộng đề bài gốc (`kit/AGENTS.md` ghi không làm nội thất). Đây là quyết định của chủ dự án, chỉ áp dụng cho làng.

## Lô nhà

Tọa độ Unreal, cm. X về bắc, Y về đông. Sàn đã gồm 15 cm móng trên điểm đất cao nhất.

| Mã | Công trình | Khu | X | Y | Sàn Z | Rộng × sâu (m) | Cao trước cháy (m) | Vào |
|---|---|---|---|---|---|---|---|---|
'''
for r in k['nha']: s += '| `%s` | %s | %s | %d | %d | %d | %d × %d | %s | %s |\n' % (r['ma'], r['ten'], 'hội' if r['khu'] == 'hoi' else 'phố', r['x_cm'], r['y_cm'], r['san_cm'], r['rong'], r['sau'], str(r['cao']).replace('.', ','), VAO_(r))
s += '''
## Đường và cầu tàu

| Đoạn | Dài | Rộng | Dốc nhất |
|---|---|---|---|
| Phố V01 đến V10 | %.0f m | %d m | %.1f độ |
| Đường bến D02 đến gốc cầu | %.0f m | %d m | %.1f độ |
| Cầu tàu | %d m | %.1f m | mặt cầu cao %.1f m trên biển |

Mốc đi thử: `kit/reference/route_lang.csv` (V phố, G lối giếng, D đường bến, T cầu tàu).

## Điểm ngắm

| Nơi | Mắt đứng (X, Y, Z) | Nhìn tới |
|---|---|---|
''' % (k['pho_dai_m'], L.RONG_PHO, k['pho_doc_do'], k['ben_dai_m'], L.RONG_BEN, k['ben_doc_do'], c['lui']+c['dai'], c['rong'], c['san'])
for m, v in k['ngam'].items(): s += '| `%s` | %d, %d, %d | %d, %d, %d |\n' % (m, *v['vt_cm'], *v['nhin_cm'])
s += '''
## Vùng cấm đặt vật

| Vùng | Giới hạn |
|---|---|
| Khe nhìn từ P14 ra biển | góc %d độ, nửa rộng 7 m + 4,5%% khoảng cách. Không vật nào cao quá 3 m |
| Lòng phố, lòng đường bến | rộng %d m và %d m, không vật có va chạm |
| Cửa, lối trong nhà, cầu thang | rộng tối thiểu 1,6 m, trần 3 m; cầu thang tháp canh 1 m. Dốc dưới 40 độ |
| Tuyến cũ P01 đến P18 | nhà cách tối thiểu 10 m |
| 9 mảnh địa hình `SM_IslandTerrain_*` | không sửa |

## Kết quả kiểm

- Đất dưới nhà chênh nhiều nhất %.2f m. Cây gần nhất cách nhà %.1f m. Nhà gần tuyến cũ nhất cách %.1f m.
- Hai nhà sát nhau nhất: `%s` và `%s`, cách %.1f m.
- Cỏ phải bỏ: %d trên %d cụm.
- Vi phạm: %s.
''' % (L.GOC_BIEN, L.RONG_PHO, L.RONG_BEN, max(r['chenh_dat'] for r in k['nha']), min(r['cay'] for r in k['nha']), min(r['tuyen_cu'] for r in k['nha']), k['hai_nha_gan_nhat'][1], k['hai_nha_gan_nhat'][2], k['hai_nha_gan_nhat'][0], k['co_bo'], k['co_tong'], '; '.join(k['loi']) or 'không có')
import re; s = re.sub(r'(?<=\d)\.(?=\d+ (?:m|độ|cm)\b)', ',', s)
open(L.DVK+'/docs/lang/HOP_DONG.md', 'w', encoding='utf-8').write(s)
