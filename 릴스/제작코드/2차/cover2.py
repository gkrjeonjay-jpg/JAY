"""확정한 질문형 표지를 화질을 높인 원본으로 만든다. (jpg 1080x1920)"""
import sys,os,subprocess
S='/tmp/claude-0/s/484875878920/scratchpad/'; HERE=os.path.dirname(os.path.abspath(__file__))
if 'sr' in sys.argv:
    sys.path.insert(0,S+'up'); from sr import net; import numpy as np; from PIL import Image
    subprocess.run(['ffmpeg','-v','error','-y','-ss','0.3','-i',S+'src/NP_v001.mp4','-frames:v','1',S+'v2/np.png'],check=True)
    im=Image.open(S+'v2/np.png').convert('RGB').crop((146,337,146+466,337+828)); o=Image.fromarray(net(466,828)(np.asarray(im)[None])[0][0])
    Image.blend(im.resize(o.size,3),o,.85).resize((1080,1920),3).save(S+'v2/np_sr.png'); sys.exit()
sys.path[:0]=[os.path.dirname(HERE)]
import importlib; m=importlib.import_module('틀비교')
from PIL import Image,ImageChops,ImageDraw,ImageFilter,ImageFont
K='#1E1E1E';P='#F4F1EA';O='#FF4B1F'; tw=lambda t,s: ImageFont.truetype('fonts/S700.ttf',s).getlength(t)
sign=Image.open('v2/np_sr.png').convert('RGB')
edge=Image.new('L',sign.size,0); ImageDraw.Draw(edge).polygon([(120,0),(1080,0),(1080,1498),(120,1846)],fill=255)
for x,y,w,h,sx,sy in ((735,1370,110,150,735,1180),(280,1610,200,130,150,1050),(440,1610,200,120,150,900)):
    k=Image.new('L',(w,h),0); ImageDraw.Draw(k).rectangle((14,14,w-14,h-14),fill=255); k=k.filter(ImageFilter.GaussianBlur(7))
    k=ImageChops.multiply(k,edge.crop((x,y,x+w,y+h)).filter(ImageFilter.GaussianBlur(1.5))); sign.paste(sign.crop((sx,sy,sx+w,sy+h)),(x,y),k)
b=m.img(m.b64(sign))+m.grad(0,545,.6)
for i,(t,c) in enumerate((('사진 좀 그만',P),('찍어 달라는 카페',O))): b+=f'<rect x="64" y="{1310+168*i}" width="{tw(t,124)+56:.0f}" height="168" fill="{c}"/>'+m.T(92,1436+168*i,124,t,K)
b=b.replace('<rect x="64" y="1310"',m.grad(1500,420,.7,up=True)+'<rect x="64" y="1310"',1)+f'<g transform="translate(445 1785) scale(.36)">{m.LOGO}</g>' # 하단 작은 텍스트 로고
open('v2/cov.html','w').write(f'<meta charset=utf8><style>@font-face{{font-family:S;font-weight:700;src:url(file://{S}fonts/S700.ttf)}}body{{margin:0}}svg{{display:block}}</style><svg width="1080" height="1920" viewBox="0 0 1080 1920">{b}</svg>')
open('v2/cov.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/cov.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.screenshot({path:__dirname+'/../v2/cov.png'});await b.close()})()")
subprocess.run(['node','v2/cov.js'],check=True); Image.open('v2/cov.png').convert('RGB').save('/home/user/JAY/릴스/릴리베이커리/릴리베이커리_표지.jpg',quality=95)
