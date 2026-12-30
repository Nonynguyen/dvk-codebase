"""Bieu tuong san pham tu anh dung kiem cua A07 (tai san cua du an). Ghi Build/Windows/Application.ico; UBT tu nhan khi bien dich ban game."""
import os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); G = os.path.join(D, '../..'); OUT = os.path.join(G, 'game/DaoVongKiem/Build/Windows/Application.ico')
im = Image.open(os.path.join(G, 'kit/reports/A07/01/kiem_hilt.png')).convert('RGB').crop((40, 780, 1080, 1820)).resize((512, 512), Image.LANCZOS)
m = Image.new('L', (2048, 2048)); ImageDraw.Draw(m).rounded_rectangle((16, 16, 2032, 2032), 360, fill=255); m = m.resize((512, 512), Image.LANCZOS)
o = Image.new('RGBA', (512, 512)); o.paste(im, (0, 0), m); ImageDraw.Draw(o).rounded_rectangle((6, 6, 505, 505), 90, outline=(176, 146, 92, 255), width=8)
os.makedirs(os.path.dirname(OUT), exist_ok=True); o.save(OUT, sizes=[(s, s) for s in (256, 128, 64, 48, 32, 24, 16)]); o.save(os.path.join(D, 'bieu_tuong.png')); print(os.path.getsize(OUT))
