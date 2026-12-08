import cv2, numpy as np, glob, json
from PIL import Image
info=json.load(open('kf/info.json')); L=[]; C=[]
for s in info:
    for k in 'ab':
        g=cv2.cvtColor(cv2.imread(f"kfm/{s['i']}_{k}_f.jpg"),cv2.COLOR_BGR2GRAY).astype(float); mk=np.asarray(Image.open(f"kfm/{s['i']}_{k}_p.png").convert('L'))>128
        var=cv2.blur(g*g,(9,9))-cv2.blur(g,(9,9))**2; v=~mk; v[int(480*0.64):int(480*0.76),:]=False; r=(var[v]<6).mean(); L.append(r)
        hm=np.asarray(Image.open(f"kfm/{s['i']}_{k}_h.png").convert('L'))>128; n,lab,st,_=cv2.connectedComponentsWithStats(hm.astype(np.uint8)); h=max([st[q,3] for q in range(1,n)],default=0)/480
        C.append((h>0.25)*(s['t1']-s['t0'])/2)
        if r>0.4 or h>0.25: print(s['i']+1, k, s['desc'][:30], 'liso', round(r,2), 'cabeca', round(h,2))
print('área lisa média', round(np.mean(L)*100,1), '| close estimado', round(sum(C)/100.22*100,1), '%')
