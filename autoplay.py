#!/usr/bin/env python3
"""Easy auto-player for your own game.

Styles:
  slice - swipe through flying targets (gem-slicer style), avoids bombs
  tap   - tap targets (pop / shooter style)

Input/output backends:
  adb    - Android phone or emulator over USB/wifi (needs `adb` on PATH)
  screen - a game window on your computer (PC build, emulator, or phone mirror)

Quick start:
  python autoplay.py --test frame.png          # check what it detects, writes frame_debug.png
  python autoplay.py --backend adb --style slice
"""
import argparse
import json
import math
import subprocess
import sys
import time

import cv2
import numpy as np

DEFAULTS = {
    # Ignore the HUD (score/timer) at the top and the floor at the bottom, as fractions of height.
    "play_top": 0.17,
    "play_bottom": 0.85,
    # Ignore decorations on the left/right walls, as fractions of width.
    "side_margin": 0.07,
    # Targets = bright, colourful blobs (gems). HSV ranges, OpenCV scale (H 0-179, S/V 0-255).
    "target_min_sat": 110,
    "target_min_val": 120,
    "target_min_area": 0.0012,   # fraction of screen area
    "target_max_area": 0.03,
    "target_min_solidity": 0.75, # paint splats are ragged, gems are solid
    # Bombs = dark round blob with a white skull. We look for the white skull marks.
    "bomb_max_sat": 40,
    "bomb_min_val": 200,
    "bomb_min_area": 0.0004,
    "bomb_max_area": 0.002,
    "bomb_dark_val": 60,         # the ball is darker than this...
    "bomb_dark_frac": 0.35,      # ...over at least this much of its inside
    "bomb_clearance": 0.09,      # keep swipes this far from a bomb (fraction of width)
    # Timing
    "latency_s": 0.08,           # how far ahead to lead moving targets
    "swipe_ms": 60,
    "loop_delay_s": 0.0,
    "max_actions_per_frame": 2,
    # screen backend: region of the monitor where the game is {left, top, width, height}
    "screen_region": None,
}


# ---------------------------------------------------------------- capture / input
class AdbBackend:
    def __init__(self, serial=None):
        self.base = ["adb"] + (["-s", serial] if serial else [])

    def grab(self):
        png = subprocess.run(self.base + ["exec-out", "screencap", "-p"],
                             capture_output=True, check=True).stdout
        return cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR)

    def swipe(self, x1, y1, x2, y2, ms):
        subprocess.Popen(self.base + ["shell", "input", "swipe",
                                      *map(str, map(int, (x1, y1, x2, y2, ms)))])

    def tap(self, x, y):
        subprocess.Popen(self.base + ["shell", "input", "tap", str(int(x)), str(int(y))])


class ScreenBackend:
    def __init__(self, region):
        import mss
        import pyautogui
        pyautogui.PAUSE = 0
        pyautogui.FAILSAFE = True  # slam the mouse into a screen corner to stop
        self.pg, self.sct = pyautogui, mss.mss()
        self.region = region or self.sct.monitors[1]

    def grab(self):
        return cv2.cvtColor(np.array(self.sct.grab(self.region)), cv2.COLOR_BGRA2BGR)

    def _abs(self, x, y):
        return self.region["left"] + x, self.region["top"] + y

    def swipe(self, x1, y1, x2, y2, ms):
        self.pg.moveTo(*self._abs(x1, y1))
        self.pg.mouseDown()
        self.pg.moveTo(*self._abs(x2, y2), duration=ms / 1000)
        self.pg.mouseUp()

    def tap(self, x, y):
        self.pg.click(*self._abs(x, y))


# ---------------------------------------------------------------- detection
def _blobs(mask, cfg_min, cfg_max, area_total, min_solidity=0.0):
    out = []
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for c in contours:
        a = cv2.contourArea(c)
        if not (cfg_min * area_total <= a <= cfg_max * area_total):
            continue
        hull = cv2.contourArea(cv2.convexHull(c)) or 1
        if a / hull < min_solidity:
            continue
        x, y, w, h = cv2.boundingRect(c)
        out.append((x + w / 2, y + h / 2, max(w, h) / 2))
    return out


def detect(frame, cfg):
    h, w = frame.shape[:2]
    top, bot = int(cfg["play_top"] * h), int(cfg["play_bottom"] * h)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    play = np.zeros((h, w), np.uint8)
    side = int(cfg["side_margin"] * w)
    play[top:bot, side:w - side] = 255
    k = np.ones((5, 5), np.uint8)

    tmask = cv2.inRange(hsv, (0, cfg["target_min_sat"], cfg["target_min_val"]), (179, 255, 255))
    tmask = cv2.morphologyEx(cv2.bitwise_and(tmask, play), cv2.MORPH_CLOSE, k)
    targets = _blobs(tmask, cfg["target_min_area"], cfg["target_max_area"], w * h,
                     cfg["target_min_solidity"])

    bmask = cv2.inRange(hsv, (0, 0, cfg["bomb_min_val"]), (179, cfg["bomb_max_sat"], 255))
    play[bot:] = 255  # bombs matter even down by the floor
    play[:, :side] = 0
    play[:, w - side:] = 0
    bmask = cv2.morphologyEx(cv2.bitwise_and(bmask, play), cv2.MORPH_CLOSE, k)
    # A bomb is a near-black ball with a white outline + skull: keep white blobs whose inside is mostly dark.
    bombs = []
    for x, y, r in _blobs(bmask, cfg["bomb_min_area"], cfg["bomb_max_area"], w * h, 0.0):
        disk = np.zeros((h, w), np.uint8)
        cv2.circle(disk, (int(x), int(y)), int(r * 0.85), 255, -1)
        inside = hsv[:, :, 2][disk > 0]
        if inside.size and (inside < cfg["bomb_dark_val"]).mean() > cfg["bomb_dark_frac"]:
            bombs.append((x, y, r))
    return targets, bombs


# ---------------------------------------------------------------- tracking
class Tracker:
    """Matches targets between frames to estimate velocity, so we can lead them."""

    def __init__(self):
        self.prev, self.t = [], None

    def update(self, pts, now):
        dt = (now - self.t) if self.t else None
        out = []
        for x, y, r in pts:
            vx = vy = 0.0
            if dt and self.prev:
                px, py, _ = min(self.prev, key=lambda p: (p[0] - x) ** 2 + (p[1] - y) ** 2)
                if math.hypot(px - x, py - y) < r * 4:
                    vx, vy = (x - px) / dt, (y - py) / dt
            out.append((x, y, r, vx, vy))
        self.prev, self.t = pts, now
        return out


# ---------------------------------------------------------------- planning
def _seg_dist(px, py, x1, y1, x2, y2):
    dx, dy = x2 - x1, y2 - y1
    L = dx * dx + dy * dy or 1
    t = max(0, min(1, ((px - x1) * dx + (py - y1) * dy) / L))
    return math.hypot(px - (x1 + t * dx), py - (y1 + t * dy))


def plan(tracked, bombs, w, h, cfg):
    """Return a list of actions ('swipe', x1,y1,x2,y2) / ('tap', x,y)."""
    lead = cfg["latency_s"]
    clear = cfg["bomb_clearance"] * w
    targets = [(x + vx * lead, y + vy * lead, r) for x, y, r, vx, vy in tracked]
    actions, used = [], set()

    def safe(x1, y1, x2, y2):
        return all(_seg_dist(bx, by, x1, y1, x2, y2) > clear + br for bx, by, br in bombs)

    # Prefer swipes that go through two targets at once (combo / "PERFECT").
    order = sorted(range(len(targets)), key=lambda i: targets[i][1])  # highest (slowest) first
    for i in order:
        if i in used or len(actions) >= cfg["max_actions_per_frame"]:
            continue
        x, y, r = targets[i]
        best = None
        for j in order:
            if j == i or j in used:
                continue
            x2, y2, _ = targets[j]
            if math.hypot(x2 - x, y2 - y) < w * 0.35:
                ext = r * 1.5 / max(math.hypot(x2 - x, y2 - y), 1)
                seg = (x - (x2 - x) * ext, y - (y2 - y) * ext, x2 + (x2 - x) * ext, y2 + (y2 - y) * ext)
                if safe(*seg):
                    best, partner = seg, j
                    break
        if best is None:
            # Single target: short stroke across it, try a few angles until one is bomb-safe.
            L = r * 2.2
            for ang in (0, 45, 90, 135, 30, 150):
                a = math.radians(ang)
                seg = (x - L * math.cos(a), y - L * math.sin(a), x + L * math.cos(a), y + L * math.sin(a))
                if safe(*seg):
                    best, partner = seg, None
                    break
        if best is None:
            continue
        used.add(i)
        if partner is not None:
            used.add(partner)
        clamp = lambda v, m: max(1, min(m - 2, v))
        actions.append(("swipe", clamp(best[0], w), clamp(best[1], h), clamp(best[2], w), clamp(best[3], h)))
    return actions


def plan_taps(tracked, bombs, cfg):
    lead, out = cfg["latency_s"], []
    for x, y, r, vx, vy in sorted(tracked, key=lambda t: t[1])[: cfg["max_actions_per_frame"]]:
        out.append(("tap", x + vx * lead, y + vy * lead))
    return out


# ---------------------------------------------------------------- debug
def annotate(frame, targets, bombs, actions):
    img = frame.copy()
    for x, y, r in targets:
        cv2.circle(img, (int(x), int(y)), int(r), (0, 255, 0), 3)
    for x, y, r in bombs:
        cv2.circle(img, (int(x), int(y)), int(r), (0, 0, 255), 4)
    for a in actions:
        if a[0] == "swipe":
            cv2.arrowedLine(img, (int(a[1]), int(a[2])), (int(a[3]), int(a[4])), (255, 255, 0), 4)
        else:
            cv2.drawMarker(img, (int(a[1]), int(a[2])), (255, 255, 0), cv2.MARKER_CROSS, 30, 4)
    return img


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--style", choices=["slice", "tap"], default="slice")
    ap.add_argument("--backend", choices=["adb", "screen"], default="adb")
    ap.add_argument("--serial", help="adb device serial (if more than one)")
    ap.add_argument("--config", help="JSON file overriding the defaults")
    ap.add_argument("--test", nargs="+", metavar="IMAGE", help="run detection on screenshots and save *_debug.png")
    ap.add_argument("--seconds", type=float, default=0, help="stop after N seconds (0 = until Ctrl+C)")
    args = ap.parse_args()

    cfg = dict(DEFAULTS)
    if args.config:
        cfg.update(json.load(open(args.config)))

    if args.test:
        for path in args.test:
            frame = cv2.imread(path)
            targets, bombs = detect(frame, cfg)
            tracked = [(x, y, r, 0, 0) for x, y, r in targets]
            h, w = frame.shape[:2]
            acts = plan(tracked, bombs, w, h, cfg) if args.style == "slice" else plan_taps(tracked, bombs, cfg)
            out = path.rsplit(".", 1)[0] + "_debug.png"
            cv2.imwrite(out, annotate(frame, targets, bombs, acts))
            print(f"{path}: {len(targets)} targets, {len(bombs)} bombs, {len(acts)} actions -> {out}")
        return

    io = AdbBackend(args.serial) if args.backend == "adb" else ScreenBackend(cfg["screen_region"])
    tracker = Tracker()
    start, frames = time.time(), 0
    print("Running. Ctrl+C to stop.")
    try:
        while not args.seconds or time.time() - start < args.seconds:
            frame = io.grab()
            h, w = frame.shape[:2]
            targets, bombs = detect(frame, cfg)
            tracked = tracker.update(targets, time.time())
            acts = plan(tracked, bombs, w, h, cfg) if args.style == "slice" else plan_taps(tracked, bombs, cfg)
            for a in acts:
                if a[0] == "swipe":
                    io.swipe(*a[1:], cfg["swipe_ms"])
                else:
                    io.tap(*a[1:])
            frames += 1
            if cfg["loop_delay_s"]:
                time.sleep(cfg["loop_delay_s"])
    except KeyboardInterrupt:
        pass
    el = time.time() - start
    print(f"Stopped. {frames} frames in {el:.1f}s ({frames / max(el, 1e-6):.1f} fps)")


if __name__ == "__main__":
    sys.exit(main())
