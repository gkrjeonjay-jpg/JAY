"""릴스 틀 제안 2차: 질문형 표지, 기획 노트, 각주형 중간 표시(임시), 주황 점, 심볼 로고."""
import sys,os,base64,subprocess,re
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import importlib; m=importlib.import_module('틀비교')
from PIL import ImageFont
K='#1E1E1E';G='#6B6B6B';P='#F4F1EA';O='#FF4B1F'
SYM=re.search(r'<path.*?/><circle.*?/>',open(HERE+'/../../디자인/사심_심볼_어두운배경용.svg').read(),re.S).group(0)
def tw(t,s,f='S700'): return ImageFont.truetype(f'fonts/{f}.ttf',s).getlength(t)
def band(t): # 가이드: y1290, 높이 112, 62px, 좌우 여백 40
    w=tw(t,62)+80; return f'<rect x="{540-w/2:.0f}" y="1290" width="{w:.0f}" height="112" fill="{P}"/>'+m.T(540,1367,62,t,K,a='middle')
def cover(im,y):
    b=m.img(m.b64(im))+m.grad(0,545,.6)+m.T(64,381,34,'* 질문')+m.T(1016,381,34,'릴리 베이커리',w=400,a='end')
    for i,(t,c) in enumerate((('사진 좀 그만',P),('찍어 달라는 카페',O))):
        b+=f'<rect x="64" y="{y+168*i}" width="{tw(t,124)+56:.0f}" height="168" fill="{c}"/>'+m.T(92,y+126+168*i,124,t,K)
    return b
def frame(src,ss,box,sub,mark=None,dot=None,num=None):
    b=m.img(m.b64(m.crop(m.src(src,ss),box,1080,1920)))+f'<rect width="1080" height="1920" fill="#000" fill-opacity="{.45 if num else .12}"/>'+m.grad(0,620,.6)+m.T(540,330,54,m.TITLE,a='middle')
    if num: b+=m.T(540,960,250,num,a='middle',c=O,w=900)
    if dot: b+=f'<circle cx="{dot[0]}" cy="{dot[1]}" r="60" fill="{O}"/>'
    if sub: b+=band(sub)
    if mark: b+=f'<rect y="1424" width="1080" height="156" fill="{P}"/>'+m.T(72,1523,58,'* '+mark,K,400)
    return b
END=f'<rect width="1080" height="1920" fill="{K}"/>'+''.join(m.T(540,720+126*i,84,t,P,600,'middle','R') for i,t in enumerate(('아, 그리고 사심은','아직 안 유명해요.','팔로우 좀요.')))+f'<g transform="translate(400 1180) scale(1.4)">{SYM}</g>'
F=[('1 훅','안내문 영상으로 시작',lambda:frame('NP_v001',.3,None,'사진 좀 그만')),
('2 소개','표시: 칸이 바뀔 때',lambda:frame('BjuGIBbgXsJ_i001',None,(60,0,759),'코펜하겐에 있는',mark='소개')),
('2 소개','주황 점: 통창',lambda:frame('BjuGIBbgXsJ_i001',None,(0,0,759),'햇살이 쏟아지고',dot=(360,640))),
('3 역사','표시: 칸이 바뀔 때',lambda:frame('Bh_n2Qlg0N9_i001',None,(220,0,759),'시작은 노마',mark='역사')),
('3 역사','주황 점: 오븐',lambda:frame('Bh_n2Qlg0N9_i001',None,(220,0,759),'오븐을 사서',dot=(560,900))),
('4 제품','표시: 칸이 바뀔 때',lambda:frame('BUN_i002',None,(0,0,1012),'시나몬 롤이 없어요',mark='제품')),
('4 제품','주황 점: 꽃빵',lambda:frame('BUN_i002',None,(80,300,843),'대신 꽃을 넣어요',dot=(530,880))),
('5 문화','표시: 칸이 바뀔 때',lambda:frame('PARTY_v005',2,None,'빵집 생일이라고',mark='문화')),
('5 문화','주황 점: 유리병',lambda:frame('DQuFVhfjd6A_v004',1.0,None,'거의 1톤이에요',dot=(600,780))),
('6 화제','표시: 칸이 바뀔 때',lambda:frame('NP_v001',2,None,'왜 싫다고 할까요?',mark='화제')),
('6 화제','주황 큰 숫자는 여기만',lambda:frame('NP_v001',4,None,'뷰가 나와요',num='577만')),
('7 사심 한 줄','심볼 로고로 끝',lambda:END)]
W,H=3200,3480
o=m.T(120,150,30,'사심 릴스 틀 제안 2차',O)+m.T(120,250,84,'질문형 표지 + 기획 노트',K)
sign=m.crop(m.src('NP_v001',.3),None,1080,1920); tab=m.crop(m.src('DLsJhhzMjZ0_i010'),(300,240,870),1080,1920)
for k,(im,y,a,d) in enumerate(((sign,440,'표지 1. 안내문','추천. 안내문이 보이게 띠를 위로 올림'),(tab,1175,'표지 2. 긴 테이블','첫 시안의 질문형 사진. 띠는 가이드 위치'))):
    x=120+k*660; o+=m.svg(cover(im,y),x,340,600)+m.T(x,1470,42,a,K)+m.T(x,1524,30,d,G,400)
L=[('고정 제목','표지와 같은 문장을 위에 끝까지 둡니다. 54px'),('하단 자막 띠','베이지 띠 한 줄, 12자 안쪽. 62px'),('중간 표시','소개부터 화제까지, 칸이 바뀔 때마다 아래에 띄웁니다.'),('* 임시 디자인','피그마 A 각주형을 아직 못 봐서, 가이드의 별표 각주로 그렸습니다.'),('주황 점','자세히 볼 곳에 한 화면에 하나씩. 지름 120px'),('끝 화면','사심 한 줄 아래에 심볼 로고')]
o+=m.T(1500,400,54,'화면 부품',K)
for i,(a,b) in enumerate(L): o+=m.T(1500,520+i*165,42,a,O)+m.T(1500,580+i*165,38,b,K,400)
for i,(a,d,f) in enumerate(F):
    x=120+(i%6)*500; y=1640+(i//6)*920
    o+=m.svg(f(),x,y,430)+m.T(x,y+812,34,a,K)+m.T(x,y+854,28,d,G,400)
ff=''.join(f"@font-face{{font-family:{a};font-weight:{w};src:url(data:font/ttf;base64,{base64.b64encode(open(f'fonts/{p}.ttf','rb').read()).decode()})}}" for a,w,p in (('S',400,'S500'),('S',700,'S700'),('S',900,'S900'),('R',600,'R600')))
open('frame/q.html','w').write(f'<meta charset=utf8><style>{ff}body{{margin:0;background:#FAFAF8}}svg{{display:block}}</style><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{o}</svg>')
open('frame/q.js','w').write(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await p.goto('file://'+__dirname+'/q.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);await p.screenshot({{path:__dirname+'/q.png'}});await b.close()}})()")
subprocess.run(['node','frame/q.js'],check=True)
