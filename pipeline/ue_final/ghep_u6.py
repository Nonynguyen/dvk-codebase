from PIL import Image; import sys
A=sys.argv[1]+'/'; im=Image.new('RGB',(1280*2,720*5))
for i in range(5):
    for j,k in enumerate(('toi','lui')): im.paste(Image.open(A+'P%d_%s.png'%(11+i,k)).convert('RGB').resize((1280,720),3),(j*1280,i*720))
im.save(A+'tam_mat.jpg',quality=88)
