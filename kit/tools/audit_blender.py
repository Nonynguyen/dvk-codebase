"""Read the opened blend without modifying or saving the scene. Run through Blender -P."""
from pathlib import Path
import bpy, sys, json, os
from collections import Counter

def use_image(im):
    if im.source in {'VIEWER','GENERATED'}:
        return None
    path=im.filepath
    packed=bool(im.packed_file or len(getattr(im,'packed_files',())))
    state='packed' if packed else 'check_tiles_or_sequence' if im.source in {'TILED','SEQUENCE'} else 'file' if path and os.path.isfile(bpy.path.abspath(path,library=im.library)) else 'unresolved'
    return dict(name=im.name,filename=bpy.path.basename(path),source=im.source,status=state,users=im.users)

def scan(ob):
    data=dict(name=ob.name,type=ob.type,collections=[c.name for c in ob.users_collection],
              modifiers=[x.type for x in ob.modifiers],scale=list(ob.scale),
              negative_determinant=ob.matrix_world.to_3x3().determinant()<0)
    if ob.type=='MESH':
        m=ob.data
        data.update(verts=len(m.vertices),faces=len(m.polygons),
            base_tris=sum(len(p.vertices)-2 for p in m.polygons),
            uv=[v.name for v in m.uv_layers],active_uv=m.uv_layers.active.name if m.uv_layers.active else None,
            materials=[s.material.name if s.material else None for s in ob.material_slots],
            vertex_groups=len(ob.vertex_groups))
    elif ob.type=='ARMATURE':
        data.update(roots=[b.name for b in ob.data.bones if b.parent is None],bones=len(ob.data.bones))
    return data

def main():
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    if len(args)!=1 or not args[0].endswith('.json'):
        raise ValueError("Pass one new report path after -- ; e.g. -- reports/A01/01/audit.json")
    if not bpy.data.filepath:raise ValueError('Expected a saved .blend input')
    path=Path(args[0]).resolve()
    d=bpy.data
    obs=[scan(o) for o in d.objects]
    ims=[i for i in (use_image(im) for im in d.images) if i is not None]
    group=[o for o in obs if o['type']=='MESH' and 'Collection' in o['collections']]
    chains=[o for o in group if o['name'].startswith(('chain_', 'chains_'))]
    obj=dict(file=Path(d.filepath).name,app=bpy.app.version_string,saved_version=list(d.version),
             units=bpy.context.scene.unit_settings.scale_length,object_counts=Counter(o['type'] for o in obs),
             mesh_datablocks=len(d.meshes),materials=len(d.materials),image_counts=Counter(i['status'] for i in ims),
             objects=obs,images=ims,collection_basic={'mesh_objects':len(group),
             'base_tris':sum(o['base_tris'] for o in group),'chain_count':len(chains),
             'chain_tris':sum(o['base_tris'] for o in chains)},
             scope='Original object data, all collections including hidden, before modifiers. No path repair, weight or UV overlap tests.')
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2)
    print('AUDIT',path,obj['object_counts'],obj['image_counts'])
if __name__=='__main__':main()
