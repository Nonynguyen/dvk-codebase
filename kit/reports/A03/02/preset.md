# A03: thông số đã chạy trong lần 02

| Khâu | Giá trị |
|---|---|
| Blender 5.2.2 xuất FBX | FBX_SCALE_NONE, global_scale 1.0, apply_unit_scale, forward -Z, up Y, smooth FACE, không xuất tangent, scale vật thể 1 |
| Trục | Blender +X là mặt trước, vào UE là +X. Blender +Y thành UE -Y. Z lên giữ nguyên |
| UE 5.9 nhập FBX | bộ nhập FBX cũ (`FbxStaticMeshImportData`; dự án tắt Interchange FBX), uniform scale 1.0, convert_scene bật, convert_scene_unit tắt, force_front_x_axis tắt, Import Normals |
| T_*_BC | sRGB bật, TC_Default |
| T_*_N | sRGB tắt, TC_Normalmap, không lật kênh xanh (ảnh đã là DirectX) |
| T_*_ORM | sRGB tắt, TC_Masks. R vào AO, G vào Roughness, B vào Metallic |
| Nhập lại | cùng tệp PNG, cùng thư mục và tên đích, `replace_existing` bật |
| Painter | chưa chạy. Dự kiến: PBR Metallic Roughness, normal DirectX, 1024, xuất bằng `sp91.export` |

Đọc lại từ tài nguyên đã nhập, xem `log/ue_buoc1.json` (`luoi.*.thiet_lap`, `texture`).
