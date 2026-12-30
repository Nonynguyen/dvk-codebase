# -*- coding: utf-8 -*-
"""perf.py them <thu muc> <ten> <build> <muc> <gpu ranh> <nen truoc> <nen sau> <json chuan hoa> | bang <thu muc>. So FPS va P95 lay tu kit/tools/frame_stats.py."""
import sys, os, json, subprocess, time
sys.stdout.reconfigure(encoding='utf-8'); G = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); v, R = sys.argv[1:3]; P = os.path.join(R, 'perf.json')
J = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
if v == 'them':
    ten, bd, muc, ranh, n1, n2, c = sys.argv[3:10]
    r = subprocess.run([sys.executable, os.path.join(G, 'kit/tools/frame_stats.py'), os.path.join(R, ten+'.csv')], capture_output=True, text=True); s = json.loads(r.stdout)
    J[ten] = dict(build_id=bd, luc=time.strftime('%Y-%m-%d %H:%M:%S'), do_phan_giai='1920x1080', muc={'3': 'Epic', '2': 'High'}.get(muc, muc), gpu_ranh_truoc_luot=ranh == '1', nen_truoc=n1, nen_sau=n2, **s, chi_tiet=json.loads(c)); json.dump(J, open(P, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('| Lượt | Mức | Giây | FPS tb | P95 ms | Max ms | Game | Render | GPU | GPU rảnh | Đạt |\n|---|---|---|---|---|---|---|---|---|---|---|')
for k, x in sorted(J.items()):
    d = x['chi_tiet']; print('| %s | %s | %.1f | %.1f | %.1f | %.1f | %s | %s | %s | %s | %s |' % (k, x['muc'], x['duration_seconds'], x['mean_fps'], x['p95_ms'], x['max_ms'], d.get('GameThreadTime'), d.get('RenderThreadTime'), d.get('GPUTime'), 'có' if x['gpu_ranh_truoc_luot'] else 'KHÔNG', 'đạt' if x['target_met'] else 'không'))
