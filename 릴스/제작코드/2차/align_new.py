"""새 녹음을 1차 녹음의 같은 칸과 소리로 맞대어(DTW) 줄마다 새 시각을 구한다. 인자: 칸번호 새파일"""
import numpy as np,subprocess,json,sys
from scipy.fft import dct
S='/tmp/claude-0/s/484875878920/scratchpad/'; R=16000; HOP=160
def rd(p,*a): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error',*a,'-i',p,'-f','f32le','-ac','1','-ar',str(R),'-']),'f4').astype(float)
def mf(x):
    x=np.append(x[0],x[1:]-.97*x[:-1]); n=(len(x)-400)//HOP; f=np.stack([x[i*HOP:i*HOP+400] for i in range(n)])*np.hamming(400); P=abs(np.fft.rfft(f,512))**2
    mel=lambda h:2595*np.log10(1+h/700); e=700*(10**(np.linspace(mel(80),mel(7600),42)/2595)-1); b=e/R*512; k=np.arange(257)
    W=np.stack([np.clip(np.minimum((k-b[i])/(b[i+1]-b[i]),(b[i+2]-k)/(b[i+2]-b[i+1])),0,None) for i in range(40)]); L=np.log(P@W.T+1e-7)
    c=dct(L,norm='ortho',axis=1)[:,:14]; c[:,0]*=.35; d=np.gradient(c,axis=0)*2; c=np.concatenate([c,d],1); return (c-c.mean(0))/c.std(0)
slot=int(sys.argv[1]); LN=[l for l in json.load(open(S+'lines.json')) if l['slot']==slot]; A0=LN[0]['s']-.06; A1=LN[-1]['e']+.1
new=rd(sys.argv[2]); a=mf(rd('/home/user/JAY/녹음/릴리베이커리_녹음_원래속도.mp3','-ss',str(A0),'-t',str(A1-A0))); b=mf(new)
D=np.sqrt(((a[:,None]-b[None])**2).mean(2)); n,m=D.shape; T=np.full((n+1,m+1),1e18); T[0,0]=0; B=np.zeros((n+1,m+1),int)
for i in range(1,n+1):
    for j in range(1,m+1):
        d=D[i-1,j-1]; q=(T[i-1,j-1]+d,T[i-1,j]+d*1.15,T[i,j-1]+d*1.15); k=q.index(min(q)); T[i,j]=q[k]; B[i,j]=k
p=[]; i,j=n,m
while i>0 and j>0: p.append((i-1,j-1,D[i-1,j-1])); k=B[i,j]; i-=k!=2; j-=k!=1
p=np.array(p[::-1]); u=np.unique(p[:,0]); mp=np.array([p[p[:,0]==x,1].mean() for x in u]); at=lambda t: float(np.interp((t-A0)*100,u,mp)/100)
e=np.array([20*np.log10(np.sqrt((new[i:i+320]**2).mean())+1e-9) for i in range(0,len(new)-320,160)]); sil=[]; i=0
while i<len(e):
    j=i
    while j<len(e) and e[j]<-42: j+=1
    if j-i>=5: sil.append((round(i/100,2),round(j/100+.01,2)))
    i=j+1
print('len',len(new)/R,'sil',sil)
for l in LN:
    s,x=at(l['s']),at(l['e']); q=p[(p[:,0]>=(l['s']-A0)*100)&(p[:,0]<(l['e']-A0)*100)]; print(f"{l['text']:<28} old {l['s']:.2f} {l['e']-l['s']:.2f}s  new {s:.2f}-{x:.2f} ({x-s:.2f}s) cost {q[:,2].mean():.2f}")
