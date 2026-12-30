# -*- coding: utf-8 -*-
"""Bảng theo dõi riêng của hiệu ứng thời tiết. Cùng lệnh với pipeline/lang/tien_do.py nhưng ghi vào vfx/weather/mockup.
  python tien_do.py chay [cong=4047] [dia_chi=127.0.0.1]"""
import sys, os
G = os.path.dirname(os.path.abspath(__file__)); D = G
while not os.path.exists(D+'/.dvk_root'): D = os.path.dirname(D)
sys.path.insert(0, D+'/pipeline/lang'); sys.dont_write_bytecode = True
import tien_do as T
T.D = os.path.normpath(G+'/../mockup'); T.F = T.D+'/tien_do.json'; os.makedirs(T.D+'/anh', exist_ok=True)
a = sys.argv[1:] or ['?']
if a[0] == 'chay': T.chay(a[1] if len(a) > 1 else 4047, a[2] if len(a) > 2 else '127.0.0.1')
else: T.main(a)
