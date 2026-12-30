"""anh: checker | tex | ao | khan (A/B). args: outdir mode views [khan_n.npy]"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,math,os,numpy as np
from mathutils import Vector,Matrix
a=sys.argv[sys.argv.index('--')+1:];out,mode,views=a[0],a[1],a[2].split(',');T=DVK+'/models/nhan-vat/textures/';sc=bpy.context.scene;D=bpy.data
S=Vector(list(sc['shift']))
with D.libraries.load(DVK+'/models/nhan-vat/blender/Knight_Hair.blend') as(f,t):t.objects=['hair_mesh']
h=t.objects[0];sc.collection.objects.link(h);h.hide_render=False;h.matrix_world=Matrix.Translation(S)@h.matrix_world;hm=D.materials.new('toc');hm.use_nodes=True;hm.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.3,.3,.33,1);h.data.materials.clear();h.data.materials.append(hm)
im=D.images.new('chk',2048,2048);im.generated_type='COLOR_GRID'
for m in list(D.materials):
    if m.name not in('ArmorUpper','ArmorLower','Cloth','PK','Head','Body','Eye'):continue
    s=m.name;p=T+('Knight/' if s in('ArmorUpper','ArmorLower','Cloth','PK') else 'Skin/')+'T_%s_'%s;m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;o=N('ShaderNodeOutputMaterial')
    def img(k,cs):i=N('ShaderNodeTexImage');i.image=D.images.load(p+k+'.png',check_existing=True);i.image.colorspace_settings.name=cs;return i
    if mode=='ao':q=N('ShaderNodeSeparateColor');L(img('ORM','Non-Color').outputs[0],q.inputs[0]);e=N('ShaderNodeEmission');L(q.outputs[0],e.inputs[0]);L(e.outputs[0],o.inputs[0]);continue
    b=N('ShaderNodeBsdfPrincipled');L(b.outputs[0],o.inputs[0])
    if mode=='checker':i=N('ShaderNodeTexImage');i.image=im;L(i.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.8;continue
    q=N('ShaderNodeSeparateColor');L(img('ORM','Non-Color').outputs[0],q.inputs[0]);L(q.outputs[1],b.inputs['Roughness']);L(q.outputs[2],b.inputs['Metallic']);L(img('BC','sRGB').outputs[0],b.inputs['Base Color'])
    x=N('ShaderNodeSeparateColor');L(img('N','Non-Color').outputs[0],x.inputs[0]);v=N('ShaderNodeMath');v.operation='SUBTRACT';v.inputs[0].default_value=1;L(x.outputs[1],v.inputs[1]);y=N('ShaderNodeCombineColor');L(x.outputs[0],y.inputs[0]);L(v.outputs[0],y.inputs[1]);L(x.outputs[2],y.inputs[2]);n=N('ShaderNodeNormalMap');n.uv_map='UVMap';L(y.outputs[0],n.inputs[1]);L(n.outputs[0],b.inputs['Normal'])
if len(a)>3:D.objects['khan_low'].data.normals_split_custom_set(np.load(a[3]).tolist())
sc.world=D.worlds.new('w');sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.5,.52,.56,1);sc.world.node_tree.nodes['Background'].inputs[1].default_value=.8
for r,e in(((50,0,35),3),((60,0,-120),2.2)):d=D.lights.new('l','SUN');d.energy=e;d.angle=.05;o=D.objects.new('l',d);o.rotation_euler=[math.radians(x) for x in r];sc.collection.objects.link(o)
cam=D.objects.new('c',D.cameras.new('c'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';sc.render.engine='BLENDER_EEVEE';sc.eevee.taa_render_samples=16;sc.view_settings.view_transform='Standard' if mode!='tex' and mode!='khan' else 'AgX'
if mode=='ao':sc.view_settings.view_transform='Raw'
V={'truoc':((-.05,0,.98),-10,2.12,800,1100),'sau':((-.05,0,.98),165,2.12,800,1100),'trai':((-.05,0,.98),75,2.12,800,1100),'phai':((-.05,0,.98),-80,2.12,800,1100),'mat_vai':((0,.0,1.68),-15,.62,1000,1000),'vai_sau':((-.05,.05,1.5),160,.8,1000,1000),'hong':((0,.0,1.05),-20,.8,1000,1000),'giay':((0,.0,.12),-25,.62,1000,1000),'tay_phai':((-.5,0,1.3),-60,.6,1000,1000),'tay_trai':((.5,0,1.3),50,.6,1000,1000)}
for v in views:
    p,az,z,w,hh=V[v];az=math.radians(az);d=Vector((math.sin(az),-math.cos(az),.08)).normalized();cam.location=Vector(p)+d*4;cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=z;sc.render.resolution_x=w;sc.render.resolution_y=hh;sc.render.filepath='%s/%s_%s.png'%(out,mode if len(a)<4 else mode+'_B',v);bpy.ops.render.render(write_still=True)
print('SHOT ok')
