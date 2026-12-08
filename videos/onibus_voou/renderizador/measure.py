import cv2, numpy as np, subprocess, json, re, glob, soundfile as sf
from PIL import Image
V='final.mp4'
cap=cv2.VideoCapture(V); fps=cap.get(5); step=int(round(fps/10)); prev=None; ph=None; cuts=[]; mot=[]; i=0; lums=[]; stds=[]
while True:
    ok,f=cap.read()
    if not ok: break
    if i%step==0:
        t=i/fps; s=cv2.resize(f,(180,320)); g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV)
        h=cv2.calcHist([hsv],[0,1],None,[16,8],[0,180,0,256]); cv2.normalize(h,h)
        lums.append(g.mean()); stds.append(g.std())
        if prev is not None:
            corr=cv2.compareHist(ph,h,cv2.HISTCMP_CORREL); dif=np.abs(g.astype(float)-prev).mean()
            if (corr<0.75 or dif>30) and (not cuts or t-cuts[-1]>=0.4): cuts.append(t)
            else:
                fl=cv2.calcOpticalFlowFarneback(prev.astype(np.uint8),g,None,0.5,3,15,3,5,1.2,0); mot.append((t,np.linalg.norm(fl,axis=2).mean()/180*100*10))
        prev=g.astype(float); ph=h
    i+=1
D=i/fps
# cortes reais do plano (determinísticos)
S=[s["t0"] for s in json.load(open("kf/info.json"))]
dur=np.diff(S+[D])
m=np.array([x[1] for x in mot])
last=np.array([x[1] for x in mot if x[0]>D-30])
print(f"duração {D:.2f} s | planos {len(S)} | cortes/min {(len(S)-1)/D*60:.1f} | plano mediano {np.median(dur):.2f} s | p90 {np.percentile(dur,90):.2f} s | maior {dur.max():.2f} s | cortes detectados no vídeo {len(cuts)}")
print(f"movimento mediano {np.median(m):.1f} %/s | quadros quase parados {np.mean(m<1)*100:.1f}% | últimos 30 s {np.median(last):.1f} (média do vídeo {np.median(m):.1f}) | cortes nos 3 primeiros s {sum(1 for x in S[1:] if x<3)}")
print(f"brilho médio {np.mean(lums):.1f} | contraste médio {np.mean(stds):.1f} | quadro 0: brilho {lums[0]:.1f} contraste {stds[0]:.1f}")
# áudio
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',V,'-ac','1','-ar','48000','/tmp/a.wav'])
a,sr=sf.read('/tmp/a.wav'); hop=int(0.01*sr); win=int(0.05*sr)
rms=np.array([np.sqrt(np.mean(a[k:k+win]**2)+1e-12) for k in range(0,len(a)-win,hop)]); db=20*np.log10(rms); ref=np.percentile(db,90)
low=db<ref-12; runs=[];c=0
for v in low:
    if v: c+=1
    else:
        if c*0.01>=0.15: runs.append(c*0.01)
        c=0
print(f"pausas/min {len(runs)/D*60:.1f} | mediana {np.median(runs) if runs else 0:.2f} s | >0,5 s: {sum(r>0.5 for r in runs)} | piso {np.percentile(db,10)-ref:.1f} dB | ar morto {np.mean(db<ref-20)*100:.1f}%")
e=subprocess.run(['ffmpeg','-hide_banner','-i',V,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
I=re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1]; LRA=re.findall(r"LRA:\s+([\d.]+) LU",e)[-1]; print(f"volume {I} LUFS | LRA {LRA}")
# closes e área lisa (máscaras)
hs=sorted(glob.glob('masks/h_*.png')); cl=[]
for f in hs:
    mk=np.asarray(Image.open(f).convert('L'))>128; n,lab,st,_=cv2.connectedComponentsWithStats(mk.astype(np.uint8)); hmax=max([st[k,3] for k in range(1,n)],default=0)/mk.shape[0]
    cl.append(hmax>0.25)
cl=np.array(cl); runs=[];c=0
for v in cl:
    c=c+1 if v else 0; runs.append(c)
print(f"close de rosto {cl.mean()*100:.1f}% do tempo | maior close contínuo {max(runs)*0.5:.1f} s")
ps=sorted(glob.glob('masks/p_*.png')); lis=[]; over=0
cap=cv2.VideoCapture(V)
for f in ps:
    t=float(f.split('_')[1][:-4]); cap.set(cv2.CAP_PROP_POS_FRAMES,int(t*fps)); ok,fr=cap.read()
    if not ok: continue
    g=cv2.cvtColor(cv2.resize(fr,(270,480)),cv2.COLOR_BGR2GRAY).astype(float); mk=np.asarray(Image.open(f).convert('L'))>128
    var=cv2.blur(g*g,(9,9))-cv2.blur(g,(9,9))**2; valid=~mk; valid[int(480*0.64):int(480*0.76),:]=False
    fr_l=(var[valid]<6).mean(); lis.append(fr_l); over+=fr_l>0.5
print(f"área lisa do cenário {np.mean(lis)*100:.1f}% (média) | segundos com mais de 50% liso: {over}")
