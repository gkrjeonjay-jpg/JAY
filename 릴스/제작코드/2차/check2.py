"""확정한 수정 사항을 실제 합치기 코드로 그린 확인용 정지 화면. 영상은 만들지 않는다."""
import render2 as r
from PIL import Image,ImageDraw,ImageFont
f=lambda s:ImageFont.truetype('fonts/S700.ttf',s)
A=[(48.84,'0초  톡 나타남'),(49.05,'0.25초  물결이 퍼짐'),(49.9,'1.1초  머묾'),(50.62,'1.8초  위로 이동'),(50.88,'2초  칸 이름 점으로')]
B=[(23.0,'5. 빈 공간'),(57.8,'2. 밭에 모인 사람들'),(67.9,'8. 반죽 바구니와 손'),(69.1,'4. 오븐 앞 제빵사'),(70.3,'3. 노을 느낌 실내')]
W=440; H=782; o=Image.new('RGB',(60+5*(W+30)+30,90+2*(H+150)),(30,30,30)); d=ImageDraw.Draw(o)
for j,(h,L) in enumerate((('B안 크기 + 작은 주황 점',A),('바꾼 에셋 5개',B))):
    y=50+j*(H+150); d.text((60,y),h,font=f(40),fill=(255,75,31))
    for i,(t,n) in enumerate(L):
        r._c.clear(); im=Image.fromarray(r.u8(r.frame(round(t*30))[0])).resize((W,H),1); x=60+i*(W+30); d.text((x,y+62),n,font=f(26),fill=(244,241,234)); o.paste(im,(x,y+104))
o.save('/home/user/JAY/디자인/릴스1차수정_4확정반영.png')
