"""anh kiem tung bo: dat set xam + normal, den xien trai va phai; AO rieng. -- <thu muc tam>"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,math,os
from mathutils import Vector
O=sys.argv[-1]+'/bo/';os.makedirs(O,exist_ok=True);T=DVK+'/models/nhan-vat/textures/';bpy.ops.wm.read_factory_settings(use_empty=True);D=bpy.data;sc=bpy.context.scene
bpy.ops.import_scene.fbx(filepath=DVK+'/models/nhan-vat/fbx/V3/SK_NuHiepSi.fbx',ignore_leaf_bones=False);b=set(D.objects);bpy.ops.import_scene.fbx(filepath=DVK+'/models/kiem/fbx/Sword/SM_KiemVong.fbx');bpy.context.view_layer.update()
kiem=[o for o in set(D.objects)-b if o.type=='MESH'];
for k in kiem:k.location.x+=5
K=dict(ArmorUpper='Knight',ArmorLower='Knight',Cloth='Knight',PK='Knight',Head='Skin',Body='Skin',Eye='Skin',Sword='Sword');MA={}
for o in D.objects:
    if o.type!='MESH':continue
    for s in o.material_slots:
        n=s.material.name.split('.')[0].replace('M_','')
        if n not in K:print('la',n);continue
        m=MA.get(n) or D.materials.new('k_'+n);MA[n]=m;s.material=m
for n,m in MA.items():
    m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;p=T+K[n]+'/T_%s_'%n
    def img(k):i=N('ShaderNodeTexImage');i.image=D.images.load(p+k+'.png');i.image.colorspace_settings.name='Non-Color';return i
    x=N('ShaderNodeSeparateColor');L(img('N').outputs[0],x.inputs[0]);v=N('ShaderNodeMath');v.operation='SUBTRACT';v.inputs[0].default_value=1;L(x.outputs[1],v.inputs[1]);y=N('ShaderNodeCombineColor');L(x.outputs[0],y.inputs[0]);L(v.outputs[0],y.inputs[1]);L(x.outputs[2],y.inputs[2]);nm=N('ShaderNodeNormalMap');L(y.outputs[0],nm.inputs[1])
    s=N('ShaderNodeBsdfPrincipled');s.inputs['Base Color'].default_value=(.42,.42,.42,1);s.inputs['Roughness'].default_value=.45;L(nm.outputs[0],s.inputs['Normal']);q=N('ShaderNodeSeparateColor');L(img('ORM').outputs[0],q.inputs[0]);e=N('ShaderNodeEmission');L(q.outputs[0],e.inputs[0]);o=N('ShaderNodeOutputMaterial');m['a']=s.name;m['b']=e.name;m['o']=o.name
def che(k):
    for m in MA.values():t=m.node_tree;t.links.new(t.nodes[m[k]].outputs[0],t.nodes[m['o']].inputs[0])
w=D.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.5,.5,.5,1)
l=D.lights.new('l','SUN');l.angle=.03;lo=D.objects.new('l',l);sc.collection.objects.link(lo);cam=D.objects.new('c',D.cameras.new('c'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';sc.render.engine='BLENDER_EEVEE';sc.eevee.taa_render_samples=16;sc.render.resolution_x=sc.render.resolution_y=700
V=dict(ArmorUpper=((-.12,0,1.42),-20,.75),ArmorLower=((0,0,.42),-15,.95),Cloth=((-.05,.1,.75),165,1.55),PK=((0,0,1.12),-8,.42),Head=((0,-.05,1.79),-25,.3),Body=((.05,.05,1.42),170,.62),Eye=((0,-.05,1.815),0,.13),Sword=((5,0,.0),0,.42))
for n,(p,az,z) in V.items():
    p=Vector(p);a=math.radians(az);d=Vector((math.sin(a),-math.cos(a),.1)).normalized();cam.location=p+d*3;R=(-d).to_track_quat('-Z','Y');cam.rotation_euler=R.to_euler();cam.data.ortho_scale=z;cam.data.clip_start=.01
    for t in('trai','phai','ao'):
        che('b' if t=='ao' else 'a');sc.view_settings.view_transform='Raw' if t=='ao' else 'Standard';bg.inputs[1].default_value=0 if t=='ao' else .12;l.energy=0 if t=='ao' else 3.2
        g=R@Vector((-1 if t=='trai' else 1,.45,.38));lo.rotation_euler=(-g).to_track_quat('-Z','Y').to_euler();sc.render.filepath=O+n+'_'+t+'.png';bpy.ops.render.render(write_still=True)
print('BO ok')
