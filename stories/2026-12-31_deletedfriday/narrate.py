import os,sys;D=os.environ['STORY_DIR'];sys.path.insert(0,D);V=os.path.expanduser('~/voice/')
from kokoro_onnx import Kokoro
import numpy as np,json,soundfile as sf
from story import LINES
import story
k=Kokoro(V+'model.onnx',V+'voices.bin'); sr=24000
out=[np.zeros(int(.15*sr),'f4')]; t=.15; L=[]
for s,txt,p in LINES:
    a,_=k.create(txt,voice=getattr(story,'VOICE','am_michael'),speed=getattr(story,'SPEED',.9),lang='en-us')
    a=a.astype('f4'); i=np.where(abs(a)>.012)[0]; a=a[max(0,i[0]-600):i[-1]+1800]
    L.append(dict(scene=s,text=txt,start=t,end=t+len(a)/sr)); out+= [a,np.zeros(int(p*sr),'f4')]; t+=len(a)/sr+int(p*sr)/sr
n=np.concatenate(out); n=n*min(1,.95/abs(n).max()); sf.write(D+'/narr.wav',n,sr); json.dump(dict(lines=L,dur=len(n)/sr),open(D+'/t.json','w'))
print(len(n)/sr,abs(n).max()); [print(l['scene'],round(l['start'],2),round(l['end'],2),l['text']) for l in L]
