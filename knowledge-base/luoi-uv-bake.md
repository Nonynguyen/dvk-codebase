---
name: luoi-uv-bake
description: Dùng khi giảm lưới nhân vật, giữ UV, ghép cặp high/low, bake normal và AO (Blender Cycles, Substance Painter), khóa cách chia tam giác, hoặc khi normal sai hướng, AO đen, bóng vải gãy tam giác.
tools: Blender 5.2.2 chạy nền (Cycles CPU), Substance Painter 9.1.1, Python 3.12 với numpy, pillow, scipy, opencv; đích Unreal Engine 5.9
---

# Lưới, UV và bake cho nhân vật giáp

Đường dẫn tương đối tính từ gốc repo. Ví dụ là một nữ hiệp sĩ 66 mesh, 168.690 tam giác, 7 slot vật liệu.

## Dùng khi nào

- Có sẵn lưới và bộ bake cũ, cần giảm lưới hoặc sửa hình mà không phải bake và sơn lại.
- Normal trông lõm, AO đen cả mảng, bóng gãy theo cạnh tam giác, hoặc không biết map là OpenGL hay DirectX.

## Tóm tắt

- **Giữ UV là giữ được tất cả.** Lấy mẫu lại lưới mà UV không đổi thì khỏi bake lại, khỏi sơn lại. Xích giảm 80% tam giác theo cách này.
- **Khóa tam giác trước khi bake và khi xuất.** Bộ bake ở đây chia tứ giác theo **đường chéo ngắn hơn trong 3D**. Cách chia mặc định của Blender chỉ khớp khoảng 50%.
- **AO đen gần 100% cả mesh: nghi high quay mặt vào trong.** Lật mặt high trong bộ nhớ rồi bake lại. Normal map không lộ lỗi này.
- **Vải một lớp dùng chung UV cho hai mặt.** Bóng của mặt úp bị in sang mặt hở. Phải đo phần camera nhìn thấy, đừng đo theo diện tích UV.
- **Đừng đoán hướng kênh xanh.** Tính tương quan normal với curvature. Lật G đúng **một** lần trong cả dây chuyền.
- **Ghép cặp high/low bằng khoảng cách hình học**, đừng ghép theo tên: tên đổi khi import, bộ lọc tên dễ loại nhầm.
- Đổi lưới (Subsurf, chia nhỏ) thì pháp tuyến đỉnh đổi, normal map tangent cũ sai theo. Phải chuyển map sang tangent mới, hoặc chép pháp tuyến cũ sang lưới mới.

## Quy trình

Lệnh Blender chung (Git Bash). Có `--factory-startup` để không dính add-on, `-t 4` để chừa CPU:

```bash
"/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -t 4 -b --factory-startup --disable-autoexec <tệp.blend> --python-exit-code 1 -P <script.py> -- <tham số>
```

Script đo và ghép ảnh cần `scipy` và `opencv-python-headless`. Python hệ thống trên máy này chỉ có numpy và pillow, nên tạo venv theo `docs/requirements.txt`.

1. **Kiểm lưới vào.** Đếm mặt trùng, cạnh đảo, non-manifold; tìm mesh nằm sai chỗ. Bộ này có tấm `giap_canh_tay_02` bị hạ thẳng 0,947 m để tách khối lúc bake (bake-exploded). Script: `models/nhan-vat/script/a06_audit.py`.
2. **Giảm xích.** `models/nhan-vat/script/a05_chains.py -- <ra.blend> <thư mục báo cáo>`. Mỗi mắt xích là torus 12x12, lấy mẫu lại thành 8x4 (chains_4, 5, 6) hoặc 6x4 (còn lại).
   - Giữ vị trí, độ xoắn, UV. Script tìm seam UV bằng bước nhảy lớn nhất rồi xoay mảng cho seam về mép.
   - `FAT=1.12` phình tiết diện để bù phần co khi ít cạnh.
   - Kết quả: 1.002 mắt, 288.576 xuống 57.584 tam giác, lệch bề mặt tối đa 0,26 mm. Nhìn ở 1 m và 3 m không khác.
3. **Kiểm UV còn khớp bản đã bake.** `models/nhan-vat/script/a06_verify.py`. Phải trùng 100% với mọi mesh dùng lại bake.
4. **Ghép cặp high/low.** `models/nhan-vat/script/a06_pairs.py`, đọc FBX bằng `models/nhan-vat/script/a06_fbxpts.py` (mmap, chỉ lấy tên, transform, đỉnh; tệp 10 triệu đỉnh mất khoảng 1 giây). Lấy khoảng cách trung vị từ low tới high bằng cKDTree.
5. **Chia nhỏ chỗ bóng gãy.** Khăn có cạnh khoảng 40 mm, giữa mặt lệch high tới 10,7 mm nên bóng đổ gãy tam giác. `models/nhan-vat/script/a06_khan.py` tăng 1.512 lên 13.608 tam giác rồi kéo về high (tối đa 12 mm, chỉ nhận điểm có pháp tuyến cùng hướng > 0,3, làm mượt 3 lần). Giữ UV và chép pháp tuyến cũ sang để hợp với normal đã bake.
6. **Ép da dưới giáp.** `models/nhan-vat/script/a06_body_under.py`: Subsurf cấp 1, đẩy da vào tối đa 18 mm, còn 0 điểm xuyên ở tư thế gốc. Riêng bước ép không đổi topology, UV hay thứ tự đỉnh. Subsurf thì đổi pháp tuyến, nên phải làm bước 8.
7. **Bake.** Triangulate low theo `SHORT_EDGE` **trước** khi bake. Tham số đã chạy tốt ở mục Công thức. Bật cả nhân vật làm vật che để AO có bóng của mảnh bên cạnh.
8. **Đổi normal sang tangent lưới mới** nếu pháp tuyến đỉnh đã đổi: `models/nhan-vat/script/a12_skin_02b_normal.py`.
9. **Khóa tam giác khi xuất.** `kit/reports/A06/03/script/choose.py` chọn đường chéo cho từng mặt, `xuat_tam_giac.py` cắt mặt và ghi pháp tuyến tự do. Phía UE phải **Import Normals** (`FBXNIM_IMPORT_NORMALS`); để UE tính lại thì mất phần sửa khăn.
   Các script trong thư mục này cần dữ liệu trung gian: `rig.npz` tạo bằng `kit/reports/A06/02/script/dump.py`, `tgn.npz` tạo bằng `kit/reports/A06/03/script/tgdump.py`.
10. **Ghép AO mới vào kênh R của ORM.** `kit/reports/A06/03/script/ghep_orm.py` (2K) hoặc `pipeline/a12/ao4k_ghep.py` (4K). Viền loang 24 px ở 2K, 48 px ở 4K, và không được tràn sang đảo khác. Kênh G và B phải đổi 0 pixel.

### Bake trong Painter hay Blender

- **Painter 9.1.1**: ghép By Mesh Name với hậu tố `_low` và `_high`. Kiếm chạy tốt ở 1024, khoảng chiếu trước 0,004 và sau 0,006 (theo cỡ lưới), high rút còn 1,44 triệu tam giác. Script `pipeline/a11/kiem_bake.py`; cách gọi ở [son-mau-painter-tu-dong.md](son-mau-painter-tu-dong.md).
- **Blender Cycles**: dùng khi cần lật mặt high, cần vật che riêng hoặc cần biết tia nào trượt. Toàn bộ AO sửa của giáp làm ở đây.
- Cùng thanh kiếm, normal Painter 1K so với Cycles 4K thu về 2K lệch p50 0,9 độ, p90 9,9 độ, p99 39 độ. Khác độ phân giải, khác high, nên đây không phải phép so công bằng. Dự án giữ bản Cycles.

## Công thức dùng lại

**Kiểm hướng kênh xanh**, từ `pipeline/normal_dir.py`. `x` là normal, `c` là curvature (trắng = lồi), giá trị 0–1. Hai tương quan cùng dấu là OpenGL, ngược dấu là DirectX:

```python
    x=rd(a);c=rd(b)[...,0];nx=x[...,0]*2-1;ny=x[...,1]*2-1
    dx=(np.roll(nx,-1,1)-np.roll(nx,1,1));dyup=(np.roll(ny,1,0)-np.roll(ny,-1,0))
    m=(np.abs(c-.5)>.04)&(np.abs(c-.5)<.45)&(np.abs(nx)<.7)&(np.abs(ny)<.7)
    cc=lambda u:np.corrcoef(u[m],c[m])[0,1]
    print(n,'mean curve %.3f'%np.median(c),'X %.3f'%cc(dx),'Y-up %.3f'%cc(dyup),'=>','OpenGL' if cc(dx)*cc(dyup)>0 else 'DirectX')
```

**Bake AO có biết tia trượt**, từ `pipeline/a12/bake_ao4k.py`. Bake EMIT 1 mẫu trước: chỗ không trúng high ra 0 và được đổi thành `nan`, nhờ vậy không lẫn với AO đen thật:

```python
    bm=bmesh.new();bm.from_mesh(lo.data);bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)==4],quad_method='SHORT_EDGE');bm.to_mesh(lo.data);bm.free()
    im=bpy.data.images.new(n,N,N,float_buffer=True);m=bpy.data.materials.new('t');m.use_nodes=True;x=m.node_tree.nodes.new('ShaderNodeTexImage');x.image=im;m.node_tree.nodes.active=x;lo.data.materials.clear();lo.data.materials.append(m)
    for p in lo.data.polygons:p.material_index=0
    bpy.ops.object.select_all(action='DESELECT')
    for h in hs:h.select_set(True)
    lo.hide_set(False);lo.select_set(True);bpy.context.view_layer.objects.active=lo;R={}
    for ty in('EMIT','AO'):
        px=np.full(N*N*4,-1,'f4');im.pixels.foreach_set(px);sc.cycles.samples=1 if ty=='EMIT' else 512
        bpy.ops.object.bake(type=ty,margin=0,use_clear=False,use_selected_to_active=True,cage_extrusion=.004,max_ray_distance=.012);im.pixels.foreach_get(px);R[ty]=px.reshape(N,N,4)[::-1,:,0].copy()
    a=R['AO'];cov=R['EMIT']>=0;hit=R['EMIT']>.5;a=np.where(hit,a,np.nan);np.savez_compressed(OUT+'/'+n+'.npz',ao=a.astype('f4'),cov=cov)
```

Đơn vị ở đây là mét: `cage_extrusion=.004` là 4 mm, tia dài 12 mm. AO dùng 512 mẫu và `world.light_settings.distance=2`. Nhân vật khác cỡ thì đổi theo tỷ lệ **(suy ra)**.

**Chọn đường chéo như lúc bake**, từ `kit/reports/A06/03/script/choose.py`. `X` là 4 đỉnh của tứ giác; `True` nghĩa là nối đỉnh 0 với 2:

```python
def pick(X):return np.linalg.norm(X[0]-X[2])<=np.linalg.norm(X[1]-X[3])*(1+1e-6)
```

**Ghi pháp tuyến tự do trong Blender 5.x**, từ `kit/reports/A06/03/script/xuat_tam_giac.py`. Ghi thẳng thuộc tính này để tránh mã hóa 16 bit; `nn` là một vector cho mỗi loop:

```python
# vector tu do (Blender 5.x): khong qua ma hoa 16 bit theo cum mat muot
if 'custom_normal' in me.attributes:me.attributes.remove(me.attributes['custom_normal'])
a=me.attributes.new('custom_normal','FLOAT_VECTOR','CORNER');a.data.foreach_set('vector',np.array(nn,'f4').ravel());me.update()
got=np.array([c.vector[:] for c in me.corner_normals]);print('canh cheo trung canh co san',co,'mat',len(me.polygons),'tu giac',sum(p.loop_total!=3 for p in me.polygons),'lech phap tuyen sau dat',float(np.linalg.norm(got-np.array(nn),axis=1).max()))
```

**Đổi normal map sang tangent mới**, từ `models/nhan-vat/script/a12_skin_02b_normal.py`. Đi vòng qua không gian thế giới; chỉ đúng khi UV hai lưới trùng nhau. `A` là lưới lúc bake, `B` là lưới mới, `raster` ở `models/nhan-vat/script/a12_skin_ras.py`:

```python
    def tbn(g):
        tri=g('tri')[g('mi')==i];m,o,_=raster(g('uv'),tri,4096,dict(n=g('n'),t=g('t'),s=g('s')[:,None]));n=nr(o['n']);t=nr(o['t']-n*(o['t']*n).sum(-1,keepdims=True));return m,n,t,np.cross(n,t)*np.sign(o['s'])
    m0,n,t,b=tbn(lambda k:A['l0_'+k]);S=np.asarray(Image.open(W+f'src/{s}_normal.png').convert('RGB'),'f4')/127.5-1;w=nr(t*S[...,:1]+b*S[...,1:2]+n*S[...,2:]);del t,b,n
    m1,n,t,b=tbn(lambda k:B[k]);both=m0&m1;print(s,'phủ UV gốc/mới',round(m0.mean(),4),round(m1.mean(),4),'giao/hợp',round(both.sum()/(m0|m1).sum(),4))
    r=np.stack([(w*t).sum(-1),(w*b).sum(-1),(w*n).sum(-1)],-1);r[...,2]=np.maximum(r[...,2],.05);r=nr(r);back=nr(t*r[...,:1]+b*r[...,1:2]+n*r[...,2:]);old=nr(t*S[...,:1]+b*S[...,1:2]+n*S[...,2:]);f=lambda q:np.degrees(np.percentile(np.arccos(np.clip((q[both]*w[both]).sum(-1),-1,1)),[50,95])).round(2)
```

**So UV giữa hai tệp**: làm tròn về số nguyên rồi mới so, vì một bên float32 một bên float64 thì không bao giờ bằng. Từ `kit/reports/A06/03/script/choose.py`:

```python
kk=lambda u:tuple(sorted(map(tuple,np.rint(np.asarray(u,'f4').astype('f8')*1e4).astype(int).tolist())))
```

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Xích 8x4 cho mọi dây | 64.128 tam giác | Vượt ngân sách 57.715 | Khi ngân sách rộng hơn hoặc camera sát xích |
| Để FBX còn tứ giác cho UE tự chia | 83.470 tứ giác; hai cách chia lệch bề mặt tới 17 mm ở vải, 5,6 mm ở giáp trên | Bóng sai so với normal đã bake | Không nên |
| Bake lại AO nguyên trạng cho 7 mesh đen | Vẫn đúng 0 | High quay ngược mặt, chưa sửa gốc | Không |
| Cho rằng bóng khăn gãy do mặt tự cắt | Chỉ có 6 cặp tự cắt | Nguyên nhân là lưới thô lệch high | Không |
| Dùng thẳng normal cũ trên thân đã Subsurf | Lệch p95 5,8 độ ở mặt, 9 độ ở thân | Tangent đã đổi. Chuyển map thì còn 0,02 độ | Chỉ khi pháp tuyến đỉnh không đổi |
| Kết luận "vùng đen của khăn là đúng, không sửa" | Theo UV thì đúng: 0,6% vùng đen thật sự hở | Đo theo phần nhìn thấy: 31,2% đen, vì hai mặt chung UV | Không: luôn đo theo phần nhìn thấy |
| Bake lại toàn bộ da từ high 1,8 GB | Không chạy | UV khớp nên dùng lại bake cũ | Khi đổi UV |
| Sửa khe đảo UV hẹp dưới 16 px | Không sửa | Đổi UV là phải bake và sơn lại | Khi thấy loang màu ở mip thấp |

## Bẫy

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| AO cả mesh gần 0, normal vẫn đẹp | 85–100% mặt high ngược hướng low (high lành: 0,4–14%) | Đo bằng `kit/reports/A06/03/script/flip.py`, rồi `flip_normals()` trong bộ nhớ, đừng sửa tệp gốc |
| Vải tối bẩn ở mặt ngoài | AO của mặt trong in chung UV | `pipeline/a12/ao_hai_mat.py`: lấy max(AO cũ, 0,9 x AO mặt trong) ở vùng gần đen, sàn 0,35 |
| Cặp ghép theo tên không ra | Blender thêm `.001` khi import; bộ lọc bỏ "body high" loại luôn `giap body high.fbx` | Ghép theo khoảng cách, lọc bằng tên tệp đầy đủ |
| Một mesh báo lệch high 53,7 mm | Trình đọc FBX tự viết bỏ qua pivot; mesh đó còn dùng chung bake với bản sao cứng | Đối chiếu bằng map position đã bake. Lệch thật 1,23 mm |
| Điểm gần nhất 3D bắt nhầm lớp vải đối diện | Hai lớp vải sát nhau | Truy theo UV. 1.010 tam giác khi đó đúng hết, lệch tối đa 0,85 mm |
| Chỉ số mặt trong `models/nhan-vat/fbx/gold_trim_faces.json` trỏ sai | Tệp ghi theo lưới tứ giác, mặt đã đổi số sau khi tam giác hóa | Tạo lại danh sách sau khi khóa tam giác |
| Mặt bị lật sau khi đổi đường chéo | Tứ giác lõm (có 4 cái) | Kiểm hai tam giác cùng chiều; không thì dùng đường chéo kia |
| Render trong Blender thấy nổi thành lõm | Node Normal Map của Blender đọc OpenGL, texture là DirectX | Đảo G trong node (1 − G), như hàm `pbr` ở `models/nhan-vat/script/a11_full.py` |
| Lớp UV của high toàn 0 | High vải có lớp UV đầu rỗng | Chọn đúng lớp UV, đừng lấy lớp đầu |
| Log báo thành công mà tệp không ra | Mã thoát là của `tail` trong ống lệnh | Ghi ra log trước, kiểm mã thoát của Blender, rồi mới `tail` |
| Script Python hệ thống chết khi in tiếng Việt | Console Windows dùng cp1252 | `sys.stdout.reconfigure(encoding='utf-8')` |

## Cổng kiểm

| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Lệch low so với high | Trung vị < 3 mm (đạt 0,00–1,43) | `models/nhan-vat/script/a06_pairs.py` | Bỏ qua pivot; hai lớp sát nhau |
| UV trùng bản đã bake | 100% | `models/nhan-vat/script/a06_verify.py` | So float thô luôn ra khác nhau |
| Chồng UV ngoài ý muốn | < 0,4% mỗi mesh | `kit/reports/A06/03/script/uvcheck.py` | Loại trước mesh cố ý chồng: xích, mắt, cánh chim |
| Tam giác trong FBX | 0 tứ giác, vị trí và trọng số lệch 0 | `kit/reports/A06/03/script/kiem_fbx.py` | Đọc lại bằng Blender có thể đổi pháp tuyến; đọc thẳng tệp bằng `raw.py` cạnh đó |
| Hướng pháp tuyến so với high | p95 1–4 độ (vải 7,44 xuống 1,51; giáp dưới 2,55 xuống 1,32; khăn 12,63 xuống 3,33) | `kit/reports/A06/03/script/dolech.py` | Vùng dùng normal vẽ riêng (giáp xích) kéo cả bộ lên 61 độ: loại ra |
| Hướng kênh xanh sau khi xuất | Đinh nổi: mép trên G < 120, mép dưới G > 136, phải R > 136, trái R < 120 (DirectX) | `pipeline/a03/5_kiem_anh.py`; đo được 105 và 149 | Cần một vết nổi biết trước hình dạng |
| AO đen ở phần nhìn thấy | 0% dưới 10/255, trừ khe thật | `pipeline/a12/nhin_thay.py`, 36 góc | Đo theo diện tích UV cho kết luận sai |
| AO bake tin được | r 0,79–0,95 với AO gốc trên 6 mesh lành | Bake cùng tham số cho mesh đối chứng | Không có đối chứng thì không biết lỗi do cách bake |
| Mật độ texel | Giáp trên 11,4; giáp dưới 8,6; vải 8,9 px/cm ở 2K; mặt 97 px/cm ở 4K | `kit/reports/A06/03/script/uvcheck.py` | Số chỉ đúng với độ phân giải đã ghi |

Ảnh duyệt không dùng kênh AO sẽ không lộ AO đen. Phải xem riêng từng kênh.

## Chưa giải quyết

- AO mới của 7 mesh có thể tối hơn mảnh bên cạnh một chút: AO gốc sáng hơn cách bake này 0,14–0,22 ở vài mesh lành.
- Trong UE dự án, AO vật liệu hiện không có tác dụng (xem [mau-va-vat-lieu-nhan-vat.md](mau-va-vat-lieu-nhan-vat.md)), nên "hết đen" mới chứng minh ở Blender và ở số đo.
- 186 tam giác ngược hướng pháp tuyến có sẵn trong lưới, chủ yếu ở hạt tròn và ba ngôi sao. Chưa thấy lỗi bằng mắt.
- Bộ bake gốc làm trong Marmoset. Tệp `.tbscene` không đọc được tên nhóm và cage.
- Chưa thử bake giáp nhân vật trong Painter; mới thử với kiếm.

## Nguồn

- Báo cáo: `kit/reports/A05/01/report.md`, `kit/reports/A06/01/report.md`, `kit/reports/A06/03/report.md`, `kit/reports/A11/02/report.md`, `kit/reports/A11/03/report.md`.
- Bảng: `kit/reports/A06/01/bake_pairs.csv`, `kit/reports/A05/01/chains_compare.csv`, `kit/reports/A11/02/bake_log.csv` (402 dòng, mỗi mesh mỗi map).
- Ảnh đáng xem: `kit/reports/A05/01/cmp_1m.png` (xích trước và sau), `kit/reports/A11/01/khan_4_kieu.png` (bóng khăn gãy), `kit/reports/A06/03/ao_truoc_sau.png`, `kit/reports/A11/02/kiem_bo_1.jpg` (kiểm hướng nổi bằng hai đèn xiên).
- Vân giáp xích lặp, không bake từ high: `models/nhan-vat/script/a11_cloth.py`, `models/nhan-vat/script/a11_chain_normal.py`.
- Rig: [rig-va-trong-so.md](rig-va-trong-so.md). Nhập UE: [ue-nhap-va-dung-map.md](ue-nhap-va-dung-map.md).
