"""Soundtrack-based montage identification using FFmpeg's built-in Chromaprint muxer.

Find which candidate videos contain a reference song anywhere inside them
(montages cut songs, so this slides the song fingerprint across the video's).

Usage:
  audio_match.py --refs REF_DIR --cands CAND_DIR [--out matches.jsonl] [--thresh 0.35]

REF_DIR:  audio files of the soundtrack songs (supply your own legally obtained copies),
          e.g. "Nonpoint - Bullet with a Name.mp3", "From Autumn to Ashes - Milligram Smile.mp3"
CAND_DIR: any video/audio files from public archives (flv, mp4, wmv, avi, ...)

Score = bit error rate of best aligned 30 s window (lower is better).
A hit needs BER <= --thresh AND contrast (median BER - best BER) >= --min-contrast.
Re-encoded YouTube/Veoh audio with gunfire over the music typically lands BER 0.15-0.32.
"""
import argparse, json, os, subprocess, sys
import numpy as np

EXT = {".mp3", ".m4a", ".wav", ".flac", ".ogg", ".flv", ".mp4", ".m4v", ".wmv", ".avi", ".mkv", ".webm", ".mov", ".3gp", ".mpg", ".mpeg"}
FPS = 8000 / 4096 * 3  # ~5.86 chromaprint frames per second (raw fp, algorithm 1 default step ~0.124s)

def fingerprint(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "11025",
           "-f", "chromaprint", "-fp_format", "raw", "-"]
    out = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(out, dtype="<u4") if out else np.zeros(0, "<u4")

def popcount32(a):
    a = a - ((a >> 1) & 0x55555555)
    a = (a & 0x33333333) + ((a >> 2) & 0x33333333)
    return (((a + (a >> 4)) & 0x0F0F0F0F) * 0x01010101 & 0xFFFFFFFF) >> 24

def best_match(ref, cand, win_s=30, step_s=5):
    """Slide windows of ref over cand; return (ber, ref_offset_s, cand_offset_s)."""
    fps = 1 / 0.1238
    win, step = int(win_s * fps), int(step_s * fps)
    if len(ref) < win or len(cand) < win:
        win = min(len(ref), len(cand))
        if win < int(8 * fps):
            return (1.0, 0, 0, 0.0)
    best = (1.0, 0, 0)
    allb = []
    c = cand.astype(np.uint64)
    for r0 in range(0, max(1, len(ref) - win + 1), step):
        w = ref[r0:r0 + win].astype(np.uint64)
        for c0 in range(0, len(cand) - win + 1):
            ber = popcount32((w ^ c[c0:c0 + win]) & 0xFFFFFFFF).sum() / (32 * win)
            allb.append(ber)
            if ber < best[0]:
                best = (float(ber), round(r0 / fps, 1), round(c0 / fps, 1))
    contrast = float(np.median(allb) - best[0]) if allb else 0.0
    return best + (round(contrast, 3),)

def files(d):
    for root, _, fs in os.walk(d):
        for f in fs:
            if os.path.splitext(f)[1].lower() in EXT:
                yield os.path.join(root, f)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refs", required=True); ap.add_argument("--cands", required=True)
    ap.add_argument("--out", default="audio_matches.jsonl"); ap.add_argument("--thresh", type=float, default=0.35)
    ap.add_argument("--min-contrast", type=float, default=0.12, help="median BER minus best BER; real matches stand far below the background")
    a = ap.parse_args()
    refs = {os.path.basename(p): fingerprint(p) for p in files(a.refs)}
    if not refs:
        sys.exit("no reference songs found")
    with open(a.out, "a") as o:
        for cp in files(a.cands):
            cf = fingerprint(cp)
            hits = {}
            for name, rf in refs.items():
                ber, ro, co, con = best_match(rf, cf)
                hits[name] = {"ber": round(ber, 3), "contrast": con, "song_at_s": ro, "video_at_s": co}
            n_strong = sum(h["ber"] <= a.thresh and h["contrast"] >= a.min_contrast for h in hits.values())
            rec = {"file": cp, "duration_s": round(len(cf) * 0.1238, 1), "songs_matched": n_strong, "detail": hits}
            o.write(json.dumps(rec) + "\n")
            flag = "  <== CANDIDATE" if n_strong else ""
            print(f"{n_strong}/{len(refs)}  {cp}{flag}")

if __name__ == "__main__":
    main()
