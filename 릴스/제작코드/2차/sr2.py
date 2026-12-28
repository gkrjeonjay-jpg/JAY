"""고른 장면만 Real-ESRGAN(realesr-general-x4v3, BSD-3)으로 화질을 높여 v2/sr에 저장. 이어서 실행할 수 있다."""
import sys,os,subprocess,time,numpy as np
S='/tmp/claude-0/s/484875878920/scratchpad/'; sys.path[:0]=[S+'up',os.path.dirname(os.path.abspath(__file__))]
from sr import net
from cuts2 import *
from PIL import Image
os.makedirs(S+'v2/sr',exist_ok=True)
from functools import lru_cache
@lru_cache(3)
def N(w,h): return net(w,h)
def even(v): return int(v)//2*2
order=sorted(range(len(C)),key=lambda i:C[i][2] is not None)
T0=time.time()
for i in order:
    _,src,t,crop,_,_=C[i]; a,b=span(i); n=b-a
    if t is None:
        out=S+f'v2/sr/{i:02d}.png'
        if os.path.exists(out): continue
        im=Image.open(S+f'src/{src}.jpg').convert('RGB'); x,y,w=crop; h=w*16/9
        w=min(w,im.width-x); h=min(w*16/9,im.height-y); w=h*9/16
        im=im.crop((round(x),round(y),round(x)+even(w),round(y)+even(h)))
        if im.width<1300:
            o=Image.fromarray(N(*im.size)(np.asarray(im)[None])[0][0])
            if o.width<1000: o=Image.fromarray(N(*o.size)(np.asarray(o)[None])[0][0])
            o=Image.blend(im.resize(o.size,3),o,.8); im=o
        im.resize((1296,2304),3).save(out); print(i,src,round(time.time()-T0),flush=True); continue
    out=S+f'v2/sr/{i:02d}.mp4'
    if os.path.exists(out): continue
    p=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',S+f'src/{src}.mp4'],text=True).strip().split(',')
    W0,H0=int(p[0]),int(p[1]); 
    if crop is None or not isinstance(crop,tuple):
        w=even(min(W0,H0*9/16)); h=even(w*16/9); x=min(crop or 0,W0-w); y=(H0-h)//2
    else: x,y,w=crop; w=even(w); h=even(w*16/9); y=min(y,H0-h)
    ss=max(0,t-HN/F); pre=round((t-ss)*F); m=pre+n+HN
    lim=min([e for e in SHOT if e>t]) if src=='NOMA_v001' else 1e9
    pr=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',S+f'src/{src}.mp4','-vf',f'fps=30,crop={w}:{h}:{x}:{y}','-frames:v',str(m),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    en=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','ultrafast','-crf','8','-pix_fmt','yuv444p',out+'.part.mp4'],stdin=subprocess.PIPE)
    N_=N(w,h); last=None; cnt=0
    def put(o): en.stdin.write(o)
    first=None; idx=0
    for k in range(m):
        bb=pr.stdout.read(w*h*3); tt=ss+k/F
        ok=len(bb)==w*h*3 and tt<=lim and not(src=='NOMA_v001' and tt<t-.001)
        if ok:
            im=np.frombuffer(bb,np.uint8).reshape(h,w,3); o=N_(im[None])[0][0]
            o=Image.blend(Image.fromarray(im).resize((2*w,2*h),3),Image.fromarray(o),.85).resize((1080,1920),3).tobytes()
            if first is None:
                for _ in range(HN-pre+(k)): put(o); cnt+=1
                first=1
            last=o; put(o); cnt+=1
        elif last: put(last); cnt+=1
    while cnt<n+2*HN: put(last); cnt+=1
    en.stdin.close(); en.wait(); pr.kill(); os.rename(out+'.part.mp4',out); print(i,src,n,cnt,round(time.time()-T0),flush=True)
print('DONE')
