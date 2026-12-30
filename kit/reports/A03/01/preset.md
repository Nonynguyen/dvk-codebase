# A03: thông số đã biết, chưa đủ để chốt thẻ

Lập khi rà soát 2026-12-23, bằng cách đọc script và log. Phần ghi "chưa thử" là chưa có bằng chứng.

## FBX (đã chạy)

| Mục | Giá trị | Nguồn |
|---|---|---|
| Blender xuất | FBX_SCALE_NONE, global_scale 1.0, forward -Z, up Y, smooth FACE | `pipeline/ue_testblock.py` |
| UE nhập | bộ nhập FBX cũ (Interchange FBX tắt), uniform scale 1.0, convert_scene bật, convert_scene_unit tắt, force_front_x_axis tắt, Import Normals, Vertex Color Replace | `pipeline/ue_final/b3_luoi.py` |
| Khối thử SM_AxisTest | khối 1 m có ba mấu bất đối xứng; mong đợi và đo được trong UE đều là [-50,-80,0] đến [100,50,120] cm, sai số cho phép 0,1 cm, 1 khối va chạm | `../../MOCK/ue/import_log.txt` |

## Texture

| Loại | Thiết lập UE | Nguồn |
|---|---|---|
| BC | sRGB bật | `pipeline/ue_final/b1_texture.py` |
| N | Normalmap, sRGB tắt, không lật kênh xanh (đã là DirectX) | như trên |
| ORM | Masks, sRGB tắt; R = AO, G = Roughness, B = Metallic | như trên |

## Chưa thử

- `models/chung/painter/Test.spp`: chưa có tệp (chỉ có MCP_probe.spp).
- Mảng tường có UV trong `models/moi-truong/fbx/Test`: chưa có, FBX của khối thử cũng chưa nằm ở đây.
- `MI_Test`, đổi nhám dải sơn 0,25 lên 0,75, hai ảnh cùng góc, số tài nguyên trước và sau: chưa làm.
- Auto Reimport hay Reimport thủ công: chưa thử. Quy trình hiện tại nhập lại bằng script, cùng đường dẫn.
