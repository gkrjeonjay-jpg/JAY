import re,base64,io,subprocess,os,json
from PIL import Image
os.chdir('/tmp/claude-0/s/484875878920/scratchpad')
t=open('guide/tpl.svg').read()
LOGO=re.search(r'<path d="M51 14L37 14A9.*?</g>',t,re.S).group(0)[:-4]
AST=re.search(r'<path d="M115 88\.45.*?</g>',t,re.S).group(0)[:-4]
def b64(im): b=io.BytesIO(); im.convert('RGB').save(b,'JPEG',quality=90); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def src(n,ss=None):
    if ss is None: return Image.open(f'src/{n}.jpg').convert('RGB')
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',f'src/{n}.mp4','-frames:v','1','frame/f.png'],check=True); return Image.open('frame/f.png').convert('RGB')
def crop(im,box,W,H):
    r=H/W
    if box is None: w=min(im.width,im.height/r); box=((im.width-w)/2,(im.height-w*r)/2,w)
    x,y,w=box; w=min(w,im.width,im.height/r); x=min(max(x,0),im.width-w); y=min(max(y,0),im.height-w*r)
    return im.crop((round(x),round(y),round(x+w),round(y+w*r))).resize((W,H),Image.LANCZOS)
n=[0]
def grad(y,h,op,up=False):
    n[0]+=1; i=f'g{n[0]}'
    a,b=('1','0') if up else ('0','1')
    return f'<defs><linearGradient id="{i}" x1="0" y1="{a}" x2="0" y2="{b}"><stop offset="0" stop-color="#000" stop-opacity="{op}"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient></defs><rect y="{y}" width="1080" height="{h}" fill="url(#{i})"/>'
def T(x,y,s,t,c='#F4F1EA',w=700,a='start',f='S'): return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{s}" font-weight="{w}" fill="{c}" text-anchor="{a}">{t}</text>'
def img(d,x=0,y=0,w=1080,h=1920): return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="{d}"/>'
def svg(b,x,y,w): return f'<svg x="{x}" y="{y}" width="{w}" height="{w*16/9:.1f}" viewBox="0 0 1080 1920">{b}</svg>'
def band(t,y=1290):
    w=len(t.replace(' ',''))*57+t.count(' ')*15+(-28 if t[-1] in '.,?' else 0)+80
    return f'<rect x="{540-w/2}" y="{y}" width="{w}" height="112" fill="#F4F1EA"/>'+T(540,y+77,62,t,'#1E1E1E',a='middle')
TITLE='사진 좀 그만 찍어 달라는 카페'
S=[('1 훅','DLsJhhzMjZ0_i010',None,(270,0,540),'사진 좀 그만'),
('2 소개','BjuGIBbgXsJ_i001',None,(60,0,759),'햇살이 쏟아지고'),
('3 역사','Bh_n2Qlg0N9_i001',None,(220,0,759),'오븐을 사서'),
('4 제품','DLsJhhzMjZ0_v003',1.2,None,'대신 꽃을 넣어요'),
('5 문화','DQuFVhfjd6A_v004',1.0,None,'거의 1톤이에요'),
('6 화제','CRlIXWgBi_B_i001',None,(140,0,659),None)]
END=f'<rect width="1080" height="1920" fill="#1E1E1E"/>'+T(540,820,76,'아, 그리고 사심은','#F4F1EA',600,'middle','R')+T(540,930,76,'아직 안 유명해요.','#F4F1EA',600,'middle','R')+T(540,1040,76,'팔로우 좀요.','#F4F1EA',600,'middle','R')+f'<g transform="translate(290 1290) scale(.95)">{LOGO}</g>'
def frA(s):
    im=crop(src(s[1],s[2]),s[3],1080,1920)
    b=img(b64(im))+'<rect width="1080" height="1920" fill="#000" fill-opacity=".12"/>'+grad(0,620,.6)+T(540,330,54,TITLE,a='middle')
    if s[4]: return b+band(s[4])
    return b+'<rect width="1080" height="1920" fill="#000" fill-opacity=".35"/>'+T(540,330,54,TITLE,a='middle')+T(540,960,250,'577만',a='middle',c='#FF4B1F',w=900)+band('뷰가 나와요')
def frB(s):
    im=src(s[1],s[2]); bx=s[3]
    if bx: bx=(bx[0],bx[1]+bx[2]*.25,bx[2])
    im=crop(im,bx,900,1000)
    b='<rect width="1080" height="1920" fill="#1E1E1E"/>'+T(540,330,64,'사진 좀 그만',a='middle')+T(540,420,64,'찍어 달라는 카페',a='middle')+img(b64(im),90,520,900,1000)
    if s[4]: return b+band(s[4],1340)
    return b+'<rect x="90" y="520" width="900" height="1000" fill="#000" fill-opacity=".4"/>'+T(540,1060,230,'577만',a='middle',c='#FF4B1F',w=900)+band('뷰가 나와요',1340)
def cov(k):
    if k==0:
        b=img(b64(crop(src('DhAwnHfja2j_i004'),(330,300,2020),1080,1920)))+'<rect width="1080" height="1920" fill="#000" fill-opacity=".16"/>'+grad(0,1045,.62)
        b+=T(64,381,34,'* 의외')+T(1016,381,34,'릴리 베이커리',w=400,a='end')
        for i,l in enumerate(('사진 좀','그만 찍어','달라는 카페')): b+=T(64,535+157.76*i,136,l)
        return b
    if k==1:
        b=img(b64(crop(src('DLsJhhzMjZ0_i010'),(300,240,870),1080,1920)))+grad(0,545,.6)+T(64,381,34,'* 질문')+T(1016,381,34,'릴리 베이커리',w=400,a='end')
        return b+'<rect x="64" y="1175" width="720" height="168" fill="#F4F1EA"/>'+T(92,1301,124,'이 카페는 왜','#1E1E1E')+'<rect x="64" y="1343" width="890" height="168" fill="#FF4B1F"/>'+T(92,1469,124,'사진을 말릴까?','#1E1E1E')
    b=img(b64(crop(src('BjuGIBbgXsJ_i001'),(60,0,759),1080,1920)))+'<rect width="1080" height="1920" fill="#000" fill-opacity=".3"/>'+grad(1120,800,.7,True)+f'<g transform="translate(64 475) scale(1.79)">{LOGO}</g>'
    return b+T(64,1345,116,'사진 좀 그만')+T(64,1481.88,116,'찍어 달라는 카페')+T(64,1571,34,'* 장소   릴리 베이커리, 코펜하겐',w=400)
if __name__=='__main__':
    K='#1E1E1E';G='#6B6B6B';W=3200
    o=T(120,150,30,'사심 릴스 틀 비교','#FF4B1F')+T(120,250,84,'표지 하나, 영상 틀 하나를 고릅니다',K)+T(120,320,34,'콘텐츠가이드의 원본 틀에 릴리 베이커리 사진과 확정 대본을 넣었습니다. 표지, 고정 제목, 자막 띠의 글자 크기는 가이드를 따랐습니다.',G,400)
    o+=T(120,460,54,'1. 표지',K)
    for k,(a,d) in enumerate((('가. 의외형','사진 가득, 큰 제목 세 줄. 추천'),('나. 질문형','제목을 띠 두 줄에. 질문으로 바꿈'),('다. 장소형','잡지처럼 큰 로고, 제목은 아래'))):
        x=120+k*1000; o+=svg(cov(k),x,510,900)+T(x,2180,44,a,K)+T(x,2234,32,d,G,400)
    y=2400
    for nm,ds,f in (('2. 영상 틀 A: 기획 노트','화면 가득 장면, 제목은 위에 끝까지 고정, 자막은 베이지 띠 한 줄. 추천',frA),('2. 영상 틀 B: 한마디','검은 바탕에 창 하나, 제목은 창 위에 끝까지 고정, 자막은 베이지 띠 한 줄',frB)):
        o+=T(120,y,54,nm,K)+T(120,y+56,34,ds,G,400)
        for i in range(7):
            x=120+i*426; o+=svg(f(S[i]) if i<6 else END,x,y+100,404)+T(x,y+100+718+50,34,S[i][0] if i<6 else '7 사심 한 줄',K)
        y+=1020
    H=y-20
    ff=''.join(f"@font-face{{font-family:{a};font-weight:{w};src:url(data:font/ttf;base64,{base64.b64encode(open(f'fonts/{p}.ttf','rb').read()).decode()})}}" for a,w,p in (('S',400,'S500'),('S',700,'S700'),('S',900,'S900'),('R',600,'R600')))
    open('frame/p.html','w').write(f'<meta charset=utf8><style>{ff}body{{margin:0;background:#FAFAF8}}svg{{display:block}}</style><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{o}</svg>')
    open('frame/s.js','w').write(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await p.goto('file://'+__dirname+'/p.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);await p.screenshot({{path:__dirname+'/sheet.png'}});await b.close()}})()")
    subprocess.run(['node','frame/s.js'],check=True)
    im=Image.open('frame/sheet.png').convert('RGB'); im.crop((0,380,3200,2280)).resize((1600,950)).save('frame/v1.png'); im.crop((0,2300,3200,H)).resize((1600,(H-2300)//2)).save('frame/v2.png')
