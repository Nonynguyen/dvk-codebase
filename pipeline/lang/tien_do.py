# -*- coding: utf-8 -*-
"""Bảng tiến trình dựng làng.
  python tien_do.py chay [cong=4046] [dia_chi=0.0.0.0]   mở trang (4045 bị trình duyệt chặn: ERR_UNSAFE_PORT) (chỉ phục vụ thư mục tien_do/, chỉ đọc)
  python tien_do.py lam L01 "đang làm gì"     đặt bước và việc đang làm
  python tien_do.py ghi L01 "nội dung" [loi|dat]   thêm dòng nhật ký
  python tien_do.py viec L01 2 [xong|loi]     đánh dấu việc con thứ 2
  python tien_do.py xong|loi|doi L01 "kết quả"     đóng bước; doi = chờ chủ dự án
  python tien_do.py so "tên" "giá trị" "ngưỡng" [dat|loi]   số đo
  python tien_do.py anh L01 tệp "chú thích"   chép (thu nhỏ) ảnh vào trang; bước chưa có ảnh thì không đóng được
  python tien_do.py nghi "lý do"              không còn việc nào đang chạy"""
import sys, os, json, time, subprocess
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tien_do'); F = D+'/tien_do.json'
def doc():
    with open(F, encoding='utf-8') as f: j = json.load(f)
    if not isinstance(j.get('dang'), list): j['dang'] = [j['dang']] if j.get('dang') else []
    return j
def khoa():
    # nhiều agent cùng ghi: giữ tệp khóa trong lúc đọc rồi ghi; khóa sót quá 15 giây thì bỏ
    import atexit; k = D+'/khoa.tam'
    for _ in range(400):
        try: os.close(os.open(k, os.O_CREAT | os.O_EXCL)); atexit.register(lambda: os.path.exists(k) and os.remove(k)); return
        except (FileExistsError, PermissionError):
            try:
                if time.time()-os.path.getmtime(k) > 15: os.remove(k)
            except OSError: pass
            time.sleep(.05)
    raise SystemExit('bảng tiến trình đang bị khóa')
def luu(j):
    j['cap_nhat'] = time.time(); t = F+'.tam'
    with open(t, 'w', encoding='utf-8') as f: json.dump(j, f, ensure_ascii=False, indent=1); f.flush(); os.fsync(f.fileno())      # máy tắt đột ngột cũng không mất bảng
    for _ in range(20):      # Windows: trang đang đọc thì thử lại
        try: os.replace(t, F); return
        except PermissionError: time.sleep(.05)
    raise SystemExit('không ghi được '+F)
def may(nho={}):
    """UE, Blender, card đồ họa. Hỏi máy tối đa 5 giây một lần."""
    if time.time()-nho.get('t', 0) < 5: return nho['v']
    v = dict(chay=[], gpu=None); co = dict(creationflags=0x08000000) if os.name == 'nt' else {}
    try:
        s = subprocess.run(['tasklist', '/fo', 'csv', '/nh'], capture_output=True, text=True, errors='ignore', timeout=8, **co).stdout.lower()
        v['chay'] = [n for k, n in (('"unrealeditor', 'Unreal'), ('"blender.exe', 'Blender'), ('"unrealbuildtool', 'Biên dịch C++'), ('"daovongkiem', 'Bản game')) if k in s]
    except Exception: pass
    try: v['gpu'] = int(subprocess.run(['nvidia-smi', '--query-gpu=utilization.gpu', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=8, **co).stdout.split()[0])
    except Exception: pass
    nho.update(t=time.time(), v=v); return v
def chay(cong=4046, dc='0.0.0.0'):
    import http.server, functools
    class H(http.server.SimpleHTTPRequestHandler):
        def do_GET(s):
            if s.path.split('?')[0] == '/may.json':
                b = json.dumps(dict(may(), gio=time.time())).encode(); s.send_response(200); s.send_header('Content-Type', 'application/json'); s.send_header('Content-Length', str(len(b))); s.end_headers(); s.wfile.write(b)
            else: super().do_GET()
        def list_directory(s, p): s.send_error(404)
        def end_headers(s): s.send_header('Cache-Control', 'no-store'); super().end_headers()
        def log_message(s, *a): pass
    http.server.ThreadingHTTPServer((dc, int(cong)), functools.partial(H, directory=D)).serve_forever()
def am():
    """Chép tiếng của làng vào trang để nghe thử: tiếng ngắn giữ WAV, bản lặp dài nén MP3 cho nhẹ. Ghi am/am.json."""
    import shutil, subprocess
    N = D+'/../../../audio/'; os.makedirs(D+'/am', exist_ok=True); g = {}
    for m in json.load(open(N+'lang/am_lang.json', encoding='utf-8'))['am']:
        t = m['ten']+('.mp3' if m['lap'] else '.wav')
        if m['lap']: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', N+m['tep'], '-b:a', '192k', D+'/am/'+t], check=True)
        else: shutil.copyfile(N+m['tep'], D+'/am/'+t)
        g.setdefault(m['nhom'], dict(ma=m['nhom'], ten=m['mo_ta'], lap=m['lap'], tep=[]))['tep'].append(t)
    json.dump(list(g.values()), open(D+'/am/am.json', 'w', encoding='utf-8'), ensure_ascii=False); print(len(g), 'nhóm tiếng')
def main(a):
    l = a[0]
    if l == 'chay': return chay(*a[1:])
    if l == 'am': return am()
    khoa(); j = doc(); t = time.time(); b = next((x for x in j['buoc'] if len(a) > 1 and x['ma'] == a[1]), None)
    if l in ('lam', 'ghi', 'viec', 'xong', 'loi', 'doi', 'anh') and not b: raise SystemExit('không có bước '+a[1])
    ky = lambda noi, loai='': j['nhat_ky'].append(dict(luc=t, ma=b['ma'] if b else '', noi=noi, loai=loai))
    if l == 'lam':
        b['tt'] = 'lam'; b.setdefault('bat', t); b.pop('het', None); j['dang'] = [x for x in j['dang'] if x['ma'] != a[1]]+[dict(ma=a[1], noi=a[2], tu=t)]; ky(a[2])
    elif l == 'ghi': ky(a[2], a[3] if len(a) > 3 else '')
    elif l == 'viec': b['viec'][int(a[2])-1]['tt'] = a[3] if len(a) > 3 else 'xong'
    elif l in ('xong', 'loi', 'doi'):
        if l == 'xong' and not any(x['ma'] == a[1] for x in j['anh']): raise SystemExit(a[1]+' chưa có ảnh nào trên trang. Thêm bằng: tien_do.py anh '+a[1]+' tệp "chú thích"')
        b.update(tt=l, het=t, ket=a[2]); ky(a[2], {'xong': 'dat', 'loi': 'loi', 'doi': ''}[l]); j['dang'] = [x for x in j['dang'] if x['ma'] != a[1]]
        if l == 'xong': [v.update(tt='xong') for v in b['viec'] if not v.get('tt')]
    elif l == 'so':
        j['so'] = [x for x in j['so'] if x['ten'] != a[1]]+[dict(ten=a[1], gia=a[2], muc=a[3] if len(a) > 3 else '', kq=a[4] if len(a) > 4 else '')]
    elif l == 'anh':
        from PIL import Image
        n = '%s_%s.jpg' % (a[1], os.path.splitext(os.path.basename(a[2]))[0]); im = Image.open(a[2]).convert('RGB'); im.thumbnail((1600, 1600)); im.save(D+'/anh/'+n, quality=84)
        j['anh'] = [x for x in j['anh'] if x['tep'] != n]+[dict(tep=n, ten=a[3], ma=a[1], luc=t)]
    elif l == 'nghi': j['dang'] = []; j['nghi'] = a[1]
    else: raise SystemExit(__doc__)
    luu(j)
if __name__ == '__main__': main(sys.argv[1:] or ['?'])
