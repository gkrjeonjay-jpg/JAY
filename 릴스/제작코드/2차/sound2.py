"""배경음악과 효과음. 곡은 직접 쓴 악보를 FluidR3 GM(MIT) 악기로 연주했고, 효과음은 계산으로 만든 소리라 남의 음원이 없다."""
import struct,subprocess,sys,os,random,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
S='/tmp/claude-0/s/484875878920/scratchpad/'; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cuts2 import *
R=48000; OFF=-.08; BAR=(M(86.14)-OFF)/37; B=BAR/4; random.seed(4)
ev=[]
def note(ch,p,t,d,v):
    t+=random.uniform(0,.008); 
    if t<0: d=max(.04,d+t); t=0
    ev.append((t,1,ch,p,max(1,min(127,int(v+random.uniform(-4,4)))))); ev.append((t+d,0,ch,p,0))
CH=[([53,57,60,64,67],41),([50,57,60,65,64],38),([55,58,62,65,69],43),([48,58,62,64,69],36),([58,62,65,69,72],34),([57,60,64,67,72],33),([55,58,62,65,69],43),([48,58,60,65,67],36)]
sw=.62 # 살짝 스윙
def at(k,b): 
    i=int(b*2)/2; return OFF+k*BAR+(int(i)+(sw if i%1 else 0))*B
MEL={0:[(0,72,1),(1.5,76,.5),(2,79,1.5)],1:[(0,77,1),(2,76,.5),(2.5,72,1)],2:[(.5,74,.5),(1,77,1),(2.5,81,1)],3:[(0,79,1.5),(2,76,1)],4:[(0,81,1),(1.5,77,.5),(2,74,1.5)],5:[(0,79,1),(2,76,1.5)],6:[(.5,77,.5),(1,74,1),(2.5,70,1)],7:[(0,72,2)]}
for k in range(37):
    t=OFF+k*BAR; q=(k+7)%8; ch,bs=CH[q]
    sec=sum(t>=s[0]-.6 for s in SEC); brk=k==32; hist=sec==2; full=sec in(1,3,4) or k>=33; buzz=sec==5 and k<32
    # 전자피아노 화음
    for b,l,v in ([(0,3.6,46)] if hist or brk else [(0,1.2,54),(1.5,.8,44),(3,.7,42)] if not buzz else [(0,.5,50),(2.5,.4,42)]):
        for j,p in enumerate(ch): note(0,p,at(k,b)+j*.007,l*B,v-j*2)
    if hist: # 기타 분산화음
        for j,b in enumerate((0,.5,1,1.5,2,2.5,3,3.5)): note(2,(ch+[ch[1]+12,ch[2]+12,ch[1]+12])[j]+(0 if j else -0),at(k,b),B*1.2,56)
    if not brk:
        for b,p,l in ([(0,bs,1.4),(1.5,bs+12 if bs<38 else bs-5,.4),(2,bs+7 if bs<39 else bs-5,1.2),(3.5,CH[(q+1)%8][1]+(1 if k%2 else -1),.4)] if not hist else [(0,bs,2.6),(3,bs+7 if bs<39 else bs-5,.8)]): note(1,p,at(k,b),l*B,78 if not hist else 66)
        for b in ((0,2) if not hist else (0,)): note(9,36,at(k,b),.1,64)
        if not hist:
            note(9,36,at(k,2.5),.1,46)
            for b in (1,3): note(9,37 if buzz else 38,at(k,b),.1,54); 
            if sec==4 or k>=33: [note(9,39,at(k,b),.1,34) for b in (1,3)]
        for b in np.arange(0,4,.5): note(9,42 if not hist else 70,at(k,b),.05,(40 if b%1==0 else 28))
        if q==7 and k: [note(9,p,at(k,b),.1,46) for b,p in ((3,48),(3.5,45))]
    else: note(9,42,at(k,0),.05,30)
    if (full and k%16 not in (4,5)) or k>=33:
        for b,p,l in MEL[q]: note(3,p,at(k,b),l*B,56)
    if k in(12,17,33): note(9,49,at(k,0),1,50)
t=OFF+37*BAR
for j,p in enumerate([41,53,57,60,64,67]): note(0,p,t+j*.02,3.1,46)
for j,(b,p) in enumerate(((1,72),(2,76),(3,79))): note(3,p,t+b*B,2,40)
for j,p in enumerate([53,57,60,64,67,72]): note(0,p,M(89.15)+j*.05,2.0,44)
note(3,84,M(89.5),1.8,36)
def vlq(n):
    o=[n&127]; n>>=7
    while n: o.insert(0,(n&127)|128); n>>=7
    return bytes(o)
ev.sort(key=lambda e:(e[0],e[1])); TPS=960 # 1초=960틱(120bpm, 480)
tr=b''; last=0
for ch,pr,vol,pan,rev in ((0,4,92,58,45),(1,32,100,64,10),(2,24,88,80,50),(3,11,78,46,60),(9,40,86,64,25)):
    tr+=b'\0'+bytes([0xC0|ch,pr]); 
    for c,v in ((7,vol),(10,pan),(91,rev)): tr+=b'\0'+bytes([0xB0|ch,c,v])
for t,on,ch,p,v in ev:
    x=round(t*TPS); tr+=vlq(x-last)+bytes([(0x90 if on else 0x80)|ch,int(p),v]); last=x
tr+=vlq(960)+b'\xff\x2f\0'
open(S+'v2/bgm.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,480)+b'MTrk'+struct.pack('>I',len(tr))+tr)
subprocess.run(['fluidsynth','-ni','-q','-r',str(R),'-g','.7','-F',S+'v2/bgm_raw.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',S+'v2/bgm.mid'],check=True)
N=round(END*R)
def lo(x,f): return sosfilt(butter(2,f,'low',fs=R,output='sos'),x,axis=0)
def hi(x,f): return sosfilt(butter(2,f,'high',fs=R,output='sos'),x,axis=0)
r,m=wavfile.read(S+'v2/bgm_raw.wav'); m=m.astype(float)/32768; m=np.pad(m,((0,max(0,N-len(m))),(0,0)))[:N]; m=hi(lo(m,9000),45); m/=abs(m).max()
f=np.ones(N); L=int(.9*R); f[-L:]=np.cos(np.linspace(0,np.pi/2,L)); m*=f[:,None]
# ---- 효과음
rng=np.random.default_rng(3); fx=np.zeros((N+R*2,2))
def put(x,t,g,pan=0):
    i=max(0,round(t*R)); x=np.asarray(x); fx[i:i+len(x)]+=g*np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1)[:len(fx)-i]
def tt(d): return np.arange(int(d*R))/R
def whoosh(d=.42,a=500,b=3800):
    t=tt(d); n=rng.standard_normal(len(t)); X=np.fft.rfft(n); o=np.zeros(len(t))
    for q in range(8):
        c=a*(b/a)**(q/7); y=sosfilt(butter(1,[c*.75,c*1.3],'band',fs=R,output='sos'),n); o+=y*np.exp(-((t/d-(.15+.6*q/7))/.16)**2)
    o*=np.sin(np.pi*t/d)**1.2; return o/abs(o).max()
def pop(f0=520): t=tt(.13); y=np.sin(2*np.pi*np.cumsum(f0*(1+1.1*np.exp(-t*60)))/R)*np.exp(-t*38); return y
def shutter():
    t=tt(.16); y=np.zeros(len(t))
    for s,g,c in ((.0,1,3200),(.018,.5,5200),(.075,.8,2500),(.092,.4,4300)):
        n=rng.standard_normal(len(t)); e=np.where(t>=s,np.exp(-(t-s)*320),0); y+=g*sosfilt(butter(1,[c*.6,c*1.6],'band',fs=R,output='sos'),n*e)
    return y/abs(y).max()
def ding(f0): t=tt(.9); return sum(g*np.sin(2*np.pi*f0*h*t)*np.exp(-t*d) for h,g,d in ((1,.7,6),(2.01,.25,9),(3.9,.12,16)))
def boom(): t=tt(.7); return np.sin(2*np.pi*np.cumsum(48+90*np.exp(-t*28))/R)*np.exp(-t*6)+.18*lo(rng.standard_normal(len(t)),1800)*np.exp(-t*22)
def riser(d=1.0): t=tt(d); n=rng.standard_normal(len(t)); y=hi(n,1500)*(t/d)**2.4; return y/abs(y).max()
def jar(): t=tt(.35); return sum(g*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,g,d in ((2350,.6,22),(3720,.4,28),(5480,.25,40)))
def tick(): t=tt(.03); return np.sin(2*np.pi*1500*t)*np.exp(-t*220)
for i,c in enumerate(C):
    if c[4]=='whip': put(whoosh(.45),c[0]-.24,.34,(-1)**i*.3)
    if c[4]=='dis' and i%5==0: put(whoosh(.4,300,1400),c[0]-.2,.08)
    if c[4]=='zoom' and i%2==0: put(whoosh(.26,300,1600),c[0]-.13,.11)
put(shutter(),.03,.5); put(shutter(),1.33,.5)
for s in SEC: put(pop(430),s[0]+.12,.32); put(ding(1318.5),s[0]+.16,.07)
DOT=[(11.1,),(25.0,),(31.6,),(48.75,)]
for d in DOT: put(pop(640),M(d[0]),.3); put(ding(1568),M(d[0])+.1,.05)
for s in (45.9,47.72,50.2): put(jar(),M(s),.12)
for s in (65.75,66.45,67.28,68.62): put(shutter(),M(s),.46)
for k in range(3): put(tick(),M(69.7)+k*.09,.2)      # 폰 켜기
put(riser(.62),M(76.56)-.64,.2); put(boom(),M(76.56),.62); put(ding(1046.5),M(76.56)+.02,.1)
put(whoosh(.5,3000,400),M(86.14)-.24,.2)
put(pop(500),M(89.25),.3)
fx=fx[:N]
def rd(p): 
    b=subprocess.check_output(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(R),'-']); return np.frombuffer(b,'f4').astype(float)
old=rd('/home/user/JAY/녹음/릴리베이커리_녹음_원래속도.mp3'); v=np.zeros(N+R)
rm=lambda x: np.sqrt((x[abs(x)>np.percentile(abs(x),70)]**2).mean())
def spec(x): # 말하는 구간의 1/3옥타브 평균
    fr=np.lib.stride_tricks.sliding_window_view(x,4096)[::2048]; e=(fr**2).mean(1); P=(abs(np.fft.rfft(fr[e>e.max()*.02]*np.hanning(4096)))**2).mean(0); q=np.fft.rfftfreq(4096,1/R); c=100*2**(np.arange(0,20)/3)
    return c,np.array([10*np.log10(P[(q>=x/1.12)&(q<x*1.12)].mean()+1e-20) for x in c])
def match(x): # 1차 목소리와 음색, 크기를 맞춤
    c,A=spec(old); _,X=spec(x); g=A-X; g-=np.median(g); g=np.convolve(np.pad(g,1,'edge'),[.25,.5,.25],'valid').clip(-5,5); print('음색 보정 dB',g.round(1))
    q=np.fft.rfftfreq(2048,1/R); h=np.fft.irfft(10**(np.interp(np.log(q+1),np.log(c),g)/20)); h=np.roll(h,1024)*np.hanning(2048); y=fftconvolve(x,h)[1024:1024+len(x)]
    y*=rm(old)/rm(y); p=abs(old).max(); k=.7*p; o=abs(y)>k; y[o]=np.sign(y[o])*(k+(p-k)*np.tanh((abs(y[o])-k)/(p-k))); return y
for f,a,b,o in VOICE:
    x=match(rd(f)) if f else old; x=x[round(a*R):round(b*R)].copy(); w=int(.012*R)
    if o>0: x[:w]*=np.linspace(0,1,w)
    x[-w:]*=np.linspace(1,0,w); i=round(o*R); x=x[:len(v)-i]; v[i:i+len(x)]+=x
v=v[:N]
rms=lambda x: np.sqrt((x**2).mean()); act=abs(v)>.02; vr=np.sqrt((v[act]**2).mean())
env=lo(abs(v),6); env=np.clip(env/np.percentile(env,80),0,1); duck=1-.45*lo(env,3).clip(0,1)
bg=m*(vr*.30/rms(m))*duck[:,None]
fx=fx*(vr*2.2)
tail=np.ones(N); 
mix=np.stack([v,v],1)+bg+fx
print('voice rms',20*np.log10(vr),'bgm',20*np.log10(rms(bg)),'fx peak',abs(fx).max(),'mix peak',abs(mix).max())
for n,x in (('voice',np.stack([v,v],1)),('bgm',bg),('fx',fx),('mix',mix)): wavfile.write(S+f'v2/{n}.wav',R,(x/max(1,abs(mix).max()*1.02)).astype('f4'))
subprocess.run(['ffmpeg','-v','error','-y','-i',S+'v2/mix.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000',S+'v2/final.wav'],check=True)
