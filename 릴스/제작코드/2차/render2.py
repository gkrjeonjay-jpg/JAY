"""컷, 넘김, 글자를 합쳐 자막 있는 영상과 없는 영상을 만든다. 인자: 없으면 전체, 숫자 목록이면 그 초의 정지 화면만."""
import sys,os,json,subprocess,numpy as np
S='/tmp/claude-0/s/484875878920/scratchpad/'; os.chdir(S); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cuts2 import *
from text2 import SUB,ENDL
from PIL import Image,ImageDraw,ImageFilter
from concurrent.futures import ProcessPoolExecutor as PX
W,H=1080,1920; TOT=round(END*F); FF=round(FIN*F); OUT='/home/user/JAY/릴스/릴리베이커리/'
ease=lambda u:1-(1-u)**3
io=lambda u:u*u*(3-2*u)
class Clip:
    def __init__(s,i):
        s.i=i; s.a,s.b=span(i); s.n=s.b-s.a; c=C[i]; s.mv=c[5]; s.v=c[2] is not None
        if s.v:
            s.p=subprocess.Popen(['ffmpeg','-v','quiet','-i',f'v2/sr/{i:02d}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=W*H*3); s.k=-1; s.im=None
        else: s.im=Image.open(f'v2/sr/{i:02d}.png').convert('RGB')
    def get(s,f,ex=1.0): # f=전체 프레임, ex=넘김 때 추가 확대
        q=f-s.a+HN
        if s.v:
            while s.k<q:
                b=s.p.stdout.read(W*H*3)
                if len(b)<W*H*3: break
                s.k+=1; s.im=Image.frombytes('RGB',(W,H),b)
        u=min(1,max(0,(f-s.a+HN)/(s.n+2*HN))); im=s.im; w,h=im.size; amt=.05 if s.v else .10
        z={'in':1+amt*u,'out':1+amt*(1-u),'l':1.12,'r':1.12,'sign':1.12+.63*io(min(1,max(0,(u-.08)/.5)))}[s.mv]
        z*=1+.05*max(0,1-(f-s.a)/9)**3 if f>=s.a else 1.05  # 컷이 들어올 때 살짝 밀려와 자리 잡음
        z*=ex; cw,chh=w/z,h/z; cx=(w-cw)/2; cy=(h-chh)/2
        if s.mv in 'lr': cx=(w-cw)*((1-u) if s.mv=='l' else u)
        if s.mv=='sign': cx=(w-cw)*.21; cy=(h-chh)*.9
        o=im.resize((W,H),Image.BICUBIC,box=(cx,cy,cx+cw,cy+chh)); return np.asarray(o,np.float32)
def blur(a,n,ax): # 움직임 흐림
    n=int(n)
    if n<3: return a
    c=np.cumsum(np.concatenate([np.repeat(np.take(a,[0],ax),n,ax),a],ax),ax,dtype=np.float32)
    s1=[slice(None)]*3; s2=[slice(None)]*3; s1[ax]=slice(n,None); s2[ax]=slice(0,-n); return (c[tuple(s1)]-c[tuple(s2)])/n
D={'cut':0,'dis':3,'zoom':2,'whip':4,'up':3} # 컷 앞뒤 프레임 수
_c={}
def clip(i):
    if i not in _c:
        for k in [k for k in _c if k<i-1]: 
            if _c[k].v: _c[k].p.kill()
            del _c[k]
        _c[i]=Clip(i)
    return _c[i]
def base(f):
    i=max(k for k in range(len(C)) if span(k)[0]<=f)
    j=None
    if i+1<len(C) and span(i)[1]-f<=D[C[i+1][4]]: j=i+1
    elif i>0 and f-span(i)[0]<D[C[i][4]]: j=i
    if j is None: return clip(i).get(f)
    ty=C[j][4]; d=D[ty]; u=(f-span(j)[0]+d+.5)/(2*d)
    if ty=='dis': u=io(u); return clip(j-1).get(f)*(1-u)+clip(j).get(f)*u
    if ty=='zoom':
        A=clip(j-1).get(f,1+.10*u); X=clip(j).get(f,1+.12*(1-u)); u=io(u); return A*(1-u)+X*u
    ax=1 if ty=='whip' else 0; N=W if ax else H; e=io(u); s=int(N*e); v=N*6*u*(1-u)/(2*d)
    A=clip(j-1).get(f); X=clip(j).get(f); o=np.concatenate([np.take(A,range(s,N),ax),np.take(X,range(0,s),ax)],ax); return blur(o,v*.8,ax)
_o={}
def ov(k):
    if k not in _o:
        a=np.asarray(Image.open(f'v2/ov/{k}.png').convert('RGBA'),np.float32); ys=np.where(a[...,3].any(1))[0]; xs=np.where(a[...,3].any(0))[0]
        y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1; _o[k]=(a[y0:y1,x0:x1],y0,x0)
    return _o[k]
def lay(im,k,al=1,dy=0,sc=1):
    a,y,x=ov(k)
    if sc!=1:
        h,w=a.shape[:2]; nw,nh=max(1,round(w*sc)),max(1,round(h*sc)); a=np.asarray(Image.fromarray(a.astype(np.uint8)).resize((nw,nh),2),np.float32); y+=(h-nh)//2; x+=(w-nw)//2
    y+=round(dy); y0=max(0,y); a=a[y0-y:H-y]; x0=max(0,x); a=a[:,x0-x:W-x]; t=a[...,3:]/255*al; r=im[y0:y0+a.shape[0],x0:x0+a.shape[1]]; r*=1-t; r+=a[...,:3]*t
DOTS=json.load(open('v2/dots.json')) if os.path.exists('v2/dots.json') else []
def dot(im,x,y,r,al=1):
    if r<1: return
    q=Image.new('L',(200*2,200*2),0); ImageDraw.Draw(q).ellipse((200-2*r,200-2*r,200+2*r,200+2*r),fill=255); t=np.asarray(q.resize((200,200),1),np.float32)[...,None]/255*al
    x,y=int(x)-100,int(y)-100; t=t[:,max(0,-x):]; x=max(0,x); R=im[y:y+200,x:x+t.shape[1]]; R*=1-t; R+=np.array([255,75,31],np.float32)*t
DT,DR,MX,MY=2.0,34,76,399 # 점이 보이는 시간, 반지름, 칸 이름 앞 자리
def ring(im,x,y,r,al,w):
    n=int(r+w+3); g=np.mgrid[-n:n,-n:n]; d=np.hypot(g[0],g[1]); t=(np.clip(w/2+.5-abs(d-r),0,1)*al)[...,None]; x,y=int(x),int(y); y0,x0=max(0,y-n),max(0,x-n)
    R=im[y0:y+n,x0:x+n]; t=t[y0-y+n:y0-y+n+R.shape[0],x0-x+n:x0-x+n+R.shape[1]]; R*=1-t; R+=np.array([255,75,31],np.float32)*t
def back(u): c=1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
def frame(f):
    t=f/F
    if f>=FF:
        im=np.empty((H,W,3),np.float32); im[:]=(30,30,30); g=im.copy()
        if f-FF<4: # 앞 장면에서 빠르게 어두워짐
            u=(f-FF+1)/5; im=clip(len(C)-1).get(min(f,FF+HN-1))*(1-u)+im*u; g=im.copy()
        for i,(s,_) in enumerate(ENDL):
            if t>=s: u=min(1,(t-s)/.3); lay(im,f'end{i}',u,22*(1-ease(u)))
        s=ENDL[2][0]+.12
        if t>=s: u=min(1,(t-s)/.35); lay(im,'logo',u,22*(1-ease(u)))
        if t>END-.25: im=im*max(0,(END-t)/.25)+np.array([30,30,30],np.float32)*(1-max(0,(END-t)/.25))
        return im,g
    g=base(f); im=g.copy(); lay(im,'shade')
    if 76.56<=t<78.3:
        lay(im,'num'); u=min(1,(t-76.56)/.27); lay(im,'num2',min(1,u*2),0,.55+.45*back(u))
    lay(im,'title')
    k=[n for n,s in enumerate(SEC) if t>=s[0]]
    if k: n=k[-1]; u=min(1,(t-SEC[n][0])/.25); lay(im,f'sec{n}',u,14*(1-ease(u)))
    # 주황 점: 톡 나타나 물결이 퍼지고, 머문 뒤 칸 이름 앞 점으로 날아간다
    act=next(((t-s,x,y) for s,_,x,y in DOTS if s<=t<s+DT),None); lnd=next((t-s-DT for s,*_ in DOTS if 0<=t-s-DT<.35),None)
    if k and act is None:
        u=min(1,(t-SEC[k[-1]][0])/.25); dot(im,MX,MY,12.2*back(u)*(1+.5*(1-lnd/.35) if lnd is not None else 1))
        if lnd is not None: ring(im,MX,MY,14+18*ease(lnd/.35),.7*(1-lnd/.35),4)
    if act:
        q,x,y=act; fl=io(max(0,min(1,(q-(DT-.4))/.4)))
        for w0 in (.1,.32,1.0):
            w=(q-w0)/.7
            if 0<w<1: ring(im,x,y,DR+68*ease(w),.85*(1-w),6)
        dot(im,x+(MX-x)*fl,y+(MY-y)*fl-60*np.sin(np.pi*fl),(DR+(12.2-DR)*fl)*(back(min(1,q/.25)) if q<.25 else 1))
    for n,(s,e,_) in enumerate(SUB):
        if round(s*F)<=f<round(e*F): u=min(1,(f-round(s*F)+1)/3); lay(im,f'sub{n:02d}',u,10*(1-u))
    return im,g
u8=lambda a:a.clip(0,255).astype(np.uint8)
def enc(p): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-vf','unsharp=5:5:0.35:5:5:0,scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-threads','2','-crf','17','-maxrate','18M','-bufsize','24M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',p],stdin=subprocess.PIPE)
def part(q):
    k,a,b=q; A=enc(f'v2/seg/a{k:02d}.mp4'); G=enc(f'v2/seg/g{k:02d}.mp4')
    for f in range(a,b): im,g=frame(f); A.stdin.write(u8(im).tobytes()); G.stdin.write(u8(g).tobytes())
    for e in (A,G): e.stdin.close(); assert e.wait()==0
    return k
if __name__=='__main__':
    if len(sys.argv)>1:
        L=[float(x) for x in sys.argv[2:]]; n=len(L); o=Image.new('RGB',(8*250,-(-n//8)*446))
        for i,t in enumerate(sorted(L)):
            _c.clear(); o.paste(Image.fromarray(u8(frame(round(t*F))[0])).resize((248,441),1),(i%8*250,i//8*446))
        o.save(sys.argv[1]); sys.exit()
    os.makedirs('v2/seg',exist_ok=True); cut=[span(i)[0]+HN+1 for i in range(6,len(C),6)]; cut=[0]+cut+[TOT]
    with PX(4) as p: print(list(p.map(part,[(k,a,b) for k,(a,b) in enumerate(zip(cut,cut[1:]))])))
    for x,nm in (('a','자막있음'),('g','자막없음')):
        open(f'v2/{x}.txt','w').write(''.join(f"file 'seg/{x}{k:02d}.mp4'\n" for k in range(len(cut)-1)))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'v2/{x}.txt','-i','v2/final.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',f'{OUT}릴리베이커리_새틀1차_{nm}.mp4'],check=True)
