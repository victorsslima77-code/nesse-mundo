"""O Tartaruga, o filme: trilha procedural + efeitos (48 kHz)."""
import numpy as np, json, soundfile as sf
SR=48000; V='/home/claude/filme/work/voz.wav'; D=sf.info(V).duration; N=int(D*SR)+SR//2; rng=np.random.default_rng(5); t=(np.arange(N)/SR).astype(np.float32); INFO=json.load(open('beats_filme.json'))
def env_adsr(n, a=0.01, r=0.3):
    e = np.ones(n); na = min(int(a * SR), n // 3); nr = min(int(r * SR), n // 2)
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.exp(-np.linspace(0, 6, nr)); return e
def note(f, dur, amp, kind='piano'):
    n = int(dur * SR); tt = np.arange(n) / SR
    if kind == 'piano':
        y = sum(np.sin(2 * np.pi * f * k * tt) * (0.6 ** (k - 1)) for k in (1, 2, 3, 4)) * np.exp(-tt * 2.8)
    elif kind == 'pad':
        y = sum(np.sin(2 * np.pi * f * (1 + d) * tt) for d in (-0.004, 0, 0.005)) / 3 * env_adsr(n, 0.35, min(0.9, dur * 0.5))
    elif kind == 'bell':
        y = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt) + 0.3 * np.sin(2 * np.pi * f * 5.4 * tt)) * np.exp(-tt * 3.5)
    elif kind == 'bass':
        y = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2 * tt); y *= env_adsr(n, 0.005, min(0.25, dur * 0.6))
    return y * amp
def add(buf, y, at):
    i = int(at * SR); j = min(len(buf), i + len(y))
    if i < len(buf) and j > i: buf[i:j] += y[:j - i]
def hz(m): return 440 * 2 ** ((m - 69) / 12)


v,_=sf.read(V); v=np.pad(v,(0,max(0,N-len(v))))[:N].astype(np.float32); vr=np.sqrt(np.mean(v[np.abs(v)>.01]**2))
mus=np.zeros(N,np.float32)
I,Vv,vi,IV=[60,64,67],[55,59,62],[57,60,64],[53,57,60]; ii,iii=[62,65,69],[64,67,71]; iv_,VM=[50,53,57],[52,56,59]; IVm=[53,56,60]; bII=[58,62,65]
HAP=[I,Vv,vi,IV]; ROM=[IV,I,ii,vi,IV,I,Vv,Vv]; VIL=[vi,bII,iv_,VM]; HER=[vi,IV,I,Vv]; TEN=[vi,iv_,IV,VM]; TRI=[vi,IV,iv_,VM]; LEM=[IV,I,vi,Vv]
SEC=[(0,5.9,TEN,132,'heroi'),(5.9,15.3,HAP,120,'mundo'),(15.3,35.4,[I,IV,vi,Vv],108,'mundo'),(35.4,46,[I,ii,IV,Vv],116,'mundo'),(46,56.4,LEM,100,'calmo'),(56.4,62.7,HAP,120,'mundo'),(62.7,80.2,VIL,104,'vilao'),(80.2,88.4,VIL,96,'vilao'),(88.4,100.1,TRI,80,'misterio'),
(100.1,107.8,HAP,124,'mundo'),(107.8,120.9,[I,IV,ii,Vv],104,'mundo'),(120.9,143.95,ROM,84,'romance'),(143.95,156.9,[IV,I,Vv,vi],92,'romance'),(156.9,167.1,HAP,120,'mundo'),(167.1,184.66,ROM,76,'romance'),(184.66,207.4,VIL,108,'vilao'),(207.4,219.45,TRI,72,'triste'),
(219.45,226.5,TRI,72,'misterio'),(226.5,240.4,TEN,148,'heroi'),(240.4,253.3,TRI,76,'triste'),(253.3,266,ROM,72,'romance'),(266,285.2,VIL,88,'misterio'),(285.2,299.6,TEN,112,'mundo'),(299.6,313.1,TEN,128,'vilao'),(313.1,333.6,VIL,152,'heroi'),(333.6,341.9,LEM,76,'triste'),(341.9,348.75,LEM,84,'romance'),
(348.75,364.8,HER,156,'heroi'),(364.8,373.9,TRI,84,'misterio'),(373.9,384.6,LEM,76,'romance'),(384.6,392.1,[vi,IV,ii,VM],160,'heroi'),(392.1,398.35,[IV,I],72,'magico'),(398.35,403.3,[IV,Vv,I],164,'heroi'),(403.3,409.6,ROM,80,'romance'),(409.6,424.3,VIL,116,'vilao'),(424.3,432.9,LEM,88,'calmo'),(432.9,446.4,VIL,132,'heroi'),
(446.4,455.3,TEN,104,'misterio'),(455.3,465.2,HER,120,'mundo'),(465.2,469,[vi,IV,Vv],160,'heroi'),(469,473.35,[I,IV],124,'heroi'),(473.35,485.5,TRI,72,'triste'),(485.5,489.55,LEM,80,'romance'),(489.55,500.2,ROM,76,'romance'),(500.2,505.45,[IV,Vv,I],160,'heroi'),(505.45,511.5,HAP,124,'mundo'),(511.5,520.7,LEM,92,'romance'),(520.7,D+.4,[IV,I],100,'mundo')]
vib=lambda f,d,a:(lambda tt:np.sin(2*np.pi*f*tt+.12*f/60*np.sin(2*np.pi*5.2*tt)*np.minimum(1,tt*2))*a*env_adsr(len(tt),.08,min(.4,d*.5)))(np.arange(int(d*SR))/SR)
KICK=(lambda k:np.sin(2*np.pi*(50*k+80*(1-np.exp(-30*k))/30))*np.exp(-k*12))(np.arange(int(.25*SR))/SR)
MEL={'romance':[2,1,0,1,2,2,1,0],'triste':[0,0,1,0,2,1,0,0],'magico':[2,2,1,2,0,1,2,2]}
for a,b,chs,bpm,nome in SEC:
    buf=np.zeros(int((b-a+2.2)*SR)); beat=60/bpm; bar=beat*4; n=max(1,round((b-a)/bar)); bar=(b-a)/n; beat=bar/4
    for k in range(n):
        x=k*bar; ch=chs[k%len(chs)]
        for m in ch: add(buf,note(hz(m),bar+.3,.05,'pad'),x)
        add(buf,note(hz(ch[0]-12),bar+.1,.10,'pad'),x)
        if nome in('mundo','heroi','calmo','romance','triste'):
            st=8 if nome in('mundo','heroi') else 4 if nome=='triste' else 8; pat=[0,1,2,1,0,2,1,2] if st==8 else [0,2,1,2]
            for s_ in range(st): add(buf,note(hz(ch[pat[s_]]+12*(s_%4==3)),beat*(1.2 if st==8 else 2.2),.07 if nome!='calmo' else .06,'piano'),x+s_*bar/st)
        if nome in MEL:
            for s_ in (0,2): add(buf,vib(hz(ch[MEL[nome][(k*2+s_//2)%8]]+12),beat*2,.055),x+s_*beat)
        if nome in('romance','magico'): add(buf,note(hz(ch[2]+24),2,.03,'bell'),x+beat*(k%3))
        if nome=='magico':
            for s_ in range(8): add(buf,note(hz(ch[s_%3]+24),.9,.03,'bell'),x+s_*beat/2)
        if nome=='vilao':
            for s_ in range(8):
                m=ch[0]-24+(12 if s_%4==3 else 0); d=beat*.42; y=note(hz(m),d,.13,'bass'); add(buf,np.tanh(y*9)*.10,x+s_*beat/2)
            for s_ in(0,2): add(buf,KICK*.26,x+s_*beat)
            for s_ in(1,3): add(buf,note(hz(ch[1]+12),.35,.06,'piano'),x+s_*beat+beat/2)
        if nome=='misterio':
            for s_ in range(4): add(buf,note(hz(ch[[0,2,1,2][s_]]+12),beat*1.5,.05,'bell'),x+s_*beat)
            for s_ in(0,2): add(buf,note(hz(ch[0]-24),beat*1.6,.16,'bass'),x+s_*beat)
        if nome in('mundo','heroi'):
            for s_ in range(4): add(buf,note(hz(ch[0]-24),beat*.9,.16,'bass'),x+s_*beat)
            for s_ in range(8):
                if nome=='heroi' and s_%2==0: add(buf,KICK*.32,x+s_*beat/2)
                h=rng.standard_normal(int(.05*SR))*np.exp(-np.arange(int(.05*SR))/SR*70)*.045; add(buf,np.diff(h,prepend=0),x+s_*beat/2+(beat/4 if nome=='mundo' else 0))
            if nome=='heroi':
                for s_ in(1,3):
                    h=rng.standard_normal(int(.16*SR))*np.exp(-np.arange(int(.16*SR))/SR*28)*.09; add(buf,h,x+s_*beat)
                add(buf,vib(hz(ch[2]),beat*2.8,.06),x); add(buf,vib(hz(ch[1]+12),beat*1.2,.05),x+3*beat)
    L=int((b-a)*SR); buf/=np.sqrt(np.mean(buf[:L]**2))+1e-9; f=int(.18*SR); e=np.ones(len(buf)); e[:f]=np.linspace(0,1,f); e[L:]=np.linspace(1,0,len(buf)-L)**3; e[min(len(e),L+f*3):]=0
    g={'heroi':1.12,'triste':.9,'romance':.95,'misterio':.95}.get(nome,1); add(mus,buf*e*g,a)
def crash(at,amp=.9):
    n=int(2.2*SR); y=rng.standard_normal(n); y=np.diff(np.diff(y,prepend=0),prepend=0)*np.exp(-np.arange(n)/SR*2.2); add(mus,y/np.abs(y).max()*amp,at)
for at in(0,7.7,56.4,100.1,184.66,226.5,313.1,315.74,348.75,384.6,391.2,398.35,401.25,409.65,445.47,468.19,469,502.05,505.45): crash(at)
n_=SR*23; w=rng.standard_normal(n_); f=np.fft.rfft(w); fr=np.fft.rfftfreq(n_,1/SR); f*=np.where(fr>7500,1,(fr/7500)**4)/np.sqrt(np.maximum(fr,20)/1000); air=np.fft.irfft(f,n_); air/=np.sqrt(np.mean(air**2)); mus+=np.resize(air.astype(np.float32),N)*.05
g=np.ones(N,np.float32); g[:int(.05*SR)]=np.linspace(.3,1,int(.05*SR)); g[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR))**1.3
for a,b in((223.7,224.6),(225.2,225.9),(397.9,398.3)): g[(t>a)&(t<b)]=.55
mus*=np.convolve(g,np.ones(2400)/2400,'same')
from scipy.ndimage import uniform_filter1d; ve=np.sqrt(np.maximum(uniform_filter1d(v**2,4800),0)); vref=np.percentile(ve,90); mus*=1-.29*np.clip(ve/vref,0,1)
mus*=vr/np.sqrt(np.mean(mus**2))*10**(-13/20); sf.write('mf.wav',mus.astype(np.float32),SR)
# ---------------- efeitos ----------------
sfx = np.zeros(N, np.float32)
def whoosh(at, var, semi=0, db=-24):
    dur = [0.32, 0.45, 0.55, 0.38, 0.6][var]; n = int(dur * SR); x = rng.standard_normal(n)
    if var in (1, 3): x = np.cumsum(x); x -= np.convolve(x, np.ones(200) / 200, 'same')   # mais grave
    tt = np.linspace(0, 1, n); fc = (400 + 3000 * np.sin(np.pi * tt) ** (1 + var * 0.3)) * 2 ** (semi / 12)
    y = np.zeros(n); lp = 0
    for i in range(n): a = min(1, 2 * np.pi * fc[i] / SR); lp += a * (x[i] - lp); y[i] = lp
    y *= np.sin(np.pi * tt) ** 1.5
    if var == 4: y = np.concatenate([y, y[-int(0.2 * SR):][::-1] * np.linspace(0.4, 0, int(0.2 * SR))])
    y /= np.abs(y).max() + 1e-9; add(sfx, y * vr * 4 * 10 ** (db / 20), at - dur * 0.5)
def impact(at, db=-12, f0=55):
    n = int(0.8 * SR); tt = np.arange(n) / SR
    y = np.sin(2 * np.pi * (f0 + 90 * np.exp(-tt * 18)) * tt) * np.exp(-tt * 5) + rng.standard_normal(n) * np.exp(-tt * 25) * 0.4
    add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), at)
def splash(at, dur=1.2, db=-14):
    n = int(dur * SR); y = rng.standard_normal(n); y = np.diff(y, prepend=0) * (np.exp(-np.arange(n) / SR * 3) * (1 - np.exp(-np.arange(n) / SR * 60)))
    add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), at)
def pop(at, db=-18, f=900):
    n = int(0.12 * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * (1 + 2 * np.exp(-tt * 40)) * tt) * np.exp(-tt * 35)
    add(sfx, y * vr * 4 * 10 ** (db / 20), at)
def rumble(a, b, db=-22):
    n = int((b - a) * SR); y = np.cumsum(rng.standard_normal(n)); y -= np.convolve(y, np.ones(2000) / 2000, 'same'); tt = np.linspace(0, 1, n)
    y *= np.sin(np.pi * tt) ** 0.7; add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def brilho(at, db=-20, dur=0.9, f0=1200):      # cintilar mágico (sininhos subindo)
    for k in range(9):
        f = f0 * 2 ** (k / 5); n = int(0.5 * SR); tt = np.arange(n) / SR
        add(sfx, np.sin(2 * np.pi * f * tt) * np.exp(-tt * 7) * vr * 4 * 10 ** ((db - 3) / 20), at + k * dur / 12)
def trovao(at, db=-14):
    n = int(1.6 * SR); y = rng.standard_normal(n); tt = np.arange(n) / SR; y = np.cumsum(y); y -= np.convolve(y, np.ones(300) / 300, 'same')
    y *= np.exp(-tt * 2.5) * (1 + 2 * np.exp(-tt * 30)); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), at)
def racha(at, db=-15):
    for k in range(5): n = int(0.08 * SR); tt = np.arange(n) / SR; add(sfx, rng.standard_normal(n) * np.exp(-tt * 60) * vr * 4 * 10 ** (db / 20), at + k * 0.045 + rng.uniform(0, 0.02))
def rangido(a, b, db=-15):           # madeira rangendo
    n = int((b - a) * SR); tt = np.arange(n) / SR; f = 180 + 140 * np.sin(2 * np.pi * 1.3 * tt); ph = np.cumsum(2 * np.pi * f / SR)
    y = np.sign(np.sin(ph)) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 23 * tt))) + rng.standard_normal(n) * 0.2; y = np.convolve(y, np.ones(8) / 8, 'same')
    y *= np.sin(np.pi * tt / (b - a)); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)

def multidao(a, b, db=-20, kind='torce'):     # plateia: ruído em banda de voz com modulação
    n = int((b - a) * SR); x = rng.standard_normal(n); F = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR)
    lo, hi = (250, 2600) if kind != 'vaia' else (120, 900)
    F *= np.exp(-((np.log(np.maximum(fr, 1)) - np.log(np.sqrt(lo * hi))) ** 2) / 0.9); y = np.fft.irfft(F, n); tt = np.arange(n) / SR
    m = 1 + 0.35 * np.sin(2 * np.pi * (2.3 if kind == 'torce' else 0.9) * tt) + 0.2 * np.sin(2 * np.pi * 5.1 * tt)
    if kind == 'vaia': y = y * 0.6 + np.sin(np.cumsum(2 * np.pi * (140 + 15 * np.sin(2 * np.pi * 0.7 * tt)) / SR)) * np.abs(y).mean() * 3
    y *= m * np.minimum(1, tt * 3) * np.minimum(1, (b - a - tt) * 2); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def corneta(at, db=-14, f=233):              # corneta de largada (metal sintético)
    n = int(1.1 * SR); tt = np.arange(n) / SR; ph = 2 * np.pi * f * tt; y = sum(np.sin(k * ph) / k * (0.9 ** k) for k in range(1, 12))
    y += 0.6 * sum(np.sin(k * ph * 1.5) / k for k in range(1, 8)); y *= np.minimum(1, tt * 12) * np.minimum(1, (1.1 - tt) * 5); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), at)
def vento(a, b, db=-30):
    n = int((b - a) * SR); y = np.cumsum(rng.standard_normal(n)); y -= np.convolve(y, np.ones(1500) / 1500, 'same'); tt = np.arange(n) / SR
    y *= (0.7 + 0.3 * np.sin(2 * np.pi * 0.23 * tt)); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def sirene(a, b, db=-21):                   # sirene de alarme (sobe e desce)
    n = int((b - a) * SR); tt = np.arange(n) / SR; f = 620 + 260 * np.sin(2 * np.pi * 0.9 * tt); ph = np.cumsum(2 * np.pi * f / SR)
    y = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.2 * np.sign(np.sin(ph)); y *= np.minimum(1, tt * 6) * np.minimum(1, (b - a - tt) * 3); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def chiado(a, dur, db=-16):
    n = int(dur * SR); y = rng.standard_normal(n); y = np.diff(y, prepend=0); tt = np.arange(n) / SR; y *= np.minimum(1, tt * 20) * np.exp(-tt * 1.2); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def bolhas(a, b, db=-26, n0=40):
    for k in range(n0):
        at = a + rng.uniform(0, b - a); n = int(0.06 * SR); tt = np.arange(n) / SR; f = rng.uniform(500, 1400)
        add(sfx, np.sin(2 * np.pi * f * (1 + 3 * tt) * tt) * np.exp(-tt * 60) * vr * 4 * 10 ** (db / 20), at)
def tique(at, db=-20, f=2100):
    n = int(0.035 * SR); tt = np.arange(n) / SR; add(sfx, (np.sin(2 * np.pi * f * tt) + 0.6 * rng.standard_normal(n)) * np.exp(-tt * 160) * vr * 4 * 10 ** (db / 20), at)
def catraca(a, b, n, db=-20, f0=1500, f1=2600):
    for k in range(n): tique(a + (b - a) * k / max(1, n - 1), db + rng.uniform(-1.5, 1.5), f0 + (f1 - f0) * k / n)
def sininho(at, db=-18, f=1320):
    for m in (1, 2.76, 5.4): n = int(1.2 * SR); tt = np.arange(n) / SR; add(sfx, np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * 4 * m ** .5) / m * vr * 4 * 10 ** (db / 20), at)
def sobe(a, dur, f0, f1, db=-20):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f0 * (f1 / f0) ** (tt / dur); ph = np.cumsum(2 * np.pi * f / SR); y = (np.sin(ph) + 0.4 * np.sin(2 * ph)) * np.sin(np.pi * np.minimum(tt / dur, 1)) ** .6; add(sfx, y * vr * 4 * 10 ** (db / 20), a)

cuts=[b['t0'] for b in INFO[1:]]; vg=[(v_,a-v_*.5) for b in INFO for a,v_ in b['al'][1:]]; tr=len(cuts)+len(vg)
cand=[b['t0'] for b in INFO[1:] if b['whoosh']]+[x for _,x in sorted(vg)]; ch=[]
PROIB=[67.6,97.4,184.7,315.74,391.3,467.2,468.2,502.05]
for c in cand:
    if len(ch)>=int(.17*tr): break
    if all(abs(c-x)>=2 for x in ch) and all(abs(c-p)>.6 for p in PROIB): ch.append(c)
ch.sort()
for i,c in enumerate(ch): whoosh(c,(i*3+1)%5,rng.uniform(-2,2),-24+rng.uniform(-3,3))
print(f'whoosh: {len(ch)} de {tr} trocas ({len(ch)/tr*100:.0f}%), menor intervalo {min(np.diff(ch)):.2f} s')
[vento(x,min(D,x+31),-34) for x in np.arange(0,D-1,30)]
def vum(at,db=-12,s=1): sobe(at-.25*s,.3*s,220,1500,db-8); whoosh(at+.05,4,-5,db); chiado(at,.6,db-5)
def passos(a,b,n,db=-27):
    for k in range(n): impact(a+(b-a)*k/n,db+rng.uniform(-2,1),rng.uniform(85,120))
def gotas(a,b,n=20,db=-25): bolhas(a,b,db,n)
def mar(a,b,db=-26):
    n=int((b-a)*SR); y=np.diff(np.cumsum(rng.standard_normal(n))*.02+rng.standard_normal(n),prepend=0); y=np.convolve(y,np.ones(5)/5,'same'); tt=np.arange(n)/SR; y*=(.35+.65*np.sin(np.pi*tt/5.2)**2)*np.minimum(1,tt*2)*np.minimum(1,(b-a-tt)*2); add(sfx,y/np.abs(y).max()*vr*4*10**(db/20),a)
def passaro(at,db=-24):
    for k in range(4):
        n=int(.09*SR); tt=np.arange(n)/SR; add(sfx,np.sin(2*np.pi*(3200*tt+9000*tt**2*(1 if k%2 else -1)))*np.sin(np.pi*tt/.09)*vr*4*10**(db/20),at+k*.13)
def maquina(a,b,db=-25,r=2.2):
    rumble(a,b,db); n=int((b-a)*r)
    for k in range(n): tique(a+k/r,db-1,700); 
def giro(a,b,db=-20):
    for k in range(int((b-a)/.05)): n=int(.03*SR); add(sfx,rng.standard_normal(n)*np.exp(-np.arange(n)/SR*90)*vr*4*10**((db+rng.uniform(-3,1))/20),a+k*.05)
    rangido(a,b,db-2)
def clique(at,db=-14): tique(at,db,1800); tique(at+.05,db-3,1200); impact(at,db-8,200)
def crac(at,db=-10): racha(at,db-1); impact(at,db-1,60); [sininho(at+.45+.22*k,-27-2*k,2600) for k in range(3)]
def sobe3(ts):
    for at,f in zip(ts,(60,72,88)): impact(at,-13,f); tique(at,-14,2400)
# cap 1
vum(1.6,-18); sobe(4.4,1.3,1200,380,-23); giro(6.3,7.2,-24)
for at in(8.9,10.6,12.4): catraca(at-.35,at,6,-22)
vum(13.1,-13); passos(16,20,4); [passaro(x,-25) for x in(25.6,27.6)]; catraca(29.7,31.4,16,-22,900,950); sininho(33.5,-24)
for k,at in enumerate((39.7,40.3,40.8,41.6)): pop(at,-15,700+70*k)
rangido(42.6,43.6,-24); impact(43.7,-19,120); passos(47.5,50.5,4); chiado(52.9,.9,-25)
# cap 2-3
sininho(56.6,-25,880); catraca(59,59.6,8,-23); vum(61.6,-19); vum(66.6,-18); vum(67.62,-9); impact(67.75,-12,50); multidao(68.2,69.6,-25); multidao(78.5,81,-17); multidao(84,86.2,-22); tique(88.5,-18); vum(97.42,-11); vum(100.5,-16); vum(102.2,-18); impact(116.9,-18,90); sobe(117,2.4,900,400,-27); impact(119.45,-14,70); brilho(121.2,-27); clique(133.85,-13); brilho(135.2,-24)
for x in(136.1,137.5,138.9,141): passaro(x,-23)
passos(139.5,143.5,5); [tique(x,-18,500) for x in(144.2,144.45,144.7)]
# praia
for a,b in((147.85,184.7),(184.7,219.45),(242.1,243.4),(489.55,505.45)): mar(a,b,-25)
vum(149.5,-20); vum(159.3,-13); vum(160.6,-13); chiado(165.2,1.4,-22); brilho(171.8,-26)
for k in range(5): impact(177.3+k*.42,-17,62); impact(177.44+k*.42,-20,58)
vum(184.72,-8); impact(184.85,-10,48); chiado(184.8,1.2,-15); giro(196.1,197.1,-20); giro(198.2,199.3,-18); impact(199.4,-15,110); passos(213,219,7)
# cap 5
chiado(224.1,.25,-21); brilho(226.6,-28); catraca(228.6,230.1,14,-19); sobe3((230.27,231.0,232.05)); vum(233.0,-9); vum(235.3,-15); sobe(236.9,1.2,1300,500,-25); splash(239.6,.8,-22); clique(241.3,-13); sobe(242.2,.8,1500,500,-25); splash(243.0,.9,-19); impact(249.2,-17,70); [tique(x,-13,480) for x in(254.2,254.45,254.75)]; chiado(266.2,.5,-24); maquina(269.35,285.2,-28,1.4); impact(269.5,-18,45); catraca(277,279.5,12,-18,600,1500); rumble(278.6,282,-19)
# cap 6
passos(288.3,289.6,6,-25); clique(293.25,-14); passos(294.6,299.4,6); multidao(299.7,303,-27); multidao(304.5,306.6,-21)
for k in range(3): sininho(307.15+k*.33,-13,880)
multidao(308.3,313,-24); [impact(x,-15,60+6*i) for i,x in enumerate((310.2,310.84,311.5,312.16,312.92))]; clique(313.3,-11); catraca(313.9,315.3,20,-19); sobe(314.7,1.05,200,1200,-20); vum(315.74,-7); impact(315.76,-9,45); multidao(315.8,319.2,-19); rumble(315.8,319.2,-19)
impact(319.3,-13,42); catraca(319.9,321.2,10,-17,500,1300); maquina(319.2,325,-20,4); giro(322,324.2,-21); rumble(324,326.4,-17); rangido(325.1,326.4,-18); sirene(325.1,333.5,-30); maquina(326.4,331.2,-23,4); multidao(331.2,333.6,-20); rumble(331.2,333.6,-20)
# cap 7
catraca(337.6,338.6,10,-20); clique(338.65,-11); impact(339.62,-13,60); sobe(339.6,2.2,250,900,-25); vum(342.4,-17); catraca(342.7,343.2,8,-21); chiado(345,.6,-24); vum(345.75,-18); sobe(347.8,1.0,250,1300,-22); vum(348.85,-8); vum(350.3,-14); vum(351.3,-14); sirene(351.8,364.8,-31); rumble(351.8,357,-21)
catraca(355.6,356.6,16,-19,1500,600); chiado(356.9,1.2,-13); rangido(357,358.1,-20); pop(358.6,-19,500); multidao(359.5,361,-25); chiado(362.5,.6,-15); sobe(363.7,1.2,1300,380,-20); rumble(364.9,374,-28); giro(370.35,371.05,-18); giro(371.65,372.1,-17); impact(371.1,-17,120); impact(372.15,-17,110)
impact(376.9,-21,160); rangido(377.7,379.3,-25); chiado(379.6,.3,-25); splash(380.1,.7,-25); [pop(382+.3*k,-14,700+120*k) for k in range(3)]
O=384.6; giro(O+1.66,O+2.1,-17); giro(O+2.58,O+3.2,-16); crac(O+3.28,-9); sobe3((O+5.02,O+5.6,O+6.12)); sobe(O+5.0,1.6,160,1500,-21); vum(O+6.55,-7); impact(O+6.6,-8,45)
sininho(392.2,-21,1760); brilho(393.2,-26); brilho(395,-26); gotas(392.2,396.3,26,-27); vum(396.4,-20); vum(398.5,-10); sobe(399.6,1.4,500,1500,-23); splash(401.3,1.4,-11); impact(401.3,-12,60); chiado(401.6,1.5,-19); gotas(403.3,409.5,24,-26); passos(404.5,405.2,0); brilho(406.4,-27)
# cap 8
impact(409.7,-11,42); sobe(409.8,2.4,1400,200,-19); rumble(409.65,418,-22); [impact(x,-15,90-9*i) for i,x in enumerate((412.4,412.95,413.5,414.05))]; sobe(418.2,2.6,200,900,-22); impact(420.85,-11,48); rumble(418,424.3,-22); multidao(424.3,429,-21,'vaia'); passos(430.35,432.8,4,-21); passos(433,435.4,3,-23)
multidao(435.1,436.1,-28); vum(436.3,-11); rumble(436.2,443.6,-18); sobe(438.2,5.2,180,700,-25); vum(443.55,-8); sobe(444.3,1.1,1300,400,-18); splash(445.47,1.8,-8); impact(445.47,-10,50); chiado(445.7,1.6,-16)
maquina(446.45,467.2,-22,5); [giro(x,x+.4,-23) for x in(447.4,449.1)]; catraca(453.4,454.2,8,-22,500,700); impact(454.7,-19,90); pop(455.3,-17,900); [impact(x,-16,100+10*i) for i,x in enumerate((460.6,462,463.9))]; giro(465.29,465.95,-15); giro(466.13,467.1,-13); rumble(465.2,467.2,-18); crac(467.19,-7); catraca(467.3,468.15,14,-16,700,2200); impact(468.2,-5,38); impact(468.22,-7,60); chiado(468.2,1.6,-12); rumble(468.2,470.5,-14); brilho(469.2,-20,1.2); brilho(470.6,-20,1.2,1500); multidao(470.7,473.4,-16)
# cap 9
gotas(473.4,485.4,50,-25); clique(475.4,-19); passos(477.7,478.4,2,-21); impact(478.75,-13,80); brilho(487.7,-26); catraca(492,492.9,6,-21); clique(493.1,-13); pop(498.75,-13,1300); brilho(498.9,-23); sobe3((500.28,501.0,501.74)); sobe(500.2,1.8,160,1500,-21); vum(502.05,-6); impact(502.1,-9,45); chiado(502.2,1.4,-15); passos(504,505.4,2); vum(505.7,-11); vum(507.1,-15); catraca(509,509.7,11,-19,2600,1200); clique(509.75,-15); catraca(510.15,510.55,8,-21,2400,1200); passaro(511.8,-25); passaro(513,-25); vum(514.3,-19); passaro(516.6,-25); passos(518.4,520.4,4,-26); brilho(521,-27); [pop(522.95+.07*k,-13,650+110*k) for k in range(7)]; brilho(523,-23,.6)
sf.write('sf.wav',sfx.astype(np.float32),SR)
