import re,json
B=[]
for c in range(1,10):
    s=open(f'c{c}.js').read(); P=[m for m in re.finditer(r"(?:^|\n|\s)(Sx?)\((-?[\d.]+), ([\d.]+), '(.)'",s)]
    for i,m in enumerate(P):
        blk=s[m.start():P[i+1].start() if i+1<len(P) else len(s)]; off=384.6 if m[1]=='Sx' else 0
        al=[(float(q[0])+off,float(v.group(1)) if (v:=re.search(r'viagem: ([\d.]+)',q[1])) else .5) for q in re.findall(r"\ba\(([\d.]+),(.*?)(?=\ba\([\d.]+,|\(T, fx)",blk,re.S)]
        B.append(dict(t0=float(m[2])+off,t1=float(m[3])+off,set=m[4],whoosh="sfx: 'whoosh'" in blk,al=al,desc=(d.group(1) if (d:=re.search(r"desc: '([^']*)'",blk)) else '')))
B.sort(key=lambda b:b['t0']); json.dump(B,open('beats_filme.json','w'),ensure_ascii=False)
print(len(B),sum(len(b['al']) for b in B),sum(b['whoosh'] for b in B))
for a,b in zip(B,B[1:]):
    if abs(a['t1']-b['t0'])>.02: print('buraco',a['t1'],b['t0'])
