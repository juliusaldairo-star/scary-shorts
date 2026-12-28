# scene, text, pause after (s)
LINES=[
(0,"This photo booth takes your picture before it happens.",0.6),
(1,"I was closing the arcade, alone, when it flashed by itself.",0.45),
(2,"Four photos dropped out. All of me.",0.6),
(3,"One. I'm asleep in my own bed, wearing a yellow scarf.",0.5),
(3,"Two. I'm awake.",0.6),
(3,"Three. I'm screaming.",0.7),
(3,"Four. The bed is empty.",0.9),
(4,"My hands shook. Then I looked closer, and almost laughed.",0.4),
(4,"I don't own a yellow scarf.",0.7),
(5,"So I pulled the plug, and went home.",0.6),
(6,"There was a box on my doormat. No name. No stamp.",0.5),
(7,"Inside, neatly folded, was a yellow scarf.",0.9),
(8,"I threw it in the trash, and locked every door.",0.8),
(9,"At three in the morning, I woke up.",0.7),
(9,"My neck was warm.",1.1),
(10,"And in the dark, a camera flashed.",3.6),
]
MOOD='dark'
# extra kinds in this story's mix.py: flash slide clunk thud lid
CUES=[('flash',0,.30,.30),('flash',0,2.35,.20),('flash',1,2.55,.30),('slide',2,-.15,.22),
('thud',3,-.12,.20),('thud',4,-.12,.20),('thud',5,-.12,.24),('thud',6,-.12,.24),('sting',5,.75,.05),
('clunk',9,.62,.35),('boom',11,1.75,.16),('sting',11,1.85,.05),('lid',12,1.05,.30),('clunk',12,1.75,.16),('boom',14,.35,.16)]
