# -*- coding: utf-8 -*-
"""Chọn bộ đánh thường. python doi_chuoi.py light | cu   rồi chạy: bash pipeline/ue_final/ue_canh.sh py b4_nhan_vat
light = AS_Light1..4 (Sword - light combo, CC0); cu = AS_Combo1..5. Clip của cả hai bộ đều nằm sẵn trong dự án."""
import json, os, re, sys
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cau_hinh.json'); s = open(f, encoding='utf-8').read(); j = json.loads(s)
bo = {'light': ['AS_Light%d' % i for i in range(1, 5)], 'cu': ['AS_Combo%d' % i for i in range(1, 6)]}[sys.argv[1]]
s, a = re.subn(r'("chuoi"\s*:\s*)\[[^\]]*\]', lambda m: m[1]+json.dumps(bo), s, count=1)
b = dict(j['anim']['blend_noi'], AS_Light1=.05, AS_Light2=.05, AS_Light3=.05, AS_Light4=.15)
s, c = re.subn(r'("blend_noi"\s*:\s*)\{[^}]*\}', lambda m: m[1]+json.dumps(b), s, count=1); assert a == c == 1; json.loads(s)
open(f, 'w', encoding='utf-8').write(s); print('chuoi =', bo)
