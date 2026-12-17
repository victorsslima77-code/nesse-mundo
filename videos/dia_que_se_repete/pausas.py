import wave,numpy as np
w=wave.open('voz_pre_pausas.wav');sr=48000;a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)
h=480;n=len(a)//h;e=20*np.log10(np.sqrt((a[:n*h].reshape(n,h)**2).mean(1))+1e-3);q=e<np.percentile(e,90)-25
S=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]:j+=1
        S.append((i,j));i=j
    i+=1
out=a[:0];pos=0;c=0;X=480;keep=[]
def join(o,b):
    if len(o)<X:return b.copy()
    r=np.linspace(0,1,X);m=o[-X:]*(1-r)+b[:X]*r
    return np.concatenate([o[:-X],m,b[X:]])
for i,j in S:
    d=(j-i)/100;t=0.6 if 63<i/100<65 else 0.35
    if i==0 or j>=n-1 or d<=0.7: keep.append(d if j<n-1 and i else 0);continue
    cut=int((d-t)*sr);mid=(i+j)*h//2
    out=join(out,a[pos:mid-cut//2]);pos=mid+cut-cut//2-X;c+=1;keep.append(t)
out=join(out,a[pos:])
o=wave.open('voz.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes(np.clip(out,-32768,32767).astype(np.int16).tobytes());o.close()
print(f'pausas: {c} encurtadas, maior pausa final {max(keep):.2f} s, duração {len(out)/sr:.2f} s')
