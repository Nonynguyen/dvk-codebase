import glob,os,sys; O=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,O+'/../_nguon'); sys.dont_write_bytecode=True
import numpy as np; from scipy.io import wavfile; from kiem_am import to100
for f in sorted(glob.glob(O+'/*.wav')+glob.glob(O+'/../fx_heavy/*Xe*.wav')+glob.glob(O+'/../SFX_Kiem_Vut*.wav')):
    s,x=wavfile.read(f); x=x/32768; i=np.abs(x).argmax(); a=x[max(0,i-2400):i+4800]; P=np.abs(np.fft.rfft(a*np.hanning(a.size)))**2; F=np.fft.rfftfreq(a.size,1/s)
    print('%-26s K100 %.1f  tam pho %5.0f Hz  phan 2,5-8k %.0f%%  cuoi tep %.4f'%(os.path.basename(f),to100(x[None]),(P*F).sum()/P.sum(),100*P[(F>2500)&(F<8000)].sum()/P.sum(),np.abs(x[-48:]).max()))
