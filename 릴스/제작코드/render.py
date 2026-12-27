import subprocess,json,os,re,shutil,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from concurrent.futures import ProcessPoolExecutor as P
from cuts import C,END
W,H,F=1080,1920,30
OUT='/home/user/JAY/릴스/릴리베이커리'; AUD='/home/user/JAY/녹음/릴리베이커리_녹음_원래속도.mp3'
BK=(30,30,30); CR=(244,241,234); OR=(255,75,31)
fr=[round(c[0]*F) for c in C]+[round(END*F)]
NAMES=[f'{i+1:02d}_{c[1]}_{c[2]}' for i,c in enumerate(C)]
def ft(n,s): return ImageFont.truetype(f'fonts/{n}.ttf',s)
def nbox(b,w0,h0):
    if b is None:
        w=min(w0,h0*9/16); return ((w0-w)/2,(h0-w*16/9)/2,w)
    x,y,w=b; k=min(1,w0/w,h0/(w*16/9)); x+=w*(1-k)/2; w*=k
    return min(max(x,0),w0-w),min(max(y,0),h0-w*16/9),w
def card(k):
    im=Image.new('RGB',(W,H),BK); d=ImageDraw.Draw(im); x0,y0,x1=130,300,950
    d.rounded_rectangle((x0,y0,x1,y0+1000),28,fill=CR)
    d.ellipse((x0+36,y0+30,x0+106,y0+100),fill=(200,196,188)); d.rounded_rectangle((x0+130,y0+52,x0+360,y0+78),13,fill=(200,196,188))
    p=Image.open('src/CyBT6fjMj2j_i004.jpg').convert('RGB').crop((0,1040,470,1540)).resize((820,872),Image.LANCZOS)
    if k==0: p=p.filter(ImageFilter.GaussianBlur(38))
    im.paste(p,(x0,y0+128-0)); d.rectangle((x0,y0+1000,x1,y0+1001),fill=BK)
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle((x0,y0,x1,y0+1000),28,fill=255)
    return Image.composite(im,Image.new('RGB',(W,H),BK),m)
def enc(path): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-threads','1','-crf','18','-maxrate','14M','-bufsize','20M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',path],stdin=subprocess.PIPE)
# ---- subtitles
L=json.load(open('lines.json'))
def overlay(text,kind):
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    if kind=='serif':
        d=ImageDraw.Draw(im); f=ft('R600',76); ls=text.split('/'); y=880-len(ls)*55
        for l in ls: assert d.textlength(l,font=f)<=852,l; d.text((64,y),l,font=f,fill=CR); y+=112
        return im
    big=kind=='hook'; f=ft('S900' if big else 'S700',100 if big else 68); lh=128 if big else 98
    ls=text.split('/'); y=1500-lh*len(ls)
    g=np.zeros((H,W,4),np.uint8); a=np.clip((np.arange(H)-(y-260))/420,0,1)*185; g[...,3]=a[:,None]; im=Image.fromarray(g)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh); tx=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(tx)
    for l in ls:
        assert d.textlength(l,font=f)<=852,(l,d.textlength(l,font=f))
        ds.text((64,y+3),l,font=f,fill=(0,0,0,255)); d.text((64,y),l,font=f,fill=OR if big and l=='사진 좀 그만' else CR); y+=lh
    return Image.alpha_composite(Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(7))),tx)
def tag(t):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=ft('S700',40); w=d.textlength(t,font=f)
    d.rounded_rectangle((64,290,64+w+92,362),36,fill=BK+(235,)); d.ellipse((92,317,110,335),fill=OR); d.text((128,326),t,font=f,fill=CR,anchor='lm'); return im
TAGS=[(38.53,40.0,'월·화 휴무'),(42.65,50.06,'2025년'),(72.32,75.86,'2024년 10월')]
def num():
    im=Image.new('RGBA',(W,H),(30,30,30,120)); d=ImageDraw.Draw(im); d.text((56,760),'577만',font=ft('S900',270),fill=OR,anchor='ls'); return im
def subs():
    S=[]
    for i,l in enumerate(L):
        s=max(0,l['s']-.04); e=L[i+1]['s']-.04 if i+1<len(L) and L[i+1]['s']-l['e']<.5 else l['e']+.25
        t=l['text']
        if l['slot']==1 and i==0: t='너무/유명해져서,'
        if l['slot']==1 and i==1: t='사진 좀 그만/찍어 달라는/카페가 있어요.'
        S.append((s,min(e,89.95),t,'hook' if l['slot']==1 else 'serif' if l['slot']==7 else 'sub'))
    return S
def pre(im):
    a=np.asarray(im,np.float32); al=a[...,3:]/255; return a[...,:3]*al,1-al
def one(i):
    c=C[i]; n=fr[i+1]-fr[i]; src=c[3]
    if os.path.exists(f'tmp/s{i:02d}.ok'): return i
    e1=enc(f'{OUT}/컷/{NAMES[i]}.mp4'); e2=enc(f'tmp/s{i:02d}.mp4')
    S=[(round(s*F),round(e*F),*pre(overlay(t,k))) for s,e,t,k in subs() if s*F<fr[i+1] and e*F>fr[i]]
    S+=[(round(s*F),round(e*F),*pre(tag(t))) for s,e,t in TAGS if s*F<fr[i+1] and e*F>fr[i]]
    if c[2]=='577만_배경': S.insert(0,(round(76.55*F),fr[i+1],*pre(num())))
    if src=='BLACK': G=(Image.new('RGB',(W,H),BK) for _ in range(n))
    elif src=='LOGO':
        def g():
            b=Image.new('RGB',(W,H),BK); lg=Image.open('src/sasim_심볼+텍스트_어두운배경용.png').convert('RGBA'); lg=lg.crop(lg.getbbox()); lg=lg.resize((620,round(620*lg.height/lg.width)),Image.LANCZOS)
            f=b.copy(); f.paste(lg,((W-620)//2,900-lg.height//2),lg); ImageDraw.Draw(f).text((W//2,1100),'@sasim.sasim.sasim',font=ft('S500',42),fill=CR,anchor='mm')
            f.save(f'{OUT}/엔딩_로고화면.png')
            for k in range(n): yield Image.blend(b,f,min(1,(k+1)/8))
        G=g()
    else:
        if src.startswith('CARD'): im0=card(int(src[-1])); vid=None
        elif c[4] is None: im0=Image.open(f'src/{src}.jpg').convert('RGB'); vid=None
        else:
            im0=None; vid=src
            w0,h0=map(int,subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f'src/{src}.mp4'],text=True).strip().strip(',').split(',')[:2])
            pr=subprocess.Popen(['ffmpeg','-v','error','-ss',str(c[4]),'-i',f'src/{src}.mp4','-vf',f'fps={F}','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
        def g():
            nonlocal im0
            if i==0: im0=im0.point([round(255*(v/255)**.72) for v in range(256)]*3)
            if im0 is not None and '577' in c[2]: im0=im0.filter(ImageFilter.GaussianBlur(4))
            last=None
            for k in range(n):
                if vid:
                    b=pr.stdout.read(w0*h0*3)
                    if len(b)==w0*h0*3: last=Image.frombytes('RGB',(w0,h0),b)
                    else: print('SHORT',NAMES[i],k,n)
                    im=last
                else: im=im0
                p,q=nbox(c[5],*im.size),nbox(c[6],*im.size)
                if src.startswith('CARD'): yield im; continue
                if not vid and c[5] is None: q=(p[0]+p[2]*.03,p[1]+p[2]*16/9*.03,p[2]*.94)
                u=k/max(1,n-1); x,y,w=[a+(b-a)*u for a,b in zip(p,q)]
                x=max(0,x); y=max(0,y); o=im.resize((W,H),Image.BICUBIC,box=(x,y,min(im.size[0],x+w),min(im.size[1],y+w*16/9)))
                yield o.filter(ImageFilter.UnsharpMask(2,45,2)) if w<900 else o
        G=g()
    for k,im in enumerate(G):
        a=np.asarray(im); e1.stdin.write(a.tobytes()); t=fr[i]+k; o=None
        for s,e,rgb,inv in S:
            if s<=t<e: o=(a.astype(np.float32) if o is None else o)*inv+rgb
        e2.stdin.write((a if o is None else o.clip(0,255).astype(np.uint8)).tobytes())
    for e in (e1,e2): e.stdin.close(); assert e.wait()==0
    open(f'tmp/s{i:02d}.ok','w').close()
    return i
def tc(t): m=round(t*1000); return f'{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}'
if __name__=='__main__':
    os.makedirs('tmp',exist_ok=True); os.makedirs(f'{OUT}/컷',exist_ok=True)
    for f in os.listdir(f'{OUT}/컷'):
        if f[:-4] not in NAMES: os.remove(f'{OUT}/컷/{f}')
    with P(4) as p: list(p.map(one,range(len(C))))
    for nm,fs in (('자막있음',[f'{os.getcwd()}/tmp/s{i:02d}.mp4' for i in range(len(C))]),('자막없음',[f'{OUT}/컷/{n}.mp4' for n in NAMES])):
        open(f'tmp/{nm}.txt','w').write(''.join(f"file '{x}'\n" for x in fs))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'tmp/{nm}.txt','-i',AUD,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-af','apad','-t',str((fr[-1])/F),'-movflags','+faststart',f'{OUT}/릴리베이커리_1차_{nm}.mp4'],check=True)
    with open(f'{OUT}/릴리베이커리_자막.srt','w',encoding='utf-8') as f:
        for i,(s,e,t,k) in enumerate(subs(),1): f.write(f"{i}\n{tc(s)} --> {tc(e)}\n{t.replace('/',chr(10))}\n\n")
