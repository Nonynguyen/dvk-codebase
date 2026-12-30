"""AO ca nhan vat tren luoi cuoi (tu the goc), nuong len UV tung mesh. ra scao/<mesh>.npy"""
import bpy,sys,time,numpy as np,os
W=sys.argv[-1];os.makedirs(W+'/scao',exist_ok=True);t0=time.time();sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=48;sc.cycles.use_denoising=False
if not sc.world:sc.world=bpy.data.worlds.new('w')
sc.world.light_settings.distance=2;N=1024
C=[o for o in bpy.data.collections['LOW_v004_cuoi'].objects if o.type=='MESH'];print(sorted(o.name for o in C))
key=['mu_ban_tay','mui_chan1','phan_V','vong_tay_da','canh_tay_01','than_cao_got','co_chan','giap_chan','khan_low','gang_tay','bap_chan','dress']
for o in C:o.hide_render=False
for o in C:
    if not any(k in o.name for k in key) or 'chain' in o.name:continue
    im=bpy.data.images.new('b',N,N,float_buffer=True);im.generated_color=(-1,-1,-1,1);px=np.full(N*N*4,-1,'f4');im.pixels.foreach_set(px)
    for s in o.material_slots:
        m=bpy.data.materials.new('t');m.use_nodes=True;n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n;s.material=m
    bpy.ops.object.select_all(action='DESELECT');o.hide_set(False);o.select_set(True);bpy.context.view_layer.objects.active=o
    bpy.ops.object.bake(type='AO',margin=0,use_clear=False);im.pixels.foreach_get(px);np.save(W+'/scao/'+o.name+'.npy',px.reshape(N,N,4)[::-1,:,0].copy());print('AO',o.name,round(time.time()-t0,1),flush=True)
