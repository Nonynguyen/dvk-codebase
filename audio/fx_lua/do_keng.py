"""Tìm nốt ngân kiểu chuông trong giây đầu: đỉnh phổ hẹp trên 400 Hz còn nổi ở nhiều khung liên tiếp. python do_keng.py"""
import os,numpy as np; from scipy.io import wavfile; from scipy.ndimage import median_filter
O=os.path.dirname(os.path.abspath(__file__))
for ten in [d+'/Phep_'+k for d in ('ban_keng_v3','thu') for k in 'ABC']+['thu/Cui_C']:
    s,x=wavfile.read(f'{O}/{ten}.wav'); x=x/32768; N=8192; w=np.hanning(N); F=np.fft.rfftfreq(N,1/s)
    S=np.array([20*np.log10(np.abs(np.fft.rfft(x[i:i+N]*w))+1e-6) for i in range(0,s-N,1024)]); noi=S-median_filter(S,(1,41)); m=np.median(noi,0); v=(F>400)&(F<8000); i=np.flatnonzero(v&(m>9))
    print('%-20s dinh hep ben nhat %.1f dB tai %4.0f Hz | so vach noi >9 dB: %d %s'%(ten,m[v].max(),F[v][m[v].argmax()],i.size,F[i][:10].astype(int)))
