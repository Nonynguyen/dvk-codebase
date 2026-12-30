# -*- coding: utf-8 -*-
"""Chạy nhiều nhóm trong một lần mở Unreal, đỡ thời gian khởi động. Dừng ở nhóm đầu tiên có lỗi.
bash ue_canh.sh py nhieu_nhom DVK_NHOM=b2_vat_lieu,b3_luoi,b5_canh"""
import os, runpy, unreal
D = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
for n in os.environ['DVK_NHOM'].split(','):
    ok = '%s/ket_qua/%s.OK' % (D, n)
    if os.path.exists(ok): os.remove(ok)
    runpy.run_path('%s/%s.py' % (D, n), run_name='__main__')
    if not os.path.exists(ok): unreal.log_warning('DVKV2 dung o '+n); break
else: open(D+'/ket_qua/nhieu_nhom.OK', 'w').close()
