# Lägger in konstpauser i rösten: python3 paus.py in.wav ut.wav 14.45:0.45 22.30:0.30   (tid i in-filen : sekunder tystnad)
# Kör EFTER tight.py och FÖRE den sista whisper-körningen (ord.py), så att bild- och texttiderna blir rätt.
import sys,subprocess,wave,numpy as np
i,o,*ps=sys.argv[1:];sr=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',i,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).astype(np.float32)
ut=[];a=0;lagt=0
for t,d in sorted(tuple(map(float,p.split(':'))) for p in ps):
    c=int(t*sr);w=int(.15*sr);h=480          # tystaste 10 ms inom 0,15 s, så att inget ord klipps av
    if not a+h<c<len(x):sys.exit(f'{t}: ogiltig tid')
    k=min(range(max(a+h,c-w),min(len(x)-h,c+w),h//2),key=lambda j:float(np.abs(x[j:j+h]).max()))
    niva=20*np.log10(np.abs(x[k:k+h]).max()/32768+1e-9);s=x[a:k+h//2].copy();s[-120:]*=np.linspace(1,0,120)
    if niva>-30:print(f'VARNING {t}: ingen paus i talet här ({niva:.0f} dB), ordet kan klippas')
    ut+=[s,np.zeros(int(d*sr),np.float32)];print(f'paus {d}s, i ut-filen {(k+h//2)/sr+lagt:.2f} till {(k+h//2)/sr+lagt+d:.2f}');lagt+=d;a=k+h//2
ut.append(x[a:]);y=np.concatenate(ut)
w=wave.open(o,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.astype(np.int16).tobytes());w.close();print(len(x)/sr,'->',len(y)/sr)
