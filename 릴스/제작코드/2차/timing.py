"""새 녹음을 끼운 시간표. 1차 시각을 새 시각으로 옮기는 M(t)와 줄 목록 LINES. 새 녹음이 더 오면 NEW에 더한다."""
import json
S='/tmp/claude-0/s/484875878920/scratchpad/'; REC='/home/user/JAY/녹음/릴리베이커리_새녹음_'
# 칸: (파일, 줄마다 새 파일 안 (시작, 끝)). align_new.py로 맞대고 쉬는 자리로 다듬은 값
NEW={3:('3역사',[(.02,1.84),(1.84,2.68),(2.82,4.01),(4.26,5.71),(5.71,6.34),(7.05,8.66),(8.71,9.53),(9.86,11.04),(11.29,12.85)]),
5:('5문화',[(.06,.99),(1.21,2.41),(2.89,4.37),(4.64,5.72),(6.30,7.91),(7.91,8.67),(8.99,10.19),(10.76,11.79),(12.32,14.08),(14.77,15.86),(15.86,18.26),(18.83,20.63),(20.85,21.73)])}
TXT={'빵집 생일이라고 파티 열어서,':'개업일에는 파티를 열어서,','겨울에도 여름 딸기/먹으려고요.':'겨울에도 여름 과일/먹으려고요.'}
OLD=json.load(open(S+'lines.json')); K=[(0,0)]; LINES=[]; VOICE=[] # VOICE: (파일|None, 파일 안 시작, 끝, 놓을 자리)
cur=0 # 지금까지 밀린 시간
for s in range(1,8):
    L=[l for l in OLD if l['slot']==s]; a=L[0]['s']; b=L[-1]['e']
    if s in NEW:
        f,T=NEW[s]; assert len(T)==len(L); o=a+cur-T[0][0]
        for l,(x,y) in zip(L,T): K+=[(l['s'],o+x),(l['e'],o+y)]; LINES.append(dict(l,s=round(o+x,3),e=round(o+y,3),text=TXT.get(l['text'],l['text'])))
        VOICE.append((REC+f+'.mp3',0,T[-1][1]+.12,o)); cur=o+T[-1][1]-b
    else:
        K+=[(a,a+cur),(b,b+cur)]; LINES+=[dict(l,s=round(l['s']+cur,3),e=round(l['e']+cur,3)) for l in L]
        VOICE.append((None,max(0,a-.07),b+.07 if s<7 else b+1.7,max(0,a-.07)+cur))
K.append((200,200+cur))
def M(t):
    for (a,x),(b,y) in zip(K,K[1:]):
        if a<=t<=b and b>a: return round(x+(y-x)*(t-a)/(b-a),3)
if __name__=='__main__':
    print('늘어난 시간',round(cur,2)); [print(v) for v in VOICE]; print([(t,M(t)) for t in (15.88,28.05,40.03,60.53,76.56,86.14,91.6)])
