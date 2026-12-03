"""Read prof.<step> files written by the multiphase-field solver."""
import glob
import os
import numpy as np


def read_prof(path):
    """Return (grain, phimax) as (nx, ny) arrays from one prof.<step> file.

    Columns: i  j  n_active  grain  phi_max  (blank line after each i).
    """
    d = np.loadtxt(path)
    nx, ny = int(d[:, 0].max()) + 1, int(d[:, 1].max()) + 1
    return d[:, 3].astype(int).reshape(nx, ny), d[:, 4].reshape(nx, ny)


def list_profs(run_dir):
    """All prof files in run_dir as [(step, path)], sorted by step."""
    files = glob.glob(os.path.join(run_dir, "prof.*"))
    return sorted((int(f.rsplit(".", 1)[1]), f) for f in files)


def read_dt(run_dir):
    """Time step from simulation_chara.dat."""
    with open(os.path.join(run_dir, "simulation_chara.dat")) as f:
        return float(f.readline().split("=")[1])
