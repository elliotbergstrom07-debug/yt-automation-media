# Kortar tystnader i rösten till max GAP sekunder: python3 tight.py in.mp3 ut.wav [gap] [tempo]
import subprocess,sys,numpy as np,wave
i,o=sys.argv[1:3];gap=float(sys.argv[3]) if len(sys.argv)>3 else .13;tempo=sys.argv[4] if len(sys.argv)>4 else '1.05'
sr=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',i,'-af',f'atempo={tempo}','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)
h=480;n=len(x)//h
db=np.array([20*np.log10(np.abs(x[k*h:k*h+h]).max()/32768+1e-9) for k in range(n)])
q=db<-38;keep=np.ones(n,bool);k=0;g=int(gap*100)
while k<n:
    if q[k]:
        e=k
        while e<n and q[e]:e+=1
        if e-k>g:keep[k+g*2//3:e-(g-g*2//3)]=False
        k=e
    else:k+=1
out=[];k=0
while k<n:
    if keep[k]:
        e=k
        while e<n and keep[e]:e+=1
        s=x[k*h:e*h].copy();s[:240]*=np.linspace(0,1,240);s[-240:]*=np.linspace(1,0,240);out.append(s);k=e
    else:k+=1
y=np.concatenate(out);w=wave.open(o,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.astype(np.int16).tobytes());w.close();print(len(x)/sr,'->',len(y)/sr)
