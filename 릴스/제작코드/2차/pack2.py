"""캡컷 재료(컷 영상, 소리 조각, 자막), 편집표, 묶음을 만든다. render2.py 뒤에 실행."""
import sys,os,subprocess,zipfile
S='/tmp/claude-0/s/484875878920/scratchpad/'; os.chdir(S); HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,'/home/user/JAY/자료']
from cuts2 import *
from text2 import SUB,ENDL
O='/home/user/JAY/릴스/릴리베이커리/'
tc=lambda t:(lambda m:f'{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}')(round(t*1000))
al=[(a,b,t) for a,b,t in SUB]+[(s,(ENDL[i+1][0] if i<2 else END-.6),t) for i,(s,t) in enumerate(ENDL)]
open(O+'릴리베이커리_완성본_자막.srt','w').write(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{t}\n\n' for i,(a,b,t) in enumerate(al,1)))
for n,k in (('목소리','voice'),('배경음악','bgm'),('효과음','fx')): subprocess.run(['ffmpeg','-v','error','-y','-i',f'v2/{k}.wav','-c:a','aac','-b:a','256k',f'{O}소리_{n}.m4a'],check=True)
import importlib; nm={f'{c}_{k[0]}{n:03d}':v for (c,k,n),v in importlib.import_module('파일이름표').table().items()}
nm.update({'SAUS_i001':'소시지롤_접시(© andershusa.com)','SAUS_i002':'소시지롤_단면가까이(출처 확인 필요)','SAUS_i003':'소시지롤_음료와함께(출처 확인 필요)','FARM_v001':'5문화_인물_밭에선농부들멀리_DZITkK6jSHR_01','NP_v001':'1훅_안내문_NOPHOTO크게_DA-rlNGslQ4_01','SIGN_i001':'When you have to improvise a sign…(Lille 간판)','NOMA_v001':'noma1','DXwkCsIjYPr_i003':'2소개_건물_햇살받은창문과빵상자_DXwkCsIjYPr_03','DVJfgUeDYEF_v009':'InstaScoop-DVJfgUeDYEF-video-009','C6OXaOTsLQy_v004':'4제품_페이스트리_쟁반든손_C6OXaOTsLQy_04','C6OXaOTsLQy_i003':'4제품_호밀빵_단면_C6OXaOTsLQy_03','DDzU6LZM-yy_i017':'4제품_사워도우_여러개_DDzU6LZM-yy_17','DEmtQLyMaF-_i007':'4제품_바게트_줄지어_DEmtQLyMaF-_07','C-7i9bbsCGA_i001':'6화제_인물_빵선반과직원뒷모습_C-7i9bbsCGA_01','DDzU6LZM-yy_i001':'3역사_인물_직원단체_DDzU6LZM-yy_01','DYmZyD1Dc3X_v001':'5문화_인물_큰프레첼든손님_DYmZyD1Dc3X_01','DYmZyD1Dc3X_v002':'5문화_생일파티_위에서본손님들_DYmZyD1Dc3X_02','DYmZyD1Dc3X_v005':'5문화_생일파티_손님들뒷모습_DYmZyD1Dc3X_05','DYmZyD1Dc3X_i004':'5문화_상차림_생일파티야외_DYmZyD1Dc3X_04','Dd8vVHdjfR7_v001':'5문화_인물_야외요리위에서_Dd8vVHdjfR7_01','Dd8vVHdjfR7_i019':'5문화_실내_저녁모임_Dd8vVHdjfR7_19','DI3uZ9tszV8_v013':'6화제_인물_손으로입가린직원_DI3uZ9tszV8_13','Ch9xlYhs4bS_i004':'InstaScoop-Ch9xlYhs4bS-image-004','Df9uyNPjQR3_i009':'InstaScoop-Df9uyNPjQR3-image-009'})
mm=lambda t:f'{int(t//60)}:{t%60:05.2f}'
H=[(0,'훅')]+[(s,n) for s,_,n in SEC]
TY={'cut':'바로 넘김','dis':'겹쳐 넘김','zoom':'확대 넘김','whip':'옆으로 휙','up':'위로 휙'}
rows=''
for i,c in enumerate(C):
    e=C[i+1][0] if i+1<len(C) else FIN; q=[h for s,h in H if s<=c[0]+.001][-1]
    w=' / '.join(t for a,b,t in SUB if min(b,e)-max(a,c[0])>.2); rows+=f'| {i+1:02d} | {mm(c[0])} | {e-c[0]:.2f} | {q} | {w} | {nm[c[1]]} | {TY[c[4]]} |\n'
open(O+'편집표_완성본.md','w').write(f'''# 릴리 베이커리 릴스 완성본 편집표

상태: 완성본. 업로드 전.
길이 {END:.1f}초, 1080x1920, 30프레임, 컷 {len(C)}개와 끝 화면.

## 만든 방법

- 사진과 영상은 운영자가 고른 파일만 썼다. 말과 맞추려고 칸 안에서 순서를 바꾸고, BUZZ는 말이 25초라 다른 칸의 사진과 영상도 다시 썼다.
- 화질: Real-ESRGAN(realesr-general-x4v3, BSD-3)으로 높였다. 원본에 없던 세부를 새로 찍은 것은 아니다.
- 목소리: 역사와 문화는 새 녹음, 나머지는 첫 녹음이다. 크기와 음색을 맞췄다.
- 배경음악: 이 릴스를 위해 새로 쓴 곡이다. 악기 소리는 FluidR3 GM(MIT)이다.
- 효과음: 계산으로 만든 소리다. 원본 영상의 소리는 쓰지 않았다.

## 올리기 전에

- [ ] 릴리 베이커리 사진, 영상 사용 허락: hello@lillebakery.com
- [ ] 소시지롤 사진 3장: 촬영자 허락. 접시 사진은 © andershusa.com, 나머지 두 장은 출처 확인부터
- [ ] `noma1` 영상의 주인 확인과 사용 허락
- [ ] 직원과 손님 얼굴이 보이는 컷을 그대로 둘지 결정
- [ ] 577만 뷰와 휴무일을 올리는 날 다시 확인

## 컷

| 번호 | 시작 | 길이(초) | 칸 | 말 | 원본 | 넘김 |
|---|---|---|---|---|---|---|
{rows}''')
z=zipfile.ZipFile(O+'릴리베이커리_완성본_캡컷재료.zip','w',zipfile.ZIP_STORED)
for f in ('릴리베이커리_완성본_자막없음.mp4','릴리베이커리_완성본_자막.srt','소리_목소리.m4a','소리_배경음악.m4a','소리_효과음.m4a','릴리베이커리_표지.jpg','편집표_완성본.md'): z.write(O+f,f)
z.close(); print(len(C),os.path.getsize(O+'릴리베이커리_완성본_캡컷재료.zip')/1e6)
