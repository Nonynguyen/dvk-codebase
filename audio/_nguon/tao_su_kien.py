# -*- coding: utf-8 -*-
"""Ghi events.json (clip, giây, nhóm âm) và mục 'vung' trong audio.json (trọng số nền ở 18 điểm tuyến).
Số có sẵn lấy từ anim_info.json; phần thiếu suy từ do_clip.json (do_clip.py đo từ FBX) và ghi uoc_luong=true. Chạy sau kiem_am.py.
Bản FBX và anim_info chọn theo chon_clip.py. Clip mới hoặc đổi thì chạy lại do_clip.py trước; FBX đổi sau khi đo là báo lỗi."""
import os, sys, json, csv, re
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
RA = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GOC = os.path.dirname(RA); J = lambda f: json.load(open(f, encoding='utf-8-sig'))
DAY = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, DAY); from chon_clip import chon, sha
TEP, I, MOI = chon(); D = J(DAY+'/do_clip.json'); loi = []
CHUOI = sorted((k for k in I if re.fullmatch(r'AS_(Combo|Light)\d+', k)), key=lambda k: (k[:8], int(k[8:])))
for k in list(I):      # sha256 trong anim_info là của bản trước khi thêm xương phụ nên không dùng để so
    f = TEP.get(k)
    if k not in D or not f: loi.append((k, 'chưa có FBX' if not f else 'chưa đo, chạy lại do_clip.py')); I.pop(k)
    elif sha(f) != D[k]['sha256']: loi.append((k, 'FBX đã đổi sau khi đo, chạy lại do_clip.py'))
    elif D[k]['khung'] != I[k]['dai_khung']: loi.append((k, 'FBX dài %d khung, anim_info ghi %s' % (D[k]['khung'], I[k]['dai_khung'])))
CHUOI = [k for k in CHUOI if k in I]
# Giây từ đầu tệp WAV tới lúc âm mạnh nhất; tiếng phải phát sớm chừng đó. Đặt trong tao_am.py (vut, nhac_kiem); váy lấy trung bình đo được.
SOM = dict(kiem_vut_nhe=.120, kiem_vut_manh=.170, kiem_nhac=.140, vay=.200)
sk = []
def them(clip, khung, nhom, vol, nguon, uoc, lop='than', gc=''):
    g = khung/30; sk.append(dict(clip=clip, giay=round(g, 4), nhom=nhom, khung=round(khung, 2), phat_luc_s=round(g-SOM.get(nhom, 0), 4), am_luong=round(vol, 2), lop=lop, uoc_luong=uoc, nguon=nguon, ghi_chu=gc))
def dat_chan(clip):
    """Lúc mũi bàn chân hạ về sát đất (xương ball về dưới 2,4 cm; đứng yên là 2,0) sau khi đã nhấc trên 3 cm. Trả (khung, chân, độ nhấc cm)."""
    ra = []
    for c in 'lr':
        z = np.array(D[clip]['vi_tri_cm']['ball_'+c])[:, 2]; cao = z[0]
        for i in range(1, z.size):
            cao = max(cao, z[i])
            if z[i] < 2.4 <= z[i-1] and z[i:i+4].max() < 3:      # phải nằm yên 1,5 khung; thấp hơn nữa là chạm hụt giữa bước
                if cao > 3: ra.append(((i-1+(z[i-1]-2.4)/(z[i-1]-z[i]))/2, c, cao-2))
                cao = 0
    return sorted(ra)
CH = dict(l='trái', r='phải'); DO = 'đo từ FBX (xương ball)'; TT = 'anim_info.json'
for clip, vol, giap, vay in (('AS_Walk', .8, .45, .5), ('AS_Run', 1., .8, .8)):
    n = I[clip]['notify_buoc_chan']; N = I[clip]['dai_khung']
    for k in ('trai', 'phai'):
        them(clip, n[k], 'buoc', vol, TT+' notify_buoc_chan', False, 'chan', 'chân '+('trái' if k == 'trai' else 'phải')); them(clip, n[k]+1, 'giap_xich', giap, 'đặt 1 khung sau bước chân', True, 'chan'); them(clip, n[k]+N/4, 'vay', vay, 'giữa hai bước', True, 'chan')
them('AS_WalkToIdle', 0, 'buoc', .6, TT+' bat_dau_tu (chân trái chạm đất)', False, 'chan', 'chân trái; bỏ nếu bước trước cách dưới 0,15 s')
bo = {}
for clip in I:
    if clip in ('AS_Walk', 'AS_Run', 'AS_Idle', 'AS_IdlePlant'): continue
    for kh, c, cao in dat_chan(clip):
        gc = 'chân %s, nhấc %.1f cm' % (CH[c], cao); cd = I[clip].get('khung_cham_dat')
        if clip == 'AS_WalkToIdle' and kh < 8: bo.setdefault(clip, []).append((round(kh, 1), 'cùng bước với khung 0')); continue
        if cd and abs(kh-cd) < 2: bo.setdefault(clip, []).append((round(kh, 1), 'đã có cham_dat')); continue
        them(clip, kh, 'buoc', np.clip(.25+cao/16, .25, .8), DO, True, 'chan', gc)
        if cao > 4: them(clip, kh+1, 'giap_xich', .4, 'đặt 1 khung sau bước chân', True, 'chan')
them('AS_IdleToWalk', 9, 'vay', .4, 'lúc đưa chân phải', True)
for clip, nh, g, v in (('AS_Slash', 'kiem_vut_nhe', .7, .7), ('AS_SlashMove', 'kiem_vut_nhe', .7, .7), ('AS_SlashHeavy', 'kiem_vut_manh', .9, .9)):
    k = I[clip]['notify_luoi_nhanh_nhat_khung']; them(clip, k, nh, 1, TT+' notify_luoi_nhanh_nhat_khung', False, gc='đúng một tiếng cho một đòn; ngắt trước notify thì tắt'); a, b = I[clip]['cua_so_chem_khung']
    them(clip, b+1, 'giap_xich', g, 'ngay sau cua_so_chem_khung, lúc tay hãm', True); them(clip, a, 'vay', v, 'đầu cua_so_chem_khung', True)
def nhat(clip):
    """Các nhát của một đòn: notify trong anim_info (số hoặc danh sách). Nhát khác thấy trên đường mũi kiếm (đỉnh trên 22 m/s, trên nửa đỉnh lớn nhất, cách nhát đã có trên 0,2 s) thêm vào, ghi ước lượng."""
    n = I[clip].get('notify_luoi_nhanh_nhat_s'); ra = [(float(x)*30, False) for x in (n if isinstance(n, list) else [n]) if x is not None]
    if clip.startswith('AS_Light'): return sorted(ra)      # lúc giơ kiếm cũng nhanh nhưng không phải nhát chém
    v = np.linalg.norm(np.diff(np.array(D[clip]['vi_tri_cm']['mui_kiem']), axis=0), axis=1)*.6; v = np.convolve(v, [.25, .5, .25], 'same')
    for i in sorted(range(1, v.size-1), key=lambda i: -v[i]):
        if v[i] >= max(v[i-1], v[i+1]) and v[i] > max(22, v.max()/2) and all(abs((i+.5)/2-k) > 6 for k, _ in ra): ra.append(((i+.5)/2, True))
    return sorted(ra)
VUT_MANH = (2, 4, 5)      # đòn 2 là cú đâm, chủ dự án muốn có lực
for clip in CHUOI:
    so = int(clip[8:]); nhe = clip.startswith('AS_Light'); manh = so in ((3, 4) if nhe else VUT_MANH); ds = nhat(clip); N = I[clip]['dai_khung']; kn = I[clip].get('khung_noi') or N
    if not ds: loi.append((clip, 'không có nhát nào'))
    for k, uoc in ds:
        them(clip, k, 'kiem_vut_manh' if manh else 'kiem_vut_nhe', 1, 'đỉnh tốc độ mũi kiếm đo từ FBX' if uoc else TT+' notify_luoi_nhanh_nhat_s', uoc, gc='nhát %d/%d của đòn %d%s' % (ds.index((k, uoc))+1, len(ds), so, '; đâm thẳng, vút mạnh theo chủ dự án' if so == 2 and not nhe else ''))
        them(clip, min(k+3, kn-1 if kn-1 > k else N), 'giap_xich', .9 if manh else .7, 'tối đa 3 khung sau nhát và trước khung_noi, lúc tay hãm', True); them(clip, max(k-2, 0), 'vay', .9 if manh else .7, '2 khung trước nhát', True)
    for q, g in (('khung_roi_dat', 'nhay_len'), ('khung_cham_dat', 'cham_dat')):
        if isinstance(I[clip].get(q), (int, float)): them(clip, I[clip][q], g, .75, TT+' '+q, False, 'chan', 'WAV đã có giáp')
for clip, v in (('AS_SlashHeavy', .75), ('AS_Jump', 1.)):
    them(clip, I[clip]['khung_roi_dat'], 'nhay_len', v, TT+' khung_roi_dat', False, 'chan', 'WAV đã có giáp và váy'); them(clip, I[clip]['khung_cham_dat'], 'cham_dat', v, TT+' khung_cham_dat', False, 'chan', 'WAV đã có giáp')
them('AS_IdleToPlant', I['AS_IdleToPlant']['kiem_cham_dat_khung'], 'kiem_chong', 1, TT+' kiem_cham_dat_khung', False); them('AS_PlantToIdle', I['AS_PlantToIdle']['kiem_roi_dat_khung'], 'kiem_nhac', 1, TT+' kiem_roi_dat_khung', False)
for c in ('AS_IdleToPlant', 'AS_PlantToIdle'): them(c, 9 if c == 'AS_IdleToPlant' else 21, 'giap_xich', .3, 'mũi kiếm đang nhanh nhất (đo từ FBX)', True)
sk = [e for e in sk if not (e['nhom'] == 'giap_xich' and 'sau bước chân' in e['nguon'] and any(q is not e and q['clip'] == e['clip'] and q['nhom'] == 'giap_xich' and q['am_luong'] > e['am_luong'] and abs(q['giay']-e['giay']) < .12 for q in sk))]      # đã có tiếng giáp mạnh hơn ngay đó
sk.sort(key=lambda e: (list(I).index(e['clip']), e['giay']))
for e in sk:
    N = I[e['clip']]['dai_khung']/30
    if not 0 <= e['giay'] <= N: loi.append(('ngoài clip', e))
    if e['phat_luc_s'] < 0:
        if I[e['clip']]['lap']: e['phat_luc_s'] = round(e['phat_luc_s']+N, 4)
        else: e['tre_s'] = round(-e['phat_luc_s'], 4); e['phat_luc_s'] = 0.; (loi if e['nhom'].startswith('kiem') and e['tre_s'] > .05 else []).append(('phát từ đầu clip vẫn trễ', e['clip'], e['nhom'], e['tre_s']))
    kn = I[e['clip']].get('khung_noi')
    if isinstance(kn, (int, float)): e['sau_khung_noi'] = bool(e['phat_luc_s'] >= kn/30)
mui = {c: np.array(D[c]['vi_tri_cm']['mui_kiem']) for c in D}; ks = {}
for c in ['AS_Slash', 'AS_SlashMove', 'AS_SlashHeavy']+CHUOI: v = np.linalg.norm(np.diff(mui[c], axis=0), axis=1)*.6; ks[c] = dict(mui_nhanh_nhat_khung=round((v.argmax()+.5)/2, 2), m_s=round(float(v.max()), 1), notify_khung=I[c].get('notify_luoi_nhanh_nhat_khung'))
z = mui['AS_IdleToPlant'][:, 2]; ks['AS_IdleToPlant'] = dict(mui_duoi_1cm_khung=float(np.argmax(z < 1)/2), anim_info=I['AS_IdleToPlant']['kiem_cham_dat_khung']); z = mui['AS_PlantToIdle'][:, 2]; ks['AS_PlantToIdle'] = dict(mui_tren_1cm_khung=float(np.argmax(z > 1)/2), anim_info=I['AS_PlantToIdle']['kiem_roi_dat_khung'])
for c in ('AS_Jump', 'AS_SlashHeavy'):
    s = np.minimum(np.array(D[c]['vi_tri_cm']['ball_l'])[:, 2], np.array(D[c]['vi_tri_cm']['ball_r'])[:, 2]); k = np.flatnonzero(s > 6); k = k[:np.argmax(np.diff(np.r_[k, 10**6]) > 1)+1]; ks[c+' cả hai chân cao trên 6 cm'] = dict(do=[float(k[0]/2), float((k[-1]+1)/2)], anim_info=[I[c]['khung_roi_dat'], I[c]['khung_cham_dat']])
json.dump(dict(_doc=['giay: lúc sự kiện xảy ra trong clip ở play rate 1 (30 khung/giây). phat_luc_s: lúc phải gọi phát để đỉnh âm rơi đúng giay.', 'Trong game mọi mốc còn được gọi sớm thêm 0,03 s (Lead trong DVKAudio.cpp), bước đi và chạy đếm sớm 0,06 pha (Early trong DVKAnimInstance.cpp): đo ngày 24-12 ở 30 khung/giây, xem kit/reports/A22/02.', 'nhom khớp audio.json; riêng "buoc" chọn buoc_dat, buoc_da hoặc buoc_co theo mặt nền dưới chân.', 'am_luong nhân thêm vào SoundWave.Volume. lop="chan": bỏ qua khi clip chỉ phủ thân trên (AS_SlashMove lúc đang đi hoặc chạy).', 'uoc_luong=true: anim_info không có số này, suy từ dữ liệu clip.', 'AS_Idle và AS_IdlePlant không có sự kiện. AS_IdleToWalk khung 18 là AS_Walk khung 14, để AS_Walk phát.', 'sau_khung_noi=true: chỉ phát khi đòn không bị nối sớm. Game tự bỏ vì montage của đòn kế thay montage cũ ở khung_noi.'], fps=30, som_s=SOM, doi_chieu=ks, su_kien=sk), open(RA+'/events.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---- trọng số nền theo tuyến
h = J(GOC+'/models/moi-truong/bo-tri/heightfield.json'); Z = np.array(h['z'], float).reshape(h['ny'], h['nx']); iy, ix = np.nonzero(Z < 0); bien = np.stack([h['origin_x']+ix*h['step'], h['origin_y']+iy*h['step']], 1); cay = np.array([(p['x'], p['y']) for p in J(GOC+'/models/moi-truong/bo-tri/placements_island.json') if p['asset'].startswith('SM_Tree_')], float)
em = lambda x: (lambda t: t*t*(3-2*t))(np.clip(x, 0, 1)); vung = []
for r in csv.DictReader(open(GOC+'/kit/reference/route.csv', encoding='utf-8-sig')):
    p = np.array([float(r['ue_x_cm']), float(r['ue_y_cm'])]); db = np.linalg.norm(bien-p, axis=1).min()/100; nc = int((np.linalg.norm(cay-p, axis=1) < 2200).sum()); s = float(em(1.1-db/110)); rung = float(em(nc/16)); trong = 1-rung
    nen = 'co' if rung < .5 else 'dat'
    if db < 28: nen = 'da'
    vung.append(dict(id=r['id'], x=p[0], y=p[1], cach_bien_m=round(db), cay_trong_22m=nc, song=round(.08+.92*s, 2), gio=round(.30+.70*trong, 2), la=round(.06+.94*rung, 2), giot=round(.35+.65*rung, 2), nen=nen))
for v in vung:
    if v['id'] in ('P17', 'P18'): v['nen'] = 'da'
a = J(RA+'/audio.json'); a['vung'] = dict(_doc='Trọng số 0..1 của bốn nền ở 18 điểm tuyến, tính từ heightfield.json (khoảng cách tới ô thấp hơn mặt nước) và placements_island.json (số cây trong 22 m). Game nội suy theo nghịch đảo khoảng cách bậc 4. nen: không còn dùng từ lần 02; mặt nền tra ở DVKGroundMap.inl, nướng từ màu đỉnh địa hình bằng tao_mat_dat.py.', diem=vung); json.dump(a, open(RA+'/audio.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# ---- bảng C++ cho đề xuất gắn vào game, cùng số với events.json
nh = {}
for m in a['am']: nh.setdefault(m['nhom'], []).append(m['ten'])
with open(os.path.dirname(os.path.abspath(__file__))+'/cpp_de_xuat/DVKAudioTable.inl', 'w', encoding='utf-8', newline='\n') as f:
    f.write('// Sinh bởi audio/_nguon/tao_su_kien.py từ events.json và audio.json. Đừng sửa tay.\n#define DVK_AUDIO_NAMES \\\n'+' \\\n'.join('\t{ TEXT("%s"), TEXT("%s") },' % (m['nhom'], m['ten']) for m in J(RA+'/lang/am_lang.json')['am'] if m['nhom'] in ('buoc_go', 'buoc_lat'))+' \\\n'+' \\\n'.join('\t{ TEXT("%s"), TEXT("%s") },' % (g, t) for g, l in nh.items() for t in l)+'\n\n')
    f.write('// clip, nhóm, lúc gọi phát (s), lúc âm mạnh nhất (s), âm lượng, chỉ khi cả chân theo clip\nstatic const FDVKCue GDVKCues[] = {\n'+''.join('\t{ TEXT("%s"), TEXT("%s"), %.4ff, %.4ff, %.2ff, %s },\n' % (e['clip'], e['nhom'], e['phat_luc_s'], e['giay'], e['am_luong'], 'true' if e['lop'] == 'chan' else 'false') for e in sk if e['clip'] not in ('AS_Walk', 'AS_Run'))+'};\n\n')
    f.write('// x, y (cm), sóng, gió, lá, giọt, nền mặc định\nstatic const FDVKZone GDVKZones[] = {\n'+''.join('\t{ %.0f.f, %.0f.f, { %.2ff, %.2ff, %.2ff, %.2ff }, TEXT("buoc_%s") }, // %s\n' % (v['x'], v['y'], v['song'], v['gio'], v['la'], v['giot'], v['nen'], v['id']) for v in vung)+'};\n')
for e in sk: print('%-15s %6.3f phát %6.3f %-14s x%.2f %-5s %s %s | %s' % (e['clip'], e['giay'], e['phat_luc_s'], e['nhom'], e['am_luong'], e['lop'], 'UL' if e['uoc_luong'] else '  ', e['nguon'], e['ghi_chu']))
print('lấy từ dot:', MOI, 'bỏ', bo); print(json.dumps(ks, ensure_ascii=False)); print('LOI', loi); print(*['%(id)s biển %(cach_bien_m)4d m cây %(cay_trong_22m)3d | sóng %(song).2f gió %(gio).2f lá %(la).2f giọt %(giot).2f %(nen)s' % v for v in vung], sep='\n')
