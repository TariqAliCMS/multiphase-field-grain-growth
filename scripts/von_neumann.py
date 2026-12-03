"""Von Neumann-Mullins check: an n-sided grain changes area at a constant rate

        dA/dt = (pi/3) * M * sigma * (n - 6)

With flag = 2 the solver uses dimensionless units (dx = 1, delta = 3,
sigma = 1, phase-field mobility = 1), giving M*sigma = 16*delta/pi^2 and

        dA/dt = 16 * (n - 6) / pi.

For each n this script runs the solver in runs/von_neumann/n<n>/ with
np = n + 1 (n outer wedge grains + the central grain),
measures the central grain's area, fits the slope, and plots it.

    python scripts/von_neumann.py            # n = 3 4 5 6 7 8 9
    python scripts/von_neumann.py --n 4 8
"""
import argparse
import os
import re
import shutil
import subprocess
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from mpfio import list_profs, read_dt, read_prof

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "examples", "von_neumann", "input_params.dat")
BIN = os.path.join(ROOT, "bin", "mpf")


def run_case(n, base):
    d = os.path.join(base, f"n{n}")
    if os.path.isdir(d):
        shutil.rmtree(d)
    os.makedirs(d)
    txt = open(TEMPLATE).read()
    txt = re.sub(r"(?m)^np\s+\S+", f"np {n + 1}", txt)
    open(os.path.join(d, "input_params.dat"), "w").write(txt)
    open(os.path.join(d, "MultiPhaseSolve"), "w").write(
        "input_params.dat\noutput_params.dat\n")
    with open(os.path.join(d, "run.log"), "w") as log:
        subprocess.run([BIN], cwd=d, stdout=log, check=True)
    return d


def area_history(d):
    dt = read_dt(d)
    t, A = [], []
    for step, path in list_profs(d):
        g, _ = read_prof(path)
        a = np.count_nonzero(g == g.max())   # central grain = highest index
        if a == 0:
            break
        t.append(step * dt)
        A.append(a)
    return np.array(t), np.array(A, float)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="*", default=[3, 4, 5, 6, 7, 8, 9])
    ap.add_argument("--runs", default=os.path.join(ROOT, "runs", "von_neumann"))
    ap.add_argument("-o", "--out",
                    default=os.path.join(ROOT, "docs", "figures", "von_neumann.png"))
    a = ap.parse_args()
    if not os.path.exists(BIN):
        sys.exit("build first: make")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.6))
    rows = []
    for n in a.n:
        d = run_case(n, a.runs)
        t, A = area_history(d)
        # skip the initial transient while the junctions relax to 120 deg
        sel = (t >= 0.15 * t[-1]) & (A > 0.1 * A[0])
        slope = np.polyfit(t[sel], A[sel], 1)[0]
        theory = 16.0 * (n - 6) / np.pi
        rows.append((n, slope, theory))
        ax1.plot(t, A, label=f"n = {n}")
        print(f"n = {n}:  dA/dt = {slope:8.3f}   theory = {theory:8.3f}")

    n_, s_, th_ = map(np.array, zip(*rows))
    nn = np.linspace(min(n_) - 0.5, max(n_) + 0.5, 50)
    ax2.plot(nn, 16 * (nn - 6) / np.pi, "k-", lw=1, label="16(n-6)/π")
    ax2.plot(n_, s_, "o", label="phase field")
    ax1.set_xlabel("time"); ax1.set_ylabel("area of central grain (cells)")
    ax1.legend(fontsize=7, ncol=2)
    ax2.set_xlabel("number of sides n"); ax2.set_ylabel("dA/dt")
    ax2.axhline(0, color="0.8", lw=0.8); ax2.legend()
    fig.tight_layout(); fig.savefig(a.out, dpi=150)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
