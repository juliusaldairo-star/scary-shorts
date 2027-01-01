# scene, text, pause after (s), voice (n narrator, m driver, w woman)
_A=[
(0,"Every night, a man pays the toll for the car behind him.",.4,'n'),
(0,"There is never a car behind him.",.7,'n'),
(1,"I work nights at a mountain toll booth.",.3,'n'),
(1,"At ten past three, his old truck rolls up.",.4,'n'),
(2,"One for me. And one for whatever's behind.",.5,'m'),
(3,"I lift the gate. He drives through. Nobody follows.",.55,'n'),
(4,"But every time, my counter goes up by two.",.7,'n'),
(5,"Last night, I shut the gate right after him.",.45,'n'),
(6,"It shook. Once.",.8,'n'),
(6,"The counter said one.",.7,'n'),
(7,"Tonight he came back, smiling, with a single coin.",.45,'n'),
(8,"I asked about the one behind him.",.5,'n'),
(9,"You shut the gate on it. It's not behind me any more.",.7,'m'),
(10,"At sunrise, I drove home over the bridge.",.5,'n'),
(11,"The woman in the toll booth frowned at her screen.",.4,'n'),
(11,"That's odd. It says two cars.",.8,'w'),
(12,"I checked my mirror. Empty road.",.9,'n'),
(12,"So I paid for two.",2.6,'n'),
]
LINES=[a[:3] for a in _A]; WHO=[a[3] for a in _A]
MOOD='dark'; VOICE='am_michael'; SPEED=.9; DISP={}
CUES=[]
