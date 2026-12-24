# scene, text, pause after (s)
LINES=[
(0,"Never wave back at the house across the lake.",0.55),
(1,"My first night in the cabin, I saw one lit window on the far shore.",0.25),
(1,"A man stood in it, waving.",0.45),
(2,"So I waved back. It seemed polite.",0.5),
(3,"Every night at nine, he waved. Every night, I answered.",0.5),
(4,"But on the sixth night, he wasn't waving.",0.35),
(4,"He was pointing.",0.8),
(5,"So I rowed across, to ask him why.",0.5),
(6,"The house had no roof. No floor.",0.3),
(6,"Just one burnt wall, and an empty window frame.",0.5),
(7,"And on the sill, someone had scratched a message.",0.5),
(7,"I was never waving at you.",1.0),
(8,"I turned around, and looked back across the water.",0.5),
(8,"My cabin light was on.",0.7),
(9,"And in the window, right behind where I always stand,",0.3),
(9,"something tall was waving back.",2.6),
]
# sound cues: (kind, line index, offset s, gain[, pan]); kinds: boom sting scratch water
CUES=[('boom',6,-.3,.16),('sting',6,-.3,.05),('boom',13,-.1,.09),('water',7,-.1,.11,.4),('water',7,.9,.11,-.4),('water',7,1.9,.11,.4),('scratch',11,-.05,.07,.2)]
MOOD='dark'
