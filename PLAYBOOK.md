# How to make one Short
1. `bash kit/setup.sh`
2. Pick today's type from the table below, look up what is trending in it (see Trends), and read `stories/LOG.md`. Invent a new premise, setting and ending. Write original work only: no known characters or brands, real people, retold stories or copied scripts, gore, self-harm or harm to children.
3. Create `stories/DATE_slug/story.py` (LINES, CUES, MOOD, and optionally VOICE and SPEED) and `scenes.py`, using `stories/2026-12-24_lake/` as the example. 110-150 words, 45-58 seconds, hook in the first line, payoff in the last line, final pause 2.6. Scenes are numbered from 0 with no gaps. BG, FG, Z and FOG need one entry per scene.
4. Draw NEW scenes for this story. Helpers in `kit/lib.py`: sky, trees, water, house, lit, man, wood, glow, line, poly, rect. Do not reuse the lake example's compositions; vary the setting and main colours.
5. `export STORY_DIR=stories/DATE_slug`, then `python3 kit/narrate.py`, then `python3 kit/render.py still T1 T2 ...` (one time per scene). Look at `sheet.jpg` and fix anything cut off, unreadable, covered by captions or unclear.
6. `python3 kit/render.py full` (one to five minutes, allow 10), `python3 kit/mix.py` (no line should be over 4 dB louder than the others, or an effect is drowning the voice), `bash kit/finish.sh Slug`. Look at `check.jpg`. The file must be under 100 MB.
7. `bash kit/host.sh $STORY_DIR/Slug.mp4` prints the public link for the upload.
8. Add a row to `stories/LOG.md`. Commit only `story.py`, `scenes.py` and the log to main.

## Type for each weekday (Europe/Stockholm)
| Day | Type | MOOD | Voice and SPEED |
|---|---|---|---|
| Monday | Scary story | dark | am_michael .9 |
| Tuesday | Mystery or riddle: fair clues, answer revealed at the end | dark or wonder | bm_george .95 |
| Wednesday | Sci-fi story with a twist | wonder | af_heart .95 |
| Thursday | Mind-blowing true fact, explained simply | wonder | am_michael 1.0 |
| Friday | Scary story | dark | am_michael .9 |
| Saturday | Funny story with a punchline | bright | am_puck 1.05 |
| Sunday | Heartwarming story | warm | af_heart .92 |

Thursday must be TRUE: check the fact in at least two reliable sources, state it no more strongly than they do, and put one source name in the description.

MOOD sets the music. `dark` adds the drone and the final sting; the others use soft chords and a chime. Extra sound cues for lighter videos: `chime`, `pop`. Match the colours to the mood; only dark stories should look like the lake example.

## Trends
Search the web for what is trending now in today's type on YouTube Shorts and TikTok (3 to 6 searches, include the current month and year). Note the topics, hook styles, pacing and formats that keep coming up, and use them to choose an idea. Take the pattern, never the content: do not copy anyone's script, story, title, characters, footage, artwork or music. If the searches find nothing useful, go ahead with a strong original idea and say so.
