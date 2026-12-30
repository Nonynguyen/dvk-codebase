# -*- coding: utf-8 -*-
"""Đọc FBX nhị phân bằng Python thường (không cần Blender, không cần UE), chỉ những gì khâu kiểm trước cần:
mesh, slot vật liệu, tam giác, hộp bao (cm, trục UE), UV, màu đỉnh, UCX, xương, độ dài clip.
Dùng: python dvk_fbx.py <tệp.fbx> [...]"""
import struct, zlib, sys, json, array

TICK = 46186158000          # số tick FBX trong một giây

def _prop(b, p, day_du):
    t = b[p:p+1]; p += 1
    if t == b'Y': return struct.unpack_from('<h', b, p)[0], p+2
    if t == b'C': return b[p] != 0, p+1
    if t == b'I': return struct.unpack_from('<i', b, p)[0], p+4
    if t == b'F': return struct.unpack_from('<f', b, p)[0], p+4
    if t == b'D': return struct.unpack_from('<d', b, p)[0], p+8
    if t == b'L': return struct.unpack_from('<q', b, p)[0], p+8
    if t in b'SR':
        n = struct.unpack_from('<I', b, p)[0]; p += 4
        return (b[p:p+n].decode('utf-8', 'replace') if t == b'S' else b''), p+n
    if t in b'fdlibc':
        n, enc, size = struct.unpack_from('<III', b, p); p += 12
        raw = b[p:p+size]; p += size
        if not day_du: return None, p
        if enc: raw = zlib.decompress(raw)
        k = {b'f': 'f', b'd': 'd', b'l': 'q', b'i': 'i', b'b': 'b', b'c': 'b'}[t]
        a = array.array(k); a.frombytes(raw[:n*a.itemsize]); return a, p
    raise ValueError('kiểu thuộc tính FBX lạ: %r' % t)

class Nut:
    __slots__ = ('ten', 'gt', 'con')
    def __init__(s, ten, gt, con): s.ten, s.gt, s.con = ten, gt, con
    def tim(s, ten): return next((c for c in s.con if c.ten == ten), None)
    def loc(s, ten): return [c for c in s.con if c.ten == ten]
    def mot(s, ten, md=None):
        c = s.tim(ten); return c.gt[0] if c and c.gt else md

# mảng lớn chỉ giải nén khi thật cần
CAN = {'Vertices', 'PolygonVertexIndex', 'Materials', 'KeyTime', 'Colors', 'ColorIndex', 'UV', 'UVIndex'}

def doc(tep):
    b = open(tep, 'rb').read()
    if b[:20] != b'Kaydara FBX Binary  ': raise ValueError('không phải FBX nhị phân')
    ver = struct.unpack_from('<I', b, 23)[0]; lon = ver >= 7500
    dau, co = ('<QQQ', 25) if lon else ('<III', 13)
    def nut(p):
        cuoi, np, _ = struct.unpack_from(dau, b, p); n = b[p+co-1]
        if cuoi == 0: return None, p+co
        ten = b[p+co:p+co+n].decode('ascii', 'replace'); q = p+co+n; gt = []
        for _ in range(np): v, q = _prop(b, q, ten in CAN); gt.append(v)
        con = []
        while q < cuoi:
            c, q = nut(q)
            if c is None: break
            con.append(c)
        return Nut(ten, gt, con), cuoi
    p = 27; con = []
    while p < len(b):
        c, p = nut(p)
        if c is None: break
        con.append(c)
    return Nut('', [ver], con)

def _ten(s): return s.split('\x00\x01')[0]
def _p70(n):
    q = n.tim('Properties70'); return {c.gt[0]: c.gt[4:] for c in q.loc('P')} if q else {}

def _ma_tran(p):
    """Ma trận cục bộ từ Lcl Translation/Rotation/Scaling (thứ tự XYZ, Blender không ghi pivot)."""
    import math
    T = p.get('Lcl Translation', [0, 0, 0]); R = p.get('Lcl Rotation', [0, 0, 0]); S = p.get('Lcl Scaling', [1, 1, 1])
    x, y, z = (math.radians(a) for a in R[:3]); cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    M = [[cz*cy, cz*sy*sx-sz*cx, cz*sy*cx+sz*sx], [sz*cy, sz*sy*sx+cz*cx, sz*sy*cx-cz*sx], [-sy, cy*sx, cy*cx]]
    return [[M[i][j]*S[j] for j in range(3)]+[T[i]] for i in range(3)]
def _nhan(A, B): return [[sum(A[i][k]*B[k][j] for k in range(3))+(A[i][3] if j == 3 else 0) for j in range(4)] for i in range(3)]

def tom_tat(tep, sau=False):
    """sau=True: thêm thống kê màu đỉnh và khoảng UV của từng kênh."""
    g = doc(tep); ob = g.tim('Objects'); kn = g.tim('Connections')
    gs = {c.gt[0]: c.gt[4] for c in g.tim('GlobalSettings').tim('Properties70').loc('P') if len(c.gt) > 4}
    model, geo, mat, ngan = {}, {}, {}, {}
    curves = []; skins = 0
    for o in ob.con:
        if o.ten == 'Model': model[o.gt[0]] = dict(ten=_ten(o.gt[1]), loai=o.gt[2], p=_p70(o))
        elif o.ten == 'Geometry' and o.gt[2] == 'Mesh': geo[o.gt[0]] = o
        elif o.ten == 'Material': mat[o.gt[0]] = _ten(o.gt[1])
        elif o.ten == 'AnimationStack': ngan[o.gt[0]] = (_ten(o.gt[1]), _p70(o))
        elif o.ten == 'AnimationCurve':
            k = o.tim('KeyTime')
            if k and k.gt[0]: curves.append((k.gt[0][0], k.gt[0][-1], len(k.gt[0])))
        elif o.ten == 'Deformer' and o.gt[2] == 'Skin': skins += 1
    con_model = {}; cha = {}; g_cua = {}
    for c in kn.loc('C'):
        if c.gt[0] != 'OO': continue
        a, b = c.gt[1], c.gt[2]
        if a in mat and b in model: con_model.setdefault(b, []).append(mat[a])
        elif a in geo and b in model: g_cua[b] = a
        elif a in model and b in model: cha[a] = b
    def the_gioi(i):
        M = _ma_tran(model[i]['p'])
        while i in cha: i = cha[i]; M = _nhan(_ma_tran(model[i]['p']), M)
        return M
    don_vi = float(gs.get('UnitScaleFactor', 1.0)); ra = dict(ver=g.gt[0], don_vi=don_vi, up=gs.get('UpAxis'), front=gs.get('FrontAxis'), mesh=[], ucx=[], skin=skins)
    for i, m in model.items():
        if i not in g_cua: continue
        G = geo[g_cua[i]]; V = G.mot('Vertices') or []; I = G.mot('PolygonVertexIndex') or []; W = the_gioi(i)
        lo, hi = [1e30]*3, [-1e30]*3
        for k in range(0, len(V), 3):
            for a in range(3):
                q = W[a][0]*V[k]+W[a][1]*V[k+1]+W[a][2]*V[k+2]+W[a][3]
                if q < lo[a]: lo[a] = q
                if q > hi[a]: hi[a] = q
        # FBX xuất trục up Y, forward -Z: bx = fx, by = -fz, bz = fy; UE = (bx, -by, bz) = (fx, fz, fy)
        d = dict(ten=m['ten'], dinh=len(V)//3, tam_giac=max(0, len(I)-2*sum(1 for x in I if x < 0)), slot=con_model.get(i, []), hong=not all(abs(x) < 1e7 for x in lo+hi),
                 min=[round(lo[a], 2) for a in (0, 2, 1)], max=[round(hi[a], 2) for a in (0, 2, 1)], scale=[round(x, 5) for x in m['p'].get('Lcl Scaling', [1, 1, 1])[:3]],
                 so_uv=len(G.loc('LayerElementUV')), so_mau=len(G.loc('LayerElementColor')), phap_tuyen=G.tim('LayerElementNormal') is not None)
        lm = G.tim('LayerElementMaterial'); d['slot_dung'] = sorted(set(lm.mot('Materials') or [])) if lm else []
        if sau:
            cl = G.tim('LayerElementColor')
            if cl:
                C = cl.mot('Colors'); d['mau'] = [[round(min(C[k::4]), 3), round(sum(C[k::4])/max(1, len(C)//4), 3), round(max(C[k::4]), 3)] for k in range(4)]
            d['uv'] = [[round(min(u[k::2]), 3), round(max(u[k::2]), 3)] for e in G.loc('LayerElementUV') for u in [e.mot('UV')] for k in (0, 1)]
        ra['ucx' if m['ten'].startswith(('UCX_', 'UBX_', 'USP_', 'UCP_')) else 'mesh'].append(d)
    ra['xuong'] = [m['ten'] for m in model.values() if m['loai'] in ('LimbNode', 'Root')]
    ra['take'] = [n for n, _ in ngan.values()]
    if curves:
        a, b = min(c[0] for c in curves), max(c[1] for c in curves); ra['clip'] = dict(giay=round((b-a)/TICK, 4), khoa_max=max(c[2] for c in curves), so_curve=len(curves))
        for n, p in ngan.values():
            if 'LocalStop' in p: ra['clip']['take_giay'] = round((p['LocalStop'][0]-p.get('LocalStart', [0])[0])/TICK, 4)
    return ra

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for f in sys.argv[1:]:
        r = tom_tat(f, True)
        if len(r['xuong']) > 12: r['xuong'] = '%d xương: %s ...' % (len(r['xuong']), ', '.join(r['xuong'][:12]))
        print(f); print(json.dumps(r, ensure_ascii=False, indent=1))
