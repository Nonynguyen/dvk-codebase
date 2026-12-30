# -*- coding: utf-8 -*-
"""Năm tiếng thời tiết từ audio/thoi_tiet vào /Game/DVK/V2/Audio (nơi DVKWeather.cpp đọc). Chỉ tạo và lưu năm tệp này, không mở map. ue_canh.sh py b13_thoi_tiet"""
import os; DVK = os.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not os.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import unreal, glob
D = '/Game/DVK/V2/Audio'; LOG = DVK+'/pipeline/ue_final/ket_qua/b13_thoi_tiet.log'; out = []; E = unreal.EditorAssetLibrary; T = unreal.AssetToolsHelpers.get_asset_tools()
MUC = {'AMB_Mua_Loop': .75, 'AMB_GioBao_Loop': .8, 'SFX_Sam_01': 1., 'SFX_Sam_02': .95, 'SFX_Sam_03': .85}
try:
    for f in sorted(glob.glob(DVK+'/audio/thoi_tiet/*.wav')):
        ten = os.path.basename(f)[:-4]; t = unreal.AssetImportTask()
        for k, x in dict(filename=f, destination_path=D, destination_name=ten, automated=True, replace_existing=True, save=False, factory=unreal.SoundFactory()).items(): t.set_editor_property(k, x)
        T.import_asset_tasks([t]); w = E.load_asset(D+'/'+ten); lap = ten.endswith('_Loop')
        w.set_editor_property('volume', MUC[ten]); w.set_editor_property('looping', lap)
        if lap: w.set_editor_property('virtualization_mode', unreal.VirtualizationMode.PLAY_WHEN_SILENT)
        E.set_metadata_tag(w, 'DVKNguon', 'tự tổng hợp; audio/_nguon/tao_am_thoi_tiet.py'); assert E.save_loaded_asset(w); out.append('%s %.2f s' % (ten, w.get_editor_property('duration')))
    assert len(out) == 5; out.append('XONG 5')
except Exception:
    import traceback; out.append('LOI '+traceback.format_exc())
open(LOG, 'w', encoding='utf8').write('\n'.join(out)+'\n')
