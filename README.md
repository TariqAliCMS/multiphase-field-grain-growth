# Multiphase-Field Grain Growth (2D)

![language](https://img.shields.io/badge/language-C-blue)
![dependencies](https://img.shields.io/badge/solver%20dependencies-none-brightgreen)
![validated](https://img.shields.io/badge/validated-von%20Neumann--Mullins-success)

A compact, serial C implementation of the **multiphase-field (MPF) model** for
curvature-driven grain growth in 2D, validated against the **von Neumann–Mullins law**.

This repository adds bug fixes, a quantitative validation (von Neumann–Mullins law),
grain-growth kinetics analysis, animation and plotting tools, and ready-to-run examples
to an existing multiphase-field solver (see [Credits](#credits)).

It is the first code in a series that builds up from pure phase field to coupled
phase field + crystal plasticity.

<p align="center">
  <img src="https://raw.githubusercontent.com/TariqAliCMS/multiphase-field-grain-growth/b919e14f266ffaff236f2dfd8214a3895deaa25f/docs/figures/grain_growth_512.gif" width="420"><br>
  <em>Normal grain growth from 64 Voronoi grains, 512 × 512 grid, Δx = 1 µm, σ = 0.2 J/m², periodic boundaries.</em>
</p>

## Results at a glance

| Test | Result |
|---|---|
| von Neumann–Mullins law, n = 3 … 9 | dA/dt matches (π/3)Mσ(n−6) within **0.5–5.5 %** |
| Normal grain growth, 1200 grains on 512 × 512 | ⟨A⟩ grows linearly in time, d⟨A⟩/dt = **1.09 Mσ** (R² = 0.998) |
| Triple junction, unequal σ | Junction moves to shorten the high-energy boundary |

All numbers above, and the data behind every figure, are in [`results/`](results).

## Validation: von Neumann–Mullins law

In 2D an *n*-sided grain with 120° triple junctions changes area at a constant rate

$$
\frac{dA}{dt} = \frac{\pi}{3}\, M\sigma\,(n - 6).
$$

A circular grain is placed at the centre of *n* wedge-shaped grains, and its area is
tracked for n = 3 … 9:

<p align="center"><img src="docs/figures/von_neumann.png" width="760"></p>

| n | dA/dt (phase field) | dA/dt (theory) | error |
|---|---|---|---|
| 3 | −14.76 | −15.28 | 3.4 % |
| 4 |  −9.62 | −10.19 | 5.5 % |
| 5 |  −5.06 |  −5.09 | 0.6 % |
| 6 |  −0.21 |   0    | — |
| 7 |   4.96 |   5.09 | 2.7 % |
| 8 |  10.24 |  10.19 | 0.5 % |
| 9 |  14.82 |  15.28 | 3.0 % |

The interface is only 3 cells wide (fixed by `flag 2`), which is the likely cause of the few-percent deviation.
Reproduce with `python scripts/von_neumann.py` (≈ 20 s). Data:
[`results/von_neumann/`](results/von_neumann).

---

## Normal grain growth kinetics

```bash
cd examples/kinetics && ../../bin/mpf && cd ../..          # ~4.5 h (1200 grains, 512 × 512)
python scripts/grain_kinetics.py examples/kinetics
python scripts/make_animation.py examples/kinetics -o grain_growth.gif
```

<p align="center"><img src="https://raw.githubusercontent.com/TariqAliCMS/multiphase-field-grain-growth/37c935069a5b63e4eee6f479c0408fba30b97ef1/docs/figures/kinetics.png" width="900"></p>

- **(a)** 1200 grains on a 512 × 512 grid. While at least 100 grains remain, the mean
  grain area grows linearly in time (parabolic growth, ⟨R⟩² ∝ t) at d⟨A⟩/dt = 1.09 Mσ
  (1197 → 100 grains, R² = 0.998). Measured over 2.5-ns windows the rate stays at
  1.03–1.16 Mσ.
- **(b)** Below about 100 grains (shaded), each disappearing grain changes ⟨A⟩ visibly,
  and the rate jumps around between 0.67 and 1.72 Mσ. That is the statistics of too few
  grains in the box, not the physics. The 1.09 Mσ is about 15 % above the 0.94 Mσ measured
  earlier with 300 grains on 256 × 256, whose fit ended at 50 grains and so carried more of
  this noise.
- **(c)** The size distributions at different times, from 334 down to 100 grains, overlap
  within the noise, consistent with self-similar growth.

### Larger domain: 512 × 512

64 Voronoi grains on a 512 × 512 grid (`examples/grain_growth_512`). Each grain is 16 times
larger in area than in the quick 128 × 128 example (`examples/grain_growth`), so the
structure needs about 16 times as many steps to coarsen as far: 160 000 steps take the
64 grains down to 8 (1.9 h on one CPU core).
The animation at the top of this page is this run.

<p align="center">
  <img src="docs/figures/grain_growth_512.png" width="900"><br>
  <em>64 → 28 → 18 → 8 grains at t = 0, 40, 80 and 160 ns.</em>
</p>

---

## Quick start

```bash
make                                    # builds bin/mpf  (gcc, no dependencies)
pip install -r requirements.txt         # numpy, matplotlib (for plotting only)

cd examples/grain_growth && ../../bin/mpf && cd ../..
python scripts/plot_microstructure.py examples/grain_growth
```

| Example | `flag` | What it shows | Run time |
|---|---|---|---|
| [`examples/grain_growth`](examples/grain_growth) | 3 | 64-grain Voronoi polycrystal, periodic BCs | ~25 s |
| [`examples/von_neumann`](examples/von_neumann) | 2 | Central grain in *n* = np − 1 wedges (np 5 → a shrinking 4-sided grain; `scripts/von_neumann.py` sweeps n) | ~3 s |
| [`examples/triple_junction`](examples/triple_junction) | 1 | Three grains with unequal σ₁₂, σ₁₃, σ₂₃ on 512 × 512, 64 000 steps | ~2.5 min |
| [`examples/kinetics`](examples/kinetics) | 3 | 1200 grains on 512 × 512, for the growth statistics below | ~4.5 h |
| [`examples/grain_growth_512`](examples/grain_growth_512) | 3 | 64 grains on 512 × 512, 160 000 steps | ~2 h |

<p align="center">
  <img src="https://raw.githubusercontent.com/TariqAliCMS/multiphase-field-grain-growth/bd6030062f9931891a6521ab5388c7a1249b59ec/docs/figures/triple_junction.png" width="480"><br>
  <em>Triple junction on a 512 × 512 grid with σ₁₂ = 1.0, σ₁₃ = 1.5, σ₂₃ = 0.7. The junction moves to shorten the high-energy boundary.</em>
</p>

---

## Model

Each grain *i* = 0 … *N*−1 has its own phase field φᵢ(**r**, t) ∈ [0, 1] with Σᵢ φᵢ = 1.
The evolution equation, as implemented in [`src/evolve.c`](src/evolve.c), is

$$
\frac{\partial \phi_i}{\partial t} = -\frac{2}{n}\sum_{j \ne i} M_\phi
\left( \frac{\delta F}{\delta \phi_i} - \frac{\delta F}{\delta \phi_j} \right),
\qquad
\frac{\delta F}{\delta \phi_i} = \sum_{k \ne i}\left( \frac{\varepsilon_{ik}^2}{2}\nabla^2 \phi_k + w_{ik}\,\phi_k \right)
$$

where *n* is the number of phases present locally. The model parameters follow
from the physical grain-boundary energy σ, the mobility *M* and the interface width δ:

| Quantity | Expression |
|---|---|
| Gradient coefficient | ε<sub>ij</sub> = (4/π) √(δ σ<sub>ij</sub>) |
| Barrier height | w<sub>ij</sub> = 2 σ<sub>ij</sub> / δ |
| Phase-field mobility | M<sub>φ</sub> = π² M / (16 δ) |
| Time step | Δt = `tifac` · Δx² / (4 M σ<sub>max</sub>) |

Numerics: explicit Euler, 5-point Laplacian, and an *active-phase list* per grid
point. Only phases present in a cell's neighbourhood are updated, so the cost
scales with the local number of grains, not with *N*.

Framework: I. Steinbach & F. Pezzolla, *Physica D* **134**, 385 (1999).

---

## Input file

The solver reads a control file (`MultiPhaseSolve` by default, or the first
command-line argument). Its two lines name the input file and an echo file.
The input file is read **in this fixed order**; the keywords are labels only.

| Key | Meaning |
|---|---|
| `nx`, `ny` | Grid size |
| `np` | Number of grains (phase fields). `flag 1` forces np = 3 |
| `dx`, `dy` | Grid spacing (physical units, e.g. m) |
| `SEED` | Random seed for the Voronoi seeds (`flag 3`) |
| `op_steps` | Write `prof.<step>` every this many steps |
| `num_steps` | Total number of steps |
| `emob` | Grain-boundary mobility *M* |
| `tifac` | Time-step safety factor (≤ 1) |
| `sigma` | Grain-boundary energy σ (`flag 2, 3`) |
| `sigma12`, `sigma13`, `sigma23` | Pairwise energies (`flag 1`) |
| `delta` | Interface width δ **in grid cells** (3–5). Converted internally to δ·Δx |
| `rad` | Radius of the central grain (`flag 2`) |
| `flag` | 1 = triple junction, 2 = von Neumann wedges, 3 = Voronoi |

`flag 2` overrides the inputs with dimensionless values (Δx = 1, δ = 3, σ = 1, M<sub>φ</sub> = 1).
`flag 3` uses periodic boundaries, the others zero-flux.

**Output:** `prof.<step>` has one line per grid point,
`i  j  n_active  grain  phi_max`, with a blank line after each *i* so that gnuplot
can read it directly (`scripts/genpng.plt`). *grain* is the index of the largest φ,
and *n_active* is the number of phases updated at that point.
`simulation_chara.dat` holds the time step.

---

## Repository layout

```
src/            solver (main.c #includes the other .c files)
examples/       ready-to-run input files
scripts/        plotting, animation, kinetics and the von Neumann–Mullins check
results/        result data behind every figure (CSV + compressed snapshots)
docs/figures/   figures shown above
```

## Changes from the original code

The physics and numerics are unchanged. The fixes:

- Removed the debug file `" A.dat"` (leading space in the name). It was opened every
  run, and earlier versions wrote to it every step: a leftover copy is 2.9 GB.
- Voronoi seeds used `ny` for both coordinates; x now uses `nx` (matters only when nx ≠ ny).
- The active-pair table `is[]` was indexed as `m + l*index`, which can map two
  different grain pairs to the same entry. It is now `m + l*np`.
- Initialised `nmin` and `nmax`, and removed unused variables. Compiles cleanly with `-Wall`.
- The control file can be passed as a command-line argument.
- New: `Makefile`, Python plotting and animation, the automated von Neumann–Mullins
  check, grain-growth kinetics analysis, and the examples.

## Credits

- **Original code:** ICAPE summer school teaching code.
- **Packaging, fixes and validation:** Tariq Ali, School of Materials Science and
  Engineering, Kookmin University, Seoul.
