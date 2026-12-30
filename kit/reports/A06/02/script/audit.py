import bpy,bmesh,collections,json,sys
out=sys.argv[-1];S=collections.Counter();r=[]
for o in bpy.data.collections['LOW_v004_cuoi'].objects:
    me=o.data;bm=bmesh.new();bm.from_mesh(me);k=collections.Counter(tuple(sorted(v.index for v in f.verts)) for f in bm.faces)
    x=dict(object=o.name,slot='|'.join(m.name for m in me.materials),dinh=len(me.vertices),mat=len(me.polygons),tam_giac=sum(len(p.vertices)-2 for p in me.polygons),ngon=sum(len(p.vertices)>4 for p in me.polygons),mat_trung=sum(c-1 for c in k.values()),canh_nguoc=sum(1 for e in bm.edges if len(e.link_faces)==2 and not e.is_contiguous),non_manifold=sum(len(e.link_faces)>2 for e in bm.edges),dinh_roi=sum(not v.link_faces for v in bm.verts),mat_dien_tich_0=sum(f.calc_area()<1e-12 for f in bm.faces),canh_ho=sum(e.is_boundary for e in bm.edges),lop_uv=len(me.uv_layers),det=round(o.matrix_world.determinant(),6));r.append(x);bm.free()
    for a,b in x.items():
        if isinstance(b,int):S[a]+=b
print('TONG',dict(S));print('KHAC 0',[(x['object'],{a:x[a] for a in('mat_trung','canh_nguoc','non_manifold','dinh_roi','mat_dien_tich_0') if x[a]}) for x in r if any(x[a] for a in('mat_trung','canh_nguoc','non_manifold','dinh_roi','mat_dien_tich_0'))],'det',{x['det'] for x in r},'uv',{x['lop_uv'] for x in r});json.dump(r,open(out,'w'))
