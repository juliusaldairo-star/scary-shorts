# scene, text, pause after (s)
LINES=[
(0,"Rule one. If the cable car stops, turn off your light.",0.6),
(1,"The text came from a number I didn't know.",0.35),
(1,"It was Christmas night. I was riding the last car down the mountain, alone.",0.45),
(2,"Then, high above the trees, the car stopped.",0.6),
(2,"So I turned off my flashlight.",0.9),
(3,"Rule two. If something knocks, do not answer.",0.7),
(4,"Three knocks. On the roof.",1.3),
(4,"I was two hundred feet in the air.",0.9),
(5,"It knocked again. Harder. I didn't make a sound.",1.0),
(6,"Then the speaker on the wall crackled.",0.4),
(6,"Our rescue man is on your roof. Why didn't you answer?",0.35),
(6,"I said, your texts told me not to.",0.9),
(7,"We never texted you.",0.45),
(7,"He was knocking to warn you.",0.4),
(7,"There is someone sitting behind you.",0.9),
(8,"My phone buzzed.",0.5),
(8,"Rule three. Do not turn around.",2.6),
]
RADIO={10,12,13,14}   # lines spoken by the control room, through the speaker
MOOD='dark'
# extra kinds in this story's mix.py: knock buzz clank click static
CUES=[('buzz',0,-.12,.10),('clank',3,2.3,.30),('boom',3,2.3,.10),('click',4,1.75,.22),('buzz',5,-.55,.13),
('knock',6,-.75,.50),('knock',7,-1.15,.42),('knock',8,-.75,.75),('knock',9,-.85,.85),
('static',9,.9,.07),('static',12,-.4,.05),('sting',14,.55,.06),('buzz',15,-.45,.15)]
