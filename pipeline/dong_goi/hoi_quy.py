# -*- coding: utf-8 -*-
"""hoi_quy.py <thu muc A25/xx> <build>: doc ket qua cac phan, ghi test_log.csv (mau kit/templates/test_log.csv) va defects.md.
Chi dien PASS/FAIL cho cai may do duoc; can mat hoac tai thi NOT_RUN. defects.md: giu phan ghi tay duoi dong '<!-- TAY -->'."""
import sys, os, re, csv
R, B = sys.argv[1:3]; G = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); sys.stdout.reconfigure(encoding='utf-8')
def doc(p, f='test_log.txt'):
    q = os.path.join(R, p, f); return open(q, encoding='utf-8-sig', errors='replace').read() if os.path.exists(q) else None
KQ, LOI = {}, []
def ghi(c, dat, thay, bc, vt='', dk=''): KQ[c] = dict(status='PASS' if dat else 'FAIL', observed=thay, evidence=bc, location=vt, conditions=dk)
def loi(muc, ca, buoc, mong, thuc, tan, bc, the): LOI.append((muc, ca, buoc, mong, thuc, tan, bc, the))
def tong(s): m = re.search(r'TONG:.*?quang=([\d.]+)m ket=(\d+) dich_chuyen=(\d+) roi=(\d+)', s or ''); return (float(m.group(1)), *map(int, m.groups()[1:])) if m else None
# van game: log co Fatal hoac khong co dong TONG
for p in sorted(os.listdir(R)):
    if not os.path.isdir(os.path.join(R, p)) or doc(p, 'game.log') is None: continue
    if re.search(r'Fatal error|Assertion failed|Unhandled Exception', doc(p, 'game.log')): loi('P0', 'T01', 'chạy phần '+p, 'không văng', 'có Fatal trong log', '1/1', p+'/game.log', 'A23')
    elif not tong(doc(p)): loi('P1', p, 'chạy phần '+p, 'chạy hết bài', 'không có dòng TONG, hết giờ hoặc dừng giữa chừng', '1/1', p+'/game.log', 'A25')
V = {p: tong(doc(p)) for p in ('vong1', 'vong2', 'vong3')}
if all(V.values()):
    dat = all(v[0] > 700 and not any(v[1:]) for v in V.values()); ghi('T02', dat, '; '.join('%s: %.0f m, kẹt %d, dịch chuyển %d, rơi %d' % (p, *v) for p, v in V.items()), 'vong1..3/test_log.txt', 'P01-P18-P01', 'thời gian x6, mỗi vòng một lần mở mới')
for p in list(V)+['that_di', 'that_ve']:
    for l in re.findall(r'(?:KET|THAT BAI)[^\n]+', doc(p) or ''): loi('P1', 'T02', 'phần '+p, 'không kẹt', l, '1/1', p+'/test_log.txt', 'A16')
c = doc('chem', 'slash_test.csv'); s = doc('chem')
if c and s:
    D = list(csv.DictReader(c.splitlines()))
    for ca, k, mt in (('T05', 'dung', '10 nhát đứng'), ('T06', 'di', '10 nhát đi')):
        d = [r for r in D if r['kind'] == k]; tot = [r for r in d if r['ends'] == '1' and r['flag_stuck'] == '0' and r['requests'] == '1']; ghi(ca, len(d) == 10 and len(tot) == 10, '%d/%d đòn: đúng 1 lệnh, 1 lần kết thúc, không kẹt cờ' % (len(tot), len(d)), 'chem/slash_test.csv', 'P14')
        for r in d:
            if r not in tot: loi('P1', ca, '%s, đòn %s' % (mt, r['index']), '1 lệnh, 1 kết thúc, cờ 0', 'lệnh %s, kết thúc %s, cờ %s' % (r['requests'], r['ends'], r['flag_stuck']), '%d/%d' % (len(d)-len(tot), len(d)), 'chem/slash_test.csv', 'A15')
    m = re.search(r'GIU CHUOT 3s: so lan phat=(\d+) ket thuc=(\d+)', s)
    if m: ghi('T07', m.groups() == ('1', '1'), 'phát %s, kết thúc %s' % m.groups(), 'chem/test_log.txt', 'P14')
    m = re.search(r'BAM DON[^\n]*lenh=(\d+) phat=(\d+)', s); n = re.search(r'NGAT GIUA CHUNG: phat=(\d+) ngat=(\d+) co_bSlashing=(\d) di_tiep=(\d+)', s); q = re.search(r'THIEU MONTAGE: co_bSlashing=(\d) di_tiep=(\d+)', s)
    if m and n and q: ghi('T08', int(m.group(2)) <= int(m.group(1)) and int(m.group(2)) <= 5 and n.group(3) == '0' and int(n.group(4)) > 50 and q.group(1) == '0' and int(q.group(2)) > 50, '%s; %s; %s' % (m.group(0), n.group(0), q.group(0)), 'chem/test_log.txt', 'P14', 'chuỗi 5 đòn: bấm dồn được phép nối đòn')
    m = re.search(r'SHIFT: giu ([\d.]+) cm/s, nha ([\d.]+)', s); w = re.findall(r'yaw camera (-?\d+), huong di (-?[\d.]+)', s)
    if m and w: ghi('T04', abs(float(m.group(1))-320) < 15 and abs(float(m.group(2))-180) < 15 and all(abs((float(a)-float(b)+180) % 360-180) < 10 for a, b in w), m.group(0)+'; hướng đi so với camera '+str(w), 'chem/test_log.txt', 'P14', 'chưa thử đi chéo hai phím')
m = re.findall(r'CAMERA GOC CAY: ([^\n]+)', doc('cay') or '')
if m: KQ['T03'] = dict(status='NOT_RUN', observed='đã xoay 360 độ ở %d chỗ, cần 3 và cần người xem ảnh cay_*.png: ' % len(m)+' | '.join(m), evidence='cay/test_log.txt', location='gốc cây gần P06, P09', conditions='')
for c, v in KQ.items():
    if v['status'] == 'FAIL' and not any(l[1] == c for l in LOI): loi('P1', c, 'xem test_log.csv', 'xem cột expected', v['observed'], '1/1', v['evidence'], 'A25')
F = list(csv.DictReader(open(os.path.join(G, 'kit/templates/test_log.csv'), encoding='utf-8-sig')))
with open(os.path.join(R, 'test_log.csv'), 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, F[0].keys()); w.writeheader()
    for r in F: r['build'] = B if r['case'] in KQ else ''; r.update(KQ.get(r['case'], {})); w.writerow(r)
D = os.path.join(R, 'defects.md'); cu = open(D, encoding='utf-8').read() if os.path.exists(D) else ''; tay = cu.split('<!-- TAY -->', 1)[1] if '<!-- TAY -->' in cu else '\n\n## Lỗi ghi tay\n\nChưa có.\n'
o = ['# Danh sách lỗi, bản %s' % (B or 'chưa có'), '', 'P0: không mở được hoặc văng. P1: mất điều khiển, hỏng tuyến, mất chức năng chính. P2: lỗi phụ. Trường hợp chưa thử nằm trong test_log.csv với NOT_RUN.', '', '| Mức | Ca | Các bước | Mong đợi | Thực tế | Tần suất | Bằng chứng | Thẻ mở lại | Bản sửa | Thử lại |', '|---|---|---|---|---|---|---|---|---|---|']
o += ['| '+' | '.join(str(x).replace('|', '/') for x in l)+' | | |' for l in LOI]
if not LOI: o += ['', 'Phần máy đo không thấy lỗi.' if KQ else 'Chưa chạy bài nào.']
open(D, 'w', encoding='utf-8', newline='\n').write('\n'.join(o)+'\n\n<!-- TAY -->'+tay); print({k: v['status'] for k, v in KQ.items()}, 'loi', len(LOI))
