# -*- coding: utf-8 -*-
"""Nhóm 6: kiểm sau nhập, chỉ đọc. Đối chiếu tài nguyên trong UE với tệp nguồn hiện tại, ghi ket_qua/b6_kiem_sau.json và danh sách thay mock."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, dvk_bang as B
from dvk_ue import *
from collections import Counter
N = Nhom('b6_kiem_sau')

def chinh():
    unreal.SystemLibrary.execute_console_command(None, 'Editor.AsyncTextureCompilation 0')      # dựng xong mới đọc cỡ, nếu không sẽ đọc phải ảnh tạm 32
    kq = N.bc['kiem'] = {}
    def d(ten, dung, tong, sai): kq[ten] = dict(dat=dung, tong=tong, sai=sai); (N.loi if sai else N.log)(ten, '%d/%d' % (dung, tong), sai[:10] if sai else '')
    ds = [t for t in B.ds_texture() if t['loai']]; sai = []
    for t in ds:
        a = nap(t['dich']+'/'+t['ten'])
        if not a: sai.append(t['ten']+': thiếu')
        elif a.get_editor_property('srgb') != (t['loai'] == 'mau'): sai.append(t['ten']+': sRGB sai')
        elif a.blueprint_get_size_x() == 32: sai.append(t['ten']+': cỡ 32')
        elif not B.CH['texture']['gioi_han_px'] and a.blueprint_get_size_x() != B.theo_tien_to(B.CH['texture']['co_rieng'], t['bo'], B.CH['texture']['co_mac_dinh']): sai.append('%s: cỡ %d' % (t['ten'], a.blueprint_get_size_x()))
        elif (t['loai'] == 'phap_tuyen') != (a.get_editor_property('compression_settings') == unreal.TextureCompressionSettings.TC_NORMALMAP): sai.append(t['ten']+': nén sai')
    d('texture', len(ds)-len(sai), len(ds), sai)
    m = B.tat_ca_mi(); sai = [k for k in m if not nap_mi(k)]; d('vật liệu instance', len(m)-len(sai), len(m), sai)
    L = B.ds_luoi(); sai = []
    for x in L:
        a = nap(x['dich']+'/'+x['ten'])
        if not a: sai.append(x['ten']+': thiếu'); continue
        if SMS.get_lod_count(a) != len(x['lod']): sai.append('%s: %d LOD, cần %d' % (x['ten'], SMS.get_lod_count(a), len(x['lod'])))
        if SMS.get_nanite_settings(a).get_editor_property('enabled') != x['nanite']: sai.append(x['ten']+': Nanite sai')
        for i in range(len(a.get_editor_property('static_materials'))):
            q = a.get_material(i)
            if not q or not q.get_path_name().startswith(MATDIR): sai.append('%s: slot %d dùng %s' % (x['ten'], i, q and q.get_name()))
    d('lưới tĩnh', len({x['ten'] for x in L})-len({s.split(':')[0] for s in sai}), len(L), sai)
    NV = B.nhan_vat(); I = B.anim_info()['clip']; sai = []; sk = nap(B.UE+'/Character/SK_NuHiepSi')
    if not sk: sai.append('thiếu SK_NuHiepSi')
    for n in NV['clip']:
        a = nap(B.UE+'/Anim/'+n)
        if not a: sai.append(n+': thiếu')
        elif n in I and abs(a.get_play_length()-I[n]['dai_s']) > B.CH['nhan_vat']['lech_giay_clip']: sai.append('%s: %.3f s khác anim_info' % (n, a.get_play_length()))
        elif sk and a.get_editor_property('skeleton') != sk.get_editor_property('skeleton'): sai.append(n+': khác skeleton')
    d('nhân vật và clip', len(NV['clip'])+1-len(sai), len(NV['clip'])+1, sai)
    p = '%s/Maps/%s' % (B.UE, B.CH['ten_map']); sai = []; fb = B.BO_TRI+'/lang_bo.json'; bo = {(q['asset'], q['x'], q['y']) for q in B.doc_json(fb)} if os.path.exists(fb) else set(); can = Counter(x['asset'] for ds in B.ds_dat().values() for x in ds if (x['asset'], x['x'], x['y']) not in bo); co = Counter()
    if not EAL.does_asset_exist(p) or not unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).load_level(p): sai.append('thiếu map '+p)
    else:
        for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
            if a.get_actor_label() == 'INST_tan_tro': continue      # tàn tro: l10_khong_khi_ue.py, không thuộc placements
            if isinstance(a, unreal.DVKInstances):
                c = a.get_editor_property('instances'); co[c.get_editor_property('static_mesh').get_name()] += c.get_instance_count()
            elif isinstance(a, unreal.StaticMeshActor):
                s = a.static_mesh_component.get_editor_property('static_mesh')
                if s and str(a.get_folder_path()).startswith(('Castle', 'Village')): co[s.get_name()] += 1
        sai += ['%s: trong map %d, placements %d' % (k, co[k], can[k]) for k in sorted(set(can) | set(co)) if co[k] != can[k]]
    d('số vật trong map', sum(co.values()), sum(can.values()), sai)
    # tài nguyên V2 còn trỏ về mock?
    reg = unreal.AssetRegistryHelpers.get_asset_registry(); xau = []; opt = unreal.AssetRegistryDependencyOptions()
    for a in EAL.list_assets(B.UE, True, False):
        for q in reg.get_dependencies(a.split('.')[0], opt) or []:
            q = str(q)
            if q.startswith(B.CH['goc_mock']+'/') and not q.startswith(B.UE+'/'): xau.append(a.split('.')[0]+' -> '+q)
    d('không trỏ về mock', 0 if xau else 1, 1, xau)
    with open(B.KET_QUA+'/thay_the.json', 'w', encoding='utf-8') as f: json.dump([dict(mock=a, moi=b, ghi_chu=c, da_co=bool(b) and EAL.does_asset_exist(b)) for a, b, c in B.ds_thay()], f, indent=1, ensure_ascii=False)
N.chay(chinh)
