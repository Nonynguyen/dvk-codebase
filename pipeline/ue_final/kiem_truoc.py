# -*- coding: utf-8 -*-
"""Kiểm nguồn trước khi nhập UE. Python thường có numpy, pillow; KHÔNG cần UE.
    python kiem_truoc.py            đầy đủ
    python kiem_truoc.py --nhanh    bỏ phần đọc màu đỉnh và điểm ảnh
Thoát 0 khi không có LOI, 1 khi có. Kết quả: ket_qua/kiem_truoc.txt và .json"""
import sys; sys.dont_write_bytecode = True
import os, re, glob, json, math, traceback, datetime
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
import dvk_bang as B, dvk_fbx
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
NHANH = '--nhanh' in sys.argv
RA = []; LOI, CB = [], []
def in_(*a): s = ' '.join(str(x) for x in a); RA.append(s); print(s, flush=True)
def dat(s): in_('  DAT  ', s)
def loi(s): LOI.append(s); in_('  LOI  ', s)
def canh(s): CB.append(s); in_('  CANH ', s)
def muc(s): in_('\n== '+s)
def rel(f): return f.replace(B.GOC+'/', '')
FBX = {}
def fbx(f):
    if f not in FBX: FBX[f] = dvk_fbx.tom_tat(f, not NHANH)
    return FBX[f]
def doc(f):
    with open(f, encoding='utf-8-sig', errors='replace') as h: return h.read()

def k_script():
    muc('Cú pháp script (biên dịch trong bộ nhớ, không ghi tệp)'); n = 0
    for f in sorted(glob.glob(B.THU_MUC+'/*.py')):
        try: compile(doc(f), f, 'exec'); n += 1
        except SyntaxError as e: loi('%s: %s' % (os.path.basename(f), e))
    dat('%d tệp .py biên dịch được, Python %s' % (n, sys.version.split()[0]))

def k_json():
    muc('JSON'); can = [B.THU_MUC+'/cau_hinh.json', B.BO_TRI+'/heightfield.json', B.GOC+'/'+B.CH['nhan_vat']['anim_info'], B.GOC+'/'+B.CH['nhan_vat']['phu_kien']]+sorted(glob.glob(B.BO_TRI+'/placements_*.json')); n = 0
    for f in can:
        try: B.doc_json(f); n += 1
        except Exception as e: loi('%s: %s' % (rel(f), e))
    ten = {os.path.basename(f) for f in can}
    for x in ('castle', 'island', 'grass', 'weapons'):
        if 'placements_%s.json' % x not in ten: loi('thiếu models/moi-truong/bo-tri/placements_%s.json' % x)
    dat('%d/%d tệp JSON đọc được' % (n, len(can)))
    h = B.doc_json(B.BO_TRI+'/heightfield.json')
    if len(h['z']) != h['nx']*h['ny']: loi('heightfield: %d điểm, cần %d' % (len(h['z']), h['nx']*h['ny']))
    if any(not math.isfinite(z) for z in h['z']): loi('heightfield có giá trị không hữu hạn')

def k_ready():
    muc('READY và mốc thời gian')
    for g in ('Castle', 'Island', 'Weapons', 'Hair', 'Sword'):
        d = B.thu_fbx(g); r = d+'/READY.txt'
        if not os.path.exists(r): loi('chưa có %s' % rel(r)); continue
        moi = [os.path.basename(f) for f in glob.glob(d+'/SM_*.fbx') if os.path.getmtime(f) > os.path.getmtime(r)+60]
        if moi: canh('%s: %d FBX mới hơn READY.txt (%s), có thể track đang xuất lại' % (g, len(moi), ', '.join(sorted(moi)[:4])))
    d = B.nhan_vat()['thu_muc']; rs = glob.glob(d+'/READY*.txt')
    if not rs: loi('chưa có READY trong %s' % rel(d))
    elif any('THU' in os.path.basename(r) for r in rs): canh('đang trỏ vào bản THỬ của nhân vật: %s' % rel(d))
    r = doc(B.GOC+'/anims/kiem/fbx/goc/READY.txt') if os.path.exists(B.GOC+'/anims/kiem/fbx/goc/READY.txt') else ''
    if re.search('CHUA khop bo', r, re.I): canh('anims/kiem/fbx/goc/READY.txt ghi clip v3 CHƯA khớp bộ; script không dùng thư mục clip này, chỉ đọc anim_info.json')
    gan = [rel(f) for f in glob.glob(B.GOC+'/models/*/[ft]*/**/*', recursive=True)+glob.glob(B.GOC+'/anims/kiem/fbx/**/*', recursive=True) if os.path.isfile(f) and datetime.datetime.now().timestamp()-os.path.getmtime(f) < 600 and '/Test' not in f.replace('\\', '/')]
    if gan: canh('%d tệp trong Export vừa đổi trong 10 phút qua, ví dụ %s' % (len(gan), ', '.join(gan[:3])))
    dat('đã đối chiếu READY của 5 nhóm lưới và nhân vật')

TX = {}
def k_texture():
    muc('Texture'); ds = B.ds_texture(); C = B.CH['texture']; dung = Counter(); dem = 0
    trung = [n for n, c in Counter(t['ten'] for t in ds).items() if c > 1]
    if trung: loi('tên texture trùng giữa các nhóm: %s' % trung)
    for t in ds:
        try:
            with Image.open(t['tep']) as im: im.load(); TX[t['ten']] = dict(size=im.size, mode=im.mode, a=im.getchannel('A').resize((256, 256)).getextrema() if im.mode == 'RGBA' else None)
        except Exception as e: loi('%s: không đọc được, %s' % (rel(t['tep']), e)); continue
        if not t['loai']: canh('%s: hậu tố lạ, sẽ bị bỏ qua' % t['ten'])
        w = B.theo_tien_to(C['co_rieng'], t['bo'], C['co_mac_dinh']); s = TX[t['ten']]['size']
        if s != (w, w): loi('%s: %dx%d, cần %d' % (t['ten'], s[0], s[1], w))
        else: dem += 1
        if s[0] & (s[0]-1) or s[1] & (s[1]-1): loi('%s: cạnh không phải lũy thừa 2' % t['ten'])
    dat('%d/%d texture đúng cỡ khai trong cau_hinh.json; %s' % (dem, len(ds), dict(Counter('%d' % v['size'][0] for v in TX.values()))))
    can = set()
    for mi, (goc, tx, so, tc) in B.tat_ca_mi().items():
        for p, n in tx.items():
            can.add(n)
            if n not in TX: loi('%s cần %s nhưng không có tệp' % (mi, n))
    co_alpha = {tx['BC'] for g, tx, _, _ in B.tat_ca_mi().values() if g in ('M_Foliage', 'M_Hair')} | {n for g, tx, _, _ in B.tat_ca_mi().values() if g in ('M_Ground', 'M_NatureRock', 'M_NatureBark', 'M_Castle') for p, n in tx.items() if p.endswith('BC') and n in ('T_Rock_BC', 'T_Moss_BC', 'T_Bark_BC', 'T_Mud_BC') or g == 'M_Ground' and p.endswith('BC')}
    for n in sorted(co_alpha):
        v = TX.get(n)
        if v and not v['a']: loi('%s cần kênh alpha (độ trong hoặc độ cao) mà ảnh là %s' % (n, v['mode']))
        elif v and v['a'][0] == v['a'][1]: loi('%s: alpha phẳng %s' % (n, v['a']))
    dat('%d texture được vật liệu dùng, %d texture cần alpha' % (len(can), len(co_alpha)))
    thua = sorted(set(TX)-can)
    if thua: in_('  ghi   nhập nhưng chưa vật liệu nào dùng: %s' % ', '.join(thua))

def k_luoi():
    muc('Lưới tĩnh, slot, LOD, màu đỉnh, UCX'); ds = B.ds_luoi(); nh = Counter(); mi = B.tat_ca_mi(); khong_col = []
    for m in ds:
        nh[m['nhom']] += 1; truoc = None
        for i, f in enumerate(m['lod']):
            try: r = fbx(f)
            except Exception as e: loi('%s: không đọc được FBX, %s' % (rel(f), e)); continue
            if len(r['mesh']) != 1: canh('%s có %d lưới trong một tệp (sẽ gộp)' % (rel(f), len(r['mesh'])))
            tg = sum(x['tam_giac'] for x in r['mesh']); slot = [B.slot_sach(x['slot'][j]) for x in r['mesh'] for j in x['slot_dung'] if j < len(x['slot'])]
            if not tg: loi('%s: không có tam giác' % rel(f))
            for s in slot:
                k = B.mi_cho_slot(m['nhom'], m['ten'], s)
                if not k: loi('%s: slot "%s" chưa có trong bảng' % (m['ten'], s))
                elif k not in mi: loi('%s: slot "%s" trỏ tới %s không tồn tại' % (m['ten'], s, k))
            if truoc:
                if tg >= truoc[0]: loi('%s: LOD%d có %d tam giác, không nhỏ hơn LOD%d (%d)' % (m['ten'], i, tg, i-1, truoc[0]))
                if not set(slot) <= set(truoc[1]): loi('%s: LOD%d có slot %s không có ở LOD trước %s' % (m['ten'], i, slot, truoc[1]))
                elif slot != [s for s in truoc[1] if s in slot]: canh('%s: LOD%d thứ tự slot %s khác LOD trước %s' % (m['ten'], i, slot, truoc[1]))
            truoc = (tg, slot)
            for x in r['mesh']:
                if not x['phap_tuyen']: loi('%s: FBX không có pháp tuyến' % rel(f))
                if not x['so_mau'] and m['nhom'] not in ('Sword', 'Accessories'): loi('%s: thiếu màu đỉnh' % rel(f))
                if m['dia_hinh'] and x['so_uv'] < 2: loi('%s: thiếu UV1 (nước, biến thiên)' % rel(f))
                if not x['so_uv']: canh('%s: không có UV' % rel(f))
        if m['lod_m'] and len(m['lod'])-1 != len(m['lod_m']): canh('%s: %d LOD thêm, cấu hình có %d khoảng cách' % (m['ten'], len(m['lod'])-1, len(m['lod_m'])))
        if len(m['lod']) > 1 and not m['lod_m']: loi('%s có LOD nhưng cau_hinh.json chưa có khoảng cách' % m['ten'])
    dat('%d Static Mesh (%s), %d tệp FBX kể cả LOD; %d bật Nanite' % (len(ds), ', '.join('%s %d' % x for x in nh.items()), sum(len(m['lod']) for m in ds), sum(m['nanite'] for m in ds)))
    mocoi = [os.path.basename(f) for g in ('Castle', 'Island', 'Weapons', 'Sword', 'Hair') for f in glob.glob(B.thu_fbx(g)+'/*_LOD*.fbx') if f.replace('\\', '/') not in {x for m in ds for x in m['lod']}]
    if mocoi: loi('LOD không có tệp gốc hoặc đứt số: %s' % mocoi)

def k_ready_slot():
    muc('Slot trong READY khớp bảng')
    for g in ('Castle', 'Island', 'Weapons', 'Hair', 'Sword'):
        t = doc(B.thu_fbx(g)+'/READY.txt'); bang = set(B.SLOT[g]); that = {B.slot_sach(x['slot'][j]) for m in B.ds_luoi() if m['nhom'] == g for f in m['lod'] if f in FBX for x in FBX[f]['mesh'] for j in x['slot_dung'] if j < len(x['slot'])}
        ready = set(re.findall(r'\bM_[A-Z]\w+', t)) - {'M_Stone', 'M_StoneDark', 'M_Moss'} if g == 'Castle' else set(re.findall(r'\bM_[A-Z]\w+', t))
        ready |= {s for s in bang if not s.startswith('M_') and re.search(r'\b%s\b' % s, t)}
        a, b, c = ready-bang, bang-ready, that ^ bang
        if a: loi('%s: READY nhắc slot %s, bảng không có' % (g, sorted(a)))
        if b: loi('%s: bảng có slot %s, READY không nhắc' % (g, sorted(b)))
        if c: loi('%s: slot thật trong FBX khác bảng ở %s' % (g, sorted(c)))
        if not (a or b or c): dat('%s: %s khớp giữa READY, FBX và bảng' % (g, ', '.join(sorted(bang))))
    for g in ('Castle', 'Island', 'Weapons', 'Hair', 'Sword'):
        for n in sorted(set(re.findall(r'\bT_[A-Z]\w*?_(?:BC|N|ORM|Mask|SSS)\b', doc(B.thu_fbx(g)+'/READY.txt')))):
            if n not in TX: loi('%s/READY nhắc %s, không có tệp' % (g, n))

def k_nhan_vat():
    muc('Nhân vật và clip'); nv = B.nhan_vat(); I = B.anim_info(); C = B.CH['nhan_vat']
    if not os.path.exists(nv['sk']): loi('thiếu %s' % rel(nv['sk'])); return
    r = fbx(nv['sk']); slot = [B.slot_sach(x['slot'][j]) for x in r['mesh'] for j in x['slot_dung'] if j < len(x['slot'])]; xs = set(r['xuong'])
    la = [s for s in slot if not B.mi_cho_slot('Character', 'SK_NuHiepSi', s)]; thieu = [s for s in B.SLOT['Character'] if s not in slot and 'M_'+s not in slot]
    if la: loi('SK: slot lạ %s' % la)
    if thieu: loi('SK: thiếu slot %s' % thieu)
    z0, z1 = min(x['min'][2] for x in r['mesh']), max(x['max'][2] for x in r['mesh']); lo, hi = C['cao_cm']
    if not lo <= z1-z0 <= hi: loi('SK cao %.1f cm, cần %s-%s' % (z1-z0, lo, hi))
    t = [x for x in C['xuong_retarget_animation']+['head', 'hand_l'] if x not in xs]
    if t: loi('SK thiếu xương %s' % t)
    dat('SK %s: %d tam giác, %d xương, cao %.1f cm, slot %s' % (rel(nv['sk']), sum(x['tam_giac'] for x in r['mesh']), len(xs), z1-z0, slot))
    in_('  ghi   anim_info.json: bộ "%s", %d clip' % (I.get('bo', '?'), len(I['clip'])))
    A = B.CH['anim']
    for k in ('dung', 'di', 'chay', 'chem'):
        if A[k] not in nv['clip']: loi('thiếu clip %s trong %s/Anim' % (A[k], rel(nv['thu_muc'])))
    if A['chem_khi_di'] not in nv['clip']: canh('chưa có clip %s ở bộ này: chém khi đang đi vẫn dùng %s' % (A['chem_khi_di'], A['chem']))
    ok = 0
    for n, f in nv['clip'].items():
        c = fbx(f); x2 = set(c['xuong']); i = I['clip'].get(n)
        if x2-xs: loi('%s có xương không có trong SK: %s' % (n, sorted(x2-xs)[:5]))
        if xs-x2: loi('%s thiếu %d xương của SK (%s ...): clip 74 xương gốc?' % (n, len(xs-x2), ', '.join(sorted(xs-x2)[:3])))
        g = c['clip']['giay']
        if not i: canh('%s không có trong anim_info.json' % n); continue
        if abs(g-i['dai_s']) > C['lech_giay_clip']: loi('%s dài %.3f s, anim_info ghi %.3f s: clip và anim_info không cùng bộ' % (n, g, i['dai_s']))
        else: ok += 1
    dat('%d/%d clip dài đúng như anim_info.json: %s' % (ok, len(nv['clip']), ', '.join(nv['clip'])))
    for n in I['clip']:
        if n not in nv['clip']: canh('anim_info có %s, thư mục clip không có' % n)
    v = B.van_toc()
    for x in v['loi']: loi(x)
    if 'chay_rate' in v: dat('đi %g cm/s, play rate %.4f; chạy %g cm/s, clip %g cm/s, play rate %.4f; đỉnh chém %s s' % (v['di'], v['di_rate'], v['chay'], v['chay_clip'], v['chay_rate'], v['chem_dinh_s']))
    for a in B.phu_kien()[0]:
        if not os.path.exists(a['tep']): loi('thiếu phụ kiện %s' % rel(a['tep']))
        if a['xuong'] not in xs: loi('phụ kiện %s gắn xương %s không có' % (a['mesh'], a['xuong']))
    in_('  ghi   phụ kiện (%s) vẫn là bản mock, chưa có bản hoàn thiện' % ', '.join(a['mesh'] for a in B.phu_kien()[0]))

def k_canh():
    muc('placements'); L = {m['ten']: m for m in B.ds_luoi()}; H = B.DoCao(); tong = 0; SO = ('x', 'y', 'yaw', 'pitch', 'roll')
    for trk, ds in B.ds_dat().items():
        dem = Counter(p.get('asset') for p in ds); tong += len(ds); khoa = Counter()
        for n, c in dem.items():
            if n not in L: loi('%s: %s (%d vật) không có FBX' % (trk, n, c))
        xau = ngoai = 0; ho = []; kucx = Counter()
        for p in ds:
            s = B.bo_ba(p.get('scale', 1)); so = [p.get(k, 0) for k in SO]+s
            if any(not isinstance(v, (int, float)) or not math.isfinite(v) for v in so) or 'x' not in p or 'y' not in p or min(s) <= 0: xau += 1; continue
            if max(abs(p['x']), abs(p['y'])) > 30000: ngoai += 1
            khoa[(p['asset'], round(p['x'], 1), round(p['y'], 1), round(p.get('z') or 0, 1))] += 1
            m = L.get(p['asset'])
            if not m: continue
            u = len(fbx(m['lod'][0])['ucx'])
            if p.get('collide', True) and not u: kucx[p['asset']] += 1
            if p.get('z') is not None and trk != 'castle':
                h = H(p['x'], p['y'])
                if p['z']-h > B.CH['canh']['nguong_ho_dat_cm']: ho.append((p['asset'], round(p['x']), round(p['y']), round(p['z']-h)))
        if xau: loi('%s: %d mục có số không hợp lệ' % (trk, xau))
        if ngoai: loi('%s: %d vật ngoài phạm vi 600 m' % (trk, ngoai))
        d = [k for k, c in khoa.items() if c > 1]
        if d: canh('%s: %d vị trí có hai vật cùng loại chồng nhau, ví dụ %s' % (trk, len(d), d[0]))
        if kucx: canh('%s: collide=true nhưng mesh không có UCX: %s' % (trk, dict(kucx)))
        if ho: canh('%s: %d vật có gốc cao hơn heightfield quá %d cm, ví dụ %s' % (trk, len(ho), B.CH['canh']['nguong_ho_dat_cm'], ho[:3]))
        zn = sum(p.get('z') is None for p in ds)
        dat('%s: %d vật, %d mẫu, va chạm %d, z trống %d' % (trk, len(ds), len(dem), sum(bool(p.get('collide', True)) for p in ds), zn))
    dung = {p['asset'] for ds in B.ds_dat().values() for p in ds}; kd = [n for n, m in L.items() if m['nhom'] in ('Castle', 'Island', 'Weapons') and n not in dung and not m['dia_hinh']]
    if kd: canh('có FBX nhưng không placements nào dùng: %s' % ', '.join(kd))
    in_('  ghi   tổng %d vật' % tong)
    lech = [(i, round(H(x, y)-z)) for i, x, y, z in B.tuyen() if abs(H(x, y)-z) > 25]
    if lech: canh('heightfield lệch route.csv quá 25 cm tại %s' % lech)
    else: dat('heightfield khớp route.csv tại %d điểm P trong 25 cm' % len(B.tuyen()))

def k_mau():
    if NHANH: return
    muc('Màu đỉnh và giới hạn')
    for m in B.ds_luoi():
        if m['nhom'] in ('Sword', 'Accessories'): continue
        for x in fbx(m['lod'][0])['mesh']:
            if x.get('mau'):
                lo, hi = min(k[0] for k in x['mau']), max(k[2] for k in x['mau'])
                if lo < -1e-3 or hi > 1.001: loi('%s: màu đỉnh ngoài 0..1 (%.3f..%.3f)' % (m['ten'], lo, hi))
                if m['nhom'] == 'Island' and any(t in m['ten'] for t in ('Grass', 'Fern', 'Bush', 'Tree')) and x['mau'][3][2] <= 0: loi('%s: kênh A (gió) bằng 0' % m['ten'])
    dat('màu đỉnh nằm trong 0..1; cỏ, cây có kênh gió')

def k_thay():
    muc('Danh sách thay mock và bản vá C++'); ds = B.ds_thay(); os.makedirs(B.KET_QUA, exist_ok=True)
    with open(B.KET_QUA+'/thay_the.json', 'w', encoding='utf-8') as f: json.dump([dict(mock=a, moi=b, ghi_chu=c) for a, b, c in ds], f, indent=1, ensure_ascii=False)
    dat('%d tài nguyên mock: %d có bản thay, %d không; ghi ket_qua/thay_the.json, không xóa gì' % (len(ds), sum(bool(b) for _, b, _ in ds), sum(not b for _, b, _ in ds)))
    h = B.GOC+'/game/DaoVongKiem/Source/DaoVongKiem/DVKKnightSetup.h'
    if 'WalkClipSpeed' in doc(h): dat('mã C++ đã có bản vá DA_KnightSetup')
    else: canh('mã C++ CHƯA áp bản vá: game vẫn nạp mock và chạy 420 cm/s cho tới khi áp (cpp/ap_dung_cpp.py) và biên dịch')

for h in (k_script, k_json, k_ready, k_texture, k_luoi, k_ready_slot, k_nhan_vat, k_canh, k_mau, k_thay):
    try: h()
    except Exception: loi('%s hỏng: %s' % (h.__name__, traceback.format_exc()))
in_('\nKET QUA %s: %d LOI, %d CANH BAO (%s)' % (datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), len(LOI), len(CB), 'nhanh' if NHANH else 'đầy đủ'))
os.makedirs(B.KET_QUA, exist_ok=True)
open(B.KET_QUA+'/kiem_truoc.txt', 'w', encoding='utf-8').write('\n'.join(RA)+'\n')
json.dump(dict(loi=LOI, canh_bao=CB), open(B.KET_QUA+'/kiem_truoc.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
sys.exit(1 if LOI else 0)
