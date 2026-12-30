"""Ghi tai may moi giay: gio, CPU toan may, CPU cua UE dang do, 3 tien trinh khac nang nhat, GPU, xung GPU, W. python tai.py <ra.csv> <giay>"""
import sys, time, subprocess, psutil
f = open(sys.argv[1], 'w', encoding='utf8'); f.write('gio,cpu,cpu_ue,khac,gpu,mhz,w,vram\n'); T = time.time()+float(sys.argv[2]); ds = {}; DA = set()
def khong_tiet_kiem(pid):
    """Chi tien trinh UE dang do cua minh (khoa bao dam chi co mot): tat EcoQoS, vi ban do chay khong co cua so nen Windows coi la chay nen."""
    import ctypes as c
    class St(c.Structure): _fields_ = [('v', c.c_ulong), ('m', c.c_ulong), ('s', c.c_ulong)]
    k = c.WinDLL('kernel32', use_last_error=True); k.OpenProcess.restype = c.c_void_p; h = k.OpenProcess(0x0200, False, pid); x = St(1, 1, 0)
    r = k.SetProcessInformation(c.c_void_p(h), 4, c.byref(x), c.sizeof(x)) if h else 0; k.CloseHandle(c.c_void_p(h)) if h else None
    psutil.Process(pid).nice(psutil.ABOVE_NORMAL_PRIORITY_CLASS); return r
N = psutil.cpu_count(); psutil.cpu_percent()
while time.time() < T:
    time.sleep(1); ue = 0; kh = []
    for p in psutil.process_iter(['pid', 'name']):
        try: q = ds.setdefault(p.pid, p); c = q.cpu_percent()/N
        except psutil.Error: continue
        n = p.info['name'] or ''
        if n == 'UnrealEditor-Cmd.exe':
            ue += c
            if p.pid not in DA: DA.add(p.pid); print('tat EcoQoS', p.pid, khong_tiet_kiem(p.pid), flush=True)
        elif 'Idle' not in n and c > .5: kh.append((c, '%s:%d' % (n, p.pid)))
    g = subprocess.run(['nvidia-smi', '--query-gpu=utilization.gpu,clocks.sm,power.draw,memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True).stdout.strip().replace(' ', '')
    f.write('%s,%.0f,%.0f,%s,%s\n' % (time.strftime('%T'), psutil.cpu_percent(), ue, ' '.join('%s=%.0f' % (b, a) for a, b in sorted(kh)[::-1][:3]), g)); f.flush()
