"""1차 피드백 제안 이미지 세 장: 틀 크기 비교, 주황 점 움직임, 에셋 교체안."""
import sys,os,json,subprocess
S='/tmp/claude-0/s/484875878920/scratchpad/'; os.chdir(S); HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,os.path.dirname(HERE)]
import text2 as t2, render2 as r2, importlib; m=importlib.import_module('틀비교')
from PIL import Image
K,P,O=t2.K,t2.P,t2.O; OUT='/home/user/JAY/디자인/'
def sh(t):
    r2._c.clear(); return Image.fromarray(r2.u8(r2.base(round(t*30))))
def st(im): return m.img(m.b64(im.resize((720,1280),1)))
# 이름: 제목 크기, 제목 y, 선 y, 선 폭, 말머리 크기, 말머리 y, 자막 크기, 띠 위 y, 띠 높이
V={'지금':(50,343,381,852,50,455,62,1400,112),'A':(42,336,366,720,42,428,52,1440,94),'B':(36,332,358,620,36,412,46,1462,84)}
def frame(im,v,sec,sub,mark=1):
    ts,ty,ly,lw,ss,sy,bs,by,bh=V[v]; w=t2.tw(sub,bs)+bs*1.3; q=ss/50
    b=st(im)+t2.A['shade']+m.T(64,ty,ts,m.TITLE)+f'<rect x="64" y="{ly}" width="{lw}" height="3" fill="{P}" fill-opacity=".5"/>'
    if mark: b+=f'<circle cx="{64+17*q}" cy="{sy-18*q}" r="{17*q}" fill="{O}"/>'
    b+=m.T(64+52*q,sy,ss,sec[0])+m.T(64+140*q,sy,ss,sec[1])
    return b+f'<rect x="{540-w/2:.0f}" y="{by}" width="{w:.0f}" height="{bh}" fill="{P}"/>'+m.T(540,by+bh/2+bs*.345,bs,sub,K,a='middle')
def page(w,h,body): return f'<rect width="{w}" height="{h}" fill="#1E1E1E"/>'+body
B={}
# 1 크기 비교
b=m.T(60,92,44,'1. 틀 크기 비교')+m.T(60,146,26,'아랫줄의 어두운 부분은 인스타그램 버튼과 글이 덮는 대략적인 자리예요','#B9B4AA',400)
sc=[(11.6,('01','INTRO'),'벽 한쪽이 통창이라'),(49.4,('04','CULTURE'),'그게 거의 1톤이에요')]
ims=[sh(x[0]) for x in sc]
for c,(v,n) in enumerate((('지금','지금 (1차안)'),('A','A. 조금 작게 (추천)'),('B','B. 더 작게'))):
    x=60+c*520; b+=m.T(x,212,32,n,O if v=='A' else P)
    for r,(q,im) in enumerate(zip(sc,ims)):
        f=frame(im,v,q[1],q[2])
        if r: f+='<rect y="1570" width="1080" height="350" fill="#000" fill-opacity=".55"/><rect x="940" y="980" width="140" height="590" fill="#000" fill-opacity=".45"/>'
        b+=m.svg(f,x,236+r*890,490)
B['릴스1차수정_1틀크기']=(1610,2030,page(1610,2030,b))
# 2 점 움직임
b=m.T(60,92,44,'2. 주황 점 움직임')+m.T(60,146,26,'지금 약 1초 만에 사라짐 → 약 2초 머문 뒤, 위쪽 칸 이름의 점으로 들어가요','#B9B4AA',400)
im=ims[1]; im2=sh(50.6); big=48
def ring(r,o): return f'<circle cx="600" cy="780" r="{r}" fill="none" stroke="{O}" stroke-width="7" stroke-opacity="{o}"/>'
D=f'<circle cx="600" cy="780" r="{big}" fill="{O}"/>'
steps=[('0초','톡 나타남',im,f'<circle cx="600" cy="780" r="30" fill="{O}"/>',0,sc[1][2]),('0.2초','물결이 퍼짐',im,ring(92,.85)+ring(140,.4)+D,0,sc[1][2]),('0.5~1.5초','그 자리에 머묾',im,D,0,sc[1][2]),
('1.7초','위로 이동',im2,f'<g fill="{O}"><circle cx="440" cy="640" r="26" opacity=".18"/><circle cx="370" cy="580" r="29" opacity=".35"/><circle cx="300" cy="530" r="32"/></g>',0,'왜 그렇게까지 하냐고요?'),('2초','칸 이름 점으로 도착',im2,f'<circle cx="78" cy="413" r="30" fill="none" stroke="{O}" stroke-width="5" stroke-opacity=".6"/>',1,'왜 그렇게까지 하냐고요?')]
for c,(a,n,i,d,mk,s) in enumerate(steps):
    x=60+c*390; b+=m.T(x,212,32,a,O)+m.T(x,252,28,n)+m.svg(frame(i,'A',sc[1][1],s,mk)+d,x,276,366)
B['릴스1차수정_2주황점']=(2010,970,page(2010,970,b))
# 3 에셋
def bot(n,ss,box): return m.crop(m.src(n,ss),box,1080,1920)
sw=[(34.6,'구운 빵이요','다른 빵이 나옴','BUNS_i005',None,(250,0,1010),'꽃빵 가까이'),(57.7,'그래서 밀 키운','농부가 안 보임','FARM_v001',2,(130,0,540),'밭에 모인 사람들'),
(70.2,'저녁에 인스타를 켜면','노란 메모, 뜻이 안 맞음','DhAwnHfja2j_i004',None,(700,0,2190),'노을 느낌 실내'),(69.1,'빵 썰다 찍히고','야외 튀김 장면','CZwQD2FsZf5_i001',None,(270,60,520),'오븐 앞 제빵사'),
(23.0,'셋이 베이커리 한번','원본이 작아 흐림','Bg1dosuFk6Q_i001',None,(180,0,759),'같은 빈 공간, 더 큰 원본'),(41.9,'노는 것도 진심이에요','파란 톤이 혼자 튐','DLsJhhzMjZ0_v004',1.5,(110,0,506),'옆돌기 하는 사람'),
(5.4,'릴리 베이커리인데요','요리 뒷모습, 가게가 안 보임','DVJfgUeDYEF_v007',1.5,(110,0,540),'BREAD WINDOW 창문'),(67.8,'밀가루 나르다 찍히고','밀가루가 안 보임','DVJfgUeDYEF_v002',1.5,(60,0,540),'반죽 바구니와 손')]
b=m.T(60,92,44,'3. 바꾸면 좋은 에셋 8개')+m.T(60,146,26,'왼쪽이 지금, 오른쪽이 추천이에요. 모두 드라이브에 있는 파일이에요','#B9B4AA',400)
for k,(t,s,why,n,ss,box,nn) in enumerate(sw):
    x=60+k%4*580; y=200+k//4*620; b+=m.T(x,y+30,30,f'{k+1}. "{s}"')
    b+=m.svg(st(sh(t)),x,y+50,255)+m.svg(st(bot(n,ss,box)),x+275,y+50,255)+f'<rect x="{x+275}" y="{y+50}" width="255" height="453" fill="none" stroke="{O}" stroke-width="5"/>'+m.T(x,y+538,22,why,'#B9B4AA',400)+m.T(x+275,y+538,22,nn,O,700)
B['릴스1차수정_3에셋교체']=(2380,1440,page(2380,1440,b))
ff=''.join(f"@font-face{{font-family:{a};font-weight:{w};src:url(file://{S}fonts/{p}.ttf)}}" for a,w,p in (('R',400,'R400'),('S',400,'S500'),('S',700,'S700'),('S',900,'S900')))
for n,(w,h,x) in B.items():
    open('v2/b/p.html','w').write(f'<meta charset=utf8><style>{ff}body{{margin:0}}svg{{display:block}}</style><svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{x}</svg>')
    subprocess.run(['node','-e',"const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:+process.argv[1],height:+process.argv[2]},deviceScaleFactor:1.5});await p.goto('file://'+process.cwd()+'/v2/b/p.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:process.argv[3]});await b.close()})()",str(w),str(h),OUT+n+'.png'],check=True)
