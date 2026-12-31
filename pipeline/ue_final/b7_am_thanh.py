# -*- coding: utf-8 -*-
"""Nhóm 7: âm thanh. Đọc audio/audio.json và *.wav, ghi <gốc>/Audio (SoundWave, SA_NhanVat, SC_*). Không phụ thuộc nhóm nào.
Sóng, gió, lá, giọt: 2D, lặp, giữ chạy khi âm lượng 0. Còn lại: mono, có suy giảm theo khoảng cách. SoundWave.Volume lấy từ am_luong_goi_y.
Cả tệp này [CHUA THU] trong UE; tên thuộc tính đã đối chiếu header 5.9. Phát âm trong game cần thêm mã C++ (audio/_nguon/cpp_de_xuat)."""
import sys, os, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, dvk_bang as B
from dvk_ue import *

VER = 'a1'
N = Nhom('b7_am_thanh'); NGUON, DICH = B.GOC+'/audio', B.UE+'/Audio'
# Nghe rõ trong 6 m quanh nhân vật (camera cách 3 m), tắt dần thêm 25 m
SUY_GIAM = dict(trong_cm=600., tat_cm=2500.)
# nhóm -> (tài nguyên giới hạn, số tiếng cùng lúc). Chặn tiếng chồng khi khung hình giật; tiếng cũ nhất bị ngắt trong 0,03 s
GIOI_HAN = {'SC_Buoc': (('buoc_dat', 'buoc_da', 'buoc_co', 'buoc_go', 'buoc_lat'), 3), 'SC_Kiem': (('kiem_vut_nhe', 'kiem_vut_manh', 'kiem_chong', 'kiem_nhac'), 2), 'SC_Giap': (('giap_xich', 'vay'), 5), 'SC_Nhay': (('nhay_len', 'cham_dat'), 2)}

def tao(ten, lop, nha_may):
    p = DICH+'/'+ten; a = nap(p) or AT.create_asset(ten, DICH, lop, nha_may)
    if not isinstance(a, lop): raise RuntimeError('không tạo được '+p)
    return a
def suy_giam():
    a = tao('SA_NhanVat', unreal.SoundAttenuation, unreal.SoundAttenuationFactory()); s = a.get_editor_property('attenuation')
    dat(s, attenuate=True, spatialize=True, distance_algorithm=unreal.AttenuationDistanceModel.NATURAL_SOUND, attenuation_shape=unreal.AttenuationShape.SPHERE, attenuation_shape_extents=unreal.Vector(SUY_GIAM['trong_cm'], 0, 0), falloff_distance=SUY_GIAM['tat_cm'])
    a.set_editor_property('attenuation', s); EAL.save_loaded_asset(a, False); return a
def gioi_han():
    ra = {}
    for ten, (nhom, so) in GIOI_HAN.items():
        a = tao(ten, unreal.SoundConcurrency, unreal.SoundConcurrencyFactory()); s = a.get_editor_property('concurrency')
        dat(s, max_count=so, resolution_rule=unreal.MaxConcurrentResolutionRule.STOP_OLDEST, voice_steal_release_time=.03); a.set_editor_property('concurrency', s); EAL.save_loaded_asset(a, False); ra.update({n: a for n in nhom})
    return ra

def nhap_wav(m, sa, sc):
    ten, tep = m['ten'], NGUON+'/'+m['tep']; p = DICH+'/'+ten
    if not os.path.exists(tep): N.loi('thiếu tệp', tep); return
    with open(tep, 'rb') as f: sha = hashlib.sha256(f.read()).hexdigest()
    if sha != m['sha256']: N.loi(ten, 'WAV khác audio.json, chạy lại kiem_am.py rồi tao_su_kien.py'); return
    dau = '%s|%s|%s|%s|%s' % (VER, sha[:16], m['am_luong_goi_y'], m['lap'], sorted(SUY_GIAM.items()))
    if con_moi(p, dau): N.bc['giu'] += 1; return
    # Chỉ định SoundFactory để không đi qua Interchange (AssetTools.cpp: có factory thì bỏ Interchange)
    t = unreal.AssetImportTask(); dat(t, filename=tep, destination_path=DICH, destination_name=ten, automated=True, replace_existing=True, save=False, factory=unreal.SoundFactory()); AT.import_asset_tasks([t])
    w = nap(p)
    if not isinstance(w, unreal.SoundWave): N.loi('không nhập được', tep); return
    dat(w, looping=m['lap'], volume=float(m['am_luong_goi_y']))
    if m['lap']: dat(w, attenuation_settings=None, virtualization_mode=unreal.VirtualizationMode.SEEK_RESTART if m['nhom'] in ('lua_chau', 'ruoi') else unreal.VirtualizationMode.PLAY_WHEN_SILENT)      # hai chục chậu lửa: ngoài tầm nghe thì nhả kênh      # âm lượng về 0 rồi lên lại không quay về đầu tệp
    else:
        dat(w, attenuation_settings=sa); c = sc.get(m['nhom'])
        if c: s = w.get_editor_property('concurrency_set'); s.clear(); s.add(c); w.set_editor_property('concurrency_set', s)
        else: N.canh(ten, 'nhóm', m['nhom'], 'không có giới hạn chồng tiếng')
    sai = []
    if w.get_editor_property('looping') != m['lap']: sai.append('looping')
    if abs(w.get_editor_property('volume')-m['am_luong_goi_y']) > 1e-3: sai.append('volume')
    if w.get_editor_property('num_channels') != m['kenh']: sai.append('num_channels %s' % w.get_editor_property('num_channels'))
    d = w.get_editor_property('duration')
    if abs(d-m['thoi_luong_s']) > .01: sai.append('duration %.3f, cần %.3f' % (d, m['thoi_luong_s']))
    if sai: N.loi(ten, 'đọc lại không đúng:', sai); return
    EAL.set_metadata_tag(w, 'DVKNguon', m['nguon']+'; '+m['nguon_chi_tiet']); dong_dau(w, dau); N.bc['moi'].append(p); N.log('âm', ten, m['nhom'], 'lặp' if m['lap'] else '', 'vol', m['am_luong_goi_y'])

def chinh():
    A = B.doc_json(NGUON+'/audio.json')['am']+B.doc_json(NGUON+'/lang/am_lang.json')['am']; sa, sc = suy_giam(), gioi_han()
    for m in A: nhap_wav(m, sa, sc)
    co = {m['tep'] for m in A}; la = [f for f in sorted(os.listdir(NGUON)) if f.lower().endswith('.wav') and f not in co]
    if la: N.canh('WAV không có trong audio.json, không nhập:', la)
    # Số tệp phải đủ cho mọi nhóm mà events.json gọi
    nhom = {m['nhom'] for m in A}; can = {e['nhom'] for e in B.doc_json(NGUON+'/events.json')['su_kien']}-{'buoc'}
    if can-nhom: N.loi('events.json gọi nhóm chưa có âm:', sorted(can-nhom))
    N.bc['tong'] = len(A)
N.chay(chinh)
