#!/usr/bin/env python3
"""DAC Short i formatet "52 minuter". python3 short52.py plan.json ut.mp4 [--ark ark.jpg]
Bygger 1080x1920/30 fps ur plan.json (se plan_exempel.json): bilder med rörelse, klipp, dokumentkort,
klockor/topptext, textning och egna ljudeffekter. Kräver ffmpeg, numpy, Pillow och Anton.ttf.
Valfritt ljud (28 dec): "whoosh":0 stänger av svischet vid klipp, "whoosh":1 på ett shot slår på det där.
"miljo":[[från,till,"rum|regn|vind|lysror|folk|puls",styrka]] lägger platsens ljud under rösten (börja på .015, puls .12).
"tyst":[[från,till]] tystar allt utom rösten. "text"-rad med två extra värden [.., "turkos", 110] = dialog: färg och sidoförskjutning per röst.
Utan nycklarna låter allt som förut."""
import json,sys,subprocess,math,os,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
W,H,FPS,SR=1080,1920,30,48000
P=json.load(open(sys.argv[1]));OUT=sys.argv[2]
FONT=P.get('font','Anton.ttf')
COL=dict(vit=(255,255,255),gul=(255,206,40),rod=(255,59,48),turkos=(80,240,220),svart=(20,20,20),bla=(35,70,170))
_f={}
def font(s):
    if s not in _f:_f[s]=ImageFont.truetype(FONT,s)
    return _f[s]
def text_im(t,size,col,stroke=None,maxw=980):
    stroke=stroke if stroke is not None else max(5,size//9)
    while size>30:
        b=font(size).getbbox(t,stroke_width=stroke)
        if b[2]-b[0]<=maxw:break
        size-=4
    im=Image.new('RGBA',(b[2]-b[0]+30,b[3]-b[1]+30));d=ImageDraw.Draw(im)
    o=(15-b[0],15-b[1])
    d.text((o[0]+4,o[1]+8),t,font=font(size),fill=(0,0,0,170),stroke_width=stroke,stroke_fill=(0,0,0,170))
    d.text(o,t,font=font(size),fill=COL[col],stroke_width=stroke,stroke_fill=(0,0,0))
    return im
def paste_c(fr,im,cx,cy,scale=1,rot=0,alpha=1):
    if scale!=1:im=im.resize((max(1,int(im.width*scale)),max(1,int(im.height*scale))),Image.BICUBIC)
    if rot:im=im.rotate(rot,expand=True,resample=Image.BICUBIC)
    if alpha<1:im=im.copy();im.putalpha(im.getchannel('A').point(lambda v:int(v*alpha)))
    fr.paste(im,(int(cx-im.width/2),int(cy-im.height/2)),im)
def pop(dt):  # studs in
    if dt<0:return 0
    if dt>.22:return 1
    x=dt/.22;return .6+.4*(1+2.2*(x-1)**3+1.2*(x-1)**2)
_im={}
def load(p):
    if p not in _im:_im[p]=Image.open(p).convert('RGB')
    return _im[p]
def still(s,u,t):
    im=load(s['bild']);z0,z1=s.get('zoom',[1.0,1.12]);x0,y0=s.get('fran',s.get('mitt',[.5,.5]));x1,y1=s.get('till',s.get('mitt',[.5,.5]))
    e=u*u*(3-2*u);z=z0*(z1/z0)**e;cx=x0+(x1-x0)*e;cy=y0+(y1-y0)*e
    bw=min(im.width,im.height*W/H);w=bw/z;h=w*H/W
    a=s.get('skak',0)*math.exp(-6*t) if s.get('skak_kort') else s.get('skak',0)
    X=cx*im.width+a*w*.01*math.sin(t*41);Y=cy*im.height+a*w*.01*math.cos(t*53)
    X=min(max(X,w/2),im.width-w/2);Y=min(max(Y,h/2),im.height-h/2)
    return im.resize((W,H),Image.BICUBIC,box=(X-w/2,Y-h/2,X+w/2,Y+h/2))
_cl={}
def clip(s,t):
    k=s['klipp']
    if k not in _cl:
        r=subprocess.run(['ffmpeg','-v','error','-i',k,'-vf',f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},unsharp=5:5:0.5','-q:v','2','-f','image2pipe','-c:v','mjpeg','-'],capture_output=True).stdout
        fr=[];i=0
        while True:
            a=r.find(b'\xff\xd8\xff',i)
            if a<0:break
            b=r.find(b'\xff\xd9',a);fr.append(r[a:b+2]);i=b+2
        _cl[k]=fr
    import io
    fr=_cl[k];n=int((s.get('in',0)+t*s.get('fart',1))*FPS);im=Image.open(io.BytesIO(fr[min(n,len(fr)-1)])).convert('RGB')
    z=s.get('zoom')
    if z:
        w=W/z;h=H/z;cx,cy=s.get('mitt',[.5,.5]);X=min(max(cx*W,w/2),W-w/2);Y=min(max(cy*H,h/2),H-h/2)
        im=im.resize((W,H),Image.BICUBIC,box=(X-w/2,Y-h/2,X+w/2,Y+h/2))
    return im
def dokument(s,u,t):
    """papper ritat i kod över en skrivbordsbild: rubrik, rader, stämpel"""
    im=still(s,u,t).convert('RGB');im=ImageEnhance.Brightness(im).enhance(.75)
    p=Image.new('RGBA',(800,1040),(247,243,232,255));d=ImageDraw.Draw(p);y=50
    for r in s['rader']:
        if r=='-':d.line((60,y+8,740,y+8),fill=(40,40,40),width=5);y+=34;continue
        if r=='~':
            for _ in range(3):d.line((80,y+10,720,y+10),fill=(185,180,170),width=4);y+=44
            continue
        tx,sz,c=r;f=font(sz)
        while f.getbbox(tx)[2]>690:sz-=2;f=font(sz)
        b=f.getbbox(tx);d.text((400-(b[0]+b[2])/2,y),tx,font=f,fill=COL[c]);y+=int(sz*1.42)
    for st in s.get('stamplar',[]):
        dt=t-st['t']
        if dt<0:continue
        sc=1+max(0,(.12-dt)/.12)*1.3
        f=font(st.get('stl',150));b=f.getbbox(st['text']);q=Image.new('RGBA',(b[2]-b[0]+80,b[3]-b[1]+70));e=ImageDraw.Draw(q);c=COL[st.get('farg','rod')]
        e.rounded_rectangle((8,8,q.width-8,q.height-8),18,outline=c+(235,),width=11);e.text((40-b[0],35-b[1]),st['text'],font=f,fill=c+(235,))
        paste_c(p,q,400,st.get('y',800),sc*min(1,720/q.width),st.get('rot',9),min(1,dt/.05+.3))
    sh=Image.new('RGBA',(p.width+40,p.height+40),(0,0,0,110)).rotate(-3,expand=True)
    k=1.12+.05*u;ent=1-(1-min(1,t/.18))**3
    paste_c(im,sh,W/2+18,880+(1-ent)*900,k,0);paste_c(im,p,W/2,860+(1-ent)*900,k,-3,1)
    return im
def shot_frame(s,t,dur):
    u=min(1,t/dur)
    if 'klipp' in s:im=clip(s,t)
    elif 'rader' in s:im=dokument(s,u,t)
    else:im=still(s,u,t)
    if s.get('rodton') is not None and t>=s['rodton']:
        g=np.asarray(im.convert('L'),np.float32)/255;im=Image.fromarray(np.uint8(np.stack([np.clip(g*1.5,0,1)*235+12,g*52,g*48],-1)))
    if s.get('puls'):
        a=.5+.5*math.sin(t*s['puls']*2*math.pi);im=Image.blend(im,Image.new('RGB',(W,H),(255,20,10)),.05+.20*a)
    if s.get('morkt'):im=ImageEnhance.Brightness(im).enhance(s['morkt'])
    if t<.10 and s.get('blixt',1):im=Image.blend(im,Image.new('RGB',(W,H),(255,255,255)),.35*(1-t/.10))
    return im
def vign():
    y,x=np.mgrid[0:H,0:W];r=np.sqrt(((x-W/2)/(W*.75))**2+((y-H/2)/(H*.72))**2);return np.clip(1.08-.45*np.clip(r-.45,0,1),0,1)[...,None].astype(np.float32)
V=vign();SH=P['shots'];DUR=P['langd']
for i,s in enumerate(SH):s['slut']=SH[i+1]['t'] if i+1<len(SH) else DUR
_ti={}
def T(*a):
    if a not in _ti:_ti[a]=text_im(*a)
    return _ti[a]
def frame(t):
    s=[x for x in SH if x['t']<=t+1e-6][-1];im=shot_frame(s,t-s['t'],s['slut']-s['t'])
    im=Image.fromarray(np.uint8(np.asarray(im,np.float32)*V))
    for o in P.get('topp',[]):
        if o['t']<=t<o['till']:
            dt=t-o['t'];q=T(o['text'],o.get('stl',150),o.get('farg','gul'));paste_c(im,q,W/2,o.get('y',300),pop(dt),o.get('rot',3))
            if o.get('under'):paste_c(im,T(o['under'],o.get('ustl',76),'vit' if o.get('farg','gul')=='gul' else 'gul'),W/2,o.get('y',300)+o.get('stl',150)*.95,pop(dt-.08) or .01,o.get('rot',3))
    for c in P['text']:
        if c[0]<=t<c[1]:
            dt=t-c[0];k=pop(dt)
            f1,f2,dx=(c[4],c[4],c[5]) if len(c)>5 else ('vit','gul',0)   # dialog: egen färg och sida per röst
            for tx,sz,fg,y in((c[2],84,f1,1330),(c[3],112,f2,1448)):
                if tx:q=T(tx,sz,fg);m=max(0,W/2-30-q.width/2);paste_c(im,q,W/2+max(-m,min(m,dx)),y,k)
    return im
# ---- ljud
def ljud():
    n=int(DUR*SR);x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',P['rost'],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)[:n]
    v=np.zeros(n,np.float32);v[:len(x)]=x;v[-1200:]*=np.linspace(1,0,1200);v/=np.sqrt((v**2).mean())/.11
    m=np.zeros(n,np.float32);rng=np.random.default_rng(7)
    def add(t,y,g):
        a=max(0,int(t*SR));y=y[:max(0,n-a)];m[a:a+len(y)]+=(y*g).astype(np.float32)
    tt=lambda d:np.arange(int(d*SR))/SR
    def lp(y,k):
        c=np.ones(k)/k;return np.convolve(y,c,'same')
    def whoosh(d=.32):
        a=tt(d);z=lp(rng.standard_normal(len(a)),9)-lp(rng.standard_normal(len(a)),60)*.5;return z*np.sin(np.pi*a/d)**2.5*2
    def small():
        a=tt(.55);return np.sin(2*np.pi*(48*a+22*(1-np.exp(-a*22))/4))*np.exp(-a*7)+lp(rng.standard_normal(len(a)),6)*np.exp(-a*40)*.9
    def pip(f=1850,d=.11):a=tt(d);return np.sin(2*np.pi*f*a)*np.minimum(1,np.minimum(a,d-a)/.006)
    def motor(d=.9):
        a=tt(d);f=45+95*np.minimum(1,a/.45)-25*np.maximum(0,a-.5);ph=2*np.pi*np.cumsum(f)/SR
        return (sum(np.sin(ph*k)/k for k in range(1,9))+lp(rng.standard_normal(len(a)),14)*1.2)*np.minimum(1,a/.05)*np.minimum(1,(d-a)/.35)*.5
    def galler():
        a=tt(.7);return sum(np.sin(2*np.pi*f*a)*np.exp(-a*q) for f,q in((410,6),(873,8),(1320,10),(2110,14)))*.4
    def stig(d=1.2):a=tt(d);return np.sin(2*np.pi*(70*a+70*a*a))*(a/d)**2+lp(rng.standard_normal(len(a)),5)*(a/d)**3
    kind=dict(whoosh=whoosh,small=small,pip=pip,motor=motor,galler=galler,stig=stig,ding=lambda:sum(np.sin(2*np.pi*f*tt(.9))*np.exp(-tt(.9)*5) for f in(1318,1976))*.5,surr=lambda:np.sign(np.sin(2*np.pi*150*tt(.35)))*.4)
    for i,s in enumerate(SH):
        if i and s.get('whoosh',P.get('whoosh',1)):add(s['t']-.16,whoosh(),.075)
    for e in P.get('fx',[]):add(e[0],kind[e[1]](),e[2] if len(e)>2 else .16)
    a=np.arange(n)/SR;m+=(np.sin(2*np.pi*55*a)*.5+np.sin(2*np.pi*82.4*a)*.3)*(.6+.4*np.sin(2*np.pi*.5*a))*.022
    def miljo(k,d):
        a=tt(d);b=rng.standard_normal(len(a));nz=lambda y:y/(np.sqrt((y**2).mean())+1e-9)
        if k=='rum':return nz(lp(b,90))
        if k=='regn':return nz(b-lp(b,5)*.6+np.where(rng.random(len(a))>.9995,9,0)*b)
        if k=='vind':return nz(lp(b,60))*(.65+.35*np.sin(2*np.pi*.23*a+1))
        if k=='lysror':return nz(np.sin(2*np.pi*120*a)+.5*np.sin(2*np.pi*240*a)+.25*np.sin(2*np.pi*600*a)+lp(b,40)*3)
        if k=='folk':return nz((lp(b,12)-lp(b,120))*np.interp(a,np.arange(0,d+.3,.18),rng.uniform(.35,1.2,len(np.arange(0,d+.3,.18)))))
        if k=='puls':q=a%.95;return np.sin(2*np.pi*52*a)*(np.exp(-((q-.08)/.05)**2)+.7*np.exp(-((q-.32)/.05)**2))
        raise SystemExit('okänd miljö: '+k)
    for t0,t1,k,g in P.get('miljo',[]):
        t1=min(t1,DUR);y=miljo(k,t1-t0);f=min(int(.12*SR),len(y)//2);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);add(t0,y,g)
    for t0,t1 in P.get('tyst',[]):
        m*=np.interp(a,[t0-.04,t0,t1,t1+.02],[1,0,0,1]).astype(np.float32)
    y=np.tanh((v+m)*1.0)
    w=wave.open('/tmp/s52.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32000).astype(np.int16).tobytes());w.close()
if __name__=='__main__':
    if '--ark' in sys.argv:
        n=int(sys.argv[sys.argv.index('--ark')+2]) if len(sys.argv)>sys.argv.index('--ark')+2 else 24
        a,b=(float(z) for z in os.environ.get('SPAN',f'0,{DUR}').split(','))
        g=[frame(a+(i+.5)*(b-a)/n).resize((270,480)) for i in range(n)];c=8
        A=Image.new('RGB',(270*c,480*math.ceil(n/c)))
        for i,q in enumerate(g):A.paste(q,(270*(i%c),480*(i//c)))
        A.save(sys.argv[sys.argv.index('--ark')+1],quality=78);sys.exit()
    ljud()
    if '--ljud' in sys.argv:  # bara ljudet, för att lyssna och mäta
        subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/s52.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=9','-ar','48000',OUT],check=True);sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/s52.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=9','-c:v','libx264','-preset','medium','-crf','18','-maxrate','14M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',OUT],stdin=subprocess.PIPE)
    N=int(DUR*FPS)
    for i in range(N):
        p.stdin.write(frame(i/FPS).tobytes())
        if i%60==0:print(i,N,flush=True)
    p.stdin.close();p.wait();print('KLAR',flush=True)
