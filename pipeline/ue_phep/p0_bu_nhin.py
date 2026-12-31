"""Bu nhin de thu phep: blender -b -P p0_bu_nhin.py. Mot luoi, 6 o vat lieu, cao ~2 m, goc o chan."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,math,random
import mathutils.noise as mn_
from mathutils import Vector as Ve,Matrix
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; rd=random.Random(3); V,F,I=[],[],[]; TEN=['go','rom','den','ao','non','bo']; UV=[]
def them(m,meo=0):
    o=bpy.context.object; bpy.context.view_layer.update(); n=len(V)
    for v in o.data.vertices: c=v.co*(1+(meo*mn_.noise(v.co*5+Ve((3,1,2))) if meo else 0)); V.append((o.matrix_world@c)[:])
    for p in o.data.polygons: F.append([n+i for i in p.vertices]); I.append(TEN.index(m))
    bpy.data.objects.remove(o)
def tru(p,q,r,m): p,q=Ve(p),Ve(q); bpy.ops.mesh.primitive_cylinder_add(vertices=14,radius=r,depth=(q-p).length,location=(p+q)/2,rotation=(q-p).to_track_quat('Z','Y').to_euler()); them(m)
def cau(p,s,m,meo=.12): bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=18,radius=1,location=p); bpy.context.object.scale=s; them(m,meo)
tru((0,0,-.05),(0,0,1.62),.042,'go'); tru((-.8,0,1.3),(.8,0,1.34),.032,'go'); cau((0,-.01,1.08),(.235,.165,.36),'ao'); cau((0,-.01,.77),(.2,.15,.12),'ao'); cau((0,-.02,1.62),(.155,.15,.185),'bo',.07)
for x in(-1,1): tru((x*.16,0,1.31),(x*.62,0,1.325),.078,'ao')
tru((-.03,0,1.435),(.03,0,1.47),.1,'rom')
for x in(-.058,.058):
    for q in(-1,1): tru((x-.022,-.158,1.655-.022*q),(x+.022,-.158,1.655+.022*q),.0065,'den')
tru((-.075,-.148,1.572),(.075,-.148,1.572),.004,'den')
bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=.33,radius2=.17,depth=.05,location=(0,0,1.755)); them('non',.12)
bpy.ops.mesh.primitive_cone_add(vertices=30,radius1=.175,radius2=.035,depth=.3,location=(.02,.02,1.92),rotation=(.12,.16,0)); them('non',.15)
def soi(p,d,l,w=.0055):
    d=Ve(d).normalized(); e=d.orthogonal().normalized()*w; h=d.cross(e); p=Ve(p); m=p+d*l*.55+Ve((rd.gauss(0,.012),rd.gauss(0,.012),-.01)); q=p+d*l+Ve((rd.gauss(0,.03),rd.gauss(0,.03),-.03)); i=len(V)
    for c,k in((p,1),(m,.8),(q,.25)): V.extend([(c+e*k)[:],(c-e*.5*k+h*.87*k)[:],(c-e*.5*k-h*.87*k)[:]])
    for u in(0,3):
        for j in range(3): F.append((i+u+j,i+u+(j+1)%3,i+u+3+(j+1)%3,i+u+3+j)); I.append(1)
for x in(-1,1):
    for _ in range(110): soi((x*.6,rd.gauss(0,.03),1.325+rd.gauss(0,.03)),(x,rd.gauss(0,.28),rd.gauss(-.12,.28)),rd.uniform(.14,.3))
for _ in range(240): an=rd.uniform(0,6.283); soi((math.cos(an)*.16,math.sin(an)*.12,.72+rd.uniform(-.02,.04)),(math.cos(an)*.35,math.sin(an)*.35,-1),rd.uniform(.16,.36))
for _ in range(120): an=rd.uniform(0,6.283); soi((math.cos(an)*.07,math.sin(an)*.07,1.455),(math.cos(an),math.sin(an),rd.uniform(-.55,.15)),rd.uniform(.08,.19))
me=bpy.data.meshes.new('SM_BuNhin'); me.from_pydata([[c*100 for c in v] for v in V],[],F)
for t in TEN: me.materials.append(bpy.data.materials.new('Bu_'+t))
me.polygons.foreach_set('material_index',I); me.polygons.foreach_set('use_smooth',[True]*len(F)); uv=me.uv_layers.new(name='UV')
for l in me.loops: c=me.vertices[l.vertex_index].co; uv.data[l.index].uv=(c.x/50,c.z/50)
me.update(); o=bpy.data.objects.new('SM_BuNhin',me); sc.collection.objects.link(o); o.select_set(True); bpy.context.view_layer.objects.active=o; sc.unit_settings.scale_length=.01
bpy.ops.export_scene.fbx(filepath=DVK+'/models/phep/SM_BuNhin.fbx',object_types={'MESH'},use_selection=True,apply_unit_scale=True,apply_scale_options='FBX_SCALE_NONE',axis_forward='-Z',axis_up='Y',mesh_smooth_type='FACE',use_tspace=False); print('BU',len(V),len(F),[round(x,1) for x in o.dimensions])
