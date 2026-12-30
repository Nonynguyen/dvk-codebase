# -*- coding: utf-8 -*-
"""Nhóm 1: texture. Đọc models/*/textures/<nhóm>/T_*.png, ghi <gốc>/Textures/<nhóm>. Không phụ thuộc nhóm nào."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, dvk_bang as B
from dvk_ue import *

VER = 't1'
N = Nhom('b1_texture')
TC, TG = unreal.TextureCompressionSettings, unreal.TextureGroup
def nhom_lod(nhom, loai):
    g = {'Knight': 'CHARACTER', 'Skin': 'CHARACTER', 'Hair': 'CHARACTER', 'Sword': 'WEAPON', 'Weapons': 'WEAPON'}.get(nhom, 'WORLD')
    return getattr(TG, 'TEXTUREGROUP_%s%s' % (g, {'mau': '', 'phap_tuyen': '_NORMAL_MAP', 'mat_na': '_SPECULAR'}[loai]))

def dat_texture(t, tx):
    """Trả về danh sách thuộc tính đọc lại không đúng."""
    C = B.CH['texture']; loai = t['loai']
    k = dict(srgb=loai == 'mau', compression_settings={'mau': TC.TC_DEFAULT, 'phap_tuyen': TC.TC_NORMALMAP, 'mat_na': TC.TC_MASKS}[loai], lod_group=nhom_lod(t['nhom'], loai),
             flip_green_channel=False, max_texture_size=int(B.theo_tien_to(C['gioi_han_px'], t['bo'], 0)))    # normal đã là DirectX
    if loai == 'mau' and t['bo'] in C['bc7']: k['compression_settings'] = TC.TC_BC7
    ng = C['giu_do_phu_alpha'].get(t['bo'])
    if loai == 'mau' and ng: k['do_scale_mips_for_alpha_coverage'] = True; k['alpha_coverage_thresholds'] = unreal.Vector4(0, 0, 0, ng)    # [CHUA THU]
    dat(tx, **k)
    return [q for q in ('srgb', 'compression_settings', 'flip_green_channel') if tx.get_editor_property(q) != k[q]]

def chinh():
    C = B.CH['texture']
    for t in B.ds_texture():
        if not t['loai']: N.canh('bỏ qua hậu tố lạ', t['ten']); continue
        p = t['dich']+'/'+t['ten']; st = os.stat(t['tep'])
        dau = '%s|%d_%d|%s|%s|%s' % (VER, st.st_mtime, st.st_size, t['bo'] in C['bc7'], C['giu_do_phu_alpha'].get(t['bo']), B.theo_tien_to(C['gioi_han_px'], t['bo'], 0))
        if con_moi(p, dau): N.bc['giu'] += 1; continue
        nhap(t['tep'], t['dich'], t['ten'], fbx=False); tx = nap(p)
        if not isinstance(tx, unreal.Texture2D): N.loi('không nhập được', t['tep']); continue
        sai = dat_texture(t, tx)
        if sai: N.loi(t['ten'], 'thuộc tính không nhận:', sai); continue
        dong_dau(tx, dau); N.bc['moi'].append(p); N.log('texture', t['nhom'], t['ten'], t['loai'])
N.chay(chinh)
