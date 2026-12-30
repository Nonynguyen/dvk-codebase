"""Decide OpenGL/DirectX by correlating normal divergence with baked curvature (white = convex)."""
import numpy as np,subprocess
M='E:/Model/Ghostblade fix new/02_GEO/Bake/Map/'
def rd(f,s=2048,ch=3):
    r=subprocess.run(['ffmpeg','-v','error','-i',M+f,'-vf',f'scale={s}:{s}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,'u1').reshape(s,s,3).astype('f4')/255
for n,a,b in(('ArmorUpper','Armor/Armor upper/armor_normal_normal.png','Armor/Armor upper/armor_curve.png'),('ArmorLower','Armor/Armor downper/armor downper_normal.png','Armor/Armor downper/armor downper_normal_curve.png'),('Cloth','Clothes/clothes_normal.png','Clothes/clothes_curve.png'),('PK','PK/PK_normal.png','PK/PK_curve.png'),('Head','Body/body_head_normal.png','Body/body_head_curve.png'),('Body','Body/body_body1_normal.png','Body/body_body1_curve.png')):
    x=rd(a);c=rd(b)[...,0];nx=x[...,0]*2-1;ny=x[...,1]*2-1
    dx=(np.roll(nx,-1,1)-np.roll(nx,1,1));dyup=(np.roll(ny,1,0)-np.roll(ny,-1,0))
    m=(np.abs(c-.5)>.04)&(np.abs(c-.5)<.45)&(np.abs(nx)<.7)&(np.abs(ny)<.7)
    cc=lambda u:np.corrcoef(u[m],c[m])[0,1]
    print(n,'mean curve %.3f'%np.median(c),'X %.3f'%cc(dx),'Y-up %.3f'%cc(dyup),'=>','OpenGL' if cc(dx)*cc(dyup)>0 else 'DirectX')
