# -*- coding: utf-8 -*-
"""A03, phần Painter. <python cua SubstancePainterMCP> -B pipeline/a03/4_painter.py <bước>
tao   đóng Knight.spp (chỉ khi không có gì chưa lưu), tạo Test.spp từ SM_Test_Tuong.fbx: thép, vết nổi (Height), dải sơn nhám 0,25
xuat  xuất T_Test_BC/N/ORM      doi  nhám dải sơn 0,75      tra  đóng Test.spp, mở lại Knight.spp      xem  in trạng thái
Tự dừng nếu project đang mở có thay đổi chưa lưu. Mọi lệnh lưu đều kiểm project đang mở là Test hoặc project mới, không bao giờ là Knight.spp."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, os, json
sys.path.insert(0, DVK+'/pipeline')
import sp91, sp91_layers as L
G = DVK; SPP = G+'/models/chung/painter/Test.spp'; KN = G+'/models/nhan-vat/painter/Knight.spp'; EX = G+'/models/moi-truong/textures/Test'; MN = G+'/models/moi-truong/nguon/Test/'
def dong(ten):
    b = sp91.busy()
    if not b['open'] or b['dirty'] or b['busy'] or not b['path'].endswith('/'+ten): sys.exit('DUNG, khong dong: %s' % b)
    sp91.py('import substance_painter.project as p\np.close()'); L.wait(lambda: not sp91.busy()['open'], 60)
def cho(): L.wait(lambda: (lambda b: b['open'] and b['edit'] and not b['busy'])(sp91.busy()), 180)
def luu():
    b = sp91.busy()
    if b['path'] not in (None, '', SPP): sys.exit('DUNG, project dang mo khong phai Test: %s' % b)
    print('luu', sp91.save_as(SPP))
def test():
    b = sp91.busy(); assert b['open'] and b['path'] == SPP, b
def lop(ten, mau, kl, nham, mask=None, cao=None):
    L.add_fill(dict({'Base color': mau, 'Metallic': kl, 'Roughness': nham}, **({'Height': cao} if cao else {}))); L.rename(ten)
    if mask: L._menu('addMask', 'Add bitmap mask'); L._pick(mask); L.wait(lambda: L.selected()['hasMask'])
    print('lop', ten, 'xong', flush=True)
def chon_noi_dung():
    """Bấm ô nội dung (bên trái ô mặt nạ) của lớp trên cùng, để bảng Tool hiện thông số lớp thay cho mặt nạ."""
    L.fire('''d=dock("LayersStackView");c=[x for x in A("contentEffectsLine",d) if x.isVisible()];c.sort(key=lambda x:x.mapTo(d,QtCore.QPoint(0,0)).y())
g=c[0].mapToGlobal(QtCore.QPoint(15,-14));t=QtWidgets.QApplication.widgetAt(g)
if t is None or not d.isAncestorOf(t): t=c[0].parentWidget().childAt(c[0].parentWidget().mapFromGlobal(g)) or c[0].parentWidget()
later(lambda:press(t,t.mapFromGlobal(g)))'''); L.time.sleep(.6); L.idle()
    L.wait(lambda: L.q('result=[l.text() for spv in A("SourceParametersView",dock("Tool")) for l in A("dropzone_title",spv)]'), 6)
v = sys.argv[1]
if v == 'tao':
    if os.path.exists(SPP): sys.exit('da co Test.spp')
    dong('Knight.spp'); sp91.create(G+'/models/moi-truong/fbx/Test/SM_Test_Tuong.fbx', 1024); cho(); print(sp91.sets()); luu(); test()
elif v == 'son':
    test(); sp91.py("import substance_painter.resource as r\nfor n in ('m_son','m_noi'): r.import_project_resource(params['d']+n+'.png',r.Usage.TEXTURE,name=n)", d=MN); L.edition(); L.use_set('Test')
    lop('Thep', '96989C', 1, .38); lop('Vet noi', '96989C', 1, .38, 'm_noi', .5); lop('Dai son', '78221A', 0, .25, 'm_son'); luu()
elif v == 'xuat': test(); print(sp91.export(EX, ['Test'], 10)); luu()
elif v == 'doi':
    test(); assert L.selected()['name'] == 'Dai son', L.selected(); chon_noi_dung(); print(L.set_values({'Roughness': .75})); luu()
elif v == 'tra': dong('Test.spp'); sp91.py("import substance_painter.project as p\np.open(params['p'])", p=KN); cho()
elif v == 'anh': print(L.grab(G+'/kit/reports/A03/03/ui_'+sys.argv[2]))
print(sp91.busy())
if sp91.busy()['open']: print(json.dumps([[m['name'], [(l['name'], l.get('hasMask')) for l in m['stacks'][0]['layers']]] for m in L.structure()['materials']], ensure_ascii=False))
