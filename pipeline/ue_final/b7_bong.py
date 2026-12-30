# -*- coding: utf-8 -*-
"""U1: đặt bóng cứng (RIGID) cho cây ngay trên map đã lưu, không rải lại; lưu, nạp lại rồi đọc ra."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, dvk_bang as B
from dvk_ue import *
N = Nhom('b7_bong'); C = B.CH['canh']; MAP = '%s/Maps/%s' % (B.UE, B.CH['ten_map']); K = 'shadow_cache_invalidation_behavior'; RIGID = unreal.ShadowCacheInvalidationBehavior.RIGID
LES, EAS = (unreal.get_editor_subsystem(x) for x in (unreal.LevelEditorSubsystem, unreal.EditorActorSubsystem))
def nhom():
    r = []
    for a in EAS.get_all_level_actors():
        if isinstance(a, unreal.DVKInstances): c = a.get_editor_property('instances'); r.append((a, c, c.static_mesh.get_name()))
    return r
def doc(t):
    X = nhom(); cay = [(n, c.get_instance_count(), str(c.get_editor_property(K)), c.get_editor_property('world_position_offset_disable_distance')) for a, c, n in X if n.startswith(tuple(C['bong_cung']))]
    vk = sum(c.get_instance_count() for a, c, n in X if n.startswith('SM_Field')); khac = [n for a, c, n in X if not n.startswith(tuple(C['bong_cung'])) and c.get_editor_property(K) == RIGID]
    N.log(t, 'actor', len(EAS.get_all_level_actors()), 'nhóm', len(X), 'món vũ khí', vk, 'nhóm khác bị RIGID', khac); [N.log(t, x) for x in cay]; return len(EAS.get_all_level_actors()), sum(c.get_instance_count() for a, c, n in X), cay
def chinh():
    if not LES.load_level(MAP): N.loi('không mở được map'); return
    t = doc('TRƯỚC')
    for a, c, n in nhom():
        if n.startswith(tuple(C['bong_cung'])): a.modify(); dat(c, **{K: RIGID})
    if not LES.save_current_level(): N.loi('không lưu được map'); return
    LES.load_level('/Engine/Maps/Entry'); LES.load_level(MAP); s = doc('SAU NẠP LẠI')
    if t[:2] != s[:2] or not s[2] or any('RIGID' not in x[2] for x in s[2]): N.loi('nạp lại không khớp')
    N.bc['moi'].append(MAP)
N.chay(chinh)
