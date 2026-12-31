---
name: son-mau-painter-tu-dong
description: Dùng khi điều khiển Substance Painter 9.1.1 đang mở bằng script (Python, MCP, HTTP) để tạo project, bake, tạo layer và mask, nhập tài nguyên, xuất BC/N/ORM kiểu Unreal Packed, và nhập lại vào UE không sinh texture trùng.
tools: Substance Painter 9.1.1 (API Python 0.2.11, PySide2), SubstancePainterMCP 1.0.0, Python 3.12, Unreal Engine 5.9
---

# Điều khiển Substance Painter 9.1.1 bằng script

Đường dẫn tương đối tính từ gốc repo.

## Dùng khi nào

- Cần dựng hoặc sửa tệp `.spp` lặp lại được, không ngồi bấm tay.
- Painter là bản 9.x, nơi API Python chưa có hàm tạo layer. Bản mới hơn: kiểm module `substance_painter.layerstack` trước, có thì đừng dùng cách ở đây **(kiến thức chung)**.

## Tóm tắt

- **API 9.1.1 làm được** tạo, mở, lưu project, bake, gắn mesh map, nhập tài nguyên, thêm kênh, xuất texture. **Không làm được** layer, mask, generator, smart material.
- **Cách vượt qua: bấm chính giao diện Qt của Painter** từ mã Python chạy bên trong nó, rồi đọc cây layer bằng JavaScript để xác nhận. Đã dựng 41 lớp có mask cho nhân vật theo cách này.
- **Hành động mở popup phải hẹn giờ** bằng `QTimer.singleShot`. Popup chạy vòng lặp lồng nhau nên câu trả lời HTTP có thể mất. Đó là bình thường.
- **SubstancePainterMCP viết cho Painter 12.** Chỉ dùng lớp kết nối của nó; các công cụ layer của nó không chạy ở 9.1.1.
- **Đổi tệp mask thì đổi tên tài nguyên** (thêm hậu tố `v2`, `v3`), nếu không Painter dùng lại bản cũ đã nhúng.
- **Luôn đọc `dirty` trước khi đóng hoặc lưu.** Có thay đổi chưa lưu mà không do mình tạo thì dừng.
- Hậu kỳ làm ngoài `.spp` sẽ mất khi xuất lại từ Painter. Ghi rõ điều này cạnh tệp.

## API 9.1.1: được gì, không được gì

| Việc | Được? | Cách |
|---|---|---|
| Tạo, mở, đóng, lưu project | Có | `substance_painter.project` |
| Bake, kể cả ghép theo tên và khoảng chiếu | Có | `substance_painter.baking`, chờ sự kiện `BakingProcessEnded` |
| Gắn mesh map có sẵn (bake ở phần mềm khác) | Có, dưới 1 giây mỗi bộ | `set_mesh_map_resource` |
| Nhập ảnh vào project | Có | `import_project_resource` |
| Độ phân giải, thêm kênh AO hoặc Opacity | Có | `set_resolution`, `add_channel` |
| Xuất với preset tự khai bằng dict | Có | `export_project_textures` |
| Đọc cây layer | Có, qua JavaScript | `alg.mapexport.documentStructure()` |
| Tạo, xóa, đổi tên layer; mask; generator; smart material | **Không có hàm** | Bấm widget Qt, `pipeline/sp91_layers.py` |
| Đặt màu, nhám, kim loại, ảnh cho kênh | **Không có hàm** | Như trên |
| Vẽ cọ | Không | Vẽ mask bằng script Python rồi nhập |

## Quy trình

1. **Mở Painter có cổng điều khiển.** Chạy Painter với cờ `--enable-remote-scripting`. Nó nghe HTTP ở `localhost:60041`, đường `/run.json`. Đừng mở cổng này ra ngoài máy.
2. **Gọi script bằng Python của gói MCP**, không phải Python hệ thống:
   ```bash
   SP_MCP_TIMEOUT=30 "$DVK_SP_MCP/.venv/Scripts/python.exe" -B <script.py>
   ```
   Venv này không có numpy. Tách phần đo ảnh sang script khác.
3. **Hỏi trạng thái**: `sp91.busy()` trả `open`, `busy`, `edit`, `path`, `dirty`. Chỉ đi tiếp khi `path` đúng tệp của mình và `busy` là False.
4. **Sao lưu** `.spp` bằng cách chép tệp, so SHA-256 của hai bản.
5. **Tạo project**: `sp91.create(fbx, 2048)`. Hàm từ chối nếu đang có project mở. Normal DirectX, tangent theo từng pixel. Tên Texture Set lấy từ tên vật liệu trong FBX, nên đặt tên trước khi xuất.
6. **Bake hoặc gắn map có sẵn.**
   - Bake: `sp91.bake('Sword', high=..., size_log2=10, match_by_name=True, front=.004, rear=.006)`.
   - Gắn: `pipeline/a11_maps.py`, 24/24 map cho 4 bộ. Map đang ở OpenGL thì phải báo hoặc lật cho khớp; xem [luoi-uv-bake.md](luoi-uv-bake.md).
7. **Nhập mask**: `import_project_resource(tệp, Usage.TEXTURE, name='m_...')`. Đặt tiền tố riêng để tìm và đếm được.
8. **Dựng layer**: gọi `L.edition()` trước (chuyển về chế độ sơn), `L.use_set('Cloth')`, rồi `L.layer(tên, màu, kim loại, nhám, mask)`. Khai mọi lớp trong một bảng như `SPEC` ở `pipeline/a11_layers.py`: chạy lại thì bỏ qua lớp có sẵn, thêm chữ `rebuild` thì chỉ xóa lớp do script tạo.
9. **Tự đếm lại**: so tên lớp và `hasMask` trong `documentStructure()` với bảng. In danh sách thiếu, mã thoát khác 0 nếu thiếu.
10. **Xuất thử ra thư mục mới**, so pixel với bản đang dùng, đạt rồi mới xuất vào chỗ thật.
11. **Nhập lại vào UE** cùng tên, cùng thư mục, `replace_existing=True`. Đếm Texture2D trước và sau.

Đừng chạm chuột vào Painter khi script đang bấm giao diện. Đừng để hai script cùng điều khiển một cửa sổ.

### Hai dự án, hai cửa sổ Painter (giáo)
Cờ `--enable-remote-scripting` luôn mở cổng 60041, nên cửa sổ thứ hai cần cổng khác. Cách đã chạy được:
1. Plugin nhỏ tự viết, nghe `127.0.0.1:60055`, cùng giao thức `/run.json`, từ chối yêu cầu thiếu header riêng (`X-Giao`). Mã: `models/giao/painter/cong/startup/giao_cong.py`.
2. Mở Painter bằng script đặt `SUBSTANCE_PAINTER_PLUGINS_PATH` trỏ tới thư mục plugin đó (`models/giao/script/mo_painter_giao.ps1`). Chỉ cửa sổ này nạp plugin.
3. Script điều khiển ghi cứng cổng, `assert` cổng, và kiểm đường dẫn tệp đang mở trước **mỗi** lệnh (`dung()` trong `giao_10_painter.py`).

### Tách một công thức màu có sẵn thành lớp sửa được (giáo)
Khi màu đã tính xong bằng script (bake → BC, N, ORM) mà người dùng muốn nguồn nằm trong Painter:
1. Tách công thức thành các chất (thép, than đen, da, nền, vàng), mỗi chất gồm một lớp nền và vài lớp loang, mòn, xước; trên cùng là gỉ và bẩn.
2. Độ sáng thay đổi liên tục thì đổi thành hai lớp: nền ở mức sáng nhất, lớp "loang tối" ở mức tối nhất, mask là tỉ lệ trộn. Trộn trong không gian tuyến tính rồi mới ra mã màu.
3. Tính mask **từ lớp trên xuống**, để xếp chồng ra đúng cả ở mép mềm.
4. Xuất từ Painter, so với bản script: màu lệch tối đa 3/255, nhám trung bình 2,6, kim loại 0,9.
5. Sau bước này `.spp` là nguồn. Ghi cảnh báo ngay đầu script màu cũ, vì chạy lại nó sẽ đè texture.

Bảng màu, kim loại, nhám của bộ thép và vàng: biến `LOP` trong `giao_10_painter.py`.

## Công thức dùng lại

**Gửi mã vào Painter đang mở**, từ `pipeline/sp91.py`. Mã gửi đi đọc `params`, gán kết quả vào `result`:

```python
from substance_painter_mcp.client import PainterRemote
R=PainterRemote()
def py(code,**params):return R.execute_python_json(code,params)['data']
def busy():return py("import substance_painter.project as p\nresult={'open':p.is_open(),'busy':p.is_busy(),'edit':p.is_open() and p.is_in_edition_state(),'path':p.file_path() if p.is_open() else None,'dirty':p.is_open() and p.needs_saving()}")
```

**Bake và chờ**, từ `pipeline/sp91.py`. Đường dẫn high phải là URL, nhiều tệp nối bằng `|`. Phải giữ tham chiếu tới hàm callback (ở đây trong `builtins`):

```python
    py('''
import substance_painter.baking as b, substance_painter.textureset as t, substance_painter.event as ev, builtins
from PySide2 import QtCore
s=t.TextureSet.from_name(params["ts"]); bp=b.BakingParameters.from_texture_set(s); c=bp.common()
v={c["OutputSize"]:(params["sz"],params["sz"])}
if params["high"]: v[c["HipolyMesh"]]="|".join(QtCore.QUrl.fromLocalFile(h).toString() for h in params["high"])
if params["front"] is not None: v[c["MaxHeight"]]=params["front"]
if params["rear"] is not None: v[c["MaxDepth"]]=params["rear"]
if params["byname"]:
    f=c["FilterMethod"]; v[f]=f.enum_value("By Mesh Name")
b.BakingParameters.set(v)
bp.set_enabled_bakers([getattr(t.MeshMapUsage,m) for m in params["maps"]])
builtins._dvk_bake=None
if getattr(builtins,"_dvk_cb",None):
    try: ev.DISPATCHER.disconnect(ev.BakingProcessEnded,builtins._dvk_cb)
    except Exception: pass
def done(e): builtins._dvk_bake=str(e.status)
builtins._dvk_cb=done; ev.DISPATCHER.connect_strong(ev.BakingProcessEnded,done)
b.bake_async(s)''',ts=texture_set,high=[high] if isinstance(high,str) else high,sz=size_log2,maps=list(maps),byname=match_by_name,front=front,rear=rear)
    t0=time.time(); r=None
    while time.time()-t0<timeout and not r:
        time.sleep(1); r=py("import builtins\nresult=builtins._dvk_bake")
```

**Xuất kiểu Unreal Packed**, từ `pipeline/sp91.py`. Phải khai `dithering`, thiếu là báo lỗi. Muốn có alpha trong BC thì thêm kênh `A` lấy từ `opacity`, `L` (có ở `pipeline/a20/2_spp.py`):

```python
def export(out,names,size_log2=11):
    """Export T_<Set>_BC / _N (DirectX) / _ORM (R=AO G=Roughness B=Metallic)."""
    return py('''
import substance_painter.export as x
def m(name,ch): return {"fileName":name,"channels":ch,"parameters":{"fileFormat":"png","bitDepth":"8","dithering":False,"sizeLog2":params["sz"],"paddingAlgorithm":"infinite"}}
def d(dst,src,ch,kind="documentMap"): return {"destChannel":dst,"srcChannel":ch,"srcMapType":kind,"srcMapName":src}
maps=[m("T_$textureSet_BC",[d(c,"baseColor",c) for c in "RGB"]),
 m("T_$textureSet_N",[d(c,"Normal_DirectX",c,"virtualMap") for c in "RGB"]),
 m("T_$textureSet_ORM",[d("R","AO_Mixed","L","virtualMap"),d("G","roughness","L"),d("B","metallic","L")])]
r=x.export_project_textures({"exportPath":params["out"],"exportShaderParams":False,"defaultExportPreset":"DVK","exportPresets":[{"name":"DVK","maps":maps}],"exportList":[{"rootPath":n} for n in params["names"]]})
result={"status":str(r.status),"message":r.message,"files":[f for v in r.textures.values() for f in v]}''',out=out,names=names,sz=size_log2)
```

**Tìm và bấm widget Qt**, từ `pipeline/sp91_layers.py`. `H` được ghép vào đầu mọi đoạn mã; `fire` dùng cho hành động có thể mở popup:

```python
H='''
import substance_painter.ui as ui
from PySide2 import QtWidgets,QtCore,QtGui
w=ui.get_main_window()
def A(n,p=None,t=QtWidgets.QWidget): return [x for x in (p or w).findChildren(t) if x.objectName()==n]
def dock(n): return [d for d in w.findChildren(QtWidgets.QDockWidget) if d.objectName()==n][0]
def later(f,ms=0): QtCore.QTimer.singleShot(ms,f)
def press(wd,pos,mods=QtCore.Qt.NoModifier,dbl=False):
    g=wd.mapToGlobal(pos)
    for t,b in ((QtCore.QEvent.MouseButtonPress,QtCore.Qt.LeftButton),(QtCore.QEvent.MouseButtonRelease,QtCore.Qt.NoButton)):
        QtWidgets.QApplication.sendEvent(wd,QtGui.QMouseEvent(t,QtCore.QPointF(pos),QtCore.QPointF(g),QtCore.Qt.LeftButton,b,mods))
'''
def q(code,**k):return sp91.py(H+code,**k)
def fire(code,**k):
    """run an action that may open a nested popup loop: the reply can be lost, so do not wait for it"""
    old=sp91.R.config;from dataclasses import replace
    sp91.R.config=replace(old,timeout_seconds=1.5)
    try:sp91.py(H+code,**k)
    except Exception as e:
        if 'Cannot connect' not in str(e):raise
    finally:sp91.R.config=old
```

**Đọc lại cây layer để xác nhận**, cùng tệp:

```python
def structure():return json.loads(sp91.py("import substance_painter.js as js\nr=js.evaluate('JSON.stringify(alg.mapexport.documentStructure())')\nresult=r"))
def layers(ts=None):
    for m in structure()['materials']:
        if (ts and m['name']==ts) or (not ts and m['selected']):return m['stacks'][0]['layers']
    raise KeyError(ts)
```

**Đặt ảnh vào một kênh của fill layer**, từ `pipeline/a20/2_spp.py`. Hộp chọn của kênh có **hai** danh sách, nên phải tìm trong mọi `QListView`:

```python
DS = """p=QtWidgets.QApplication.activePopupWidget()
c=[(v,v.model().index(i,0,v.rootIndex())) for v in (p.findChildren(QtWidgets.QListView) if p else []) if v.model() for i in range(v.model().rowCount(v.rootIndex())) if str(v.model().index(i,0,v.rootIndex()).data())==params["n"]]
"""
def chon(ten):
    """Như L._pick nhưng tìm trong mọi danh sách của hộp chọn (hộp của kênh có hai danh sách)."""
    L.wait(lambda: L.q('p=QtWidgets.QApplication.activePopupWidget()\nresult=bool(p and p.findChildren(QtWidgets.QLineEdit))'))
    L.q('p=QtWidgets.QApplication.activePopupWidget();e=p.findChildren(QtWidgets.QLineEdit)[0]\nbase=" ".join(x for x in e.text().split() if x.startswith("u:"));e.setText((base+" "+params["n"]).strip()+" ")', n=ten)
    L.wait(lambda: L.q(DS+'result=bool(c)', n=ten))
    L.fire(DS+'v,i=c[0];v.scrollTo(i);r=v.visualRect(i).center();vp=v.viewport()\nlater(lambda:press(vp,r))', n=ten)
    import time; time.sleep(.6); L.idle()
def dat_anh(kenh, res):
    """Đặt một ảnh vào kênh của lớp fill đang chọn, qua hộp chọn tài nguyên của Painter, rồi đọc lại tên."""
    L.fire('''for spv in A("SourceParametersView",dock("Tool")):
    t=[l.text().replace("<b>","").replace("</b>","") for l in A("dropzone_title",spv)]
    if t and t[0]==params["k"]:
        z=[x for x in A("source",spv) if x.metaObject().className()=="Alg::DropZoneWidget"][0]
        later(lambda z=z:press(z,QtCore.QPoint(120,z.height()//2)))''', k=kenh)
    chon(res)
```

**Gắn mesh map có sẵn**, từ `pipeline/a11_maps.py`:

```python
    t=time.time();print(s,sp91.py('''import substance_painter.textureset as t, substance_painter.resource as r
s=t.TextureSet.from_name(params['s']);out={}
for k,p in params['d'].items():
    x=r.import_project_resource(p,r.Usage.TEXTURE,name=params['s']+'_mesh_'+k);s.set_mesh_map_resource(getattr(t.MeshMapUsage,k),x.identifier());out[k]=s.get_mesh_map_resource(getattr(t.MeshMapUsage,k)) is not None
result=out''',s=s,d=d),round(time.time()-t,1))
```

**Nhập lại vào UE không nhân đôi**, từ `pipeline/ue_final/dvk_ue.py`. `AT` là AssetTools; ảnh thì gọi `fbx=False`:

```python
def nhap(tep, thu_muc, ten, options=None, fbx=True):
    t = unreal.AssetImportTask(); dat(t, filename=tep, destination_path=thu_muc, destination_name=ten, automated=True, replace_existing=True, save=False)
    if fbx: dat(t, replace_existing_settings=True, options=options, factory=unreal.FbxFactory())
    AT.import_asset_tasks([t]); return [str(p) for p in t.get_editor_property('imported_object_paths')]
```

### Tên widget đã dùng được ở 9.1.1

| Việc | `objectName` |
|---|---|
| Dock layer, dock thông số | `LayersStackView`, `Tool` |
| Nút thêm fill, smart material, mask, hiệu ứng, xóa | `addFillLayer`, `addPresetLayer`, `addMask`, `addEffect`, `deleteLayer` |
| Khối một kênh, tên kênh, ô số | `SourceParametersView`, `dropzone_title`, `value` (QLineEdit) |
| Ô màu, cửa sổ màu, ô mã hex | `colorZone`, `ColorWidget`, `colorHexa` |
| Ô generator, chữ tên tài nguyên đang gắn | `generator`, `dropzone_text` |

- Menu của nút mask và hiệu ứng dựng lười: gọi `m.aboutToShow.emit()` rồi mới đọc `actions()`.
- Đổi tên lớp: gọi `enterEdition` qua `QMetaObject.invokeMethod`, đặt chữ, gửi phím Return.
- Ô tìm kiếm trong hộp chọn có sẵn tiền tố `u:`. Phải giữ nó, chỉ thêm tên cần tìm.
- Lớp có mask thì bảng `Tool` hiện thông số của **mask**. Muốn sửa nhám phải bấm ô nội dung trước: `chon_noi_dung()` ở `pipeline/a03/4_painter.py`.

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Dùng trọn bộ công cụ SubstancePainterMCP | Phần layer không chạy | Cần module layer của bản mới; tác giả thử với 12.1.1 | Khi lên Painter 12 |
| Nâng lên Painter 12 | Không làm | Tệp lưu ở bản mới không mở lại được ở 9.1.1 | Khi bắt đầu dự án mới |
| Kết luận "9.1.1 không tạo được layer, phải sơn tay" | Sai | Bấm Qt làm được, có xác nhận | Không |
| `_pick` chỉ xem danh sách đầu tiên của hộp chọn | Không tìm thấy ảnh cho kênh | Hộp của kênh có hai danh sách | Dùng `chon()` |
| Dùng map normal bake trong Painter thay bản Cycles của kiếm | Lệch p50 0,9 độ, p99 39 độ | Bản Cycles đã duyệt | Khi không có bake sẵn |
| Auto Reimport của UE | Không nhập lần nào | Tắt khi có `-unattended`; bỏ cờ vẫn không nhận thư mục khai trong ini, chưa rõ vì sao | Thử khai trong Editor Preferences của editor có cửa sổ **(chưa kiểm)** |

## Bẫy

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Lệnh HTTP hết giờ sau khi bấm nút | Popup chạy vòng lặp lồng, không trả lời | Dùng `fire()` với giờ chờ 1,5 giây, rồi hỏi lại trạng thái |
| Sửa mask, Painter vẫn hiện mask cũ | Tài nguyên cùng tên đã nằm trong project, script bỏ qua vì đã có | Tăng hậu tố trong bảng `V` của `pipeline/a11_layers.py` |
| Normal quá gắt, AO quá tối ở lớp có mask | Normal **cộng dồn**, AO **nhân** giữa các lớp | Lớp có mask chỉ mang màu, nhám, kim loại. `Env_KimLoai.spp` hỏng ở lần dựng đầu vì lỗi này |
| Bake xong không có callback | Hàm callback bị thu gom bộ nhớ | `connect_strong` và giữ trong `builtins`; ngắt callback cũ trước khi gắn mới |
| Báo lỗi khi xuất, thiếu tham số | Preset dạng dict không có `dithering` | Khai đủ `fileFormat`, `bitDepth`, `dithering`, `sizeLog2`, `paddingAlgorithm` |
| Xuất ra, normal lệch ở 0,13% điểm của kiếm | Painter kẹp normal quay ra sau về mặt phẳng | Chấp nhận, hoặc giữ map gốc |
| Xuất lại vải mà mất phần chỉnh màu | Hậu kỳ (`pipeline/a12/va_vai.py`) nằm ngoài `.spp` | Chạy lại hậu kỳ sau mỗi lần xuất, hoặc đừng xuất lại bộ đó |
| Chọn mask lúc được lúc không khi dựng nhiều lớp | Hộp chọn tài nguyên mở chậm một nhịp | Thử lại tối đa 4 lần, xác nhận bằng `hasMask`; giữa các lần đóng popup (`lop()` trong `riu_07_painter.py` của dự án rìu) |
| Người dùng đang mở một Painter khác không có cổng | Không bật cổng được khi đang chạy | Để yên cửa sổ đó, mở cửa sổ thứ hai có cờ. Hai dự án thì hai cửa sổ, hai cổng; hỏi `path` trước mỗi lệnh |
| Phải tắt Painter mà `execute_python` bị khóa | MCP chặn theo thiết kế | Chép `.spp` ra bản lưu, đóng cửa sổ bình thường, đọc hộp thoại rồi bấm Save. Đừng vượt khóa, đừng giết tiến trình |
| Log của việc khác bị đè | Hai script ghi cùng tên tệp | Mỗi lượt một thư mục báo cáo riêng |

## Cổng kiểm

| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Đủ lớp và mask | 41/41 | Script tự so với `SPEC` | Đếm số lớp thôi thì không biết lớp thiếu mask |
| Đúng giá trị nhám | Đặt 0,25 và 0,75, đo kênh G 0,251 và 0,749 | `pipeline/a03/5_kiem_anh.py` | 8 bit nên lệch tới 0,004 là bình thường |
| Hướng normal | DirectX: mép trên vết nổi G < 120, mép dưới > 136 | Như trên | Cần vết nổi biết trước |
| Hai lần xuất chỉ khác thứ đã sửa | BC, N trùng hash | So SHA-256 tệp PNG | |
| `.spp` dựng lại từ texture có sẵn | BC, ORM lệch 0; N tối đa 1/255 (Moss 3/255) | `pipeline/a20/3_kenh.py so <csv>` | Chỉ so **trong đảo UV**: viền loang mỗi phần mềm một khác |
| Nhập lại UE | Số Texture2D không đổi: 3 và 3, 93 và 93 | Đếm qua Asset Registry, `pipeline/a12/nhap_lai.py` | Đếm cả đường dẫn, không chỉ số lượng |
| sRGB, nén, kênh xanh sau nhập lại | BC sRGB; N Normalmap; ORM Masks, sRGB tắt; không lật G | Đặt rồi **đọc lại**, `pipeline/ue_final/b1_texture.py` | |

## Chưa giải quyết

- Tên widget chỉ đúng với 9.1.1. Bản khác phải dò lại bằng `pipeline/sp91_ui_probe.py`.
- Không thấy lần thử nào với cọ vẽ, anchor point, nhóm lớp, hay xuất kênh Height và Emissive **(suy ra)**.
- Các `.spp` môi trường và kiếm được dựng **từ** texture làm bằng script, không phải nguồn tạo ra texture đó.

## Bài học từ làng chợ cháy (31-12-2026)
Làm lại 15 đồ nhìn gần, gom thành bốn bộ 2048. Mất khoảng 50 phút kể cả dựng lưới. Script `models/moi-truong/script/l13_*`.

- **Chỉ đưa vào Painter thứ người chơi đứng sát.** Tường, mái, nền giữ texture lặp 1.024 điểm ảnh mỗi mét, nét hơn một bộ riêng trải trên cả căn nhà.
- **Gom theo chất liệu và cỡ.** Thuyền hơn 90 m² phải tách riêng, nếu không món khác bị nhòe. Dù vậy thuyền chỉ còn 234 điểm ảnh mỗi mét, đứng sát vẫn mờ.
- **Chia việc:** numpy lo màu nền và ảnh vùng (chỗ cháy, dấu nung, vết dao); Painter lo mòn cạnh, bẩn khe, bụi, gỉ, rêu dựa trên curvature và AO đã bake.
- **Khi nối vào Unreal, tắt lớp cháy, muội, rêu của vật liệu gốc** (`BurnAmount`, `ThanHinh`, `SootAmount`, `MossAmount` = 0), vì ảnh đã có sẵn; để nguyên là bẩn hai lần.
- Kéo smart material từ kệ vào lớp qua Qt không được nhận.
- Giữ nguyên tên, pivot, UCX, hộp bao thì thay vào map không phải đặt lại. Đi thử lại vẫn kẹt 0.

## Bài học từ lâu đài đổ nát (01-01-2027)

22 dự án Painter: 17 bộ đồ vật (44 lưới) và 5 bộ nhân vật. Script `d13_*`, `d14_*`; cách dùng ở đầu `d13_bo.py`.

- **Tách khung khỏi dữ liệu.** Một khung chạy chung, mỗi bộ chỉ khai bảng: lưới nào, vùng nào, lớp nào. Thêm bộ mới không phải sửa khung.
- **Mặt nạ phải là hàm của tọa độ, không dùng số ngẫu nhiên theo thứ tự đỉnh.** Lưới thấp và lưới cao có số đỉnh khác nhau; dùng thứ tự đỉnh là vết xước lệch nhau.
- **Mọi xác lính chung một UV gốc.** Áo, giáp gắn vào người mẫu trước khi tạo dáng, nên đổi dáng không phải vẽ lại.
- **Nhập lưới và ảnh cùng lúc.** UV mới với ảnh cũ cho ra màu loang lổ. Game chỉ dùng lưới mới khi mọi ảnh của nó đã có (`bo.json`).
- **Tóc và lông cháy trắng trong game** dù trong Painter trông đúng: hạ sáng ảnh, và chạy lại `d14_mat_na.py <bộ> sau` sau mỗi lần xuất.
- **Painter văng giữa chừng (3 lần) chỉ hỏng dự án đang mở.** Mỗi bộ một tệp `.spp`, dựng lại được bằng script, nên chỉ mất công một bộ.
- **Chốt mức kỹ trước.** Đồ nhỏ, đứng xa thì gom một bộ và làm vừa đủ; dồn công cho thứ người chơi đứng sát (ngai, vua, bàn thờ).
- Tệp `.spp` nặng 130 đến 145 MB mỗi bộ và có chứa tên tài khoản Windows. Không đưa lên git; chép riêng ra ổ khác.

## Nguồn

- Script chính: `pipeline/sp91.py`, `pipeline/sp91_layers.py`, `pipeline/a11_layers.py`, `pipeline/a11_maps.py`, `pipeline/a20/2_spp.py`, `pipeline/a03/4_painter.py`, `pipeline/a11/kiem_bake.py`.
- Script dò ban đầu: `pipeline/sp91_ui_probe.py`, `pipeline/sp91_ui_test.py`, `pipeline/sp91_ui_test2.py`, `pipeline/sp91_bake_test.py`.
- Gói MCP: `$DVK_SP_MCP/README.md`, lớp kết nối `$DVK_SP_MCP/src/substance_painter_mcp/client.py`.
- Dự án thứ hai dùng lại trọn cách này: `models/riu/script/riu_07_painter.py`, 25 lớp, 24 mask, bốn lệnh `tao lop map xuat`.
- Báo cáo: `kit/reports/A03/03/report.md` (vòng xuất và nhập lại), `kit/reports/A11/03/report.md`, `kit/reports/A20/02/report.md`.
- Ảnh đáng xem: `kit/reports/A11/01/ui_mask_LayersStackView.png`, `kit/reports/A11/01/ui_mask_Tool.png`, `kit/reports/A03/03/so_sanh.png`.
- Sơn gì và màu nào: [mau-va-vat-lieu-nhan-vat.md](mau-va-vat-lieu-nhan-vat.md).
