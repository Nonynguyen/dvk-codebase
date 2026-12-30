"""Local progress board. Listens on 127.0.0.1 only (extra allowed host names: env DVK_HOST, comma separated) and serves only images and mp4 videos under kit/reports."""
import json, os, subprocess, hashlib, threading
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse, parse_qs
HERE=Path(__file__).resolve().parent; REP=HERE.parent.parent/'kit'/'reports'; CACHE=HERE/'thumbs'; CACHE.mkdir(exist_ok=True)
PORT=8765; EXT={'.png':'image/png','.jpg':'image/jpeg','.mp4':'video/mp4'}; gate=threading.Semaphore(3)
def images():
    out=[]
    for p in REP.rglob('*'):
        if p.suffix.lower() in EXT:
            try: s=p.stat()
            except OSError: continue
            r=p.relative_to(REP); q=r.parts
            out.append({'p':r.as_posix(),'t':s.st_mtime,'k':q[1] if q[0]=='MOCK' and len(q)>2 else q[0],'n':p.stem})
    return sorted(out,key=lambda x:-x['t'])
def find(rel):
    p=(REP/rel).resolve()
    return p if p.is_relative_to(REP) and p.suffix.lower() in EXT and p.is_file() else None
def thumb(p):
    t=CACHE/(hashlib.md5(f'{p}{p.stat().st_mtime_ns}'.encode()).hexdigest()+'.jpg')
    if not t.exists():
        with gate:
            tmp=t.with_name(t.stem+f'_{threading.get_ident()}.jpg')
            r=subprocess.run(['ffmpeg','-v','error','-y','-i',str(p),'-vf',"scale='min(720,iw)':-2",'-frames:v','1','-q:v','4',str(tmp)],creationflags=0x08000000)
            if r.returncode or not tmp.exists(): return p
            tmp.replace(t)
    return t
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def out(self,b,ct,cache='no-store'):
        self.send_response(200); self.send_header('Content-Type',ct); self.send_header('Content-Length',str(len(b))); self.send_header('Cache-Control',cache); self.end_headers(); self.wfile.write(b)
    def video(self,p):
        n=p.stat().st_size; a,b=0,n-1; g=self.headers.get('Range','')
        if g.startswith('bytes='):
            x,_,y=g[6:].split(',')[0].partition('-')
            try:
                if x: a=int(x); b=min(int(y),n-1) if y else n-1
                else: a=max(n-int(y),0)
            except ValueError: return self.send_error(400)
            if a>b or a>=n: return self.send_error(416)
        self.send_response(206 if g else 200); self.send_header('Content-Type','video/mp4'); self.send_header('Accept-Ranges','bytes'); self.send_header('Content-Length',str(b-a+1))
        if g: self.send_header('Content-Range',f'bytes {a}-{b}/{n}')
        self.end_headers()
        with open(p,'rb') as f: f.seek(a); self.wfile.write(f.read(b-a+1))
    def do_GET(self):
        if self.headers.get('Host','').split(':')[0] not in ('127.0.0.1','localhost',*filter(None,os.environ.get('DVK_HOST','').split(','))): return self.send_error(403)
        u=urlparse(self.path); q=parse_qs(u.query)
        try:
            if u.path=='/': return self.out((HERE/'index.html').read_bytes(),'text/html; charset=utf-8')
            if u.path=='/data':
                d=json.loads((HERE/'tracks.json').read_text(encoding='utf8')); d['images']=images()
                return self.out(json.dumps(d,ensure_ascii=False).encode(),'application/json; charset=utf-8')
            if u.path in ('/img','/thumb'):
                p=find(q.get('p',[''])[0])
                if p and p.suffix.lower()=='.mp4' and u.path=='/img': return self.video(p)
                if p:
                    f=thumb(p) if u.path=='/thumb' else p
                    if f.suffix.lower()=='.mp4': return self.send_error(404)
                    return self.out(f.read_bytes(),EXT[f.suffix.lower()],'max-age=86400')
            self.send_error(404)
        except (ConnectionError,OSError): pass
if __name__=='__main__': ThreadingHTTPServer(('127.0.0.1',PORT),H).serve_forever()
