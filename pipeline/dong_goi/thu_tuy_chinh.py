"""thu_tuy_chinh.py lenh <1|2>    in chuoi -csvExecCmds
thu_tuy_chinh.py kiem <thu muc>   doc lan1/game.log, lan2/game.log
Bom phim bang lenh Input.+key / Input.-key cua Enhanced Input, KHONG dung -DVKTest (may thu co y bo qua tuy chinh)."""
import sys, re, os
sys.stdout.reconfigure(encoding='utf-8'); C = []; DO = {1: [], 2: []}
def c(k, s): C.append((k, s))
def bam(k, phim): c(k, 'Input.+key '+phim); c(k+1, 'Input.-key '+phim)
def do(k, ten, phim, v, n, lan): c(k, 'getall PlayerController ControlRotation'); c(k+2, 'Input.+key %s %s' % (phim, v)); c(k+2+n, 'Input.-key %s' % phim); c(k+10+n, 'getall PlayerController ControlRotation'); DO[lan].append(ten)
def lap(lan):
    C.clear(); DO[lan].clear(); c(1, 't.MaxFPS 60'); c(2, 'r.VSync 0')
    if lan == 1:
        do(300, 'chuot_100', 'MouseX', 20, 20, 1)
        for i in range(5): bam(350+8*i, 'Equals')
        do(410, 'chuot_sau_5_lan_cong', 'MouseX', 20, 20, 1)
        for i in range(10): bam(460+8*i, 'Hyphen')
        do(560, 'chuot_sau_10_lan_tru', 'MouseX', 20, 20, 1)
        do(610, 'can_X_goc', 'Gamepad_RightX', 1.0, 20, 1); do(660, 'can_Y_goc', 'Gamepad_RightY', 1.0, 8, 1); bam(700, 'Gamepad_DPad_Right')
        do(720, 'can_X_dao_ngang', 'Gamepad_RightX', 1.0, 20, 1); do(770, 'can_Y_chua_dao', 'Gamepad_RightY', -1.0, 8, 1); bam(810, 'Gamepad_DPad_Up')
        do(830, 'can_Y_dao_doc', 'Gamepad_RightY', 1.0, 8, 1); do(870, 'can_X_van_dao', 'Gamepad_RightX', 1.0, 20, 1)
        c(910, 'Shot'); bam(930, 'Gamepad_DPad_Down'); c(1060, 'Shot'); bam(1100, 'Gamepad_DPad_Down'); c(1240, 'Shot'); bam(1300, 'Escape')
    else: do(300, 'chuot_mo_lai', 'MouseX', 20, 20, 2); do(350, 'can_X_mo_lai', 'Gamepad_RightX', 1.0, 20, 2); do(400, 'can_Y_mo_lai', 'Gamepad_RightY', 1.0, 8, 2); c(440, 'Shot'); bam(460, 'Escape')
    return ','.join('%d:%s' % x for x in C)
if sys.argv[1] == 'lenh': print(lap(int(sys.argv[2]))); sys.exit()
R = sys.argv[2]; V = {}; loi = 0; L = {}
for lan in (1, 2):
    lap(lan); s = L[lan] = open(os.path.join(R, 'lan%d' % lan, 'game.log'), encoding='utf-8', errors='replace').read(); g = []
    for l in s.split('\n'):
        if '.ControlRotation = ' in l:
            f = lambda n: float((re.search(n+r'=(-?[\d.]+)', l) or [0, 0])[1]); g.append((f('Yaw'), f('Pitch')))
    q = lambda a: (a+180) % 360-180
    for i, t in enumerate(DO[lan]):
        if 2*i+1 < len(g): V[t] = (q(g[2*i+1][0]-g[2*i][0]), q(g[2*i+1][1]-g[2*i][1]))
    print('lan', lan, '| so lan doc goc', len(g), 'can', 2*len(DO[lan])); print('\n'.join('  %-24s ngang %8.2f  doc %8.2f do' % (t, *V[t]) for t in DO[lan] if t in V)); print('  '+'\n  '.join(re.findall(r'Tuy chinh[^\n]*', s)))
def xet(t, d, ct=''): global loi; loi += not d; print('%-52s %s %s' % (t, 'dat' if d else 'KHONG DAT', ct))
def ti(a, b, k): return V[a][k]/V[b][k] if a in V and b in V and abs(V[b][k]) > .5 else float('nan')
P = [int(x) for x in re.findall(r'Tuy chinh doi: chuot (\d+)%', L[1])]; m = [int(x) for x in re.findall(r'Tuy chinh: chuot (\d+)%', L[2])]
cong, tru = (P[4], P[14]) if len(P) >= 15 else (None, None); gan = lambda a, b: abs(a-b) <= .06*max(1, abs(b))
xet('+ nam lan, - muoi lan: phan tram', (cong, tru) == (150, 50), '%s %s, day %s' % (cong, tru, P[:15]))
xet('toc do chuot theo phan tram, 150', bool(cong) and gan(ti('chuot_sau_5_lan_cong', 'chuot_100', 0), cong/100), '%.3f' % ti('chuot_sau_5_lan_cong', 'chuot_100', 0)); xet('toc do chuot theo phan tram, 50', bool(tru) and gan(ti('chuot_sau_10_lan_tru', 'chuot_100', 0), tru/100), '%.3f' % ti('chuot_sau_10_lan_tru', 'chuot_100', 0))
xet('D-pad phai: chi dao ngang', gan(ti('can_X_dao_ngang', 'can_X_goc', 0), -1) and V.get('can_Y_chua_dao', (0, 0))[1]*V.get('can_Y_goc', (0, 0))[1] < 0, '%.2f' % ti('can_X_dao_ngang', 'can_X_goc', 0))
xet('D-pad len: chi dao doc', gan(ti('can_Y_dao_doc', 'can_Y_goc', 1), -1) and gan(ti('can_X_van_dao', 'can_X_dao_ngang', 0), 1), '%.2f, ngang %.2f' % (ti('can_Y_dao_doc', 'can_Y_goc', 1), ti('can_X_van_dao', 'can_X_dao_ngang', 0)))
xet('mo lai van nho: dong log', 'Tuy chinh: chuot 50%, dao doc 1, dao ngang 1' in L[2], str(m)); xet('mo lai van nho: goc quay', gan(ti('chuot_mo_lai', 'chuot_sau_10_lan_tru', 0), 1) and gan(ti('can_X_mo_lai', 'can_X_van_dao', 0), 1) and gan(ti('can_Y_mo_lai', 'can_Y_dao_doc', 1), 1), '%.2f %.2f %.2f' % (ti('chuot_mo_lai', 'chuot_sau_10_lan_tru', 0), ti('can_X_mo_lai', 'can_X_van_dao', 0), ti('can_Y_mo_lai', 'can_Y_dao_doc', 1)))
xet('Esc thoat sach ca hai lan', all('LogExit: Exiting' in L[i] for i in L)); print('D-pad xuong: xem anh lan1/ (truoc, dang chong, da nhac)'); print('KHONG DAT' if loi else 'DAT'); sys.exit(bool(loi))
