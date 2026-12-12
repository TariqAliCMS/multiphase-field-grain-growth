"""Animated GIF of the microstructure evolution.

    python scripts/make_animation.py examples/grain_growth_512 -o docs/figures/grain_growth_512.gif --ms 140

Uses one global palette for all frames and no dithering, so grain colours
stay fixed and flat from frame to frame.
"""
import argparse
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
from mpfio import list_profs, read_dt, read_prof
from plot_microstructure import grain_image


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--size", type=int, default=400, help="frame size in pixels")
    ap.add_argument("--every", type=int, default=1, help="use every n-th output")
    ap.add_argument("--ms", type=int, default=80, help="ms per frame")
    a = ap.parse_args()

    profs = list_profs(a.run_dir)[:: a.every]
    dt = read_dt(a.run_dir)
    fields = [(s, *read_prof(p)) for s, p in profs]
    ngr = max(g.max() for _, g, _ in fields) + 1

    frames = []
    for s, g, p in fields:
        rgb = (grain_image(g, p, ngr).transpose(1, 0, 2)[::-1] * 255).astype(np.uint8)
        im = Image.fromarray(rgb).resize((a.size, a.size), Image.NEAREST)
        canvas = Image.new("RGB", (a.size, a.size + 24), "white")
        canvas.paste(im, (0, 24))
        ImageDraw.Draw(canvas).text(
            (6, 6), f"t = {s * dt * 1e9:5.2f} ns    grains: {len(np.unique(g))}",
            fill="black")
        frames.append(canvas)

    # one global palette from a strip of sampled frames
    sample = frames[:: max(1, len(frames) // 8)]
    strip = Image.new("RGB", (a.size, sum(f.height for f in sample)))
    y = 0
    for f in sample:
        strip.paste(f, (0, y)); y += f.height
    pal = strip.quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    durations = [a.ms] * (len(q) - 1) + [1500]
    q[0].save(a.out, save_all=True, append_images=q[1:], duration=durations,
              loop=0, optimize=True)
    print(f"wrote {a.out}  ({len(q)} frames, {os.path.getsize(a.out) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
