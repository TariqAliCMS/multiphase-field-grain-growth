"""Normal grain growth statistics from a run directory (flag = 3 runs).

Plots
  (a) mean grain area <A> versus time; parabolic growth predicts <A> - <A0> = k t
  (b) number of grains versus time
  (c) grain-size distribution R/<R> at several times (self-similar if it collapses)

    python scripts/grain_kinetics.py examples/kinetics
"""
import argparse
import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from mpfio import list_profs, read_dt, read_prof


def read_param(run_dir, key):
    txt = open(os.path.join(run_dir, "input_params.dat")).read()
    return float(re.search(rf"(?m)^{key}\s+(\S+)", txt).group(1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("-o", "--out", default=None)
    ap.add_argument("--min-grains", type=int, default=100,
                    help="fit <A>(t) only while at least this many grains remain; "
                         "below it single disappearing grains dominate (finite size)")
    a = ap.parse_args()

    dt = read_dt(a.run_dir)
    dx = read_param(a.run_dir, "dx")
    Msig = read_param(a.run_dir, "emob") * read_param(a.run_dir, "sigma")

    t, ngr, Amean, radii = [], [], [], {}
    for step, path in list_profs(a.run_dir):
        g, _ = read_prof(path)
        counts = np.bincount(g.ravel())
        areas = counts[counts > 0] * dx * dx
        t.append(step * dt)
        ngr.append(len(areas))
        Amean.append(areas.mean())
        radii[step] = np.sqrt(areas / np.pi)
    t, ngr, Amean = map(np.array, (t, ngr, Amean))

    sel = ngr >= a.min_grains
    k, c = np.polyfit(t[sel], Amean[sel], 1)
    r2 = np.corrcoef(t[sel], Amean[sel])[0, 1] ** 2

    um2, ns = 1e12, 1e9
    plt.rcParams.update({"font.size": 20})
    fig, ax = plt.subplots(1, 3, figsize=(18, 6.0))
    t_fs = t[~sel][0] * ns if (~sel).any() else None
    for axx in ax[:2]:
        if t_fs is not None:
            axx.axvspan(t_fs, t[-1] * ns, color="0.92", zorder=0)
    if t_fs is not None:
        ax[0].text(t_fs + 0.3, 0.05 * Amean.max() * um2,
                   f"< {a.min_grains}\ngrains", fontsize=18, color="0.4")
    ax[0].plot(t * ns, Amean * um2, "o", ms=5, label="phase field")
    tt = t[sel]
    ax[0].plot(tt * ns, (k * tt + c) * um2, "k-", lw=2.5,
               label=f"fit: d⟨A⟩/dt = {k / Msig:.2f} Mσ\n(R² = {r2:.3f})")
    ax[0].set_xlabel("time (ns)"); ax[0].set_ylabel("mean grain area (µm²)")
    ax[0].legend(fontsize=17, loc="upper left", frameon=False)
    ax[0].set_title("(a) mean grain area", fontsize=21)

    ax[1].semilogy(t * ns, ngr, "o", ms=5)
    ax[1].set_xlabel("time (ns)"); ax[1].set_ylabel("number of grains")
    ax[1].set_title("(b) grain count", fontsize=21)

    steps = sorted(radii)
    picks = [s for s in steps if ngr[steps.index(s)] >= a.min_grains]
    picks = picks[len(picks) // 4 :: max(1, (len(picks) - len(picks) // 4) // 3)][:4]
    bins = np.linspace(0, 2.5, 13)
    for s in picks:
        R = radii[s]
        h, e = np.histogram(R / R.mean(), bins=bins, density=True)
        ax[2].plot(0.5 * (e[1:] + e[:-1]), h, "o-", ms=5, lw=2,
                   label=f"t = {s * dt * ns:.1f} ns ({len(R)} grains)")
    ax[2].set_xlabel("R / ⟨R⟩"); ax[2].set_ylabel("probability density")
    ax[2].set_ylim(0, 1.95); ax[2].legend(fontsize=14, frameon=False, loc="upper right"); ax[2].set_title("(c) size distribution", fontsize=21)
    fig.tight_layout()
    out = a.out or os.path.join(a.run_dir, "kinetics.png")
    fig.savefig(out, dpi=150)

    print(f"d<A>/dt = {k:.4e} m^2/s   = {k / Msig:.3f} M*sigma   (R^2 = {r2:.5f}, "
          f"{sel.sum()} points, {ngr[sel][0]} -> {ngr[sel][-1]} grains)")
    print("wrote", out)


if __name__ == "__main__":
    main()
