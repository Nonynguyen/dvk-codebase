"""python ghep_anh.py <thu muc>: ghep 6 anh shots thanh tong.jpg de xem nhanh."""
import sys, os
from PIL import Image
d = sys.argv[1]; W = Image.new('RGB', (1920, 1620))
for i, k in enumerate(['P01', 'P06', 'P10', 'P14', 'P18', 'P18_back']):
    p = os.path.join(d, k+'.png')
    if os.path.exists(p): W.paste(Image.open(p).convert('RGB').resize((960, 540), Image.LANCZOS), ((i % 2)*960, (i//2)*540))
W.save(os.path.join(d, 'tong.jpg'), quality=90)
