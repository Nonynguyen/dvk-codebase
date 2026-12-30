# -*- coding: utf-8 -*-
"""Map phẳng để thử animation: /Game/DVK/V2/Maps/LV_TestAnim. Lưới ô 1 m lấy từ vật liệu engine."""
import unreal
M='/Game/DVK/V2/Maps/LV_TestAnim'; EAL=unreal.EditorAssetLibrary
LES=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); EAS=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
if EAL.does_asset_exist(M):
    LES.load_level(M)
    for a in EAS.get_all_level_actors():
        if not isinstance(a,(unreal.WorldSettings,unreal.Brush)): EAS.destroy_actor(a)
else: LES.new_level(M)
def sp(c,p=(0,0,0),r=None,n=''):
    a=EAS.spawn_actor_from_class(c,unreal.Vector(*p),r or unreal.Rotator()); a.set_actor_label(n or c.__name__); return a
def rot(p,y): r=unreal.Rotator(); r.pitch=p; r.yaw=y; return r
s=sp(unreal.DirectionalLight,(0,0,800),rot(-42,150),'Sun'); c=s.get_component_by_class(unreal.DirectionalLightComponent); c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_editor_property('intensity',5.0); c.set_editor_property('atmosphere_sun_light',True)
sp(unreal.SkyAtmosphere)
k=sp(unreal.SkyLight,(0,0,400)); c=k.get_component_by_class(unreal.SkyLightComponent); c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_editor_property('real_time_capture',True); c.set_editor_property('intensity',1.4)
pl=EAL.load_asset('/Engine/BasicShapes/Plane.Plane'); f=EAS.spawn_actor_from_object(pl,unreal.Vector(0,0,0)); f.set_actor_label('San'); f.set_actor_scale3d(unreal.Vector(200,200,1))
g=EAL.load_asset('/Engine/EngineMaterials/WorldGridMaterial.WorldGridMaterial'); f.static_mesh_component.set_material(0,g)
pp=sp(unreal.PostProcessVolume,n='PP'); pp.set_editor_property('unbound',True); st=pp.get_editor_property('settings')
for q,v in dict(auto_exposure_method=unreal.AutoExposureMethod.AEM_HISTOGRAM,auto_exposure_min_brightness=-0.6,auto_exposure_max_brightness=1.6,auto_exposure_bias=0.0,motion_blur_amount=0.0,bloom_intensity=.3).items(): st.set_editor_property('override_'+q,True); st.set_editor_property(q,v)
pp.set_editor_property('settings',st)
sp(unreal.PlayerStart,(0,0,110),n='PlayerStart')
w=unreal.EditorLevelLibrary.get_editor_world(); gm=unreal.load_class(None,'/Script/DaoVongKiem.DVKGameMode'); w.get_world_settings().set_editor_property('default_game_mode',gm)
unreal.log('DVKV2 TESTANIM luu=%s actor=%d'%(LES.save_current_level(),len(EAS.get_all_level_actors())))
