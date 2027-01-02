# scene, text, pause after (s), voice (n narrator, f foreman, g gym instructor)
_A=[
(0,"Last January, I joined a gym. It was not a gym.",.45,'n'),
(1,"The sign said, we lift heavy things.",.2,'n'),
(1,"So I paid for the whole year.",.4,'n'),
(2,"No mirrors. No music. Just three huge men, and a sofa.",.45,'n'),
(3,"Monday, we carried it up four floors.",.25,'n'),
(3,"Leg day.",.45,'n'),
(4,"Wednesday, a fridge. My trainer kept yelling.",.15,'n'),
(4,"Mind the wall!",.2,'f'),
(4,"So motivating.",.45,'n'),
(5,"For cardio, they drove off without me.",.6,'n'),
(6,"And after every class, a stranger gave us sandwiches.",.25,'n'),
(6,"Best gym ever.",.45,'n'),
(7,"By December, I had arms like tree trunks, and an award.",.25,'n'),
(7,"Employee of the month.",.6,'n'),
(8,"That's when I finally read the truck.",.9,'n'),
(9,"I had been paying a moving company, to work there.",.55,'n'),
(10,"So this January, I joined a real gym. The instructor smiled.",.2,'n'),
(10,"Pick any machine you like!",.35,'g'),
(11,"So I picked up the treadmill.",.75,'n'),
(12,"It's on the fourth floor now.",.35,'n'),
(12,"And the man who was running on it, gave me a sandwich.",2.6,'n'),
]
LINES=[a[:3] for a in _A]; WHO=[a[3] for a in _A]
MOOD='bright'; VOICE='am_puck'; SPEED=1.05; DISP={}
CUES=[('whoosh',0,.0,.10),('pop',0,.75,.12),('boing',0,1.95,.12),('ding',2,.45,.07),('flip',2,.7,.10),('clunk',3,2.35,.34),
('steps',4,-.1,.14),('pop',5,0,.14),('pop',7,-.05,.10),('chime',8,.0,.07),('engine',9,.2,.13,.3),('crunch',10,.9,.05),('crunch',10,1.9,.05),('pop',11,0,.10),
('boing',12,.5,.12),('fw',12,.9,.05),('ding',13,0,.07),('engine',14,.2,.12,.3),('clunk',14,1.55,.22),('whoosh',15,-.1,.09),('pop',15,1.3,.12),
('chime',16,.0,.05),('boing',18,.0,.12),('steps',18,.15,.08),('clunk',19,-.1,.24),('whoosh',20,1.5,.07),('pop',20,2.25,.13),('crunch',20,3.0,.11)]
