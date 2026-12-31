# -*- coding: utf-8 -*-
"""D10: đo khoảng cách đầu dây treo tới mặt lưới SM_Tree_* thật, ba mức LOD. blender -b --factory-startup -P do_treo.py (chạy từ gốc repo)"""
import bpy,json,math,numpy as np
from mathutils import Matrix,Vector
H=json.load(open('models/moi-truong/bo-tri/laudai/treo.json'));C={(p['asset'],p['x'],p['y']):p for p in json.load(open('models/moi-truong/bo-tri/placements_island.json')) if 'SM_Tree_' in p['asset']};O={}
for k in 'ABC':
    for l in ('','_LOD1','_LOD2'):
        c=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath='models/moi-truong/fbx/Island/SM_Tree_%s%s.fbx'%(k,l));o=[x for x in set(bpy.data.objects)-c if x.type=='MESH' and not x.name.startswith('UCX')][0];O[k+l]=(o,o.matrix_world.copy())
for p in H:
    c=C[tuple(p['cay'])];s=c['scale'];ra=[]
    for l in ('','_LOD1','_LOD2'):
        o,m=O[c['asset'][8:]+l];W=Matrix.Translation((c['x']/100,-c['y']/100,c['z']/100))@Matrix.Rotation(-math.radians(c['yaw']),4,'Z')@Matrix.Scale(s,4)@m;q=W.inverted()@Vector((p['x']/100,-p['y']/100,p['z']/100));ok,co,n,i=o.closest_point_on_mesh(q);ra.append((round((W@co-W@q).length,3),o.data.materials[o.data.polygons[i].material_index].name))
    print('TREO',p['asset'],p['x'],p['y'],ra)
