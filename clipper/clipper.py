#!/usr/bin/env python3
"""Auto-clip PvP recordings into vertical Shorts/TikTok/Reels clips.

Finds the loudest/most intense moments (hit sounds, kills, hype) by audio
energy, cuts a clip around each, and converts to 9:16 with a blurred
background so the full 16:9 gameplay stays visible.

Usage:
    python3 clipper.py recording.mp4 [--out clips] [--top 5] [--len 25]
    python3 clipper.py /path/to/folder_of_recordings --top 5
Needs only ffmpeg + python3 (no pip installs).
"""
import argparse, array, math, os, subprocess, sys

VIDEO_EXT = (".mp4", ".mkv", ".mov", ".webm", ".avi")


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    return float(out.stdout.strip())


def energy_per_second(path):
    """RMS loudness for each second of audio (mono, 8kHz, stdlib only)."""
    rate = 8000
    raw = run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1",
               "-ar", str(rate), "-f", "s16le", "-"], capture_output=True).stdout
    samples = array.array("h")
    samples.frombytes(raw[: len(raw) // 2 * 2])
    secs = len(samples) // rate
    out = []
    for s in range(secs):
        chunk = samples[s * rate:(s + 1) * rate]
        out.append(math.sqrt(sum(x * x for x in chunk) / max(len(chunk), 1)))
    return out


def pick_moments(energy, top, clip_len):
    """Smooth the energy, then greedily take the top peaks that don't overlap."""
    if not energy:
        return []
    win = 3
    smooth = [sum(energy[max(0, i - win):i + win + 1]) / len(energy[max(0, i - win):i + win + 1])
              for i in range(len(energy))]
    order = sorted(range(len(smooth)), key=lambda i: smooth[i], reverse=True)
    chosen = []
    for i in order:
        if all(abs(i - c) >= clip_len for c in chosen):
            chosen.append(i)
        if len(chosen) >= top:
            break
    return sorted(chosen)


def make_clip(src, peak, total, clip_len, dest):
    # Put the peak ~60% into the clip so there's build-up and a payoff.
    start = max(0, min(peak - clip_len * 0.6, total - clip_len))
    vf = ("split[a][b];"
          "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:5[bg];"
          "[b]scale=1080:-2[fg];"
          "[bg][fg]overlay=(W-w)/2:(H-h)/2")
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{start:.2f}", "-t", str(clip_len),
         "-i", src, "-vf", vf, "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "21", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", dest])


def process(src, out_dir, top, clip_len):
    total = duration(src)
    clip_len = min(clip_len, int(total))
    energy = energy_per_second(src)
    peaks = pick_moments(energy, top, clip_len)
    base = os.path.splitext(os.path.basename(src))[0]
    os.makedirs(out_dir, exist_ok=True)
    for n, p in enumerate(peaks, 1):
        dest = os.path.join(out_dir, f"{base}_clip{n}.mp4")
        make_clip(src, p, total, clip_len, dest)
        print(f"  clip {n}: peak at {p}s -> {dest}")
    return len(peaks)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", help="video file or folder of recordings")
    ap.add_argument("--out", default="clips")
    ap.add_argument("--top", type=int, default=5, help="clips per recording")
    ap.add_argument("--len", type=int, default=25, help="clip length in seconds")
    a = ap.parse_args()

    files = ([os.path.join(a.input, f) for f in sorted(os.listdir(a.input))
              if f.lower().endswith(VIDEO_EXT)] if os.path.isdir(a.input) else [a.input])
    if not files:
        sys.exit("No video files found.")
    total = 0
    for f in files:
        print(f"Processing {f}")
        total += process(f, a.out, a.top, a.len)
    print(f"Done: {total} clips in {a.out}/")


if __name__ == "__main__":
    main()
