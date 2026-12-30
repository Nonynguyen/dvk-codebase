# -*- coding: utf-8 -*-
"""Ảnh mini map T_BanDo vào /Game/DVK/V2/FX (thư mục luôn được cook, DVKMiniMap.cpp đọc). Ảnh do pipeline/lang/ban_do.py vẽ. Không mở map. ue_canh.sh py b14_ban_do"""
import os; DVK = os.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not os.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import unreal
D = '/Game/DVK/V2/FX'; LOG = DVK+'/pipeline/ue_final/ket_qua/b14_ban_do.log'; E = unreal.EditorAssetLibrary
try:
    t = unreal.AssetImportTask()
    for k, x in dict(filename=DVK+'/models/moi-truong/textures/BanDo/T_BanDo.png', destination_path=D, destination_name='T_BanDo', automated=True, replace_existing=True, save=False).items(): t.set_editor_property(k, x)
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]); w = E.load_asset(D+'/T_BanDo')
    for k, x in dict(lod_group=unreal.TextureGroup.TEXTUREGROUP_UI, mip_gen_settings=unreal.TextureMipGenSettings.TMGS_SIMPLE_AVERAGE, never_stream=True, srgb=True, address_x=unreal.TextureAddress.TA_CLAMP, address_y=unreal.TextureAddress.TA_CLAMP).items(): w.set_editor_property(k, x)
    assert E.save_loaded_asset(w); s = 'XONG b14_ban_do: %d x %d' % (w.blueprint_get_size_x(), w.blueprint_get_size_y())
except Exception:
    import traceback; s = 'LOI '+traceback.format_exc()
open(LOG, 'w', encoding='utf8').write(s+'\n')
