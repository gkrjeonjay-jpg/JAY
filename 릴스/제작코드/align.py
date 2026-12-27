import subprocess,re,json
A='/home/user/JAY/녹음/릴리베이커리_녹음_원래속도.mp3'
import numpy as np
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',A,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
h=160; e=np.array([20*np.log10(np.sqrt(np.mean(x[i:i+320]**2))+1e-6) for i in range(0,len(x)-320,h)])
sil=[];i=0
while i<len(e):
    if e[i]<-38:
        j=i
        while j<len(e) and e[j]<-38:j+=1
        if j-i>=5: sil.append((i/100,j/100+.01))
        i=j
    else:i+=1
slots=[(0,3.52),(3.67,15.77),(15.92,27.94),(28.09,39.92),(40.07,60.42),(60.57,85.73),(86.18,89.93)]
# | = 자막 나눔, / = 화면 줄바꿈, 줄 = 문장
T=[["너무 유명해져서,|사진 좀 그만/찍어 달라는 카페가 있어요."],
["덴마크 코펜하겐에 있는|릴리 베이커리인데요.","릴리가 '작다'는 뜻이래요.","이미 해외는 물론,|국내에서도 바이럴된/베이커리예요.","벽 한쪽이 통창이라|햇살이 쏟아지고,","2층에 앉으면,|빵 굽는 게/다 내려다보여요."],
["시작은 노마 자매 식당에서|같이 일하던,|제스퍼, 미아, 사라예요.","네, 미쉐린 3스타 받은|그 노마요.","셋이 베이커리 한번/차려 보자고|펀딩을 열었고,","그 돈으로 오븐을 사서,|2018년에 문을 열었어요."],
["근데 여기, 덴마크 빵집인데|시나몬 롤이 없어요.","대신 꽃을 넣어요.","말린 꽃에 버터랑 설탕 넣고|구운 빵이요.","근데 후기를 뒤져 보면,|다들 소시지롤 얘기를 해요.","이거 하나 먹으러,|거기까지 간다는/사람도 있어요."],
["그리고 여기 사람들,|노는 것도 진심이에요.","빵집 생일이라고 파티 열어서,|손님들이랑 춤을 춰요.","또 여름 내내 과일을 끓여서|병에 담는데,|그게 거의 1톤이에요.","왜 그렇게까지 하냐고요?","겨울에도 여름 딸기/먹으려고요.","여긴 빵만 파는 가게 말고,|동네 사람들이 모이는 곳이/되고 싶대요.","그래서 밀 키운/농부까지 불러서,|같이 저녁을 먹어요."],
["근데 이렇게/사람 좋아하는 곳이,|왜 사진은 싫다고 할까요?","손님들이 빵만 찍은 게 아니라,|일하는 사람까지 찍었거든요.","밀가루 나르다 찍히고,|빵 썰다 찍히고.","저녁에 인스타를 켜면,|남의 계정에/내가 있는 거죠.","그래서 영상을 하나 올려요.","폰은 넣고,|빵 냄새부터 맡아 보라고.","근데 이게|577만 뷰가 나와요.","찍지 말라고 했다가,|더 유명해진 거예요.","그러니까 혹시 코펜하겐 가면,|여긴 꼭 들러 보세요.","폰은 잠깐 넣어 두고,|소시지롤부터요."],
["아, 그리고 사심은|아직 안 유명해요.","팔로우 좀요."]]
num={'3스타':'삼스타','2018':'이천십팔','577만':'오백칠십칠만','1톤':'일톤','2층':'이층'}
def syl(s):
    for a,b in num.items(): s=s.replace(a,b)
    return len(re.findall('[가-힣]',s))
out=[]
for k,((a,b),L) in enumerate(zip(slots,T)):
    ch=[]
    for l in L:
        p=l.split('|')
        for q,c in enumerate(p): ch.append((c,2 if q==len(p)-1 else (1 if c.endswith(',') else 0)))
    S=[syl(c) for c,_ in ch]
    cand=[(s,t) for s,t in sil if s>a+.2 and t<b-.15]
    gap=sum(t-s for s,t in cand); rate=(b-a-gap)/sum(S)
    # speech time axis
    sp=lambda t:(t-a)-sum(min(t,v)-u for u,v in cand if u<t)
    n=len(ch); INF=1e9
    grid=sorted(set([(s,t,1) for s,t in cand]+[(a+i*.05,a+i*.05,0) for i in range(4,int((b-a)/.05)-3)]))
    best=[{} for _ in range(n)]
    nodes=[(a,a,1)]+grid+[(b,b,1)]
    pos=[sp(v[0]) for v in nodes]
    D={0:(0,None)}; hist=[]
    for i in range(n):
        N={}
        for j,(c,pr) in D.items():
            rng=[len(nodes)-1] if i==n-1 else range(j+1,len(nodes)-1)
            for q in rng:
                d=pos[q]-pos[j]; w=S[i]*rate
                if d<=.15 or d>2.2*w+.3: continue
                cost=((d-w)**2)/(w*.06)
                if i<n-1:
                    g=nodes[q][1]-nodes[q][0]
                    if g==0: cost+=[.25,1.2,2.5][ch[i][1]]
                    else: cost-=min(g,.25)*[1,3,5][ch[i][1]]
                if c+cost<N.get(q,(INF,))[0]: N[q]=(c+cost,j)
        hist.append(N); D=N
    q=len(nodes)-1; path=[q]
    for i in range(n-1,-1,-1): q=hist[i][q][1]; path.append(q)
    path=path[::-1]
    print(f'--slot{k+1} rate{rate:.3f} sil',[(round(s,2),round(t-s,2)) for s,t in cand])
    for i in range(n):
        s=nodes[path[i]][1]; t=nodes[path[i+1]][0]; w=nodes[path[i+1]]
        out.append(dict(slot=k+1,text=ch[i][0],s=round(s,2),e=round(t,2),cut=round((w[0]+w[1])/2,2),sure=bool(w[2])))
        print(f"{s:6.2f} {t:6.2f} {(t-s)/S[i]:.3f}/syl {'ok' if w[2] else '??'} {ch[i][0]}")
json.dump(out,open('lines.json','w'),ensure_ascii=False,indent=0)
