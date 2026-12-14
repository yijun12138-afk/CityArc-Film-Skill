"""Original sample-free stereo score 'Crossing', or an explicitly supplied local track."""
import subprocess
import wave
from pathlib import Path
import numpy as np
from storyboard import FPS, N, CUTS
from imageio_ffmpeg import get_ffmpeg_exe

RATE=48000
LENGTH=N*RATE//FPS

def crossing():
    rng=np.random.default_rng(914)
    bus=np.zeros((LENGTH,2))
    def voice(start,note,length,level,pan=0,kind="key"):
        i=round(start*RATE)
        t=np.arange(min(LENGTH-i,round(RATE*length)))/RATE
        if not len(t):
            return
        hz=440*2**((note-69)/12)
        a=2*np.pi*hz*t
        tail=np.minimum(1,(length-t)*16)
        if kind=="key":
            u=a+.006*np.sin(33*t)
            wave=(np.sin(u)+.35*np.sin(2.002*u)+.17*np.sin(3.01*u)+.08*np.sin(5.02*u))
            sig=(1-np.exp(-t*780))*np.exp(-t*4.5)*wave
        elif kind=="bass":
            sig=(1-np.exp(-t*21))*np.exp(-t*2.7)*(np.sin(a)+.27*np.sin(a*2))
        elif kind=="kick":
            sig=np.sin(2*np.pi*49*t+18*(1-np.exp(-t*51)))*np.exp(-t*9.4)
        elif kind=="hat":
            sig=np.diff(rng.standard_normal(len(t)+1))*np.exp(-t*47)
        elif kind=="pad":
            sig=sum(np.sin(a*f+.046*np.sin(t*32)) for f in (.997,1.004,2.002))/3
            sig*=np.sin(np.pi*t/length)**1.5
        else:
            sig=sum(np.sin(a*j+.029*j*np.sin(29*t))/j for j in range(1,7))
            sig*=np.sin(np.pi*t/length)**.84
        bus[i:i+len(t)]+=level*(sig*tail)[:,None]*np.sqrt([1-pan,1+pan])
    motif=[69,76,74,81,76,78,69,71]
    roots=[38,35,31,33,35,31,38,33]
    for j,r in enumerate(roots):
        at=j*1.98
        voice(at,r,1.96,.27,kind="bass")
        for pos,interval in enumerate([12,19,26,31]):
            voice(at+pos*.029,r+interval,2.23,.126,(pos-1.5)*.49,"pad")
    for j,frame in enumerate(CUTS[:-2]):
        t=frame/FPS
        gain=.155+.085*t/16
        voice(t,motif[j%8],1.1,gain,.48*np.sin(j*2.2))
        if j<4 or j%2==0:
            voice(t,motif[j%8]-12,.318 if j<4 else .235,.165,.04,"horn")
            voice(t,38,.54,.25,0,"kick")
        if t>3:
            voice(t,60,.14,.038,.5*np.cos(j),"hat")
        if j<3:
            voice(t+.33,motif[j%8]+12,.76,.08,-.5)
    for j in range(47):
        t=4.0+j*.248
        voice(t,[50,57,64,69,66,62][j%6],.194,.06+.11*j/47,(-1)**j*.49,"horn")
        if j>21:
            voice(t+.125,72,.073,.017,.56,"hat")
    for a in [15.75,17.58]:
        voice(a,38,1.45,.43,0,"kick")
        voice(a,38,1.76,.31,0,"bass")
        for j,n in enumerate([50,57,64,66,69,76]):
            voice(a+.022*j,n,.89,.113,(j-2.5)*.28,"horn")
            voice(a+.023*j,n+12,1.57,.118,(j-2.5)*.28)
    voice(18.43,74,1.5,.17,-.34)
    voice(18.81,81,1.24,.099,.41)
    # Asymmetric early reflections, then a breath at the title reveal.
    for delay,gain in [(.041,.14),(.083,.102),(.197,.155),(.321,.13),(.491,.09)]:
        d=int(delay*RATE)
        bus[d:]+=bus[:-d,::-1]*gain
    clock=np.arange(LENGTH)/RATE
    bus*=np.interp(clock,[0,.004,15.95,16.24,17.49,17.57,19.5,N/FPS],
                   [0,.73,.97,.21,.21,.93,.82,0])[:,None]
    return .87*np.tanh(bus*1.13)

def local_track(file,start):
    if start<0 or not Path(file).is_file():
        raise ValueError("Supply an existing local media file and nonnegative offset")
    data=subprocess.check_output([get_ffmpeg_exe(),"-v","error","-protocol_whitelist","file,pipe",
        "-ss",str(start),"-i",str(Path(file).resolve()),"-t",str(N/FPS),"-vn",
        "-ac","2","-ar",str(RATE),"-f","f32le","-"])
    a=np.frombuffer(data,dtype="<f4").reshape(-1,2)
    if len(a)<LENGTH-RATE//20:
        raise ValueError(f"Need {N/FPS}s of music after offset, got {len(a)/RATE:.3f}s")
    return np.pad(a[:LENGTH],((0,max(0,LENGTH-len(a))),(0,0)))

def onsets(a):
    mono=a.mean(1).reshape(N,-1)
    power=np.abs(np.fft.rfft(mono*np.hanning(mono.shape[1]),axis=1))
    flux=np.maximum(0,np.diff(np.log1p(power),axis=0,prepend=power[:1])).mean(1)
    return flux

def sync(a):
    # Match local onsets while protecting the title, loop and a minimum shot duration.
    flux=onsets(a)
    out=CUTS.copy()
    for j in range(1,len(CUTS)-3):
        c=CUTS[j]
        p=np.arange(max(out[j-1]+9,c-5),min(c+5,CUTS[j+1]-9)+1)
        if flux[p].max()>max(1e-5,np.median(flux)):
            out[j]=int(p[np.argmax(flux[p]*(1-.065*abs(p-c)))])
    return out

def save(file,a):
    if not np.isfinite(a).all() or np.max(np.abs(a))<.0005:
        raise ValueError("Silent or invalid sound")
    with wave.open(str(file),"wb") as w:
        w.setparams((2,2,RATE,0,'NONE','not compressed'))
        w.writeframes((a.clip(-1,1)*32767).astype("<i2").tobytes())
