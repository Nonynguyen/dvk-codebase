# -*- coding: utf-8 -*-
"""Bảng dữ liệu dùng chung cho kiem_truoc.py (Python thường) và b*.py (trong UE). Không import unreal ở đây.
Mọi danh sách tệp được quét từ models/ và anims/ mỗi lần gọi."""
import os, re, sys, json, glob, hashlib

THU_MUC = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
GOC = os.path.dirname(os.path.dirname(THU_MUC)).replace('\\', '/')
MT = GOC + '/models/moi-truong'
BO_TRI = MT + '/bo-tri'
_NHOM = {'Sword': 'kiem', 'Hair': 'nhan-vat', 'Knight': 'nhan-vat', 'Skin': 'nhan-vat'}      # còn lại (Castle, Island, Weapons) thuộc moi-truong
def goc_nhom(g): return '%s/models/%s' % (GOC, _NHOM.get(g, 'moi-truong'))
def thu_fbx(g): return '%s/fbx/%s' % (goc_nhom(g), g)
def thu_tex(g): return '%s/textures/%s' % (goc_nhom(g), g)
KET_QUA = THU_MUC + '/ket_qua'

def doc_json(f):
    with open(f, encoding='utf-8-sig') as h: return json.load(h)
CH = doc_json(THU_MUC + '/cau_hinh.json')
if os.environ.get('DVK_NHAN_VAT'): CH['nhan_vat']['thu_muc'] = os.environ['DVK_NHAN_VAT'].replace('\\', '/').strip('/')
if os.environ.get('DVK_ANIM_INFO'): CH['nhan_vat']['anim_info'] = os.environ['DVK_ANIM_INFO'].replace('\\', '/').strip('/')
UE = CH['goc_ue']

def md5(*tep):
    h = hashlib.md5()
    for f in tep:
        with open(f, 'rb') as g:
            for b in iter(lambda: g.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

def theo_tien_to(bang, ten, md=None):
    """Khóa dài nhất là tiền tố của tên thì thắng (SM_TreeBG_ trước SM_Tree)."""
    k = [k for k in bang if not k.startswith('_') and ten.startswith(k)]
    return bang[max(k, key=len)] if k else md

# ------------------------------------------------------------------ texture
HAU_TO = {'BC': 'mau', 'N': 'phap_tuyen', 'ORM': 'mat_na', 'Mask': 'mat_na', 'SSS': 'mat_na'}
def ds_texture():
    """[{ten, bo, loai, nhom, tep, dich}]"""
    ra = []
    for g in CH['texture']['nhom']:
        for f in sorted(glob.glob(thu_tex(g)+'/T_*.png')):
            n = os.path.splitext(os.path.basename(f))[0]; bo, _, hau = n.rpartition('_')
            ra.append(dict(ten=n, bo=bo, hau=hau, loai=HAU_TO.get(hau), nhom=g, tep=f.replace('\\', '/'), dich='%s/Textures/%s' % (UE, g)))
    return ra

# ------------------------------------------------------------------ vật liệu
# Tên MI -> (vật liệu gốc, {tham số texture: tên texture}, {tham số}, {tùy chọn}). Texture khai bằng tên, tìm ở mọi nhóm.
def _bo(t, tien=''): return {tien+'BC': t+'_BC', tien+'N': t+'_N', tien+'ORM': t+'_ORM'}
REU = _bo('T_Moss', 'Reu_')
def _than(t, **k): return ('M_Castle', dict(_bo(t), **REU), k, {})
MI = {
 # nhân vật và kiếm
 'MI_ArmorUpper': ('M_Surface', _bo('T_ArmorUpper'), {}, dict(hai_mat=True)),
 'MI_ArmorLower': ('M_Surface', _bo('T_ArmorLower'), {}, {}),
 # voan: A11 báo còn đục, độ xuyên sáng phải làm ở vật liệu UE; cường độ XuyenSang chỉnh bằng mắt
 'MI_Cloth':      ('M_Surface', _bo('T_Cloth'), dict(XuyenSang=.30), dict(hai_mat=True, shading='TSF')),
 'MI_PK':         ('M_Surface', _bo('T_PK'), {}, {}),
 'MI_Eye':        ('M_Surface', _bo('T_Eye'), {}, {}),
 'MI_Head':       ('M_Skin', dict(_bo('T_Head'), SSS='T_Skin_SSS'), dict(KenhSSS=(1, 0, 0), CuongDoSSS=.25), dict(hai_mat=True)),   # lông mi nằm trong slot này
 'MI_Body':       ('M_Skin', dict(_bo('T_Body'), SSS='T_Skin_SSS'), dict(KenhSSS=(0, 1, 0), CuongDoSSS=.25), {}),
 'MI_Hair':       ('M_Hair', _bo('T_Hair'), {}, {}),
 'MI_Sword':      ('M_Surface', _bo('T_Sword'), {}, {}),
 # thành: ba MI riêng, chỉnh lượng rêu độc lập (Castle/READY.txt)
 'MI_Masonry':    _than('T_Masonry'),
 'MI_CastleTrim': _than('T_CastleTrim'),
 'MI_CastleRock': _than('T_Rock'),
 'MI_CastleGate_Masonry': _than('T_Masonry'),
 'MI_CastleGate_Trim':    _than('T_CastleTrim'),
 'MI_Ivy':        ('M_Foliage', _bo('T_Ivy'), dict(ToiGoc=0, SangThap=.55, SangCao=1.35, NhamRieng=.82, DungNhamRieng=1, Specular=.25, D=0), dict(nguong=.4)),
 # đảo
 'MI_Ground':     ('M_Ground', {t+'_'+k: 'T_%s_%s' % (n, k) for t, n in (('Rung', 'GroundForest'), ('Co', 'GroundGrass'), ('Bo', 'GroundShore'), ('Da', 'Rock'), ('Reu', 'Moss'), ('Bun', 'Mud')) for k in ('BC', 'N', 'ORM')}, {}, {}),
 'MI_Rock':       ('M_NatureRock', dict(_bo('T_Rock'), **REU), dict(ReuUV=1.7), {}),
 'MI_Bark':       ('M_NatureBark', dict(_bo('T_Bark'), **REU), dict(ReuUV=1.6, D=5), {}),
 'MI_Leaves':     ('M_Foliage', _bo('T_Leaves'), dict(D=5), {}),
 'MI_LeavesBG':   ('M_Foliage', _bo('T_LeavesBG'), dict(D=5), {}),
 'MI_Grass':      ('M_Foliage', _bo('T_Grass'), dict(D=8), {}),
 # khối thô của làng (L02): màu phẳng, thay dần bằng vật liệu cháy ở L03
 **{'MI_Tho_'+n: ('M_Surface', {}, dict(Tint=c, Metallic=0, Roughness=.9, XuyenSang=0), dict(khong_texture=True)) for n, c in dict(Da=(.21, .19, .16), Gach=(.17, .08, .055), Go=(.055, .035, .022), Vach=(.27, .23, .17), Mai=(.02, .017, .015), San=(.11, .075, .045)).items()},
 'MI_FieldWeapons': ('M_FieldWeapon', _bo('T_FieldWeapons'), {}, {}),
}
# slot trong FBX -> MI, theo nhóm (tên slot trùng nhau giữa các nhóm nhưng nghĩa khác)
SLOT = {
 'Castle': {'M_Masonry': 'MI_Masonry', 'M_CastleTrim': 'MI_CastleTrim', 'M_Rock': 'MI_CastleRock', 'M_Ivy': 'MI_Ivy'},
 'Island': {'M_Ground': 'MI_Ground', 'M_Stone': 'MI_Rock', 'M_Bark': 'MI_Bark', 'M_Leaf': 'MI_Leaves', 'M_LeafBG': 'MI_LeavesBG', 'M_Grass': 'MI_Grass'},
 'Weapons': {'FieldWeapons': 'MI_FieldWeapons'},
 'Village': {'M_Tho_'+n: 'MI_Tho_'+n for n in ('Da', 'Gach', 'Go', 'Vach', 'Mai', 'San')},
 'Sword': {'Sword': 'MI_Sword'},
 'Hair': {'M_Hair': 'MI_Hair'},
 'Character': {k: 'MI_'+k for k in ('ArmorUpper', 'ArmorLower', 'Cloth', 'PK', 'Head', 'Body', 'Eye')},
}
SLOT_RIENG = {('SM_Lang_QuanAn', 'M_LangVach'): 'MI_LangVach_QuanAn', ('SM_Lang_TiemDuoc', 'M_LangVach'): 'MI_LangVach_TiemDuoc', ('SM_Gate', 'M_Masonry'): 'MI_CastleGate_Masonry', ('SM_Gate', 'M_CastleTrim'): 'MI_CastleGate_Trim'}

sys.path.append(MT+'/script')
import l03_vat_lieu_ue as L3
MI.update(L3.mi_lang()); SLOT['Village'].update(L3.SLOT_LANG)
for _n, _m in (('QuanAn', (1.12, .95, .68)), ('TiemDuoc', (.80, .97, .95))): MI['MI_LangVach_'+_n] = (*MI['MI_LangVach'][:2], dict(MI['MI_LangVach'][2], Tint=_m), {})      # vữa vàng đất, xanh xám
MI['MI_LangDo'] = ('M_Lang', dict(MI['MI_LangSat'][1], **_bo('T_LangDo')), dict(ThanHinh=0, SootAmount=.8, VarAmount=.12), {}); SLOT['Village']['M_LangDo'] = 'MI_LangDo'
for _b, _t, _v, _w in (('Go', .85, .10, .30), ('KimLoaiGom', .9, .06, .25), ('VaiDa', 1, .06, .15), ('Thuyen', .9, .10, .40)):     # đồ nhìn gần, vẽ bằng Painter: cháy, muội, rêu đã nằm trong ảnh
    MI['MI_LangHero'+_b] = ('M_Lang', dict(MI['MI_LangSat'][1], **_bo('T_LangHero'+_b)), dict(BurnAmount=0, ThanHinh=0, SootAmount=0, MossAmount=0, AOVaoMau=.25, Tint=(_t, _t, _t), VarAmount=_v, Wetness=_w), {}); SLOT['Village']['M_LangHero'+_b] = 'MI_LangHero'+_b
import d03_vat_lieu_ue as D3
MI.update(D3.mi()); SLOT['LauDai'] = {**SLOT['Village'], **SLOT['Castle'], **D3.SLOT}      # lâu đài: dùng lại vật liệu thành, làng; thêm bộ T_Ld
MI['MI_Fauna'] = ('M_Fauna', _bo('T_Fauna'), {}, {}); SLOT['Fauna'] = {'M_Fauna': 'MI_Fauna'}

def srgb(h): return tuple(((c/12.92) if c <= .04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2], 16)/255 for i in (1, 3, 5)))
def phu_kien():
    """Đọc attach.json: [{mesh, tep, xuong, vi_tri, goc(pitch,yaw,roll), scale, hien, slots}], MI phụ kiện {tên: mục MI}, slot (mesh, slot) -> MI"""
    f = GOC + '/' + CH['nhan_vat']['phu_kien']; ds, mi, slot = [], {}, {}
    if not os.path.exists(f): return ds, mi, slot
    for e in doc_json(f)['items']:
        t = e['transform']; ds.append(dict(mesh=e['mesh'], tep=os.path.dirname(f)+'/'+e['file'], xuong=e['bone'], vi_tri=t['location_cm'], goc=t['rotation'], scale=t['scale'], hien=e['default_visible']))
        for s, v in e.get('slots', {}).items():
            n = 'MI_Acc_%s_%s' % (e['mesh'][3:], s[2:]); long_vu = s == 'M_Feather'
            mi[n] = ('M_Surface', {}, dict(Tint=(1, 1, 1) if long_vu else srgb(v['color']), Metallic=v['metallic'], Roughness=v['roughness'], XuyenSang=.55 if long_vu else 0), dict(khong_texture=True, mau_dinh=long_vu, shading='TSF' if long_vu else None))
            slot[(e['mesh'], s)] = n
    return ds, mi, slot
def tat_ca_mi():
    m = dict(MI); m.update(phu_kien()[1]); return m
def slot_sach(s): return re.sub(r'\.\d+$|_\d{3}$', '', str(s))
def mi_cho_slot(nhom, mesh, slot):
    s = slot_sach(slot)
    if (mesh, s) in SLOT_RIENG: return SLOT_RIENG[(mesh, s)]
    if nhom == 'Accessories': return phu_kien()[2].get((mesh, s))
    b = SLOT.get(nhom, {}); return b.get(s) or b.get(s[2:] if s.startswith('M_') else 'M_'+s)

# ------------------------------------------------------------------ lưới tĩnh
def ds_luoi():
    """[{ten, nhom, lod: [tệp LOD0, LOD1, ...], dich, nanite, dia_hinh, lod_m}]"""
    ra = []
    for g, dich in (('Castle', 'Environment/Castle'), ('Island', 'Environment/Island'), ('Weapons', 'Environment/Weapons'), ('Village', 'Environment/Village'), ('Fauna', 'Environment/Fauna'), ('LauDai', 'Environment/LauDai'), ('Sword', 'Character'), ('Hair', 'Character')):
        tep = {os.path.splitext(os.path.basename(f))[0]: f.replace('\\', '/') for f in glob.glob(thu_fbx(g)+'/SM_*.fbx')}
        if g == 'Village':      # bản chi tiết trùng tên thay khối thô
            for h in ('VillageProps', 'VillageHouse', 'VillageHero'): tep.update({os.path.splitext(os.path.basename(f))[0]: f.replace('\\', '/') for f in glob.glob(MT+'/fbx/'+h+'/SM_*.fbx')})
        if g == 'LauDai':      # khối thô trước, bản chi tiết trùng tên đè lên
            tep = {}
            for h in ('LauDaiTho', 'LauDai', 'LauDaiDo', 'TuSi'): tep.update({os.path.splitext(os.path.basename(f))[0]: f.replace('\\', '/') for f in glob.glob(MT+'/fbx/'+h+'/SM_*.fbx')})
            tep.update(D3.luoi_hero())      # bản vẽ bằng Painter
        for n in sorted(tep):
            if re.search(r'_LOD\d+$', n): continue
            l = [tep[n]]
            while '%s_LOD%d' % (n, len(l)) in tep: l.append(tep['%s_LOD%d' % (n, len(l))])
            nn = CH['nanite']; ra.append(dict(ten=n, nhom=g, lod=l, dich='%s/%s' % (UE, dich), dia_hinh='Terrain' in n, lod_m=theo_tien_to(CH['lod_m'], n, []),
                      nanite=bool(nn['bat_nhom'].get(g)) and len(l) == 1 and not any(n.startswith(x) for x in nn['tat_ten'])))
    for a in phu_kien()[0]:
        ra.append(dict(ten=a['mesh'], nhom='Accessories', lod=[a['tep']], dich=UE+'/Character', dia_hinh=False, lod_m=[], nanite=False))
    return ra

# ------------------------------------------------------------------ nhân vật, clip
def nhan_vat():
    d = GOC + '/' + CH['nhan_vat']['thu_muc']; dc = d+'/Anim' if os.path.isdir(d+'/Anim') else GOC + '/' + CH['nhan_vat']['clip']; clip = {os.path.splitext(os.path.basename(f))[0]: f.replace('\\', '/') for f in sorted(glob.glob(dc+'/AS_*.fbx'))}
    return dict(sk=d+'/SK_NuHiepSi.fbx', clip=clip, thu_muc=d)
def anim_info():
    return doc_json(GOC + '/' + CH['nhan_vat']['anim_info'])
def _so(v): return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None
def van_toc():
    """Tốc độ chơi lấy từ quyết định chủ dự án; tốc độ gốc của clip và play rate lấy từ anim_info.json."""
    I = anim_info()['clip']; T, A = CH['toc_do_cm_s'], CH['anim']; ra = dict(di=float(T['di']), chay=float(T['chay']), loi=[])
    for k in ('di', 'chay'):
        c = I.get(A[k])
        if not c or not _so(c.get('toc_do_cm_s')): ra['loi'].append('anim_info thiếu toc_do_cm_s của %s' % A[k]); continue
        v = _so(c['toc_do_cm_s']); r = ra[k]/v; ra[k+'_clip'] = v; ra[k+'_rate'] = round(r, 4); d = _so(c.get('play_rate_dung'))
        if d and abs(d-r) > .01: ra['loi'].append('%s: play_rate_dung %.4f trong anim_info khác %.4f tính từ tốc độ' % (A[k], d, r))
    for k in ('chem', 'chem_khi_di'): ra[k+'_dinh_s'] = _so((I.get(A[k]) or {}).get('notify_luoi_nhanh_nhat_s'))
    return ra
def blend(ten):
    c = anim_info()['clip'].get(ten, {}); return _so(c.get('blend_vao_s')), _so(c.get('blend_ra_s'))

# ------------------------------------------------------------------ cảnh
def ds_dat():
    """{track: [vật]} từ models/moi-truong/bo-tri/placements_*.json"""
    d = {os.path.basename(f)[11:-5]: f for t in ('', '/de-xuat') for f in sorted(glob.glob(BO_TRI+t+'/placements_*.json'))}      # de-xuat: bản của làng, đè lên tệp gốc trùng tên
    return {k: doc_json(f) for k, f in d.items()}
def tuyen():
    import csv
    with open(GOC+'/kit/reference/route.csv', encoding='utf-8-sig') as f: return [(r['id'], float(r['ue_x_cm']), float(r['ue_y_cm']), float(r['ground_z_cm'])) for r in csv.DictReader(f)]
class DoCao:
    def __init__(s): s.h = doc_json(BO_TRI+'/heightfield.json')
    def __call__(s, x, y):
        h = s.h; fx, fy = (x-h['origin_x'])/h['step'], (y-h['origin_y'])/h['step']; i, j = int(fx//1), int(fy//1)
        if not (0 <= i < h['nx']-1 and 0 <= j < h['ny']-1): return -600.0
        a, b = fx-i, fy-j; n = h['nx']; z = h['z']
        return (z[j*n+i]*(1-a)+z[j*n+i+1]*a)*(1-b)+(z[(j+1)*n+i]*(1-a)+z[(j+1)*n+i+1]*a)*b
def bo_ba(s): return list(s) if isinstance(s, (list, tuple)) else [s, s, s]

# ------------------------------------------------------------------ danh sách thay mock
def ds_thay():
    """[(tài nguyên mock, tài nguyên V2 hoặc '', ghi chú)] theo các .uasset mock đang có trên đĩa."""
    C = GOC + '/game/DaoVongKiem/Content/DVK'; moi = {}
    for m in ds_luoi(): moi[m['ten']] = m['dich']+'/'+m['ten']
    for t in ds_texture(): moi[t['ten']] = t['dich']+'/'+t['ten']
    for c in nhan_vat()['clip']: moi[c] = UE+'/Anim/'+c
    moi.update({'SK_NuHiepSi': UE+'/Character/SK_NuHiepSi', 'SK_NuHiepSi_Skeleton': UE+'/Character/SK_NuHiepSi_Skeleton', 'SM_HairTemp': UE+'/Character/SM_Hair', 'AM_Slash': UE+'/Anim/AM_Slash',
      'DA_KnightSetup': UE+'/Character/DA_KnightSetup', 'LV_DaoVongKiem': '%s/Maps/%s' % (UE, CH['ten_map']), 'M_Water': UE+'/Materials/M_Water', 'MI_CloudsGrey': UE+'/Materials/MI_CloudsGrey',
      'MM_DVK_Terrain': UE+'/Materials/M_Ground', 'M_Terrain': UE+'/Materials/MI_Ground', 'M_Ground': UE+'/Materials/MI_Ground', 'MM_DVK_Foliage': UE+'/Materials/M_Foliage', 'M_Leaf': UE+'/Materials/MI_Leaves', 'M_Grass': UE+'/Materials/MI_Grass', 'M_DryGrass': UE+'/Materials/MI_Grass',
      'M_Bark': UE+'/Materials/MI_Bark', 'M_Stone': UE+'/Materials/MI_Rock', 'MI_CastleStone': UE+'/Materials/MI_Masonry', 'MI_CastleDark': UE+'/Materials/MI_CastleTrim', 'MI_CastleMoss': UE+'/Materials/MI_CastleRock',
      'MM_DVK_Char': UE+'/Materials/M_Surface', 'M_ArmorUpper': UE+'/Materials/MI_ArmorUpper', 'M_ArmorLower': UE+'/Materials/MI_ArmorLower', 'M_Chainmail': UE+'/Materials/MI_ArmorUpper', 'M_Cloth': UE+'/Materials/MI_Cloth', 'M_ClothUpper': UE+'/Materials/MI_Cloth', 'M_Silver': UE+'/Materials/MI_PK', 'M_Glove': UE+'/Materials/MI_PK',
      'M_Head': UE+'/Materials/MI_Head', 'M_Body': UE+'/Materials/MI_Body', 'M_Eye': UE+'/Materials/MI_Eye', 'M_HairTemp': UE+'/Materials/MI_Hair', 'MI_Sword_Gold': UE+'/Materials/MI_Sword', 'MI_Sword_Steel': UE+'/Materials/MI_Sword', 'MI_Sword_Silver': UE+'/Materials/MI_Sword', 'M_Feather': UE+'/Materials/MI_Acc_EarFeather_Feather', 'MI_Acc_Silver': UE+'/Materials/MI_Acc_Crown_Silver', 'M_Gem': UE+'/Materials/MI_Acc_Crown_Gem', 'M_Petal': UE+'/Materials/MI_Acc_Lotus_Petal', 'M_Stem': UE+'/Materials/MI_Acc_Lotus_Stem'})
    ra = []
    for d, sub, fs in os.walk(C):
        d = d.replace('\\', '/')
        if '/V2' in d[len(C):]: continue
        for f in sorted(fs):
            n, e = os.path.splitext(f)
            if e in ('.uasset', '.umap'): p = '/Game/DVK'+d[len(C):]+'/'+n; ra.append((p, moi.get(n, ''), '' if n in moi else 'mock, không có bản thay trực tiếp'))
    return ra
