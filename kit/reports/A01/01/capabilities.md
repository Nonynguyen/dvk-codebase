# Năng lực công cụ, đo ngày 2026-12-23

| Công cụ | Phiên bản | Đọc | Sửa / lưu | Ghi chú |
|---|---|---|---|---|
| Blender (chạy nền) | 5.2.2 LTS | Đạt | Đạt | Phiên đang mở của chủ dự án không bị đụng tới |
| Unreal Engine | 5.9.0-61469031 | Đạt (Python commandlet) | Chưa thử lưu asset | Dự án mới game/DaoVongKiem. Remote Control + Python bật, chỉ dùng nội bộ. Editor có giao diện, chụp ảnh, đóng gói: chưa thử |
| MCP unreal | - | Lỗi lúc thử | - | Editor chưa mở lúc thử |
| Substance Painter | 9.1.1, Python API 0.2.11 | Đạt | Đạt tạo / lưu .spp, bake, export | Qua cổng 60041 |
| SubstancePainterMCP | 1.0.0, commit e382927 | Một phần | Một phần | Chỉ được tác giả thử trên Painter 12.1.1, xem bảng dưới |

## SubstancePainterMCP trên Painter 9.1.1

| Thao tác | Kết quả |
|---|---|
| painter_status, get_project_info, list_shelves, search_resources | Chạy |
| create_project | Lỗi, Settings không có mesh_settings. Thay bằng pipeline/sp91.py, đã chạy |
| preflight_bake | Lỗi, thiếu PySide6 (9.1.1 dùng PySide2). Thay bằng sp91.bake, đã chạy |
| list_export_presets | Lỗi, API chưa có. Thay bằng sp91.export (BC / N DirectX / ORM), đã chạy |
| list_layers, create_fill_layer, get_capabilities | Lỗi, 9.1.1 không có module layerstack / colormanagement |

Kết luận: tự động được tạo dự án, bake, export. Không tạo hoặc sửa layer sơn được qua API Python của bản này.
Các công cụ MCP còn lại chưa thử riêng.

## Phần mềm còn thiếu
Không thiếu phần mềm bắt buộc. Để tự động hóa layer ở A12 cần bản Painter có module layerstack.
