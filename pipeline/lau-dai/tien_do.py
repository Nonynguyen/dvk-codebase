# -*- coding: utf-8 -*-
"""Bảng tiến trình dựng lâu đài. Cùng lệnh với pipeline/lang/tien_do.py, dữ liệu riêng, cổng 4048.
  python tien_do.py khoi     tạo bảng mới từ kế hoạch (không đè bảng đang có)
  python tien_do.py chay     mở trang, chỉ máy này xem được"""
import sys, os, json, re, time, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); G = os.path.join(H, '../lang/tien_do.py'); sys.dont_write_bytecode = True
_s = importlib.util.spec_from_file_location('td_lang', G); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T); T.D = H+'/tien_do'; T.F = T.D+'/tien_do.json'
def khoi():
    if os.path.exists(T.F): raise SystemExit('đã có bảng')
    s = open(H+'/../../docs/lau-dai/ke_hoach_lau_dai.html', encoding='utf-8').read(); s = s[s.index('const B=[')+8:]; s = s[:s.index('].map(a=>')+1]
    os.makedirs(T.D+'/anh', exist_ok=True); B = json.loads(re.sub(r'(?<!\\)\'', '"', s))
    T.luu(dict(cap_nhat=time.time(), dang=[], buoc=[dict(ma=b[0], ten=b[1], tt='cho', phut=b[2], can=b[3], duyet=b[4], dat=b[7], viec=[dict(t=v) for v in b[5]]) for b in B], nhat_ky=[], so=[], anh=[], nghi='Chuẩn bị'))
if __name__ == '__main__':
    a = sys.argv[1:]
    khoi() if a[:1] == ['khoi'] else T.chay(4048, '127.0.0.1') if a[:1] == ['chay'] else T.main(a or ['?'])
