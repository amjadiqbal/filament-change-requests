"""Fail if an image has brown-ish pixels: hue 0-50 or 345-360 deg, saturation > 0.25, value 0.15-0.75 (dark/muted warm).
Transparent images are scanned flattened on white and on GitHub dark (#0D1117), the two places they are shown.
Usage: python3 -I brown_scan.py img...   Needs ImageMagick (magick) on PATH."""
import colorsys, subprocess, sys
def scan(f, bg=None):
    pre = ["-background", bg, "-flatten"] if bg else ["-alpha", "off"]
    raw = subprocess.run(["magick", f, *pre, "-resize", "400x400>", "-depth", "8", "rgb:-"], capture_output=True).stdout
    n = hits = 0
    for i in range(0, len(raw) - 2, 3):
        h, s, v = colorsys.rgb_to_hsv(raw[i] / 255, raw[i + 1] / 255, raw[i + 2] / 255)
        n += 1
        if (h * 360 <= 50 or h * 360 >= 345) and s > 0.25 and 0.15 < v < 0.75:
            hits += 1
    return hits, n
bad = 0
for f in sys.argv[1:]:
    alpha = subprocess.run(["magick", "identify", "-format", "%A", f], capture_output=True, text=True).stdout.strip().lower()
    for bg in (["white", "#0D1117"] if alpha not in ("", "undefined", "false") else [None]):
        hits, n = scan(f, bg)
        pct = 100 * hits / max(n, 1)
        print(f"{f}{' on ' + bg if bg else ''}: {hits} brown-ish px of {n} ({pct:.3f}%)")
        bad |= pct > 0.05
sys.exit(1 if bad else 0)
