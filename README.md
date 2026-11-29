# Auto-player

A small Python tool that plays your own game automatically. It reads the screen, finds the targets and avoids the bombs.

| Style | What it does | Use for |
|---|---|---|
| `slice` | Swipes through flying gems, joins two gems into one swipe when it can (combos) and keeps swipes away from bombs | Gem/fruit slicing games |
| `tap` | Taps targets, leading them by how fast they're moving | Pop / shooter games |

## Setup
```
pip install -r requirements.txt
```

## 1. Check the detection first (no phone needed)
Take a screenshot of the game and run:
```
python autoplay.py --test screenshot.png
```
This writes `screenshot_debug.png`. Green circles are targets, red circles are bombs and cyan arrows are the swipes it would make.

## 2. Run it
**Android phone or emulator** (turn on USB debugging, plug in, `adb devices` should list it):
```
python autoplay.py --backend adb --style slice
```
**A game window on your computer** (PC build, emulator, or a mirrored phone):
```
python autoplay.py --backend screen --style slice --config my.json
```
Put the game's position on screen in `my.json`: `{"screen_region": {"left": 0, "top": 0, "width": 590, "height": 1280}}`.
To stop the screen backend in an emergency, move the mouse into a screen corner.

`--seconds 30` stops it after 30 seconds. Ctrl+C stops it any time.

## Tuning
Any value in `DEFAULTS` at the top of `autoplay.py` can be overridden in a JSON file passed with `--config`. The ones you're most likely to change:
- `play_top` / `play_bottom` / `side_margin`: crop out the score bar, the floor and the wall decorations.
- `target_min_sat`: lower it if pale gems (pink, opal) get missed.
- `bomb_clearance`: make it bigger if swipes still clip bombs.
- `latency_s`: raise it if swipes land behind fast targets.

**iPhone:** iOS doesn't let apps send touches to other apps. Either run the game in an Android emulator or a desktop build and use `--backend screen`, or add an auto-play mode inside the game itself.
