"""python ghep.py <ra.jpg> <so cot> <co o> <anh[=nhan]>..."""
import sys
from PIL import Image,ImageDraw,ImageFont
ra,c,s=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',max(16,s//26));fs=[a.split('=') for a in sys.argv[4:]];r=-(-len(fs)//c);o=Image.new('RGB',(c*s,r*s),(20,20,22));d=ImageDraw.Draw(o)
for i,f in enumerate(fs):
    x,y=i%c*s,i//c*s;m=Image.open(f[0]).convert('RGB');m.thumbnail((s-4,s-4),Image.LANCZOS);o.paste(m,(x,y));t=f[1] if len(f)>1 else ''
    if t:b=d.textbbox((x+8,y+6),t,font=F);d.rectangle((b[0]-4,b[1]-3,b[2]+4,b[3]+3),fill=(0,0,0));d.text((x+8,y+6),t,font=F,fill='white')
o.save(ra,quality=90)
