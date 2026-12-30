"""Bake one matching high part onto the armour-upper low mesh, then export; prints timings and files."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,time,json
sys.path.insert(0,DVK+r'/pipeline')
import sp91
HIGH=r'E:\Model\Ghostblade fix new\02_GEO\Bake\High\Armor\armor upper\giap mu ban tay 001 high.fbx'
OUT=DVK+r'/models/moi-truong/textures/Test'
assert (sp91.busy()['path'] or '').endswith('MCP_probe.spp')
print(json.dumps(sp91.py('''
import substance_painter.baking as b, substance_painter.textureset as t
s=t.all_texture_sets()[0]; bp=b.BakingParameters.from_texture_set(s)
result={'common':{k:str(v.value()) for k,v in bp.common().items()},'enabled':[str(x) for x in bp.get_enabled_bakers()]}'''),indent=0)[:2500])
print(sp91.py('''
import substance_painter.baking as b, substance_painter.textureset as t, substance_painter.event as ev, builtins
from PySide2 import QtCore
s=t.all_texture_sets()[0]; bp=b.BakingParameters.from_texture_set(s); c=bp.common()
b.BakingParameters.set({c['HipolyMesh']:QtCore.QUrl.fromLocalFile(params['high']).toString(), c['OutputSize']:(9,9)})
bp.set_enabled_bakers([t.MeshMapUsage.Normal,t.MeshMapUsage.AO])
builtins._dvk_bake=None
def done(e): builtins._dvk_bake=str(e.status)
builtins._dvk_cb=done
ev.DISPATCHER.connect_strong(ev.BakingProcessEnded,done)
b.bake_async(s); result='started' ''',high=HIGH))
t0=time.time()
while time.time()-t0<70:
    time.sleep(2); r=sp91.py("import builtins\nresult=builtins._dvk_bake")
    if r: break
print('bake',r,round(time.time()-t0),'s')
print(sp91.py('''
import substance_painter.event as ev,builtins, substance_painter.textureset as t
ev.DISPATCHER.disconnect(ev.BakingProcessEnded,builtins._dvk_cb)
s=t.all_texture_sets()[0]
result={str(u):str(s.get_mesh_map_resource(u)) for u in (t.MeshMapUsage.Normal,t.MeshMapUsage.AO)}'''))
print(sp91.py('''
import substance_painter.export as x, substance_painter.textureset as t
n=t.all_texture_sets()[0].name()
def m(name,chs):return {"fileName":name,"channels":chs,"parameters":{"fileFormat":"png","bitDepth":"8","sizeLog2":10,"paddingAlgorithm":"infinite"}}
def d(dst,src,ch,kind="documentMap"):return {"destChannel":dst,"srcChannel":ch,"srcMapType":kind,"srcMapName":src}
maps=[m("T_$textureSet_BC",[d(c,"baseColor",c) for c in "RGB"]),
 m("T_$textureSet_N",[d(c,"Normal_DirectX",c,"virtualMap") for c in "RGB"]),
 m("T_$textureSet_ORM",[d("R","AO_Mixed","L","virtualMap"),d("G","roughness","L"),d("B","metallic","L")])]
r=x.export_project_textures({"exportPath":params["out"],"exportShaderParams":False,"defaultExportPreset":"DVK","exportPresets":[{"name":"DVK","maps":maps}],"exportList":[{"rootPath":n}]})
result=[str(r.status),r.message,[f for v in r.textures.values() for f in v]]''',out=OUT))
sp91.py("import substance_painter.project as p\np.save(p.ProjectSaveMode.Full)\nresult=1")
