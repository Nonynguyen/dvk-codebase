import bpy,sys,numpy as np,addon_utils
A,Z=sys.argv[-2:];bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=A);o=next(o for o in bpy.data.objects if o.type=='MESH');m=o.data;m.calc_tangents(uvmap=m.uv_layers[0].name)
g=lambda c,k,w,t:(lambda a:(c.foreach_get(k,a),a.reshape(-1,w) if w>1 else a)[1])(np.empty(len(c)*w,t))
from io_scene_fbx import parse_fbx
r,_=parse_fbx.parse(A);ge=[e for q in r.elems if q.id==b'Objects' for e in q.elems if e.id==b'Geometry' and e.props[2]==b'Mesh'][0];s={e.id:e for e in ge.elems};nl={e.id:e for e in s[b'LayerElementNormal'].elems};raw=np.array(nl[b'Normals'].props[0]).reshape(-1,3);pv=np.array(s[b'PolygonVertexIndex'].props[0]);print('RAW',nl[b'MappingInformationType'].props,nl[b'ReferenceInformationType'].props,len(raw),'moi mat 3 canh',bool(((pv<0).nonzero()[0]==np.arange(2,len(pv),3)).all()),[e.id for e in ge.elems])
np.savez(Z,co=g(m.vertices,'co',3,'f8'),vi=g(m.loops,'vertex_index',1,'i4'),n=g(m.corner_normals,'vector',3,'f8'),t=g(m.loops,'tangent',3,'f8'),s=g(m.loops,'bitangent_sign',1,'f8'),uv=g(m.uv_layers[0].data,'uv',2,'f8'),mi=g(m.polygons,'material_index',1,'i4'),raw=raw,rawvi=np.where(pv<0,-pv-1,pv))
