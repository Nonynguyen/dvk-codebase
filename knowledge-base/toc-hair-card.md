---
name: toc-hair-card
description: Dùng khi dựng tóc nhân vật game bằng hair card trong Blender rồi xuất FBX cho UE. Từ khóa - hair card, atlas tóc, búi thấp, bím tết ba lọn, truyền normal từ khối mịn, màu đỉnh AO, LOD tóc, alpha coverage mip, lớp lót da đầu, hở da đầu, gắn xương tóc, Leader Pose.
tools: Blender 5.2 chạy nền (Python + numpy, mathutils, EEVEE), Python hệ thống có numpy và Pillow, Unreal Engine 5.9
---
# Tóc bằng hair card, dựng và kiểm bằng script

## Dùng khi nào
- Có sẵn dáng tóc (curve hoặc card thô) và một bộ texture tóc, cần ra mesh card sạch, có LOD, gắn xương được.
- Cần thêm bím tết vào tóc card, hoặc tóc hiện ra phẳng, loang bóng, hở da đầu, chập chờn mất hình trong UE.

## Tóm tắt
- Tóc card đẹp nhờ ba thứ ngoài texture: normal truyền từ khối mịn, AO và id ngẫu nhiên trong màu đỉnh, một lớp lót đục sát da đầu. Thiếu lớp lót thì thêm bao nhiêu card vẫn hở da.
- Chọn ô atlas theo VAI TRÒ và BỀ RỘNG của card, đừng rải ngẫu nhiên. Card to dùng ô dày, sợi bay dùng ô mảnh. Bề rộng cửa sổ UV tỉ lệ với bề rộng card.
- Kiểm hướng kênh xanh của normal map bằng số, đừng tin tên tệp.
- Giãn màu sợi ra toàn nền (push-pull) trước khi lưu BC, nếu không mip sẽ viền đen.
- Bím tết là ba ống lưới bện theo phương trình, dùng chung atlas. Hai đầu ống phải giấu: một đầu dưới tóc mái, một đầu chui vào búi.
- Đo hở da đầu bằng ảnh render hai màu, đo xuyên bằng `BVHTree.overlap`. Phép "điểm gần nhất cộng dấu normal" báo nhầm ở vùng cong như tai.
- Trong UE, tóc theo Leader Pose phải dùng khung bao của thân, nếu không tóc biến mất ở vài tư thế.

## Quy trình
Đường dẫn script tính từ `models/nhan-vat/script/`. Lệnh Blender nền:
`"/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --disable-autoexec <tệp.blend> --python-exit-code 1 -P <script.py> -- <tham số>`

1. **Đọc nguồn trước khi viết gì.** Liệt kê collection, curve đang ẩn, Mirror, số đỉnh tiết diện, chiều UV.
   - Nguồn của dự án là curve có bevel object. Tiết diện thật là **4 đỉnh**; lần đầu giả định 3 đỉnh nên bề rộng card sai hết.
   - Đo chiều UV: ở nguồn này u=1 là chân, u=0 là ngọn. Script đảo lại để hàng 0 luôn là chân.
   - Bỏ curve đang ẩn (6 cái) và curve trùng (4 cái, lệch dưới 0,6 mm sau khi lấy mẫu lại 12 điểm). Báo cho chủ file biết đã bỏ gì.
2. **Texture** (`python a13_textures.py <thư mục PNG 2K> <thư mục ra>`). Đầu vào alpha, color, AO, normal, depth, id. Đầu ra `T_Hair_BC` (alpha trong A), `_N`, `_ORM`, `_Mask` (R depth, G id, B chân tới ngọn).
   - Kiểm kênh xanh bằng hai cách độc lập và `assert` hai cách khớp nhau.
   - Chuẩn hóa độ sáng cục bộ (blur sigma 45 px) trong không gian tuyến tính rồi mới nhân màu đích và gradient chân tới ngọn. Đích #9A9DA6, tức 154/157/166; đo lại vùng đặc ra 153/156/165.
   - Ghép một **ô đặc** (alpha 1, tối 0,80 lần) vào chỗ trống của atlas cho lớp lót. `assert` vùng đó thật sự trống.
3. **Card** (`a13_build.py`, mở file nguồn, không lưu đè). Tắt modifier, lấy mesh đã evaluate, `reshape(-1,4,3)`, gộp 4 đỉnh ngang còn 3, tự áp Mirror.
   - Phân loại: card mái và card to vào ô dày; lọn bên mặt, sợi ngắn, sợi bay vào ô riêng. Lật ngang ngẫu nhiên, xoay vòng các ô cùng loại, seed cố định (13).
   - Đẩy card ra khỏi da 2,2 mm, khỏi giáp 2 mm; điểm sâu quá 12 mm thì bỏ qua (đó là phần cố ý nằm trong). Làm mượt độ dịch dọc sợi.
   - Hai card gần trùng (cách dưới 1,6 mm suốt chiều dài): nâng card sau 0,9 mm để khỏi z-fighting.
4. **Lớp lót da đầu.** Quét tia từ tâm sọ theo tọa độ cực, trục cực đi qua búi, lưới 72 x 35, góc quét tới **168 độ**. Chỉ giữ ô nằm dưới card, lấp lỗ nhỏ rồi co mép một ô. Lót nằm trên da ít nhất 0,6-0,7 mm và dưới mọi card 1,2 mm.
   - Chặn mép trán theo hình chữ V của đường chân tóc. Chặn theo mặt phẳng y thì lót tràn ra trán.
   - Chạy `fixcap` cho TỪNG LOD: đỉnh nằm trên da chưa đủ, tâm ô và giữa cạnh cũng phải trên da.
5. **Bím** (`a13_braid.py`, `a13_build.py` gọi `make()`). Đặt 12 điểm dẫn (y, z, độ nhô), bắn tia ngang để lấy mặt tóc, nội suy B-spline, tính ba tâm lọn, quấn ống.
   - Đo từ concept theo chiều cao đầu rồi mới đặt số. Ở đây đầu 0,25 m, bím rộng khoảng 39 mm; bản dựng dài 249,5 mm, rộng 37-41 mm, 9,6 mắt một hàng.
   - Tham số cuối: `WIDTH=.041`, `LAM=.084` (một chu kỳ có 3 mắt, mỗi mắt 28 mm), `TH=.0064`. Ống LOD0/1/2: bước .0066/.0092/.0145 m, 8/6/6 cạnh.
   - Thêm 26 sợi xù mỗi bên (`fuzz`) để không giống dây thừng nhựa, và 5 card mái (`cover`) chiếu lên hợp của mặt tóc và ống bím để giấu đầu trước.
6. **Normal, màu đỉnh, LOD** (cùng `a13_build.py`).
   - Normal = 82% khối mịn (ellipsoid sọ, ellipsoid búi) + 18% normal hình học. Bím dùng normal của chính ống.
   - Màu đỉnh `Col` kiểu FLOAT_COLOR: R = AO (28 tia, tầm 45 mm, tính cả da), G = số ngẫu nhiên theo card, B = chân tới ngọn. AO của lót có sàn 0,62 để khe nhỏ không thành vết đen.
   - LOD: sai số bỏ hàng .00022/.0009/.0016 m; bỏ card hẹp hơn 0/3,4/7,5 mm; nở card còn lại 0/12/35% để giữ độ phủ. Kết quả 22.214/13.302/6.556 tam giác.
   - UV1 xếp kệ không chồng cho lightmap hoặc mask riêng.
7. **Xuất tĩnh**: đổi tọa độ sang hệ cục bộ của xương head để gắn socket transform 0. Phải xoay cả corner normal, vì `data.transform` không giữ custom normal đúng ý (suy ra từ script). Nhập lại: lệch vị trí 0 mm, normal 0,04 độ.
8. **Bản có xương** (`a09_hair.py -- [thư mục ra]`, mở `Knight_Rig.blend`). Xuất `SK_Hair` LOD0-2 cùng bộ xương với thân.
   - Búi và bím bám head tuyệt đối. Lọn bên mặt có xương riêng, trọng số tăng từ 0 ở gốc lên 1 ở ngọn. Tóc sát gáy chép trọng số cổ của da gần nhất (dưới 45 mm) rồi làm mượt 4 lần.
   - LOD1/2 lấy trọng số gáy từ 3 đỉnh LOD0 gần nhất, để đổi LOD không giật (suy ra).
9. **Kiểm** (`a13_check.py -- <thư mục tạm>`, `a13_shots.py`), rồi đặt ảnh cạnh concept cùng góc.
10. **UE**: Import Normals, Vertex Color = Replace, vật liệu Masked ngưỡng 0,33, two-sided. Công thức màu khớp ảnh Blender: `BaseColor = BC * (0,45 + 0,55*R) * (0,84 + 0,36*G)`. Bỏ màu đỉnh thì tóc phẳng và sáng hơn.
    - LOD đang dùng: LOD0 tới 4,5 m, LOD1 tới 10 m, xa hơn là LOD2, đo ở góc nhìn 75 độ, 16:9 (`pipeline\ue_final\a13_toc.py`).

## Công thức dùng lại

### Kiểm normal map là DirectX hay OpenGL (`a13_textures.py`)
Cần alpha và depth cùng bộ. Cách 1 so ny với độ dốc depth theo hàng, cách 2 so dấu ở biên sợi.
```python
nx,ny=N[...,0]*2-1,N[...,1]*2-1
dy,dx=np.gradient(dep);m=(al>.95)&(np.hypot(dx,dy)<.05)&(np.hypot(dx,dy)>.002)
c1=np.corrcoef(ny[m],dy[m])[0,1]
gy,gx=np.gradient(al);m2=(np.hypot(gx,gy)>.15)&(np.abs(nx)>.1)&(np.abs(ny)>.02)
c2=np.mean(np.sign(nx*ny)[m2]==np.sign(gx*gy)[m2])
print('G vs dDepth/dhang (am=DirectX): %.3f | dau nx*ny trung dau gradient bien soi (>0.5=DirectX): %.3f n=%d'%(c1,c2,m2.sum()))
FLIP=(c1>0) and (c2<.5)
assert (c1<0)==(c2>.5),'hai phep kiem trai nhau'
print('ban goc la','OpenGL -> dao G' if FLIP else 'DirectX -> giu nguyen')
if FLIP:N[...,1]=1-N[...,1]
```

### Giãn màu ra nền để mip không viền đen (`a13_textures.py`)
`a` là ảnh float HxWxC, `w` là trọng số 0-1 (sợi đặc = 1). Ảnh phải vuông và cạnh là lũy thừa của 2.
```python
def fill(a,w):
    """push-pull: gian mau soi ra nen"""
    P=[(a*w[...,None],w)]
    while P[-1][1].shape[0]>1:
        x,k=P[-1];x=(x[::2,::2]+x[1::2,::2]+x[::2,1::2]+x[1::2,1::2])/4;k=(k[::2,::2]+k[1::2,::2]+k[::2,1::2]+k[1::2,1::2])/4;P.append((x,k))
    x,k=P[-1];cur=x/np.maximum(k,1e-9)[...,None]
    for x,k in P[-2::-1]:
        up=cur.repeat(2,0).repeat(2,1);t=np.clip(k*4,0,1)[...,None];cur=np.where(k[...,None]>1e-6,x/np.maximum(k,1e-9)[...,None],0)*t+up*(1-t)
    return cur
```

### Normal từ khối mịn (`a13_build.py`)
`CH`, `RH`: tâm và bán kính ellipsoid sọ. `bc`, `rb`: của búi. `p` là lưới hàng x cột của một card.
```python
RH=np.array([.108,.128,.120]);bp=np.concatenate([c['p'].reshape(-1,3) for c in C if c['bun']]);bc=(bp.min(0)+bp.max(0))/2;rb=(bp.max(0)-bp.min(0))/2;print('BUI tam',bc.round(4),'ban kinh',rb.round(4))
def nproxy(x,bun):
    if bun:d=(x-(bc+np.array([0,-.012,0])))/rb**2;d[1]=max(d[1],-2)
    else:
        d=(x-CH)/RH**2
        if x[2]<CH[2]-.02:d[2]*=max(0.,1-(CH[2]-.02-x[2])/.06)
    return d/np.linalg.norm(d)
def gnorm(p):
    t=np.gradient(p,axis=0);s=np.gradient(p,axis=1);n=np.cross(s,t);return n/np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-12)
# trong vòng lặp từng card
        p=c['p'];gn=gnorm(p);px=np.array([[nproxy(x,c['bun']) for x in r] for r in p])
        if (gn*px).sum(2).mean()<0:p=p[:,::-1];gn=-gn[:,::-1];px=px[:,::-1]     # mat truoc huong ra ngoai
        nn=px*.82+gn*np.sign((gn*px).sum(2,keepdims=True)+1e-9)*.18;nn/=np.linalg.norm(nn,axis=2,keepdims=True)
```
Gán bằng `me.normals_split_custom_set_from_vertices(...)`. Dòng đổi `p[:,::-1]` bảo đảm mặt trước hướng ra ngoài.

### Tâm ba lọn của bím (`a13_braid.py`)
`fr` = (đường tâm, normal, vector ngang, độ dài tích lũy). `prof` thon hai đầu.
```python
def strands(fr,step):
    c,n,a,L=fr;q=np.arange(0,L[-1],.0005);I=lambda X:np.stack([np.interp(q,L,X[:,i]) for i in range(3)],1)
    c,n,a=I(c),I(n),I(a);pr=prof(q/L[-1]);ph=np.cumsum(2*math.pi/(LAM*(.35+.65*pr)))*.0005;out=[]
    A=WIDTH*.285;W=WIDTH*.265
    for k in range(3):
        f=ph+k*2*math.pi/3
        x=A*pr*(np.sin(f)+.06*np.sin(3*f));z=.0050*pr*np.sin(2*f+.25)
        p=c+a*x[:,None]+n*z[:,None];top=.5+.5*np.sin(2*f+.25)
        out.append(dict(p=p,n=n,w=W*pr*(.80+.27*top),h=TH*pr*(.86+.22*top),q=q/L[-1],f=f))
    return out
```

### Nâng lớp lót khỏi da, tính cả tâm ô và giữa cạnh (`a13_build.py`)
`B` là BVH của da, `c0` là tâm sọ, `mg` là khoảng hở tối thiểu (m).
```python
def fixcap(V,F,mg=.0007):
    # nang dinh lot cho toi khi tam o va giua canh deu nam tren da
    V={k:np.array(v,float) for k,v in V.items()};top=0
    for _ in range(12):
        up={}
        for f in F:
            q=[V[z] for z in f];smp=[(sum(q)/4,f)]+[((q[i]+q[(i+1)%4])/2,(f[i],f[(i+1)%4])) for i in range(4)]
            for x,ids in smp:
                d=Vector(x-np.array(c0));r=d.length;d.normalize();h=B.ray_cast(c0,d,.3)
                if h[0] and r-h[3]<mg:
                    for z in ids:up[z]=max(up.get(z,0),mg-(r-h[3]))
        if not up:break
        for z,u in up.items():
            d=V[z]-np.array(c0);V[z]=V[z]+d/np.linalg.norm(d)*u;top=max(top,u)
    print('FIXCAP vong',_,'nang max mm',round(top*1000,2));return V
```

### Xuất theo hệ trục cục bộ của xương, giữ custom normal (`a13_build.py`)
```python
BM=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,1.765),(0,0,0,1)));X=BM.inverted()@Matrix.Translation(SHIFT)
# trong vòng lặp từng LOD; e là bản sao để xuất
    ns=[X.to_3x3()@l.normal for l in e.data.corner_normals and [type('n',(),{'normal':c.vector.copy()}) for c in e.data.corner_normals]]
    e.data.transform(X);e.data.normals_split_custom_set([tuple(n) for n in ns])
```
`BM` chỉ đúng với xương head của rig này. Rig khác thì lấy `bone.matrix_local`.

## Đã thử và bỏ
| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Lớp lót quét tới 150 độ | Đường ngôi trước nằm ở khoảng 161 độ nên không có lót, da lộ thành chấm | Tăng lên 168 độ mới hết | Tóc không có ngôi trước |
| Chữa chấm da ở đường ngôi bằng nới mép lót, rồi bằng kéo lót tới sát chân tóc | Nới mép: số ô lót không đổi, chấm vẫn còn | Đoán sai nguyên nhân hai lần trước khi thấy lưới quét không với tới. In số ô và góc quét trước khi sửa | Không |
| Chặn mép lót ở trán theo tọa độ y | Lót tràn xuống trán ở hai bên ngôi | Chân tóc là hình chữ V, không phải mặt phẳng | Trán che kín bởi mái |
| Ống bím LOD2 5 cạnh, UV gương | Mặt giữa ống không có vân sợi, trơn bóng | Đổi sang 6 cạnh | Ống nhìn rất xa |
| Lọn bên mặt và mép tóc trước dùng ô mảnh | Hở da ở mép trước, lọn quá mảnh so với tóc gốc | Card rộng từ khoảng 8 mm ở đó chuyển sang ô dày | Sợi bay, card hẹp |
| Dịch phụ kiện cài tóc 0,3 cm cho khớp tóc mới | Sau khi có bím thì cuống cắm thẳng vào bím, rút lại đề xuất | Đo lại sau khi tóc chốt | Khi đổi dáng tóc |

## Bẫy
| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Card hẹp hoặc xoắn sai so với file gốc | Đoán sai số đỉnh tiết diện của curve bevel | In số đỉnh chia số hàng trước khi reshape |
| Tóc loang bóng từng mảng, thấy rõ từng card | Dùng normal hình học | Truyền normal từ khối mịn, nhập UE bằng Import Normals |
| Viền đen quanh sợi khi lùi xa | Nền texture màu đen lọt vào mip | `fill()` push-pull, rồi giữ độ phủ alpha |
| Tóc thưa dần ở xa | Mip trung bình hóa alpha, tụt dưới ngưỡng cắt | Dự án bật `do_scale_mips_for_alpha_coverage` với ngưỡng kênh A = 0,33 trong `b1_texture.py`. Thuộc tính ghi được; hiệu quả trên ảnh **(chưa kiểm)** |
| LOD0 trong UE chỉ còn 56% số đỉnh | Nhập đè lên asset cũ giữ mục giảm lưới của lần trước | Xóa asset rồi nhập mới; đối chiếu số đỉnh từng LOD |
| Tóc biến mất vài khung khi nhân vật cúi hoặc nhảy | Khung bao của mesh tóc đứng yên, bị cull | Trên mesh thân: `bComponentUseFixedSkelBounds = true`. Đối chứng 46/105 khung mất tóc, sau sửa 860/860 khung đủ |
| LOD tóc không tự đổi | Tóc bị ép theo LOD của thân (thân chỉ có một LOD) | `bIgnoreLeaderPoseComponentLOD = true` trên component tóc |
| Tóc trắng xóa trong UE | Phơi sáng của cảnh, không phải texture | Chỉnh ánh sáng trước, đừng sửa BC |
| Đầu bím hở như ống cắt | Đầu ống nằm ngoài khối tóc | Thon đầu ống về 0,35 và phủ card mái |

## Cổng kiểm
| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Hở da đầu | Đỉnh 0 px; sau và gáy dưới 0,1%; trước 1,1% ở thái dương là mức đã chấp nhận | Da tô emission đỏ, tóc emission xanh có alpha clip 0,33; ortho, view transform Raw, 800x800, 10 góc, từng LOD. Tỉ số px đỏ trên px xanh | Chỉ tô đỏ phần da vốn phải có tóc che, và loại tai, nếu không trán và tai bị tính là hở |
| Tóc xuyên da | Không đặt mốc cứng. Đạt 0,33% điểm lún quá 0,5 mm, tóc cũ 2,06% | Đỉnh và giữa cạnh so với BVH da | Dấu normal của điểm gần nhất sai ở vùng cong: từng báo bím "lún" 21,7 mm dù nằm ngoài tai |
| Bím cắt da, tai | 0 cặp mặt | `BVHTree.overlap` | Phải chạy với lưới bím riêng, không gộp tóc |
| Khe giữa phụ kiện và tóc | 1-3 mm | Bắn nhiều tia, lấy trung vị 9 tia | Một tia dễ trúng card lẻ, số nhảy vài mm |
| UV1 không chồng | 0 ô chồng ở lưới 2048 | Tô ô chữ nhật từng mặt | - |
| Nhập lại FBX | Đủ UVMap, UV1, Col. Đạt: vị trí 0 mm, normal 0,04 độ | So với mesh trong .blend | Số đỉnh trong UE lớn hơn Blender vì tách đỉnh theo UV và normal; đặt mốc riêng (16.858/11.008/5.826) |
| LOD | Không thấy đổi ở khoảng cách chơi | Ảnh ba LOD cùng cỡ, và bảng LOD theo từng khung trong game | - |

## Chưa giải quyết
- Ngọn lọn bên mặt còn rõ là card phẳng; LOD2 gãy khúc khi nhìn gần; khe sau thái dương hơi sẫm.
- Rig và trọng số chung của nhân vật: xem `rig-va-trong-so.md`.
- Độ phủ alpha theo mip chưa có ảnh đối chứng bật và tắt.
- Hở 1,1% ở thái dương chưa sửa; giả thuyết là thiếu card ngắn ở mép, không phải lỗi lót **(suy ra)**.

## Nguồn
Gốc: ``
- Script: `models/nhan-vat/script/a13_textures.py`, `a13_build.py`, `a13_braid.py`, `a13_check.py`, `a13_shots.py`, `a09_hair.py`; phía UE `pipeline\ue_final\a13_toc.py`, `pipeline\ue_final\b1_texture.py`.
- Kết quả: `models/nhan-vat/blender/Knight_Hair.blend`, bản không bím `models/nhan-vat/blender/Knight_Hair_v1_khong_bim.blend`, `models/nhan-vat/fbx/Hair/READY.txt`, `models/nhan-vat/fbx/Hair/hair_bones.json`.
- Số đo: `kit\reports\A13\01\kiem_so.json`, `kit\reports\A13\01\bim_so_do.json`, `kit\reports\A13\02\ue\lod_tung_khung.csv`.
- Ảnh đáng xem: `kit\reports\A13\01\09_uon_thu_va_ho_da_dau.png`, `12_bim_vs_concept.png`, `14_bim_lod_va_uon.png` (cùng thư mục), `kit\reports\A13\02\ue\toc_di_xoay_chay_20_khung.png`.
