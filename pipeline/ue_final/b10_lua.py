# -*- coding: utf-8 -*-
"""Nhập bốn tấm ảnh lửa mô phỏng (CC0, Unity Labs Paris) cho lửa kiểu 7 vào /Game/DVK/V2/FX/Lua. ue_canh.sh py b10_lua"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import unreal, os, glob
R=DVK; D='/Game/DVK/V2/FX/Lua'; LOG=R+'/pipeline/ue_final/ket_qua/b10_lua.log'; out=[]
E=unreal.EditorAssetLibrary; T=unreal.AssetToolsHelpers.get_asset_tools()
try:
    for f in sorted(glob.glob(R+'/vfx/nguon/lua_dung/*.jpg')):
        ten=os.path.basename(f)[:-4]; t=unreal.AssetImportTask()
        for k,x in dict(filename=f,destination_path=D,destination_name=ten,automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,x)
        T.import_asset_tasks([t]); a=E.load_asset(D+'/'+ten); assert isinstance(a,unreal.Texture2D),ten
        # giữ nguyên số trong ảnh như trình duyệt đọc: không sRGB, không mip
        for k,x in dict(srgb=False,mip_gen_settings=unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS,compression_settings=unreal.TextureCompressionSettings.TC_BC7,never_stream=True,address_x=unreal.TextureAddress.TA_CLAMP,address_y=unreal.TextureAddress.TA_CLAMP).items(): a.set_editor_property(k,x)
        E.save_loaded_asset(a); out.append('%s %dx%d'%(ten,a.blueprint_get_size_x(),a.blueprint_get_size_y()))
    out.append('XONG'); open(R+'/pipeline/ue_final/ket_qua/b10_lua.OK','w').write('ok')
except Exception:
    import traceback; out.append('LOI '+traceback.format_exc())
open(LOG,'w',encoding='utf8').write('\n'.join(out)+'\n')
