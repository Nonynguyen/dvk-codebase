# -*- coding: utf-8 -*-
"""Dựng .spp từ lưới và texture đang dùng (texture gốc làm bằng script, .spp dựng lại từ đó), rồi xuất thử và so pixel.
<python cua SubstancePainterMCP> -B pipeline/a20/2_spp.py <spp> <bước>
bước: tao | xuat | tra (mở lại Knight.spp). Ảnh kênh tách sẵn do 3_kenh.py ghi vào models/chung/painter/kenh/."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, os, json
sys.path.insert(0, DVK+'/pipeline')
import sp91, sp91_layers as L
G = DVK; SP = G+'/models/chung/painter/'; KE = SP+'kenh/'; TH = SP+'xuat_thu/'
BO = dict(Env_Da=['Rock', 'Masonry', 'CastleTrim', 'Moss'], Env_Dat=['GroundForest', 'GroundGrass', 'GroundShore', 'Mud'], Env_Go=['Bark'], Env_Co=['Grass', 'Leaves', 'LeavesBG', 'Ivy'], Env_KimLoai=['FieldWeapons'], Sword=['Sword'])
CO = dict(Ivy=1024, LeavesBG=1024)
def tt(): return sp91.busy()
def cho(): L.wait(lambda: (lambda b: b['open'] and b['edit'] and not b['busy'])(tt()), 240)
def dong():
    b = tt()
    if not b['open']: return
    if b['dirty'] or b['busy']: sys.exit('DUNG, project dang mo co thay doi chua luu: %s' % b)
    sp91.py('import substance_painter.project as p\np.close()'); L.wait(lambda: not tt()['open'], 60)
def luu(spp):
    b = tt(); d = SP+spp+'.spp'
    if b['path'] not in (None, '', d): sys.exit('DUNG, project dang mo khong phai %s: %s' % (spp, b))
    print('luu', sp91.save_as(d), flush=True)
def co_kenh(s, ten): return os.path.exists('%s%s_%s.png' % (KE, s, ten))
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
    L.wait(lambda: L.q('''result=False
for spv in A("SourceParametersView",dock("Tool")):
    t=[l.text().replace("<b>","").replace("</b>","") for l in A("dropzone_title",spv)]
    if t and t[0]==params["k"]: result=any(params["n"] in l.text() for l in A("dropzone_text",spv))''', k=kenh, n=res), 12)
KENH = [('Base color', 'BC'), ('Roughness', 'R'), ('Metallic', 'M'), ('Normal', 'N'), ('Ambient occlusion', 'AO'), ('Opacity', 'A')]
def lop(s, ten, mask=None):
    L.add_fill(); L.rename(ten)
    bo = ('N', 'AO') if mask or s == 'Sword' else ()      # Normal cộng dồn và AO nhân đôi nếu có ở hai lớp; kiếm lấy N và AO từ mesh map
    for k, h in KENH:
        if h not in bo and co_kenh(s, h): dat_anh(k, '%s_%s' % (s, h))
    if mask: L._menu('addMask', 'Add bitmap mask'); chon(mask); L.wait(lambda: L.selected()['hasMask'])
    print('  lop', s, ten, flush=True)
def tao(spp):
    if os.path.exists(SP+spp+'.spp'): sys.exit('da co '+spp+'.spp')
    dong(); sp91.create(SP+'luoi/'+('Sword_low' if spp == 'Sword' else spp)+'.fbx', 2048); cho()
    for s in BO[spp]:
        f = [KE+x for x in sorted(os.listdir(KE)) if x.startswith(s+'_') and x[len(s)+1:-4] in ('BC', 'R', 'M', 'N', 'AO', 'A') or x.startswith(s+'_mask')]
        sp91.py('''import substance_painter.textureset as t, substance_painter.resource as r
s=t.TextureSet.from_name(params['s']); s.set_resolution(t.Resolution(params['c'],params['c'])); k=s.get_stack()
for n,on in (('AO',params['ao']),('Opacity',params['a'])):
    c=getattr(t.ChannelType,n)
    if on and not k.has_channel(c): k.add_channel(c,t.ChannelFormat.L8)
for p in params['f']: r.import_project_resource(p,r.Usage.TEXTURE,name=p.split('/')[-1][:-4])''', s=s, c=CO.get(s, 2048), ao=s != 'Sword' and co_kenh(s, 'AO'), a=co_kenh(s, 'A'), f=f)
        L.edition(); L.use_set(s); lop(s, 'Nen tu script')
        for x in sorted(os.listdir(KE)):
            if x.startswith(s+'_mask_'): lop(s, x[len(s)+6:-4].replace('_', ' '), x[:-4])
    luu(spp)
def xuat(spp):
    b = tt(); assert b['path'] == SP+spp+'.spp', b
    os.makedirs(TH, exist_ok=True)
    def m(s, dst, src, ch, kind='documentMap'): return {'destChannel': dst, 'srcChannel': ch, 'srcMapType': kind, 'srcMapName': src}
    for s in BO[spp]:
        a = co_kenh(s, 'A'); p = {'fileFormat': 'png', 'bitDepth': '8', 'dithering': False, 'sizeLog2': 10 if CO.get(s) == 1024 else 11, 'paddingAlgorithm': 'infinite'}
        maps = [{'fileName': 'T_$textureSet_BC', 'channels': [m(s, c, 'baseColor', c) for c in 'RGB']+([m(s, 'A', 'opacity', 'L')] if a else []), 'parameters': p},
                {'fileName': 'T_$textureSet_N', 'channels': [m(s, c, 'Normal_DirectX', c, 'virtualMap') for c in 'RGB'], 'parameters': p},
                {'fileName': 'T_$textureSet_ORM', 'channels': [m(s, 'R', 'AO_Mixed', 'L', 'virtualMap'), m(s, 'G', 'roughness', 'L'), m(s, 'B', 'metallic', 'L')], 'parameters': p}]
        print(s, sp91.py('''import substance_painter.export as x
r=x.export_project_textures({"exportPath":params["o"],"exportShaderParams":False,"defaultExportPreset":"DVK","exportPresets":[{"name":"DVK","maps":params["m"]}],"exportList":[{"rootPath":params["s"]}]})
result=[str(r.status),r.message]''', o=TH, m=maps, s=s), flush=True)
    if tt()['dirty']: luu(spp)
def mo(p): dong(); sp91.py("import substance_painter.project as p\np.open(params['p'])", p=p); cho()
if __name__ == '__main__':
    spp, v = sys.argv[1:3]
    if v == 'tao': tao(spp); xuat(spp)
    elif v == 'xuat': xuat(spp)
    elif v == 'mo': mo(SP+spp+'.spp')
    print(tt())
