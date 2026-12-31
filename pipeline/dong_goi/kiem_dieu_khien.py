"""kiem_dieu_khien.py <thu muc anim> <thu muc clip>: combo du 4 don (chuoi mac dinh tu 25-12), chong kiem nhac len khong kep, Esc thoat duoc."""
import sys, re, os
a, c = sys.argv[1:3]; doc = lambda d, f: open(os.path.join(d, f), encoding='utf-8-sig', errors='replace').read() if os.path.exists(os.path.join(d, f)) else ''
s, g = doc(a, 'test_log.txt'), doc(a, 'game.log'); loi = 0
def xet(ten, dat, ct): global loi; loi += not dat; print('%-34s %-10s %s' % (ten, 'dat' if dat else 'KHONG DAT', ct[:230]))
for n in ('dung yen', 'dang chay'):
    m = re.search(r'COMBO %s:([^|]*)\|[^\n]*khoa=(\d)' % n, s); t = re.findall(r'(\d+)@', m.group(1)) if m else []; xet('combo 4 don, '+n, bool(m) and all(str(i) in t for i in range(1, 5)) and m.group(2) == '0', m.group(0) if m else 'khong co dong COMBO')
m = re.findall(r'CHONG KIEM: khoa sau khi nhac=(\d)', s); xet('chong kiem (D-pad)', bool(m) and set(m) == {'0'}, str(m))
for d, ten in ((a, 'anim'), (c, 'clip')):
    t, l = doc(d, 'test_log.txt'), doc(d, 'game.log'); xet('Esc thoat, '+ten, 'Bam ESC' in t and 'ESC khong thoat' not in t and 'LogExit: Exiting' in l, 'Bam ESC: %s, thoat sach: %s' % ('Bam ESC' in t, 'LogExit: Exiting' in l))
print('phim F: xem anh trong', c, len([f for f in os.listdir(c) if f.endswith('.png')]) if os.path.isdir(c) else 0, 'anh'); sys.exit(bool(loi))
