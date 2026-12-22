---
name: ai-video-editor
description: "Cut interviews, podcasts and multicamera recordings locally with FFmpeg and an edit decision list."
---

# AI Video Editor

Inspect each file with ffprobe. Use supplied transcripts or local Whisper with timestamps. Align camera clocks using shared audio. Mark the best takes, preserve complete statements and review private material. Save selects and rejected intervals separately.

Write a CSV with file,start,end in playback order. Paths are relative to the CSV and times are seconds on each source. Run python3 "$ROOT/tools/cut.py" edit.csv review.mp4 with optional --vertical. The renderer letterboxes, uses each clip's audio or silence and joins hard cuts. Pre-mix external microphones separately when needed.

## Deliver

Review joins, duration, level changes, captions and sync. Deliver MP4, edit CSV and timecoded review notes. For a revision change selections and render a new file. Share a review link only through an approved destination.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
