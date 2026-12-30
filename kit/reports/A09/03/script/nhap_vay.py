# -*- coding: utf-8 -*-
"""Nhập AS_SlashHeavy và AS_Jump mới bằng chính b4_nhan_vat.py, rồi so DA_KnightSetup và mọi clip trước / sau. Ghi ue/nhap_vay.json."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, os, json
D = DVK+'/pipeline/ue_final'; OUT = DVK+'/kit/reports/A09/03/ue'; sys.path.insert(0, D); sys.dont_write_bytecode = True
import unreal
EAL = unreal.EditorAssetLibrary; AL = unreal.AnimationLibrary; V2 = '/Game/DVK/V2'
def ten(a): return a.get_name() if a else None
def mv(m): return dict(clip=ten(m.get_editor_property('clip')), khung_toc_do=len(m.get_editor_property('speed')), tong_toc_do=round(sum(m.get_editor_property('speed')), 2), **{k: round(m.get_editor_property(k), 4) for k in ('play_rate', 'blend_in', 'blend_out', 'leave_time', 'land_time', 'peak_time', 'chain_time', 'chain_blend', 'power')})
def chup():
    da = EAL.load_asset(V2+'/Character/DA_KnightSetup'); g = da.get_editor_property; r = dict(hair_skel=ten(g('hair_skel')), skeletal_mesh=ten(g('skeletal_mesh')), sword=ten(g('sword')), phu_kien=len(g('accessories')), di=g('walk_speed'), chay=g('run_speed'), slash_peak_time=round(g('slash_peak_time'), 4), combo=[mv(m) for m in g('combo')], **{k: mv(g(k)) for k in ('slash_heavy', 'jump', 'stop_walk', 'slash_move')}); c = {}
    for p in EAL.list_assets(V2+'/Anim', False):
        a = EAL.load_asset(p.split('.')[0])
        if isinstance(a, (unreal.AnimSequence, unreal.AnimMontage)): c[a.get_name()] = dict(dai_s=round(a.get_play_length(), 4), notify=[round(AL.get_anim_notify_event_trigger_time(e), 4) for e in AL.get_animation_notify_events(a)] if isinstance(a, unreal.AnimSequence) else None, dau=EAL.get_metadata_tag(a, 'DVKSig') if isinstance(a, unreal.AnimSequence) else None)
    return dict(da=r, clip=c)
t = chup(); exec(compile(open(D+'/b4_nhan_vat.py', encoding='utf-8').read(), D+'/b4_nhan_vat.py', 'exec'), dict(__file__=D+'/b4_nhan_vat.py', __name__='b4'))
s = chup(); doi = [k for k in s['clip'] if s['clip'][k]['dau'] != t['clip'].get(k, {}).get('dau')]; khac = [k for k in s['clip'] if {q: v for q, v in s['clip'][k].items() if q != 'dau'} != {q: v for q, v in t['clip'].get(k, {}).items() if q != 'dau'}]
J = dict(clip_nhap_lai=doi, clip_doi_thoi_luong_hoac_moc=khac, DA_giong_truoc=t['da'] == s['da'], hair_skel=s['da']['hair_skel'], so_don_combo=len(s['da']['combo']), truoc=t, sau=s); json.dump(J, open(OUT+'/nhap_vay.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
unreal.log_warning('DVKVAY '+json.dumps({k: v for k, v in J.items() if k not in ('truoc', 'sau')}))
