import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys;sys.path.insert(0,DVK+r'/pipeline')
import sp91,time
assert sp91.busy()['path'].endswith('Knight.spp')
T=DVK+'/models/nhan-vat/nguon/Armor/';M='E:/Model/Ghostblade fix new/02_GEO/Bake/Map/'
def fam(d,p,**o):
    r={'Normal':d+p+'normal.png','AO':d+p+'ao.png','Curvature':d+p+'curve.png','WorldSpaceNormal':d+p+'normalobj.png','Position':d+p+'position.png','Thickness':d+p+'thickness.png'};r.update(o);return r
J={'ArmorUpper':fam(M+'Armor/Armor upper/','armor_',Normal=T+'ArmorUpper_normal_chain.png',AO=T+'ArmorUpper_ao_chain.png',Curvature=T+'ArmorUpper_curve_chain.png'),
 'ArmorLower':fam(M+'Armor/Armor downper/','armor downper_normal_',Normal=M+'Armor/Armor downper/armor downper_normal.png'),
 'Cloth':fam(M+'Clothes/','clothes_'),'PK':fam(M+'PK/','PK_')}
for s,d in J.items():
    t=time.time();print(s,sp91.py('''import substance_painter.textureset as t, substance_painter.resource as r
s=t.TextureSet.from_name(params['s']);out={}
for k,p in params['d'].items():
    x=r.import_project_resource(p,r.Usage.TEXTURE,name=params['s']+'_mesh_'+k);s.set_mesh_map_resource(getattr(t.MeshMapUsage,k),x.identifier());out[k]=s.get_mesh_map_resource(getattr(t.MeshMapUsage,k)) is not None
result=out''',s=s,d=d),round(time.time()-t,1))
import glob,os
fs=[f.replace('\\','/') for f in glob.glob(T+'*.png') if not any(x in f for x in('relief','_height','normal_chain','curve_chain','ao_chain'))]
print(len(fs),sp91.py('''import substance_painter.resource as r
result=[r.import_project_resource(p,r.Usage.TEXTURE,name='m_'+p.split('/')[-1][:-4]).identifier().name for p in params['f']]''',f=fs))
