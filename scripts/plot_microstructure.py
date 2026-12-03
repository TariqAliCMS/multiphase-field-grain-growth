"""Plot grain maps from a run directory.

    python scripts/plot_microstructure.py examples/grain_growth -o out.png
    python scripts/plot_microstructure.py examples/grain_growth --steps 0 1000 5000

Grains are coloured by index; interfaces are darkened by (1 - phi_max).
"""
import argparse
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from mpfio import list_profs, read_dt, read_prof


def grain_image(grain, phimax, ngr_max):
    cmap = plt.get_cmap("tab20")
    # shuffle colours so neighbouring indices are not similar
    order = np.random.default_rng(0).permutation(max(ngr_max, 1))
    rgb = cmap((order[grain] % 20) / 19.0)[..., :3]
    shade = np.clip((phimax - 0.5) / 0.5, 0, 1)
    # also outline sharp boundaries (e.g. the t = 0 Voronoi structure)
    edge = np.zeros(grain.shape, bool)
    edge[1:, :] |= grain[1:, :] != grain[:-1, :]
    edge[:, 1:] |= grain[:, 1:] != grain[:, :-1]
    shade = np.where(edge, np.minimum(shade, 0.3), shade)[..., None]
    return rgb * (0.25 + 0.75 * shade)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--steps", type=int, nargs="*",
                    help="steps to plot (default: first, middle, last)")
    ap.add_argument("-o", "--out", default=None)
    a = ap.parse_args()

    profs = dict(list_profs(a.run_dir))
    if not profs:
        sys.exit(f"no prof.* files in {a.run_dir}")
    keys = sorted(profs)
    steps = a.steps or [keys[0], keys[len(keys) // 2], keys[-1]]
    dt = read_dt(a.run_dir)

    fields = [read_prof(profs[s]) for s in steps]
    ngr = max(g.max() for g, _ in fields) + 1
    fig, axes = plt.subplots(1, len(steps), figsize=(3.2 * len(steps), 3.4))
    axes = np.atleast_1d(axes)
    for ax, s, (g, p) in zip(axes, steps, fields):
        ax.imshow(grain_image(g, p, ngr).transpose(1, 0, 2), origin="lower",
                  interpolation="nearest")
        ax.set_title(f"t = {s * dt:.3g}  ({len(np.unique(g))} grains)",
                     fontsize=10)
        ax.set_xticks([]); ax.set_yticks([])
    fig.tight_layout()
    out = a.out or os.path.join(a.run_dir, "microstructure.png")
    fig.savefig(out, dpi=150)
    print("wrote", out)


if __name__ == "__main__":
    main()
