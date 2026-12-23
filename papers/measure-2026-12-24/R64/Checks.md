# Checks and scope

[Overview](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Earlier edition](../R63/Checks.md)

From the extracted Inside-Trace directory, with the dependencies available, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks the SHA-256 manifest, local links, the R63 pin and eight Python calculations against the transcripts below. The second adds the browser logic test under Node and five Lean files with warnings treated as errors. The third repeats R63. Each earlier package checks its own immediate predecessor's files. These checks use no network service.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. The older R62 replay additionally uses SymPy 1.14.0 and mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on LEAN_PATH. Installed runtimes and libraries are separate. Transcript comparison is exact after trimming, so investigate any difference in versions or formatting.

| Note | Calculations | Lean statements |
|---|---|---|
| [Clock](Clock/README.md) | [Hamiltonian reduction](Clock/results.txt) | [8](Clock/Clock.lean) |
| [Transfer](Transfer/README.md) | [Other stretch and time lag](Transfer/results.txt) | [7](Transfer/Transfer.lean) |
| [Return](Return.md) | [Cyclic phase calibration](Cycle/results.txt) | [10](Cycle/Cycle.lean) |
| [Packet](Packet/README.md) | [Carrier and phase tests](Packet/results.txt) | Written estimates |
| [Orbit](Orbit/README.md) | [Flow and spread tests](Orbit/results.txt) | Numerical and written |
| [Leakage](Leakage/README.md) | [Both error coefficients and resource comparison](Leakage/results.txt) | [5](Leakage/Leakage.lean) |
| [Stiffness](Stiffness/README.md) | [Longitudinal bounds](Stiffness/results.txt) | Interval and written |
| [Sound](Sound/README.md) | [Two materials, all polarizations](Sound/results.txt) | [5](Sound/Sound.lean) |
| [Exhibit](Demo/index.html) | [10,001 positions, 1,083 phase settings and controls](Demo/results.txt) | [Node tests](Demo/test.js) |

The 35 Lean statements check selected algebraic identities and inequalities under their hypotheses. The verifier compares compiler output to the logs and matches each theorem to its printed dependencies. Only propext, Classical.choice and Quot.sound occur. The full dynamical and operator arguments, the sound estimates and the passage to limits include written mathematics. Interval scripts check enclosures using python-flint and exact arithmetic. They are outside Lean. The floating-point orbit calculations and example visualizations serve as cross-checks.

The original drive fails a local sound test. The revised one passes under the specified strain law and bounds. The exhibit visualizes the original reference paths and reports both resource costs. Neither version includes the quantum dynamics of spatially varying disturbances. The final probabilities are limiting predictions in models. There are no laboratory observations in this edition.
