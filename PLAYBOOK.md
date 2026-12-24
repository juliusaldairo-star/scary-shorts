# How to make one Short
1. `bash kit/setup.sh`
2. Read `stories/LOG.md`. Invent a new premise, setting and twist. Write original work only: no known characters, real people, retold creepypasta, gore, self-harm or harm to children.
3. Create `stories/DATE_slug/story.py` (LINES and CUES) and `scenes.py`, using `stories/2026-12-24_lake/` as the example. 110-150 words, 45-58 seconds, hook in the first line, twist in the last line, final pause 2.6. Scenes are numbered from 0 with no gaps. BG, FG, Z and FOG need one entry per scene.
4. Draw NEW scenes for this story. Helpers in `kit/lib.py`: sky, trees, water, house, lit, man, wood, glow, line, poly, rect. Do not reuse the lake example's compositions; vary the setting and main colours.
5. `export STORY_DIR=stories/DATE_slug`, then `python3 kit/narrate.py`, then `python3 kit/render.py still T1 T2 ...` (one time per scene). Look at `sheet.jpg` and fix anything cut off, unreadable, covered by captions or unclear.
6. `python3 kit/render.py full` (one to five minutes, allow 10), `python3 kit/mix.py` (no line should be over 4 dB louder than the others, or an effect is drowning the voice), `bash kit/finish.sh Slug`. Look at `check.jpg`. The file must be under 100 MB.
7. `bash kit/host.sh $STORY_DIR/Slug.mp4` prints the public link for the upload.
8. Add a row to `stories/LOG.md`. Commit only `story.py`, `scenes.py` and the log to main.
