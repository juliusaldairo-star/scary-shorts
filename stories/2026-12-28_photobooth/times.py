import json,os
_L=json.load(open(os.environ['STORY_DIR']+'/t.json'))['lines']
# last scene: three camera flashes that repeat photos two, three and four
F1=_L[15]['end']-.42; F2=_L[15]['end']+.75; F3=_L[15]['end']+1.75
