import numpy as np, soundfile as sf, json, re, difflib, unicodedata
v1,sr=sf.read('work/v1.wav'); v2,_=sf.read('work/v2.wav'); off=len(v1)/sr; v=np.concatenate([v1,v2])
W=json.load(open('work/raw1.json'))+[dict(w=w['w'],s=w['s']+off,e=w['e']+off) for w in json.load(open('work/raw2.json'))]
h=sr//100; n_=len(v)//h; db=20*np.log10(np.sqrt((v[:n_*h].reshape(n_,h)**2).mean(1))+1e-6); ref=np.percentile(db[db>-50],90); q=db<ref-25
S=[];i=0
while i<n_:
    if q[i]:
        j=i
        while j<n_ and q[j]: j+=1
        if j-i>=15: S.append((i*h,j*h))
        i=j
    else: i+=1
def ini(seq,a,b):
    n=lambda s:re.sub(r'\W','',s.lower())
    for k in range(len(W)-len(seq)):
        if a<W[k]['s']<b and [n(x['w']) for x in W[k:k+len(seq)]]==seq: return W[k]['s']
rev=[x for x in (ini(['foi','eu'],200,300),ini(['todo','dia','cada'],off,1e9)) if x]; print('revelações em',rev)
# mapa: lista de (tempo original, tempo novo)
f=sr//100; out=[]; mp=[(0,0)]; tot=0; p=0; nn=0; fin=[]
def app(x):
    global tot
    if out and len(x)>f: k=np.linspace(0,1,f); out[-1][-f:]=out[-1][-f:]*(1-k)+x[:f]*k; x=x[f:]
    out.append(x.copy()); tot+=len(x)
for a,b in S:
    d=(b-a)/sr; r=any(abs(b/sr-x)<.45 for x in rev); tgt=.6 if r else .35
    if b>=len(v)-2*h: tgt=.8
    if a<h: tgt=.04
    if (d>.7 or r or a<h) and d>tgt+.03:
        k=int(tgt*sr); app(v[p:a+k//2+f]); mp.append((a+k//2,tot-f)); p=b-k//2; mp.append((p,tot-f)); nn+=1; fin.append(tgt)
    else: fin.append(d)
app(v[p:]); mp.append((len(v),tot)); y=np.concatenate(out); sf.write('work/voz.wav',y,sr)
print(f'pausas: {nn} encurtadas, maior pausa final {max(fin):.2f} s, duração {len(y)/sr:.2f} s ({len(y)/sr/60:.2f} min)')
X,Y=np.array(mp,float).T/sr; m=lambda t:float(np.interp(t,X,Y))
t=open('O_Seletor_Travado_O_Filme_roteiro_v2.txt').read().split('PARTE 1 =')[1]
t=re.sub(r'=+ ?PARTE 2 =+|\[.*?\]|<.*?>|^## .*$|^=+','',t,flags=re.M); T=[x for x in t.split() if re.search(r'\w',x)]
nz=lambda s:re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
A=[nz(x) for x in T];B=[nz(w['w']) for w in W]; o=[None]*len(T); eq=0; div=[]
for op,a,b,c,d in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if op=='equal':
        for k in range(b-a): o[a+k]=[W[c+k]['s'],W[c+k]['e']]; eq+=1
    else:
        div.append((' '.join(T[a:b]),' '.join(w['w'] for w in W[c:d])))
        if op=='replace':
            
            if b-a==d-c:
                for k in range(b-a): o[a+k]=[W[c+k]['s'],W[c+k]['e']]
                continue
            s,e=W[c]['s'],W[d-1]['e']; L=[max(1,len(A[k])) for k in range(a,b)]; z=s
            for k,l in zip(range(a,b),L): o[k]=[z,z+(e-s)*l/sum(L)]; z=o[k][1]
for k in range(len(T)):
    if o[k] is None:
        p0=o[k-1][1] if k else 0; q0=next((x for x in o[k+1:] if x),[p0+.3])[0]; o[k]=[p0,max(q0,p0+.05)]
R=[dict(w=w,s=round(m(x[0]),3),e=round(m(x[1]),3)) for w,x in zip(T,o)]; json.dump(R,open('work/words.json','w'),ensure_ascii=False)
print(f'{eq}/{len(T)} palavras iguais ({eq/len(T):.1%})'); print(div)
i=next(k for k in range(len(T)-5) if A[k:k+5]==['e','so','um','pote','leo']); print([(x['w'],x['s'],x['e']) for x in R[i-4:i+18]])
