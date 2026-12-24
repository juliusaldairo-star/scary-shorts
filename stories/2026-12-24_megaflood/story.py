# scene, text, pause after (s)
# Facts: Micallef et al. 2024, Communications Earth & Environment 5:794 (68-100 Sv, up to 32 m/s in model, 2-16 years,
# >300 ridges, crisis 5.97-5.33 Ma); Univ. of Southampton release Jan 2025; Scientific American (10 m a day, hypothesis).
# Still debated: how far the sea dried out and how sudden the refill was. The script says so.
LINES=[
(0,"If you swim in the Mediterranean, you may be floating above a lost desert of salt.",0.45),
(1,"About six million years ago, this sea was cut off from the Atlantic.",0.4),
(2,"The sun kept drinking. The water sank, and left behind vast, blinding salt flats.",0.45),
(3,"Then, near today's Gibraltar, the ocean broke through.",0.5),
(4,"By some estimates, the flood carried hundreds of times more water than the Amazon River.",0.4),
(5,"In their model, it hit seventy miles an hour.",0.45),
(6,"At its peak, the sea may have risen more than thirty feet in a single day.",0.45),
(7,"In Sicily, researchers mapped over three hundred ridges that look carved by that rushing water.",0.45),
(8,"Experts still argue about how sudden it was.",0.4),
(9,"But if this team is right, a sea cut off for six hundred thousand years",0.12),
(9,"came back in as little as two.",2.6),
]
CUES=[('water',0,.3,.10),('boom',1,2.4,.09),('chime',2,2.0,.06),('boom',3,1.5,.22),('water',3,1.9,.14),('pop',4,1.6,.07),('water',5,.2,.12),('water',6,.6,.10),('pop',6,2.9,.07),('chime',7,1.6,.06),('pop',8,.4,.07),('pop',8,1.1,.07),('water',10,.1,.12)]
MOOD='wonder'; VOICE='am_michael'; SPEED=1.0
# Pronunciation fix: say "Mediterranean" with a clear t instead of the default soft d
from kokoro_onnx.tokenizer import Tokenizer as _T
_p=_T.phonemize
def _say(self,*a,**k): return _p(self,*a,**k).replace('ɪnðə mˌɛdɪɾɪɹˈeɪniən','ɪn ðə mˌɛdɪtəɹˈeɪniən')
_T.phonemize=_say
