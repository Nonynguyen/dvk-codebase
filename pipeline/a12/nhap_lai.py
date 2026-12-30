# -*- coding: utf-8 -*-
"""Trong editor: đếm Texture2D, chạy b1 (và đặt tham số da nếu A12_DA=1), đếm lại, ghi kit/reports/A12/02/nhap_lai_<A12_TEN>.json"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import unreal, os, sys, json
UF = DVK+'/pipeline/ue_final'; sys.path.insert(0, UF); AR = unreal.AssetRegistryHelpers.get_asset_registry()
def ds(): return sorted(str(a.package_name) for a in AR.get_assets_by_path('/Game/DVK', True) if str(a.asset_class_path.asset_name) == 'Texture2D')
def chay(n): p = UF+'/'+n+'.py'; exec(compile(open(p, encoding='utf-8').read(), p, 'exec'), {'__name__': '__main__', '__file__': p})
t = ds(); chay('b1_texture')
L = unreal.MaterialEditingLibrary; sys.modules.pop('dvk_bang', None); import dvk_bang as DB
if os.environ.get('A12_DA') == '1':      # chỉ đặt tham số da theo dvk_bang.py, không chạy b2 (người khác đang sửa b2)
    for n in ('MI_Head', 'MI_Body'):
        x = unreal.load_asset('/Game/DVK/V2/Materials/'+n); v = DB.MI[n][2]['CuongDoSSS']; L.set_material_instance_scalar_parameter_value(x, 'CuongDoSSS', v); L.update_material_instance(x); unreal.EditorAssetLibrary.save_loaded_asset(x, False)
        unreal.log_warning('A12 %s CuongDoSSS = %.2f' % (n, L.get_material_instance_scalar_parameter_value(x, 'CuongDoSSS')))
s = ds(); mi = {}
for n in ('ArmorUpper', 'ArmorLower', 'Cloth', 'PK', 'Head', 'Body', 'Eye', 'Sword', 'Hair'):
    a = unreal.load_asset('/Game/DVK/V2/Materials/MI_'+n); mi[n] = dict(goc=a.get_editor_property('parent').get_name(), **{q: L.get_material_instance_texture_parameter_value(a, q).get_path_name() for q in ('BC', 'N', 'ORM')})
from collections import Counter
trung = [k for k, v in Counter(x.split('/')[-1] for x in s if x.startswith('/Game/DVK/V2')).items() if v > 1]
sk = unreal.load_asset('/Game/DVK/V2/Character/SK_NuHiepSi'); slot = [[str(m.get_editor_property('material_slot_name')), m.get_editor_property('material_interface').get_name()] for m in sk.get_editor_property('materials')]
b1 = json.load(open(UF+'/ket_qua/b1_texture.json', encoding='utf-8'))
r = dict(truoc=len(t), sau=len(s), them=sorted(set(s)-set(t)), mat=sorted(set(t)-set(s)), ten_trung_trong_V2=trung, nhap_lai=b1['moi'], loi=b1['loi'], mi=mi, slot=slot)
json.dump(r, open(DVK+'/kit/reports/A12/02/nhap_lai_%s.json' % os.environ.get('A12_TEN', 'x'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
unreal.log_warning('A12 ' + json.dumps({k: r[k] for k in ('truoc', 'sau', 'them', 'mat', 'ten_trung_trong_V2', 'nhap_lai', 'loi', 'slot')}))
