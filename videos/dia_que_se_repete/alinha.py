import json,re,unicodedata,difflib,wave,numpy as np
N=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
R=[w for l in open('roteiro.txt') if l[0]!='#' for w in l.split()]
W=json.load(open('wh.json'));T=[None]*len(R)
sm=difflib.SequenceMatcher(None,[N(x) for x in R],[N(x['w']) for x in W],autojunk=False)
for a,b,k in sm.get_matching_blocks():
    for z in range(k):T[a+z]=[W[b+z]['i'],W[b+z]['f']]
miss=[i for i,t in enumerate(T) if t is None]
for op in sm.get_opcodes():
    if op[0]!='equal':
        _,a,b,c,d=op;print(R[a:b],'<-',[x['w'] for x in W[c:d]])
        if b>a:
            s=W[c]['i'] if d>c else W[c-1]['f'];f=W[d-1]['f'] if d>c else (W[d]['i'] if d<len(W) else s+.3)
            L=[len(N(x))+1 for x in R[a:b]];t=s
            for z,l in zip(range(a,b),L):T[z]=[round(t,3),round(t+(f-s)*l/sum(L),3)];t=T[z][1]
print('sem par',len(miss),'de',len(R),f'{100*len(miss)/len(R):.1f}%','ordem ok',all(T[i][0]<=T[i+1][0] for i in range(len(T)-1)))
json.dump([dict(w=r,i=t[0],f=t[1]) for r,t in zip(R,T)],open('words.json','w'),ensure_ascii=False,indent=0)
v=wave.open('voz.wav');a=np.frombuffer(v.readframes(v.getnframes()),np.int16).astype(float);p=np.sqrt((a**2).mean())
for z in (5,len(R)//2,len(R)-5):
    s,f=T[z];print(R[z],s,'rms/medio',round(np.sqrt((a[int(s*48000):int(f*48000)]**2).mean())/p,2))
