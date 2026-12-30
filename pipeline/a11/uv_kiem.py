# Ghi tam giác UV của lưới thấp kiếm ra tệp, để tạo mặt nạ trong đảo UV. blender -b -t 4 --factory-startup -P uv_kiem.py
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, json
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.fbx(filepath=DVK+'/models/kiem/fbx/Sword/SM_KiemVong.fbx'); t=[]
for o in bpy.data.objects:
    if o.type=='MESH' and not o.name.startswith('UCX'):
        u=o.data.uv_layers[0].data; print('UV', o.name, len(o.data.polygons), [l.name for l in o.data.uv_layers]); t+=[[list(u[i].uv) for i in p.loop_indices] for p in o.data.polygons]
json.dump(t,open(DVK+'/models/chung/painter/kenh/Sword_uv.json','w'))
