python3 - <<'P'
import soundfile as sf,numpy as np,json
v,_=sf.read('work/voz.wav');m,_=sf.read('work/music.wav');s,sr=sf.read('work/sfx.wav');n=len(v);m=m[:n];s=s[:n]
pk=np.abs(s).max(); e=np.sqrt(np.convolve(v**2,np.ones(3600)/3600,'same')); d=.92-.46*np.clip(e/np.percentile(e,85),0,1); s=s*d*.82
s=np.tanh(s/ .7)*.7
W=sr//4; r=lambda x:np.sqrt(np.mean(x[:n//W*W].reshape(-1,W)**2,1)+1e-10); R=20*np.log10(r(v)/r(m+s)); sp=r(v)>.25*np.percentile(r(v),90)
w=[(round(i*.25,2),round(float(R[i]),1)) for i in np.where(sp&(R<5))[0]]; print('voz/fundo mediana',np.median(R[sp]).round(1),'p10',np.percentile(R[sp],10).round(1),'apertados',w)
sf.write('/tmp/sfx2.wav',s.astype('f4'),sr)
P
ffmpeg -loglevel error -y -i work/voz.wav -i work/music.wav -i /tmp/sfx2.wav -filter_complex "[0:a]aresample=48000[v];[v][1:a][2:a]amix=inputs=3:normalize=0:duration=first,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=150,loudnorm=I=-13.2:LRA=3:TP=-1,aresample=48000[a]" -map "[a]" mix.wav
ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|LRA:|Peak:"
python3 - <<'P'
import soundfile as sf,numpy as np
a,sr=sf.read('mix.wav');a=a if a.ndim==1 else a.mean(1);hop=480;win=2400
r=np.array([np.sqrt(np.mean(a[k:k+win]**2)+1e-12) for k in range(0,len(a)-win,hop)]);db=20*np.log10(r);ref=np.percentile(db,90);print('dur',len(a)/sr,'piso',round(np.percentile(db,10)-ref,1),'ar morto',round(np.mean(db<ref-20)*100,1))
P
