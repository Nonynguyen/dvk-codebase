---
name: mau-va-vat-lieu-nhan-vat
description: Dùng khi sơn màu nhân vật theo concept (giáp thép, vàng chạm, vải voan, ren, da, mắt, lông mi, SSS), khi so màu trong Unreal với concept, hoặc gặp da đỏ gắt, vải quá xanh hay bệt, kim loại ngả nâu, kênh AO trong ORM không có tác dụng.
tools: Substance Painter 9.1.1, Blender 5.2.2 (EEVEE và Cycles, chạy nền), Unreal Engine 5.9, Python 3.12 với numpy, pillow, scipy, opencv
---

# Màu và vật liệu nhân vật theo concept

Đường dẫn tương đối tính từ gốc repo.

## Dùng khi nào

- Có ảnh concept, có lưới đã bake, cần ra bộ BC, N, ORM và vật liệu UE giống concept.
- Texture nhìn đúng trong Blender hoặc Painter nhưng sai dưới ánh sáng game.

## Tóm tắt

- **Chốt bộ ảnh concept trước khi sơn**, ghi thành bảng: phần nào, màu nào, metallic, roughness. Sót một ảnh là phải làm lại (nốt ruồi bị bỏ rồi đặt lại vì sót một ảnh).
- **So màu ở hai chế độ đèn**: đèn trung tính để biết texture, đèn game để biết người chơi thấy gì. Lỗi da đỏ lộ ra ở đèn game.
- **Da đỏ gắt ở mép bóng là do cường độ SSS**, không do màu da. Giảm từ 1 xuống 0,25 là hết. Không sửa texture.
- **Vải trong UE đậm hơn concept.** Đo được bão hòa 0,42–0,52 so với 0,23–0,36. Giảm trong texture còn 66%, ra 0,27–0,37.
- **Kim loại lấy màu của thứ nó phản chiếu.** Lưỡi kiếm trông nâu nhưng đo thì R luôn thấp hơn B. Đo trước, đừng vội sửa màu.
- **AO trong ORM không có tác dụng khi static lighting đang BẬT** (`r.AllowStaticLighting`, mặc định bật). Tắt đi thì AO có tác dụng nhưng cả cảnh đổi. Dự án giữ mặc định.
- **BC là sRGB; N, ORM, SSS là tuyến tính.** Màu hex đưa vào tham số vật liệu UE phải tự đổi sang tuyến tính.

## Quy trình

### 1. Đọc concept thành bảng số

Ghi bảng như `pipeline/KNIGHT_ART_SPEC.md`: mỗi phần một dòng, có mesh, vẻ ngoài, mã màu, metallic, roughness. Mã màu lấy bằng mắt từ ảnh có đèn ấm nên chỉ là điểm xuất phát. Khi so cùng góc rồi mới chỉnh.

Giá trị đã duyệt, chép từ `SPEC` trong `pipeline/a11_layers.py`:

| Phần | Màu | Metallic | Roughness |
|---|---|---|---|
| Thép giáp trên, nền | 5E6073, loang 474A68 | 1 | 0,36 và 0,44 |
| Thép giáp dưới, ánh tím | 68678C | 1 | 0,34 |
| Cạnh sáng bạc | C6C9D2 | 1 | 0,22 |
| Bẩn trong rãnh | 1A1920 | 0,4 | 0,7 |
| Vàng chạm; tối trong rãnh | C9973F; 5A3E18 | 1; 0,7 | 0,30; 0,6 |
| Voan: nền, đỉnh, gấu | 6895CB, 4A79B8, 8D84C2 | 0 | 0,32–0,36 |
| Váy trên: eo, chân váy | 262F52, 7F90BA | 0 | 0,38 và 0,35 |
| Ren chìm | B4C6E6 | 0 | 0,27 |
| Đá xanh | 0E5C8F | 0 | 0,08 |
| Da, nền | EBCDBE | 0 | 0,47 |

### 2. Vẽ mask bằng script

1. Trải UV và vị trí 3D ra tệp: `models/nhan-vat/script/a11_uvdump.py`. Mọi mask sau đọc từ đây.
2. **Vàng chạm**: `models/nhan-vat/script/a11_height.py` dựng độ nổi từ normal map (FFT Poisson), rồi `models/nhan-vat/script/a11_gold.py` lấy phần nổi **trong đa giác vẽ tay theo concept**. Chỉ dựa vào độ nổi thì mọi vết búa đều thành vàng **(suy ra)**.
3. **Viền vàng của vải**: `models/nhan-vat/script/a11_cloth.py`, lấy khoảng cách 3D tới gấu vải, dải rộng 7–8,5 mm. Phải phân biệt mép thật với seam UV: hai mặt kề seam cùng hướng (tích pháp tuyến > 0,3) là seam, bỏ qua.
4. **Ren**: chi tiết nổi nhỏ trên vải, giới hạn trong vùng họa tiết và gần gấu.
5. **Mài mòn**: `models/nhan-vat/script/a11_wear.py` sinh cạnh sáng, bẩn, loang, hạt mịn, xước từ curvature, AO và nhiễu 3D. Nhiễu lấy theo **vị trí 3D**, nên liền qua seam UV.
6. **Trộn**: `models/nhan-vat/script/a11_mix.py` ra vàng tối trong rãnh, vàng sáng ở gờ, tím ở gấu, nếp vải. Vàng một màu trông như nhựa **(kiến thức chung)**; ở đây dùng ba lớp: nền, rãnh tối, gờ sáng.
7. Nhập mask và dựng lớp trong Painter: xem [son-mau-painter-tu-dong.md](son-mau-painter-tu-dong.md).

### 3. Render kiểm và so concept

- `models/nhan-vat/script/a11_look.py` cho từng phần, `models/nhan-vat/script/a11_full.py` cho cả nhân vật. EEVEE, AgX Medium High Contrast, ba đèn mặt trời và HDRI. Texture là DirectX nên phải đảo G trong node.
- Đặt cạnh concept cùng góc, sửa **vài điểm rõ nhất** mỗi lượt. Giáp được duyệt ở lượt 5. Lượt cuối sửa: cổ áo có nền ánh vàng, vảy hông bạc tương phản hơn.

### 4. Da, mắt, lông mi

Chạy theo thứ tự `models/nhan-vat/script/a12_skin_00_src.py`, `00b_bones`, `01_mesh`, `01b_body_l1`, `02_maps`, `02b_normal`, `03_masks`, `06_lash`, `04_compose`, `05_render` (cùng tiền tố `a12_skin_`). Chỉnh về sau chỉ cần sửa `models/nhan-vat/nguon/Skin/skin_params.json` rồi chạy lại `04_compose` với `head body noi eye sss`.

- **Da**: một màu nền, chồng các vùng màu nhạt (trán ngả vàng, má, chóp mũi, tai, khớp ngón ửng đỏ), cường độ 0,13–0,55. AO trong màu phải **ấm và rất nhẹ**, đừng sơn bóng đổ.
- **Roughness da**: nền 0,47; vùng chữ T 0,37; chóp mũi 0,34; môi 0,38; chân tóc 0,62.
- **Đường nối cổ** giữa hai Texture Set: bước `noi` chia đôi độ lệch, tan dần trong 30 mm. Lệch trước khi khử: trung bình 0,7, tối đa 3 trên 255.
- **Mắt** vẽ bằng công thức: mống 54749F, đồng tử 0,36 bán kính mống, vòng viền tối, bóng mí trên 0,85, lòng trắng D3CFCB (xám ấm, đừng trắng tinh).
- **Lông mi**: 1.092 tam giác, UV dồn về một điểm, dùng chung slot đầu, vật liệu hai mặt. Chân mi cách da trung bình 0,12 mm, tối đa 0,19 mm.
- **SSS map**: đổi thickness theo phân vị 2 và 99,7, sáng nghĩa là mỏng. R cho đầu, G cho thân, dùng làm Opacity của Subsurface Profile.

### 5. Vật liệu trong UE

Khai trong bảng `MI` ở `pipeline/ue_final/dvk_bang.py`; vật liệu gốc ở `pipeline/ue_final/b2_vat_lieu.py`.

| Instance | Gốc | Thiết lập đáng nhớ |
|---|---|---|
| `MI_Cloth` | `M_Surface` | Two Sided Foliage, hai mặt, `XuyenSang=.30` |
| `MI_Head`, `MI_Body` | `M_Skin` | Subsurface Profile, `CuongDoSSS=.25`, `KenhSSS` chọn R hoặc G, Specular 0,45 |
| `MI_ArmorUpper` | `M_Surface` | Hai mặt |

Texture: BC bật sRGB, `TC_DEFAULT`; N dùng `TC_NORMALMAP`; ORM và SSS dùng `TC_MASKS`, tắt sRGB; `flip_green_channel=False` vì đã là DirectX. Cách nhập: `pipeline/ue_final/b1_texture.py`.

### 6. So trong ánh sáng game rồi hậu kỳ

1. Chụp cùng góc, cùng tư thế ở đèn game và đèn trung tính bằng `pipeline/a12/chup_nhan_vat.py`, kế hoạch sinh bởi `pipeline/a12/ke_hoach.py`. Texture và tham số đổi **tạm** bằng Material Instance Dynamic, không sinh asset, nên thử được nhiều phương án trong một lượt mở game.
2. Đo bão hòa vải trên ảnh, so với cùng vùng ở concept.
3. Lệch thì hậu kỳ texture: `pipeline/a12/va_vai.py <vào> <ra>`. Giữ nguyên vàng và ren.
4. Nhập lại, chụp lại đúng góc đó.

## Công thức dùng lại

**Giảm bão hòa vải, giữ vàng và ren**, từ `pipeline/a12/va_vai.py`. `BH=.66`, `NEP=.42`; `w` là 1 ở vải, 0 ở vàng; `b2` đã qua bước làm nhạt nếp:

```python
# 2. nep to san: dao nguoc mot phan lop phu mau 1F3260
c=np.array([0x1F,0x32,0x60],'f4')/255;f=np.clip(g(S%'fold'),0,.8)*(1-lace)*w;b2=b2+(NEP*f/(1-.85*f))[:,:,None]*(b2-c)*(b2.mean(2)>.3)[:,:,None]
b2=lap(b2)
# 1. bao hoa
Y=(b2*np.array([.3,.59,.11],'f4')).sum(2,keepdims=True);b2=bc*(1-w[:,:,None])+(Y+(b2-Y)*BH+np.array([.012,0,-.004],'f4'))*w[:,:,None]
```

Đúng thứ tự: đảo nếp, vá vết, rồi mới giảm bão hòa.

**Đèn trung tính để xem texture**, từ `pipeline/a12/ke_hoach.py`:

```python
TT = dict(sun_xoay=[-40, -120], sun=dict(intensity=3, light_color=[255, 255, 255]), troi=dict(intensity=3, light_color=[255, 255, 255]), suong=dict(fog_density=0), suong_2=dict(fog_density=0),
          hau_ky=dict(auto_exposure_bias=0, color_saturation=[1, 1, 1, 1], color_contrast=[1, 1, 1, 1], white_temp=6500, vignette_intensity=0, bloom_intensity=0), vom_troi=dict(Toi=[.2, .2, .2, 1], Sang=[.5, .5, .5, 1], Chan=[.35, .35, .35, 1], Am=[0, 0, 0, 1]))
```

**Da trong UE**, từ `pipeline/ue_final/b2_vat_lieu.py`, hàm `m_skin()`. Dòng cuối nối mặt nạ nhân cường độ vào Opacity:

```python
    dat(v.m, shading_model=MSM.MSM_SUBSURFACE_PROFILE, subsurface_profile=ssp)
    t = v.bo('', 'T_Head'); sss = v.anh('SSS', 'T_Skin_SSS')
    v.ra(v.ma('return C * T.rgb;', F3, C=(t['BC'], 'RGB'), T=v.mau('Tint', (1, 1, 1))), P.MP_BASE_COLOR); v.ra((t['N'], 'RGB'), P.MP_NORMAL)
    v.ra((t['ORM'], 'R'), P.MP_AMBIENT_OCCLUSION); v.ra(v.ma('return saturate(R + D);', F1, R=(t['ORM'], 'G'), D=v.so('CongNham', 0)), P.MP_ROUGHNESS); v.ra(v.so('Specular', .45), P.MP_SPECULAR)
    v.ra(v.ma('return saturate(dot(S, K.rgb) * M);', F1, S=(sss, 'RGB'), K=v.mau('KenhSSS', (1, 0, 0)), M=v.so('CuongDoSSS', 1)), P.MP_OPACITY)
```

**Đổi mã hex sang tuyến tính**, từ `pipeline/ue_final/dvk_bang.py`:

```python
def srgb(h): return tuple(((c/12.92) if c <= .04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2], 16)/255 for i in (1, 3, 5)))
```

**Đổi texture tạm trong game đang chạy**, từ `pipeline/a12/chup_nhan_vat.py`. Phải tự đặt `srgb` và kiểu nén, vì ảnh nạp lúc chạy không biết mình là gì:

```python
    for s, ds in b.get('tex', {}).items():      # {slot: {tham số: tệp} | null}; null trả về vật liệu gốc
        i = ten.index(s); GOC.setdefault(s, m.get_material(i))
        if ds is None: m.set_material(i, GOC[s]); continue
        d = m.create_dynamic_material_instance(i, GOC[s])
        for q, p in ds.items():
            tx = unreal.RenderingLibrary.import_file_as_texture2d(W, p); tx.set_editor_property('srgb', q == 'BC')
            if q == 'N': tx.set_editor_property('compression_settings', unreal.TextureCompressionSettings.TC_NORMALMAP)
            d.set_texture_parameter_value(q, tx); GIU.append((tx, d)); log('TEX', s, q, p.split('/')[-1], tx.blueprint_get_size_x())
```

**Khoanh đúng mép vải, bỏ seam UV**, từ `models/nhan-vat/script/a11_cloth.py`:

```python
    def seam(a,b):  # both sides face the same way: a UV seam on the surface, not a hem fold
        f=pos[frozenset((R(a),R(b)))];return len(f)==2 and fn[f[0]]@fn[f[1]]>.3
    pts=[]
    for q,l in e.items():
        if len(l)==1 and not seam(*l[0]):
            a,b=p[l[0][0]],p[l[0][1]]
            if (a[2]+b[2])/2<zmax:pts+=[a+(b-a)*f for f in np.linspace(0,1,max(2,int(np.linalg.norm(b-a)/.003)))]
```

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| `CuongDoSSS` bằng 1 | Mép bóng đỏ gắt thành mảng ở mặt, cổ, ngực khi nắng xiên qua lá | Người chơi gặp đúng góc này | Không |
| 0,5; 0,4; 0,12 và giảm `mean_free_path_distance` còn 0,35 | Có chụp để so | Chọn 0,25: hết đỏ, chuyển sáng tối vẫn mềm | Khi đổi đèn hoặc hồ sơ da |
| Sửa vật liệu kiếm cho bớt nâu | Không làm | Thép đo ra xanh xám; nâng màu nền sẽ quá sáng khi bắt nắng | Khi đèn trung tính cũng cho R > B |
| Tắt `r.AllowStaticLighting` để AO có tác dụng | Giáp không rõ hơn; cỏ sân thành lộ đốm lặp; ở rừng, vùng dưới 12/255 tăng từ 7,0% lên 9,8% (một phần do vỏ cây nhân AO hai lần) | Cái giá lớn hơn cái được | Khi làm cảnh mới từ đầu |
| Tự dò vết xước trên vải | Bị bỏ | Thay bằng danh sách vết đã nhìn xác nhận (`VET`) | Khi có quá nhiều vết |
| Mày xếch, môi đỏ đậm ở lượt đầu | Mặt thành giận, môi gắt | Concept: mày gần ngang, môi hồng đất trầm | Không |
| Sửa môi rộng, mắt to bằng texture | Không được | Đó là hình khối | Sửa lưới |

## Bẫy

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Da đỏ gắt ở mép bóng | Opacity của Subsurface Profile quá cao | Giảm cường độ. Giữ màu da |
| Vải xanh gắt trong game | Màu chọn dưới đèn Blender, đèn game làm đậm thêm **(suy ra)** | Đo bão hòa, giảm trong texture |
| Vải bệt, có mảng tối cố định | Nếp sơn sẵn vào màu quá đậm; AO mặt trong in ra mặt ngoài | Giảm nếp (`NEP`), đặt sàn AO 0,35 bằng `pipeline/a12/ao_hai_mat.py` |
| Đổi AO trong ORM mà ảnh không đổi | `r.AllowStaticLighting` mặc định bật, `BasePassPixelShader.usf` bỏ qua AO vật liệu | Biết trước; để Lumen lo che khuất. Vẫn giữ kênh R đúng để dùng về sau |
| Tắt static lighting xong, xem GBuffer AO vẫn trắng 255 | Cách hiển thị GBuffer trong lượt chụp đó hỏng, không phải bằng chứng | Thử bằng cách ép AO bằng 0 rồi 1 và so ảnh |
| Đá, vỏ cây tối hai lần khi AO có tác dụng | Vật liệu đó đã nhân sẵn AO vào màu nền | Bỏ hệ số nhân nếu quyết định tắt static lighting |
| Kiếm trông nâu | Phản chiếu đất, lại nằm cạnh vàng và nền nâu | Đo RGB dọc lưỡi, tách riêng thép khỏi vàng |
| Phụ kiện màu nhạt hơn mã hex | Đưa thẳng sRGB vào tham số tuyến tính | Dùng `srgb()`; màu đỉnh thì `pow(V, 2.2)` |
| Chỗ vá lộ ra khi đèn xiên | Vùng vá không liền độ dốc với xung quanh | Nội suy Laplace từ viền vào cho cả BC, N, ORM (hàm `lap` trong `pipeline/a12/va_vai.py`), kiểm bằng đèn xiên |
| Chụp ra ảnh vật liệu xám hoặc thiếu | Shader chưa biên dịch xong **(suy ra)** | Gọi `unreal.AutomationLibrary.finish_loading_before_screenshot()` trước khi chụp |

## Cổng kiểm

| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Bão hòa vải | Nằm gần khoảng của concept (0,23–0,36). Đạt 0,27–0,37 | Ảnh UE, cùng vùng vải với concept | Loại vàng và ren ra khỏi vùng đo |
| Da dưới nắng xiên | Không còn mảng đỏ | So cùng khung trước và sau: `kit/reports/A12/02/cay_3_truoc_sau.jpg` | Phải chụp đúng góc người chơi gặp: nắng xiên qua lá, camera gần |
| Màu kim loại | R < B với thép | `pipeline/a07/do_mau.py`, lấy 15 điểm dọc lưỡi, vẽ điểm đo lên ảnh | Một lần điểm đo rơi vào trời; lần khác gộp cả vàng (137, 131, 127) nên tưởng thép ngả nâu |
| Chỉ vải đổi sau hậu kỳ | Vàng đổi 0 pixel | `va_vai.py` tự in số pixel đổi trên viền vàng | |
| Đường nối cổ | Tối đa 3/255 | `noi` trong `a12_skin_04_compose.py` tự in | |
| Tham số texture | sRGB, nén, kênh xanh đúng | Đọc lại sau khi đặt, `pipeline/ue_final/b1_texture.py` | |
| A/B một biến cấu hình | Cùng map, cùng tệp ánh sáng, cùng góc | `pipeline/a12/ab.sh` in dấu băm của map và tệp đèn mỗi ca | Lượt đầu biên dịch shader, đừng lấy số ms của nó |

Số đo thép để so: texture 122, 126, 142. Dưới đèn trung tính 118, 120, 134. Cùng kiếm cùng đèn, lưỡi dựng dọc 38, 43, 60, lưỡi nằm ngang 23, 23, 27.

## Chưa giải quyết

- Vải là vật liệu đục có xuyên sáng, chưa phải voan trong. Bản translucent chưa thử.
- Phép A/B static lighting: số ms hai lần đo lệch xa nên không kết luận được về hiệu năng.
- Công thức bão hòa và chế độ đèn của lần đo vải không được ghi lại; lần đo đầu ghi 0,41–0,53, lần sau 0,42–0,52. Đo lại thì đo cả concept và ảnh UE bằng cùng một cách.
- Hồ sơ SSS vẫn để mặc định của UE, chỉ chỉnh cường độ.
- Normal môi gốc có sọc dọc, thấy ở đèn xiên trong Blender, không thấy trong UE. Để nguyên.
- Số vết vá trên vải: danh sách `VET` trong script có 28 mục, báo cáo ghi 29. Lấy script làm chuẩn.
- Chưa có báo cáo chốt cho lần so concept cuối của vải trong UE.

## Nguồn

- Bảng màu: `pipeline/KNIGHT_ART_SPEC.md`; lớp sơn: `pipeline/a11_layers.py`; da: `models/nhan-vat/nguon/Skin/skin_params.json`, `models/nhan-vat/textures/Skin/READY.txt`.
- Báo cáo: `kit/reports/A11/01/report.md`, `kit/reports/A11/02/report.md`, `kit/reports/A12/01/report.md`, `kit/reports/A07/03/report.md`.
- Ảnh đáng xem: `kit/reports/A11/01/concept_1.png` (giáp cạnh concept), `kit/reports/A12/01/05_so_concept_cuoi.png` (mặt cạnh concept), `kit/reports/A12/02/cay_3_truoc_sau.jpg` (da đỏ), `kit/reports/A12/02/ab/ab_canh.jpg` (A/B static lighting), `kit/reports/A12/02/chung_cu/ao_khong_tac_dung.jpg`, `kit/reports/A07/03/diem_do_mau.png`.
- Bake, hướng normal, AO đen: [luoi-uv-bake.md](luoi-uv-bake.md).
- Tóc: [toc-hair-card.md](toc-hair-card.md). Nhập UE và ánh sáng cảnh: [ue-nhap-va-dung-map.md](ue-nhap-va-dung-map.md).
