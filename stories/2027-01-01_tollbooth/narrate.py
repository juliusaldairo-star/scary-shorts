# like kit/narrate.py, with one voice per speaker, all at the same level
import os,sys;D=os.environ['STORY_DIR'];sys.path.insert(0,D);V=os.path.expanduser('~/voice/')
from kokoro_onnx import Kokoro
import numpy as np,json,soundfile as sf
from story import LINES,WHO
k=Kokoro(V+'model.onnx',V+'voices.bin'); sr=24000; VO=dict(n=('am_michael',.9),m=('am_onyx',.85),w=('af_sarah',.95))
out=[np.zeros(int(.15*sr),'f4')]; t=.15; L=[]; ref=None
for (s,txt,p),w in zip(LINES,WHO):
    vo,sp=VO[w]; a,_=k.create(txt,voice=vo,speed=sp,lang='en-us')
    a=a.astype('f4'); i=np.where(abs(a)>.012)[0]; a=a[max(0,i[0]-600):i[-1]+1800]; rms=np.sqrt((a**2).mean())
    if ref is None: ref=rms
    a=a*float(np.clip(ref/rms,.6,1.7))
    L.append(dict(scene=s,text=txt,start=t,end=t+len(a)/sr)); out+=[a,np.zeros(int(p*sr),'f4')]; t+=len(a)/sr+int(p*sr)/sr
n=np.concatenate(out); sf.write(D+'/narr.wav',n,sr); json.dump(dict(lines=L,dur=len(n)/sr),open(D+'/t.json','w'))
print(len(n)/sr,abs(n).max()); [print(i,l['scene'],round(l['start'],2),round(l['end'],2),l['text']) for i,l in enumerate(L)]
