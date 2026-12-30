"""Painter 9.1.1 bridge: native API calls the SubstancePainterMCP 1.0.0 tools cannot make on this version.
Uses the MCP package's own HTTP client (localhost only)."""
from substance_painter_mcp.client import PainterRemote
R=PainterRemote()
def py(code,**params):return R.execute_python_json(code,params)['data']
def busy():return py("import substance_painter.project as p\nresult={'open':p.is_open(),'busy':p.is_busy(),'edit':p.is_open() and p.is_in_edition_state(),'path':p.file_path() if p.is_open() else None,'dirty':p.is_open() and p.needs_saving()}")
def create(mesh,resolution=2048):
    """Refuses to replace an open project."""
    return py('''
import substance_painter.project as p
if p.is_open(): raise RuntimeError("a project is already open: "+str(p.file_path()))
p.create(mesh_file_path=params["mesh"], settings=p.Settings(default_texture_resolution=params["res"],
   normal_map_format=p.NormalMapFormat.DirectX, tangent_space_mode=p.TangentSpace.PerFragment))
result=True''',mesh=mesh,res=resolution)
def save_as(path):return py("import substance_painter.project as p\np.save_as(params['path'],p.ProjectSaveMode.Full)\nresult=p.file_path()",path=path)
def sets():return py("import substance_painter.textureset as t\nresult=[{'name':s.name(),'res':[s.get_resolution().width,s.get_resolution().height],'channels':[str(c) for c in s.get_stack().all_channels()]} for s in t.all_texture_sets()]")
def bake(texture_set,high=None,size_log2=11,maps=("Normal","WorldSpaceNormal","AO","Curvature","Position"),match_by_name=False,timeout=600,front=None,rear=None):
    """Bake one texture set and wait. Returns the status string and the resulting mesh-map ids."""
    import time
    py('''
import substance_painter.baking as b, substance_painter.textureset as t, substance_painter.event as ev, builtins
from PySide2 import QtCore
s=t.TextureSet.from_name(params["ts"]); bp=b.BakingParameters.from_texture_set(s); c=bp.common()
v={c["OutputSize"]:(params["sz"],params["sz"])}
if params["high"]: v[c["HipolyMesh"]]="|".join(QtCore.QUrl.fromLocalFile(h).toString() for h in params["high"])
if params["front"] is not None: v[c["MaxHeight"]]=params["front"]
if params["rear"] is not None: v[c["MaxDepth"]]=params["rear"]
if params["byname"]:
    f=c["FilterMethod"]; v[f]=f.enum_value("By Mesh Name")
b.BakingParameters.set(v)
bp.set_enabled_bakers([getattr(t.MeshMapUsage,m) for m in params["maps"]])
builtins._dvk_bake=None
if getattr(builtins,"_dvk_cb",None):
    try: ev.DISPATCHER.disconnect(ev.BakingProcessEnded,builtins._dvk_cb)
    except Exception: pass
def done(e): builtins._dvk_bake=str(e.status)
builtins._dvk_cb=done; ev.DISPATCHER.connect_strong(ev.BakingProcessEnded,done)
b.bake_async(s)''',ts=texture_set,high=[high] if isinstance(high,str) else high,sz=size_log2,maps=list(maps),byname=match_by_name,front=front,rear=rear)
    t0=time.time(); r=None
    while time.time()-t0<timeout and not r:
        time.sleep(1); r=py("import builtins\nresult=builtins._dvk_bake")
    ids=py("import substance_painter.textureset as t\ns=t.TextureSet.from_name(params['ts'])\nresult={m:str(s.get_mesh_map_resource(getattr(t.MeshMapUsage,m))) for m in params['maps']}",ts=texture_set,maps=list(maps))
    return r or 'TIMEOUT',ids
def export(out,names,size_log2=11):
    """Export T_<Set>_BC / _N (DirectX) / _ORM (R=AO G=Roughness B=Metallic)."""
    return py('''
import substance_painter.export as x
def m(name,ch): return {"fileName":name,"channels":ch,"parameters":{"fileFormat":"png","bitDepth":"8","dithering":False,"sizeLog2":params["sz"],"paddingAlgorithm":"infinite"}}
def d(dst,src,ch,kind="documentMap"): return {"destChannel":dst,"srcChannel":ch,"srcMapType":kind,"srcMapName":src}
maps=[m("T_$textureSet_BC",[d(c,"baseColor",c) for c in "RGB"]),
 m("T_$textureSet_N",[d(c,"Normal_DirectX",c,"virtualMap") for c in "RGB"]),
 m("T_$textureSet_ORM",[d("R","AO_Mixed","L","virtualMap"),d("G","roughness","L"),d("B","metallic","L")])]
r=x.export_project_textures({"exportPath":params["out"],"exportShaderParams":False,"defaultExportPreset":"DVK","exportPresets":[{"name":"DVK","maps":maps}],"exportList":[{"rootPath":n} for n in params["names"]]})
result={"status":str(r.status),"message":r.message,"files":[f for v in r.textures.values() for f in v]}''',out=out,names=names,sz=size_log2)
