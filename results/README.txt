RESULTS
=======

Data behind every figure and number in the main README. Regenerate with

    python scripts/von_neumann.py                       # runs/von_neumann/n3..n9
    cd examples/kinetics && ../../bin/mpf && cd ../..   # (and the other examples)
    python scripts/export_results.py


von_neumann/
------------
rates.csv          Area change rate dA/dt of the central n-sided grain:
                   phase field vs. theory 16(n-6)/pi, and % error
area_history.csv   Area of the central grain (in cells) against time, for n = 3 ... 9

Dimensionless units: dx = 1, sigma = 1, delta = 3 cells, M_phi = 1.


kinetics/  (300 grains, 256 x 256, dx = 1 um)
---------
grain_stats.csv    Per snapshot: time (s), number of grains, mean grain area (m^2)
grain_sizes.csv    Per snapshot: the area of every grain (m^2); use it for size distributions
fit.txt            Linear fit of <A>(t) while >= 50 grains remain:
                   d<A>/dt = 0.944 M sigma, R^2 = 0.995


microstructures/
----------------
Every saved snapshot of each example, as compressed NumPy archives:

    file                  snapshots   grid
    kinetics.npz          81          256 x 256
    grain_growth.npz      11          128 x 128
    triple_junction.npz   9           128 x 128

    import numpy as np
    d = np.load("results/microstructures/kinetics.npz")
    d["step"], d["time"]        # (n_snap,)
    d["grain"]                  # (n_snap, nx, ny) uint16, index of the dominant grain
    d["phi_max"] / 255          # (n_snap, nx, ny) largest phase-field value (1 = grain interior)
    print(d["input_params"])    # the input file used for the run

Raw prof.* output (about 220 MB for all runs) is not stored. Rerun the examples to regenerate it.
