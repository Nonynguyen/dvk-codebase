# -*- coding: utf-8 -*-
"""Đọc slot -> MI -> texture trực tiếp từ asset trong UE, ghi kit/reports/A12/02/slot_map.csv. Chỉ đọc."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import unreal, csv
AR = unreal.AssetRegistryHelpers.get_asset_registry(); L = unreal.MaterialEditingLibrary; R = []
MUON = ('SK_NuHiepSi', 'SM_KiemVong', 'SM_Hair', 'SM_Crown', 'SM_EarFeather', 'SM_Lotus')
for a in AR.get_assets_by_path('/Game/DVK/V2', True):
    if str(a.asset_name) not in MUON or str(a.asset_class_path.asset_name) not in ('SkeletalMesh', 'StaticMesh'): continue
    o = a.get_asset(); ds = o.get_editor_property('materials' if isinstance(o, unreal.SkeletalMesh) else 'static_materials')
    for i, m in enumerate(ds):
        x = m.get_editor_property('material_interface'); d = dict(luoi=o.get_name(), slot=i, ten_slot=str(m.get_editor_property('material_slot_name')), MI=x.get_name() if x else 'TRONG', duong_dan_luoi=str(a.package_name))
        if isinstance(x, unreal.MaterialInstanceConstant):
            d['vat_lieu_goc'] = x.get_editor_property('parent').get_name(); co = [str(n) for n in L.get_texture_parameter_names(x)]
            for q in ('BC', 'N', 'ORM', 'SSS'):
                t = L.get_material_instance_texture_parameter_value(x, q) if q in co else None; d[q] = t.get_name() if t else ''
        R.append(d)
R.sort(key=lambda r: (MUON.index(r['luoi']), r['duong_dan_luoi'], r['slot']))
with open(DVK+'/kit/reports/A12/02/slot_map.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, ['luoi', 'slot', 'ten_slot', 'MI', 'vat_lieu_goc', 'BC', 'N', 'ORM', 'SSS', 'duong_dan_luoi']); w.writeheader(); w.writerows(R)
for r in R: unreal.log_warning('A12 SLOT %s' % ' | '.join(str(r.get(k, '')) for k in ('luoi', 'slot', 'ten_slot', 'MI', 'vat_lieu_goc', 'BC', 'ORM')))
