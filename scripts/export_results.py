"""Collect the simulation output into compact, version-controlled result files.

    python scripts/export_results.py

Reads   runs/von_neumann/n*/, examples/kinetics/, examples/grain_growth/,
        examples/triple_junction/, examples/grain_growth_512/   (run the examples first)
Writes  results/von_neumann/{area_history.csv, rates.csv}
        results/kinetics/{grain_stats.csv, grain_sizes.csv, fit.txt}
        results/microstructures/<case>.npz   all snapshots, compressed
"""
import csv
import glob
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from mpfio import list_profs, read_dt, read_prof

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "results")


def param(run_dir, key):
    txt = open(os.path.join(run_dir, "input_params.dat")).read()
    return float(re.search(rf"(?m)^{key}\s+(\S+)", txt).group(1))


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("wrote", os.path.relpath(path, ROOT), f"({len(rows)} rows)")


def von_neumann():
    hist, rates = [], []
    for d in sorted(glob.glob(os.path.join(ROOT, "runs", "von_neumann", "n*")),
                    key=lambda p: int(p.rsplit("n", 1)[1])):
        n = int(d.rsplit("n", 1)[1])
        dt = read_dt(d)
        t, A = [], []
        for step, path in list_profs(d):
            g, _ = read_prof(path)
            a = int(np.count_nonzero(g == g.max()))
            if a == 0:
                break
            t.append(step * dt); A.append(a)
            hist.append((n, step, f"{step * dt:.6g}", a))
        t, A = np.array(t), np.array(A, float)
        sel = (t >= 0.15 * t[-1]) & (A > 0.1 * A[0])
        k = np.polyfit(t[sel], A[sel], 1)[0]
        th = 16 * (n - 6) / np.pi
        err = "" if n == 6 else f"{abs(k - th) / abs(th) * 100:.2f}"
        rates.append((n, f"{k:.4f}", f"{th:.4f}", err))
    write_csv(os.path.join(OUT, "von_neumann", "area_history.csv"),
              ["n_sides", "step", "time", "area_cells"], hist)
    write_csv(os.path.join(OUT, "von_neumann", "rates.csv"),
              ["n_sides", "dAdt_phase_field", "dAdt_theory_16(n-6)/pi", "error_percent"],
              rates)


def kinetics(min_grains=100):
    d = os.path.join(ROOT, "examples", "kinetics")
    dt, dx = read_dt(d), param(d, "dx")
    Msig = param(d, "emob") * param(d, "sigma")
    stats, sizes, t, Am, ng = [], [], [], [], []
    for step, path in list_profs(d):
        g, _ = read_prof(path)
        c = np.bincount(g.ravel())
        ids = np.nonzero(c)[0]
        areas = c[ids] * dx * dx
        stats.append((step, f"{step * dt:.6g}", len(ids), f"{areas.mean():.6g}"))
        sizes += [(step, int(i), f"{a:.6g}") for i, a in zip(ids, areas)]
        t.append(step * dt); Am.append(areas.mean()); ng.append(len(ids))
    t, Am, ng = map(np.array, (t, Am, ng))
    write_csv(os.path.join(OUT, "kinetics", "grain_stats.csv"),
              ["step", "time_s", "n_grains", "mean_area_m2"], stats)
    write_csv(os.path.join(OUT, "kinetics", "grain_sizes.csv"),
              ["step", "grain_id", "area_m2"], sizes)
    sel = ng >= min_grains
    k, c0 = np.polyfit(t[sel], Am[sel], 1)
    r2 = np.corrcoef(t[sel], Am[sel])[0, 1] ** 2
    with open(os.path.join(OUT, "kinetics", "fit.txt"), "w") as f:
        f.write(f"Linear fit of mean grain area vs time while n_grains >= {min_grains}\n")
        f.write(f"points used        : {sel.sum()}  ({ng[sel][0]} -> {ng[sel][-1]} grains)\n")
        f.write(f"d<A>/dt            : {k:.6e} m^2/s\n")
        f.write(f"M*sigma            : {Msig:.6e} m^2/s\n")
        f.write(f"d<A>/dt / (M*sigma): {k / Msig:.4f}\n")
        f.write(f"R^2                : {r2:.5f}\n")
    print("wrote results/kinetics/fit.txt")


def maps(case):
    d = os.path.join(ROOT, "examples", case)
    profs = list_profs(d)
    if not profs:
        return
    dt = read_dt(d)
    fields = [read_prof(p) for _, p in profs]
    path = os.path.join(OUT, "microstructures", f"{case}.npz")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    np.savez_compressed(
        path,
        step=np.array([s for s, _ in profs]),
        time=np.array([s * dt for s, _ in profs]),
        grain=np.array([g for g, _ in fields], dtype=np.uint16),
        phi_max=np.round(np.array([p for _, p in fields]) * 255).astype(np.uint8),
        input_params=open(os.path.join(d, "input_params.dat")).read(),
    )
    print("wrote", os.path.relpath(path, ROOT),
          f"({len(profs)} snapshots, {os.path.getsize(path) / 1e6:.1f} MB)")


if __name__ == "__main__":
    von_neumann()
    kinetics()
    for case in ("grain_growth", "grain_growth_512", "triple_junction", "kinetics"):
        maps(case)
