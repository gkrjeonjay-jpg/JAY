"""틀비교.py의 부품으로 '의외형 + 틀 A' 제안 한 장을 그린다."""
import sys,os,base64,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import importlib; m=importlib.import_module('틀비교')
from PIL import Image
K='#1E1E1E';G='#6B6B6B'
def cover():
    b=m.img(m.b64(m.crop(m.src('NP_v001',.3),None,1080,1920)))+'<rect width="1080" height="1920" fill="#000" fill-opacity=".16"/>'+m.grad(0,1045,.72)
    b+=m.T(64,381,34,'* 의외')+m.T(1016,381,34,'릴리 베이커리',w=400,a='end')
    for i,l in enumerate(('사진 좀','그만 찍어','달라는 카페')): b+=m.T(64,535+157.76*i,136,l)
    return b
S=[('1 훅','NP_v001',.3,None,'사진 좀 그만')]+m.S[1:5]+[('6 화제','NP_v001',4,None,None)]
W,H=3200,2060
o=m.T(120,150,60,'사심 릴스 틀 제안: 의외형 표지 + 영상 틀 A',K)
for k,(c,a,d) in enumerate(((cover(),'표지 1. 안내문','베이커리가 실제로 붙인 안내문. 추천'),(m.cov(0),'표지 2. 햇살 실내','분위기 위주. 지난번 시안'))):
    x=120+k*620; o+=m.svg(c,x,230,560)+m.T(x,1290,40,a,K)+m.T(x,1340,30,d,G,400)
L=[('위 고정 제목','표지와 같은 문장, 끝까지 그대로'),('자막','베이지 띠 한 줄, 12자 안쪽'),('강조','주황 큰 숫자는 577만에서 한 번만'),('컷 속도','첫 3초는 0.8초마다, 그 뒤 2~3초마다'),('마지막','사심 한 줄과 로고 2초')]
o+=m.T(1420,290,54,'영상 틀 A에서 정하는 것',K)
for i,(a,b) in enumerate(L): o+=m.T(1420,410+i*165,42,a,'#FF4B1F')+m.T(1420,470+i*165,38,b,K,400)
for i in range(7):
    x=120+i*426; o+=m.svg(m.frA(S[i]) if i<6 else m.END,x,1420,300)+m.T(x,2005,34,S[i][0] if i<6 else '7 사심 한 줄',K)
ff=''.join(f"@font-face{{font-family:{a};font-weight:{w};src:url(data:font/ttf;base64,{base64.b64encode(open(f'fonts/{p}.ttf','rb').read()).decode()})}}" for a,w,p in (('S',400,'S500'),('S',700,'S700'),('S',900,'S900'),('R',600,'R600')))
open('frame/q.html','w').write(f'<meta charset=utf8><style>{ff}body{{margin:0;background:#FAFAF8}}svg{{display:block}}</style><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{o}</svg>')
open('frame/q.js','w').write(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await p.goto('file://'+__dirname+'/q.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);await p.screenshot({{path:__dirname+'/q.png'}});await b.close()}})()")
subprocess.run(['node','frame/q.js'],check=True)
