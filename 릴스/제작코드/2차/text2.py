"""자막 띠, 고정 제목, 각주 표시, 점, 577만, 끝 화면을 투명 PNG로 만든다. 확정한 틀의 치수를 그대로 쓴다."""
import sys,os,json,re,subprocess
S='/tmp/claude-0/s/484875878920/scratchpad/'; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,os.path.dirname(HERE)]
import importlib; m=importlib.import_module('틀비교')
from PIL import ImageFont
from cuts2 import *
K='#1E1E1E';P='#F4F1EA';O='#FF4B1F'
def tw(t,s): return ImageFont.truetype(f'fonts/S700.ttf',s).getlength(t)
def band(t):
    w=tw(t,62)+80; assert w<=952,(t,w)
    return f'<rect x="{540-w/2:.0f}" y="1400" width="{w:.0f}" height="112" fill="{P}"/>'+m.T(540,1477,62,t,K,a='middle')
L=json.load(open('lines.json'))
SPLIT={'사진 좀 그만/찍어 달라는 카페가 있어요.':['사진 좀 그만','찍어 달라는 카페가 있어요'],
'국내에서도 바이럴된/베이커리예요.':['국내에서도 바이럴된','베이커리예요'],'빵 굽는 게/다 내려다보여요.':['빵 굽는 게','다 내려다보여요'],
'셋이 베이커리 한번/차려 보자고':['셋이 베이커리 한번','차려 보자고'],'거기까지 간다는/사람도 있어요.':['거기까지 간다는','사람도 있어요'],
'겨울에도 여름 딸기/먹으려고요.':['겨울에도 여름 딸기','먹으려고요'],'동네 사람들이 모이는 곳이/되고 싶대요.':['동네 사람들이','모이는 곳이 되고 싶대요'],
'그래서 밀 키운/농부까지 불러서,':['그래서 밀 키운','농부까지 불러서'],'근데 이렇게/사람 좋아하는 곳이,':['근데 이렇게','사람 좋아하는 곳이'],
'남의 계정에/내가 있는 거죠.':['남의 계정에','내가 있는 거죠']}
SUB=[]; ENDL=[]
for i,l in enumerate(L):
    s=max(0,l['s']-.04); e=L[i+1]['s']-.04 if i+1<len(L) and L[i+1]['s']-l['e']<.5 else l['e']+.25
    if l['slot']==7: ENDL.append((s,l['text'])); continue
    e=min(e,FIN)
    ps=SPLIT.get(l['text'],[l['text'].replace('/',' ')]); syl=[len(re.sub(r'[^가-힣0-9]','',p)) for p in ps]; t=s
    for p,n in zip(ps,syl):
        d=(e-s)*n/sum(syl); SUB.append((t,t+d,p.rstrip('.,') )); t+=d
line=f'<rect x="64" y="381" width="852" height="3" fill="{P}" fill-opacity=".5"/>'
A={'shade':'<rect width="1080" height="1920" fill="#000" fill-opacity=".1"/>'+m.grad(0,720,.65),'title':m.T(64,343,50,m.TITLE)+line,
'num':'<rect width="1080" height="1920" fill="#000" fill-opacity=".42"/>','num2':m.T(540,960,250,'577만',a='middle',c=O,w=900)}
for n,(s,a,b) in enumerate(SEC): A[f'sec{n}']=f'<circle cx="80" cy="437" r="17" fill="{O}"/>'+m.T(116,455,50,a)+m.T(204,455,50,b)
for n,(s,e,t) in enumerate(SUB): A[f'sub{n:02d}']=band(t)
for i,t in enumerate(('아, 그리고 사심은','아직 안 유명해요.','팔로우 좀요.')): A[f'end{i}']=m.T(540,720+126*i,84,t,P,400,'middle','R')
A['logo']=f'<g transform="translate(302.4 1290) scale(.9)">{m.LOGO}</g>'
if __name__=='__main__':
    os.makedirs('v2/ov',exist_ok=True)
    ff=''.join(f"@font-face{{font-family:{a};font-weight:{w};src:url(file://{S}fonts/{p}.ttf)}}" for a,w,p in (('R',400,'R400'),('S',400,'S500'),('S',700,'S700'),('S',900,'S900')))
    json.dump(A,open('v2/ov/a.json','w')); open('v2/ov/i.html','w').write(f'<meta charset=utf8><style>{ff}body{{margin:0;background:transparent}}svg{{display:block}}</style><div id=d></div>')
    open('v2/ov/r.js','w').write("""const {chromium}=require('playwright'),fs=require('fs');(async()=>{const A=JSON.parse(fs.readFileSync(__dirname+'/a.json'));const b=await chromium.launch();const ks=Object.keys(A);
const w=async q=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/i.html');for(const k of q){await p.evaluate(h=>{document.getElementById('d').innerHTML='<svg width=1080 height=1920 viewBox="0 0 1080 1920">'+h+'</svg>'},A[k]);await p.evaluate(async()=>{await Promise.all(['400 20px R','400 20px S','700 20px S','900 20px S'].map(f=>document.fonts.load(f,'가A')));});await p.waitForTimeout(40);await p.screenshot({path:__dirname+'/'+k+'.png',omitBackground:true})}};
await Promise.all([0,1].map(j=>w(ks.filter((_,i)=>i%2==j))));await b.close()})()""")
    subprocess.run(['node','v2/ov/r.js'],check=True); print(len(A),len(SUB)); print([(round(a,2),t) for a,b,t in SUB])
