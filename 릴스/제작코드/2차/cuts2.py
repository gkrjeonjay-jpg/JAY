"""릴리 베이커리 새 틀 1차 컷표. (시작초, 원본, 영상 안 시각 | None, 자르기 x|(x,y,w), 넘김, 움직임)
영상 x는 세로 9:16으로 자를 왼쪽 위치. 사진은 (x,y,w). 움직임 in/out/l/r."""
C=[
# 훅
(0.00,'NP_v001',.3,None,'cut','in'),
(0.80,'BlivAe2gjWZ_i001',None,(140,40,620),'zoom','in'),
(1.31,'NP_v001',2.4,(130,300,500),'cut','in'),
(2.50,'BjuGIBbgXsJ_i001',None,(0,0,759),'zoom','in'),
# INTRO
(3.63,'DXwkCsIjYPr_i003',None,(366,0,1074),'whip','in'),
(4.88,'DK1jZspMqKL_v007',.6,60,'zoom','in'),
(6.17,'SIGN_i001',None,(380,330,560),'dis','sign'),
(7.84,'Cza2CBQsi0a_v002',1.0,60,'zoom','in'),
(8.94,'CoKdx7HsL5m_i001',None,(420,500,731),'dis','in'),
(9.90,'BjuGIBbgXsJ_i001',None,(321,0,759),'zoom','l'),
(10.84,'DVJfgUeDYEF_v009',.4,40,'dis','in'),
(11.98,'CyBT6fjMj2j_i004',None,(420,0,1010),'dis','r'),
(13.15,'BlivAe2gjWZ_i001',None,(0,0,648),'dis','out'),
(14.14,'B02yxfehGXF_i001',None,(60,0,559),'zoom','r'),
# HISTORY
(15.88,'NOMA_v001',0.0,None,'whip','in'),
(16.85,'NOMA_v001',11.2,None,'zoom','in'),
(17.65,'NOMA_v001',8.8,None,'dis','in'),
(18.69,'C3nUR8mtpxy_i001',None,(60,880,517),'zoom','in'),
(19.99,'NOMA_v001',7.97,None,'zoom','in'),
(20.69,'NOMA_v001',14.2,None,'dis','in'),
(21.38,'NOMA_v001',19.2,None,'zoom','in'),
(22.08,'Bg1dosuFk6Q_i001',None,(180,0,759),'dis','r'),
(23.79,'Bg1dosuFk6Q_i001',None,(0,330,574),'zoom','in'),
(24.78,'Bh_n2Qlg0N9_i001',None,(300,0,758),'zoom','in'),
(26.18,'C3nUR8mtpxy_i001',None,(380,0,1012),'dis','l'),
# PRODUCT
(28.05,'C6OXaOTsLQy_v004',.4,60,'whip','in'),
(28.95,'DDzU6LZM-yy_i017',None,(300,0,1012),'zoom','in'),
(29.85,'DEmtQLyMaF-_i007',None,(150,0,1012),'dis','in'),
(31.26,'DLsJhhzMjZ0_v006',.4,107,'dis','in'),
(32.46,'DLsJhhzMjZ0_v006',5.0,214,'dis','in'),
(34.17,'BkAKN83gzF5_i001',None,(200,0,759),'zoom','in'),
(34.97,'DQuFVhfjd6A_v018',.8,40,'zoom','in'),
(36.17,'C-7i9bbsCGA_i001',None,(150,150,870),'dis','r'),
(37.60,'C6OXaOTsLQy_i003',None,(330,60,979),'zoom','in'),
(38.52,'DVJfgUeDYEF_v005',3.6,120,'dis','in'),
# CULTURE
(40.03,'DDzU6LZM-yy_i001',None,(250,0,1012),'whip','in'),
(41.33,'DYmZyD1Dc3X_v001',.4,40,'zoom','in'),
(42.67,'DYmZyD1Dc3X_v005',2.0,90,'dis','in'),
(43.62,'DYmZyD1Dc3X_i004',None,(150,300,1290),'zoom','in'),
(44.54,'DYmZyD1Dc3X_v002',7.0,90,'zoom','in'),
(45.85,'DQuFVhfjd6A_v001',.3,150,'dis','in'),
(46.75,'Dd8vVHdjfR7_v001',.6,90,'dis','in'),
(47.63,'DQuFVhfjd6A_v017',1.0,20,'zoom','in'),
(48.52,'DQuFVhfjd6A_v004',.8,90,'dis','in'),
(50.09,'DQuFVhfjd6A_v017',3.2,90,'zoom','in'),
(51.39,'DQuFVhfjd6A_v001',2.0,150,'dis','in'),
(52.40,'Dd8vVHdjfR7_v001',3.5,(300,250,400),'zoom','in'),
(53.38,'C3nUR8mtpxy_i001',None,(0,700,618),'dis','r'),
(54.68,'DYmZyD1Dc3X_v002',14.0,20,'zoom','in'),
(55.94,'DYmZyD1Dc3X_v005',8.6,60,'dis','in'),
(57.20,'FARM_v001',2.0,130,'dis','in'),
(58.30,'C3nUR8mtpxy_i001',None,(0,0,1012),'zoom','in'),
(59.37,'Dd8vVHdjfR7_i019',None,(150,0,843),'dis','in'),
# BUZZ
(60.53,'Ch9xlYhs4bS_v006',3.6,150,'whip','in'),
(62.38,'NP_v001',1.0,(60,160,600),'zoom','in'),
(63.99,'C-7i9bbsCGA_i001',None,(380,0,980),'dis','in'),
(65.68,'Ch9xlYhs4bS_i004',None,(340,0,1012),'zoom','l'),
(67.21,'DVJfgUeDYEF_v002',1.5,60,'cut','in'),
(68.58,'CZwQD2FsZf5_i001',None,(270,60,520),'cut','in'),
(69.62,'DhAwnHfja2j_i004',None,(700,0,2190),'dis','in'),
(70.86,'DI3uZ9tszV8_v013',2.6,120,'zoom','in'),
(72.33,'NP_v001',3.4,None,'dis','in'),
(73.58,'Cza2CBQsi0a_v005',3.4,107,'zoom','in'),
(74.85,'BkAKN83gzF5_i001',None,(160,150,640),'dis','in'),
(75.88,'NP_v001',.2,(100,240,560),'cut','in'),
(78.30,'DI3uZ9tszV8_v013',.2,140,'whip','in'),
(79.53,'Ch9xlYhs4bS_v006',5.4,150,'zoom','in'),
(80.70,'DXwkCsIjYPr_i003',None,(100,0,1074),'dis','r'),
(82.45,'Ch9xlYhs4bS_i004',None,(0,0,1012),'dis','in'),
(83.62,'NP_v001',4.4,(90,220,600),'zoom','in'),
(84.85,'C-7i9bbsCGA_i001',None,(80,560,690),'zoom','in'),
]
# 위 표와 아래 칸 시작은 1차 녹음 기준 시각이고, 새 녹음 시간표로 옮겨 쓴다
from timing import M,LINES,VOICE
C=[(M(c[0]),)+c[1:] for c in C]
FIN=M(86.14); END=M(91.6); F=30; HN=5
SEC=[(3.63,'01','INTRO'),(15.88,'02','HISTORY'),(28.05,'03','PRODUCT'),(40.03,'04','CULTURE'),(60.53,'05','BUZZ')]; SEC=[(M(a),b,c) for a,b,c in SEC]
SHOT=[1.13,2.07,2.7,3.53,4.33,4.73,5.1,5.87,6.77,7.9,8.73,9.83,10.6,11.13,11.97,12.8,13.53,14.13,14.9,15.43,16.03,16.57,17.07,17.53,18.03,18.47,19.13,20.27] # noma1 장면 끝
def span(i):
    a=round(C[i][0]*F); b=round((C[i+1][0] if i+1<len(C) else FIN)*F); return a,b
