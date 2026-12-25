# like kit/narrate.py, with a second voice filtered to sound like a wall speaker
import os,sys;D=os.environ['STORY_DIR'];sys.path.insert(0,D);V=os.path.expanduser('~/voice/')
from kokoro_onnx import Kokoro
import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt
from story import LINES,RADIO
k=Kokoro(V+'model.onnx',V+'voices.bin'); sr=24000
out=[np.zeros(int(.15*sr),'f4')]; t=.15; L=[]; ref=None
for i_,(s,txt,p) in enumerate(LINES):
    rad=i_ in RADIO
    a,_=k.create(txt,voice='bf_emma' if rad else 'am_michael',speed=.92 if rad else .9,lang='en-us')
    a=a.astype('f4'); i=np.where(abs(a)>.012)[0]; a=a[max(0,i[0]-600):i[-1]+1800]
    if ref is None: ref=np.sqrt((a**2).mean())
    if rad:
        a=sosfilt(butter(3,[420,3300],'bp',fs=sr,output='sos'),a); a=np.tanh(a/np.abs(a).max()*2.6)
        a=(a*ref*1.15/np.sqrt((a**2).mean())).astype('f4')
    L.append(dict(scene=s,text=txt,start=t,end=t+len(a)/sr)); out+= [a,np.zeros(int(p*sr),'f4')]; t+=len(a)/sr+int(p*sr)/sr
n=np.concatenate(out); sf.write(D+'/narr.wav',n,sr); json.dump(dict(lines=L,dur=len(n)/sr),open(D+'/t.json','w'))
print(len(n)/sr,abs(n).max()); [print(i,l['scene'],round(l['start'],2),round(l['end'],2),l['text']) for i,l in enumerate(L)]
