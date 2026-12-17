import cv2,numpy as np,glob,json
T=sorted(float(f[5:-4]) for f in glob.glob('qa/f_*.jpg'));cl=[];fl=[];br=[];lis=[];uni=[]
for t in T:
    a=cv2.imread(f'qa/f_{t:.1f}.jpg');g=cv2.cvtColor(a,6);h=cv2.imread(f'qa/h_{t:.1f}.png',0)>100;p=cv2.imread(f'qa/p_{t:.1f}.png',0)>60
    n,_,st,_=cv2.connectedComponentsWithStats(h.astype(np.uint8));H=max([s[3] for s in st[1:] if s[4]>60] or [0])/480
    if H>.25:cl.append(t)
    G=cv2.resize(g,(540,960)).astype(np.float32);v=cv2.blur(G*G,(9,9))-cv2.blur(G,(9,9))**2;m=~(cv2.resize(p.astype(np.uint8),(540,960))>0);m[640:710]=False
    q=(v<6)[m].mean() if m.sum()>2000 else 0;lis.append(q);br.append(g.mean())
    if q>.5:fl.append((t,round(float(q),2)))
    hist=cv2.calcHist([a],[0,1,2],None,[12]*3,[0,256]*3).max()/g.size
    if hist>.6:uni.append((t,round(float(hist),2)))
    if t==0:print('quadro0 brilho',g.mean().round(1),'contraste',g.std().round(1))
print('close %.1f%%'%(100*len(cl)/len(T)),cl);print('lisa média',round(float(np.mean(lis)),3),fl);print('brilho',round(float(np.mean(br)),1),'min',[(T[i],round(float(br[i]))) for i in np.argsort(br)[:5]]);print('cor única',uni)
b=[]
for t,c in json.load(open('qa/sign.json')):
    if c and all(x[2]<1 for x in c) and any(0<x[0]<1 and 0<x[1]<1 for x in c) and not all(.03<x[0]<.97 and .03<x[1]<.97 for x in c):b.append(round(t,1))
print('placa cortada',b)
S=json.load(open('qa/info.json'));A=[a for s in S for a in s['alvos'] if a['t']>=0];print('cortes',len(S)-1,round((len(S)-1)/68.645*60,1),'/min alvos',len(A),round(len(A)/68.645*60,1),'plano mediano',np.median([s['t1']-s['t0'] for s in S]).round(2),'maior',max(s['t1']-s['t0'] for s in S))
