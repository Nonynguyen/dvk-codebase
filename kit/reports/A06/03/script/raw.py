import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,numpy as np
from io_scene_fbx import parse_fbx
r,_=parse_fbx.parse(DVK+'/models/nhan-vat/fbx/V3_tam_giac/SK_NuHiepSi.fbx');g=[e for q in r.elems if q.id==b'Objects' for e in q.elems if e.id==b'Geometry' and e.props[2]==b'Mesh'][0];s={e.id:e for e in g.elems};n={e.id:e for e in s[b'LayerElementNormal'].elems}
N=np.array(n[b'Normals'].props[0]).reshape(-1,3)[np.array(n[b'NormalsIndex'].props[0])];p=np.array(s[b'PolygonVertexIndex'].props[0]);np.savez(sys.argv[-1],n=N,vi=np.where(p<0,-p-1,p))
