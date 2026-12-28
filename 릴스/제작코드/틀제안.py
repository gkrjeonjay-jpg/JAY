"""릴스 틀 제안 5차: 질문형 표지, 기획 노트, A 각주형 중간 표시, 주황 점, 텍스트 로고."""
import sys,os,base64,subprocess,re
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import importlib; m=importlib.import_module('틀비교')
from PIL import ImageFont
K='#1E1E1E';G='#6B6B6B';P='#F4F1EA';O='#FF4B1F'
def tw(t,s,f='S700'): return ImageFont.truetype(f'fonts/{f}.ttf',s).getlength(t)
# 피그마 '7_릴스 중간 표시' A 각주형 캡처를 재서 옮긴 치수(1080 기준)
def band(t): # 가이드: 베이지 띠, 가운데, y1400(가이드 1290에서 내림), 높이 112, 62px
    w=tw(t,62)+80; return f'<rect x="{540-w/2:.0f}" y="1400" width="{w:.0f}" height="112" fill="{P}"/>'+m.T(540,1477,62,t,K,a='middle')
def head(mark): # 고정 제목, 얇은 선, 주황 점과 번호
    b=m.T(64,343,50,m.TITLE)+f'<rect x="64" y="381" width="852" height="3" fill="{P}" fill-opacity=".5"/>'
    if mark:
        n,t=mark if isinstance(mark,tuple) else (None,mark)
        b+=f'<circle cx="80" cy="437" r="17" fill="{O}"/>'+(m.T(116,455,50,n)+m.T(204,455,50,t) if n else m.T(116,455,50,t))
    return b
def cover(im,y):
    b=m.img(m.b64(im))+m.grad(0,545,.6)+f'<g transform="translate(334 335) scale(.78)">{m.LOGO}</g>'
    for i,(t,c) in enumerate((('사진 좀 그만',P),('찍어 달라는 카페',O))):
        b+=f'<rect x="64" y="{y+168*i}" width="{tw(t,124)+56:.0f}" height="168" fill="{c}"/>'+m.T(92,y+126+168*i,124,t,K)
    return b
def frame(src,ss,box,sub,mark=None,dot=None,num=None):
    b=m.img(m.b64(m.crop(m.src(src,ss),box,1080,1920)))+f'<rect width="1080" height="1920" fill="#000" fill-opacity="{.45 if num else .12}"/>'+m.grad(0,720,.65)+head(mark)
    if num: b+=m.T(540,960,250,num,a='middle',c=O,w=900)
    if dot: b+=f'<circle cx="{dot[0]}" cy="{dot[1]}" r="35" fill="{O}"/>'
    if sub: b+=band(sub)
    return b
END=f'<rect width="1080" height="1920" fill="{K}"/>'+''.join(m.T(540,720+126*i,84,t,P,400,'middle','R') for i,t in enumerate(('아, 그리고 사심은','아직 안 유명해요.','팔로우 좀요.')))+f'<g transform="translate(302.4 1290) scale(.9)">{m.LOGO}</g>'
so,hi,pr,cu,to=[(f'0{i+1}',t) for i,t in enumerate(('INTRO','HISTORY','PRODUCT','CULTURE','BUZZ'))]
F=[('훅','제목과 선만, 번호 없음',lambda:frame('NP_v001',.3,None,'사진 좀 그만')),
('01 INTRO','번호가 처음 나타남',lambda:frame('BjuGIBbgXsJ_i001',None,(60,0,759),'덴마크 코펜하겐에 있는',so)),
('01 INTRO','주황 점: 통창',lambda:frame('BjuGIBbgXsJ_i001',None,(0,0,759),'햇살이 쏟아지고',so,dot=(360,680))),
('02 HISTORY','주황 점: 오븐',lambda:frame('Bh_n2Qlg0N9_i001',None,(220,0,759),'그 돈으로 오븐을 사서',hi,dot=(560,900))),
('03 PRODUCT','번호가 바뀜',lambda:frame('BUN_i002',None,(0,0,1012),'시나몬 롤이 없어요',pr)),
('03 PRODUCT','주황 점: 꽃빵',lambda:frame('BUN_i002',None,(80,300,843),'대신 꽃을 넣어요',pr,dot=(530,880))),
('04 CULTURE','번호가 바뀜',lambda:frame('PARTY_v005',2,None,'빵집 생일이라고',cu)),
('04 CULTURE','주황 점: 유리병',lambda:frame('DQuFVhfjd6A_v004',1.0,None,'그게 거의 1톤이에요',cu,dot=(600,780))),
('05 BUZZ','번호가 바뀜',lambda:frame('NP_v001',2,None,'왜 사진은 싫다고 할까요?',to)),
('05 BUZZ','주황 큰 숫자는 여기만',lambda:frame('NP_v001',4,None,'577만 뷰가 나와요',to,num='577만')),
('사심 한 줄','가운데 텍스트 로고로 끝',lambda:END)]
W,H=3200,3480
o=m.T(120,150,30,'사심 릴스 틀 제안 5차',O)+m.T(120,250,84,'질문형 표지 + 기획 노트, A 각주형',K)
sign=m.crop(m.src('NP_v001',.3),(146,337,465),1080,1920)
# 띠 밖으로 삐져나온 글자 조각을 옆 종이 결로 덮는다: (대상 x,y,w,h, 가져올 x,y)
from PIL import Image,ImageChops,ImageDraw,ImageFilter
edge=Image.new('L',sign.size,0); ImageDraw.Draw(edge).polygon([(120,0),(1080,0),(1080,1498),(120,1846)],fill=255) # 종이 아랫변 위쪽만
for x,y,w,h,sx,sy in ((735,1370,110,150,735,1180),(280,1610,200,130,150,1050),(440,1610,200,120,150,900)):
    k=Image.new('L',(w,h),0); ImageDraw.Draw(k).rectangle((14,14,w-14,h-14),fill=255); k=k.filter(ImageFilter.GaussianBlur(7))
    k=ImageChops.multiply(k,edge.crop((x,y,x+w,y+h)).filter(ImageFilter.GaussianBlur(1.5)))
    sign.paste(sign.crop((sx,sy,sx+w,sy+h)),(x,y),k)
o+=m.svg(cover(sign,1310),120,340,600)+m.T(120,1470,42,'표지. 안내문',K)+m.T(120,1524,30,'위에 사심 로고, 띠는 더 아래로',G,400)
L=[('고정 제목','표지와 같은 문장. 왼쪽 위, 아래에 얇은 선 하나'),('중간 표시: A 각주형','영어 이름. INTRO, HISTORY, PRODUCT, CULTURE, BUZZ'),('하단 자막 띠','베이지 띠 한 줄, 가운데. 110px 아래로 옮김'),('주황 점','자세히 볼 곳에 한 화면에 하나씩. 지름 120px에서 70px로'),('큰 숫자','577만에서 한 번만'),('끝 화면','위 틀 없이 사심 한 줄과 텍스트 로고, 모두 가운데')]
o+=m.T(860,400,54,'화면 부품',K)
for i,(a,b) in enumerate(L): o+=m.T(860,520+i*165,42,a,O)+m.T(860,580+i*165,38,b,K,400)
for i,(a,d,f) in enumerate(F):
    x=120+(i%6)*500; y=1640+(i//6)*920
    o+=m.svg(f(),x,y,430)+m.T(x,y+812,34,a,K)+m.T(x,y+854,28,d,G,400)
ff=''.join(f"@font-face{{font-family:{a};font-weight:{w};src:url(data:font/ttf;base64,{base64.b64encode(open(f'fonts/{p}.ttf','rb').read()).decode()})}}" for a,w,p in (('R',400,'R400' if os.path.exists('fonts/R400.ttf') else 'R600'),('S',400,'S500'),('S',700,'S700'),('S',900,'S900'),('R',600,'R600')))
open('frame/q.html','w').write(f'<meta charset=utf8><style>{ff}body{{margin:0;background:#FAFAF8}}svg{{display:block}}</style><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{o}</svg>')
open('frame/q.js','w').write(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await p.goto('file://'+__dirname+'/q.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);await p.screenshot({{path:__dirname+'/q.png'}});await b.close()}})()")
subprocess.run(['node','frame/q.js'],check=True)
