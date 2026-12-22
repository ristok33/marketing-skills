---
name: ugc-video
description: "Make a vertical creator ad from recordings or an approved avatar and script."
---

# UGC Video

Check the script for supported claims, permissions and pronunciation. Estimate duration at 150 words per minute. Prepare shot list, captions and a recording brief. Use supplied presenter footage by default. If missing, return the recording kit or use an authorized HeyGen avatar with create_video_from_avatar after checking cost and approval.

For an external render keep the job ID and check get_video before retrying. Use ai-video-editor with file,start,end in seconds and run python3 "$ROOT/tools/cut.py" edit.csv vertical.mp4 --vertical. For a supplied voice reference inspect scripts/fix_words.py requirements before using --check-only.

## Deliver

Deliver the 1080×1920 MP4, script and QA notes. Listen for misreads, check lip sync and safe areas. If only a script exists and rendering is unavailable, state that footage is still needed.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
