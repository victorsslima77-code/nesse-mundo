import sys,glob,cv2,numpy as np
c,p,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=sorted(glob.glob(f'F/c{c}/*.jpg')); L=[l for l in L if int(l[-9:-4])%p==0]; a=int(sys.argv[4]) if len(sys.argv)>4 else 0; L=[l for l in L if int(l[-9:-4])>=a][:n*9]
I=[]
for l in L:
    i=cv2.resize(cv2.imread(l),(1980//n,1114//n),interpolation=cv2.INTER_AREA); cv2.putText(i,f'{int(l[-9:-4])/30:.1f}',(4,14),0,.45,(0,255,255),1); I.append(i)
while len(I)%n: I.append(I[0]*0)
cv2.imwrite('ver.jpg',np.vstack([np.hstack(I[k:k+n]) for k in range(0,len(I),n)]))
