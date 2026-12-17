import numpy as np, soundfile as sf, json
v,sr=sf.read('work/voz_pre_pausas.wav'); h=sr//100
r=np.array([np.sqrt(np.mean(v[i:i+h]**2)+1e-12) for i in range(0,len(v)-h,h)]); db=20*np.log10(r)
ref=np.percentile(db[db>-50],90); q=db<ref-25
S=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=15: S.append((i*h,j*h))
        i=j
    else: i+=1
W=json.load(open('work/raw_pre.json')); rev=next(w['s'] for w in W if w['s']>60 and w['w'].startswith('Ele'))
out=[];p=0;n=0;f=sr//100; L=[]
def app(x):
    global out
    if len(out) and len(x)>f:
        k=np.linspace(0,1,f); out[-f:]=out[-f:]*(1-k)+x[:f]*k; out=np.concatenate([out,x[f:]])
    else: out=np.concatenate([out,x])
out=np.zeros(0)
for a,b in S:
    d=(b-a)/sr; isrev=abs(b/sr-rev)<0.35
    end=b>=len(v)-2*h
    tgt=0.6 if isrev else 0.35
    if end: tgt=0.5
    if (d>0.7 or isrev) and d>tgt:
        if a==0: tgt=0.03
        k=int(tgt*sr); app(v[p:a+k//2+f]); p=b-k//2; n+=1; L.append(tgt)
    else: L.append(d)
    if isrev: print('revelação',a/sr,b/sr)
app(v[p:]); sf.write('work/voz.wav',out,sr)
print(f'pausas: {n} encurtadas, maior pausa final {max(L):.2f} s, duração {len(out)/sr:.2f} s')
