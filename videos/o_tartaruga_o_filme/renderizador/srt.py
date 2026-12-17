import json,re
W=json.load(open('work/words.json')); out=[];cur=[]
def ts(t): h=int(t//3600);m=int(t%3600//60);s=t%60;return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s%1)*1000))%1000:03d}'
def fl():
    global cur
    if cur: out.append(cur); cur=[]
for i,w in enumerate(W):
    cur.append(w); n=len(' '.join(x['w'] for x in cur)); nx=W[i+1] if i+1<len(W) else None
    gap=nx['s']-w['e'] if nx else 9
    if re.search(r'[.!?]$',w['w']) and (n>=24 or gap>0.6 or (nx and n+len(nx['w'])>60)): fl()
    elif n>=62 or (re.search(r'[,:]$',w['w']) and n>=40): fl()
fl(); L=[]
for k,c in enumerate(out):
    a=c[0]['s']; b=max(c[-1]['e']+.25,a+.9)
    if k+1<len(out): b=min(b,out[k+1][0]['s']-.02) if out[k+1][0]['s']-.02>a+.3 else out[k+1][0]['s']
    t=' '.join(x['w'] for x in c)
    if len(t)>42:
        s=t.split(' ');best=min(range(1,len(s)),key=lambda q:abs(len(' '.join(s[:q]))-len(' '.join(s[q:])))); t=' '.join(s[:best])+'\n'+' '.join(s[best:])
    L.append(f'{k+1}\n{ts(a)} --> {ts(min(b,523.7))}\n{t}\n')
open('O_Tartaruga_O_Filme.srt','w',encoding='utf-8').write('\n'.join(L)); print(len(L),'legendas')
