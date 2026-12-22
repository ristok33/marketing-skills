---
name: ai-story-shorts
description: "Produce short narrated stories using sourced scripts, original footage and a local captioned edit."
---

# AI Story Shorts

Verify each story claim against primary sources and record links. Write a 30–60 second script, storyboard and original cast sheet. Use supplied or authorized clips and narration. Plan contiguous shots in seconds with at least 0.3 seconds of extra footage per shot.

In a fresh job directory create plan.json like {"shots":[{"id":"a","t0":0,"t1":3}],"end":3,"sfx":[]}, clips/a.mp4, audio/vo.wav, audio/music.mp3 and audio/words.json like {"segments":[{"words":[{"word":"Hello","start":0.2,"end":0.6}]}]}. Use real word alignment. Check music rights and inspect the bundled style and sfx folders.

## Deliver

With FFmpeg, NumPy and Pillow run python3 "$ROOT/skills/ai-story-shorts/scripts/edit.py" JOB_DIRECTORY. Inspect out/ for the MP4 and contact sheet, review sound and caption timing and return the project and source log. If media is missing, deliver the storyboard and list missing files.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
