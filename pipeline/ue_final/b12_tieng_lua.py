# -*- coding: utf-8 -*-
"""Năm tiếng kiếm lửa vào /Game/DVK/V2/FX/Audio; xoá bảy tiếng bản chói (gốc ở audio/fx_lua/ban_choi_v1). Không đụng tiếng có sẵn. ue_canh.sh py b12_tieng_lua"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import unreal, os, glob
R=DVK; D='/Game/DVK/V2/FX/Audio'; LOG=R+'/pipeline/ue_final/ket_qua/b12_tieng_lua.log'; out=[]
E=unreal.EditorAssetLibrary; T=unreal.AssetToolsHelpers.get_asset_tools()
MUC={'Chay':1.4,'Vu':1.6}
try:
    sa=E.load_asset('/Game/DVK/V2/Audio/SA_NhanVat'); assert sa
    for f in sorted(glob.glob(R+'/audio/fx_lua/*.wav')):
        ten=os.path.basename(f)[:-4]; t=unreal.AssetImportTask()
        for k,x in dict(filename=f,destination_path=D,destination_name=ten,automated=True,replace_existing=True,save=False,factory=unreal.SoundFactory()).items(): t.set_editor_property(k,x)
        T.import_asset_tasks([t]); w=E.load_asset(D+'/'+ten); w.set_editor_property('attenuation_settings',sa); w.set_editor_property('volume',MUC[ten.split('_')[2]]); assert E.save_loaded_asset(w); out.append('%s %.2f'%(ten,w.get_editor_property('duration')))
    for ten in ['Bat_01','Chem_01','Chem_02','Chem_03','ChemManh_01','ChemManh_02']:
        if E.does_asset_exist(D+'/SFX_Lua_'+ten): out.append('xoa %s %s'%(ten,E.delete_asset(D+'/SFX_Lua_'+ten)))
    out.append('XONG %d'%len(out))
except Exception:
    import traceback; out.append('LOI '+traceback.format_exc())
open(LOG,'w',encoding='utf8').write('\n'.join(out)+'\n')
