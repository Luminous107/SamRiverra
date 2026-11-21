# PvP Auto-Clipper

Turns long Minecraft PvP recordings into vertical (9:16) clips for YouTube Shorts, TikTok and Reels.

## Use
1. Record gameplay with OBS or Medal as usual.
2. Run: `python3 clipper/clipper.py /path/to/recordings --top 5 --len 25`
3. Upload the files from `clips/` (YouTube Shorts, TikTok and Instagram let you schedule posts).

Needs only `ffmpeg` and `python3`.

## How it picks moments
It finds the loudest stretches of audio (hits, kills, hype) and cuts a clip around each,
with the peak about 60% in so there's build-up and a payoff. Review the clips and delete the duds.

## Tips
- Add your server IP or Discord to the pinned comment and bio, since that is where money comes from.
- Post daily. Consistency matters more than quality early on.
