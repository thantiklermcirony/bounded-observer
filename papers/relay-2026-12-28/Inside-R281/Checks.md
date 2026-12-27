# Reproduce R281

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R281. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R281/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs thirteen calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Topic | Calculation and saved reference | What it checks |
|---|---|---|
| Four local preparations | [local.py](local.py) · [output](local.txt) | Projection gap, 1,000 perturbed maps, 300 frames and fixed-horizon local decisions |
| Two-fermion realization | [realize.py](realize.py) · [output](realize.txt) | Quartic lift on eight modes, number and energy conservation, complex transfer and 500 superpositions |
| Every input fits, common channel fails | [witness.py](witness.py) · [output](witness.txt) | 1,000 single inputs, 501 product normals, 500 Gaussian ensembles, nine-setting reconstruction and synthetic binomial decisions |
| Controlled preparations | [steer.py](steer.py) · [output](steer.txt) | Fixed-device Haar samples, exact example, calibration and a repeated singular value |
| Common imitation | [common.py](common.py) · [output](common.txt) | 450 full-rank lower maps, deficient success maps, all matrix units and real frame completions |
| Selection | [law.py](law.py) · [output](law.txt) | 1,024 filter grids, exact rational completions and integer rounding decisions |
| Pilot validation | [counts.py](counts.py) · [output](counts.txt) | Fixed-horizon decisions, zero cells and the maximum nuisance allowance |
| Uncertain axes | [robust.py](robust.py) · [output](robust.txt) | Frame and distance certificates, matched Gaussian completions, bounded changes to records |
| Same gate twice | [collision.py](collision.py) · [output](collision.txt) | Explicit fermionic evolution in 64 dimensions with independent occupation readout |
| Interaction reconstruction | [twice.py](twice.py) · [output](twice.txt) | 1,220 timing histories plus a discontinuity at a zero row |
| Two phase gates | [cost.py](cost.py) · [output](cost.txt) | Exact sign certificate with rational arithmetic over a quadratic field and direct pulse replay |
| Four-mode preparation | [phase.py](phase.py) · [output](phase.txt) | Invariant, 28 generators, 360 ensembles, 100 circuits and energy restrictions |
| Separate contact times | [order.py](order.py) · [output](order.txt) | Grouped versus mixed order, attainable matrices and a transfer phase invisible to counts |
| Interactive page | [chart.py](chart.py) · [page](index.html) | Browser replay compares the embedded tables with fresh calculations and tests the controls and layout |

## Formal scope

[Record.lean](Record.lean) and [dependency report](Record-log.txt) contain 56 named results. The declaration four_settings proves the exact finite-branch obstruction given the zero sums and Gaussian amplitude identity. The declaration source_columns checks the orthogonality of the prescribed transfer columns. They check the scalar filter criterion, Cauchy bounds and equality cases, curvature and integer obstructions, rank-nullity bounds, quaternion identities, binary factorization, calibration identities, determinant signs, timing losses, forced transfers, concurrence bounds, the explicit three-by-three determinant, the single-input implication and the final scalar error relaxation. Some results are short algebraic steps with the physical inequalities supplied as hypotheses. No declaration adds a project axiom. The verifier permits the usual Lean dependencies propext, Classical.choice and Quot.sound.

The file does not formalize the full Gaussian model, Choi and Kraus arguments, orbit or optimal-control geometry, noisy operator bounds, statistical coverage or the emission dynamics. Those derivations are on paper or in the opening text of the calculation files. Exact arithmetic verifies specific certificates. Floating-point checks sample models, including deliberate boundary cases. Passing them cannot establish a physical model.

## Errors caught in review

The first version placed an immediate double release in the wrong column of a history row. The forward and inverse timing functions shared that error. The corrected version asks the Fock calculation to count occupations independently, including the empty second contact. A tiny nonzero row also used to be treated as zero. The replay now includes a case of mass 1e-14 that changes the inferred price from zero to pi/2 radians. The common-instrument demonstration now drops zero singular directions on success. The steering code uses a real symmetric eigenproblem when top singular values coincide. Numerical rank thresholds in simulated frame calculations are unsuitable as experimental decision rules.
