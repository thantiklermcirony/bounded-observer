# R601 · Three comparisons and a seventh possibility

**Daniel John Murray · 3 January 2027 · Research edition for independent review**

[Interactive test](../R601-signs.html) · [Decision argument](Signs.md) · [Full replay](../R601-replay.txt) · [Previous study](../Draft-R600/README.md)

Six simulated gas preparations have identical initial energy, net momentum, stress and geometry. A probe wave writes a second wave shifted by four axial wave-number units. As the wavelength changes, that second signal passes through zero. The simulations place the crossing at a different point for each gas.

Given the six possibilities, a reference and at most three adaptive sign comparisons identify the simulated label. Add another physically allowed gas and the same reader reports the wrong label in both rooms. A magnitude check rejects this particular extra case. That change costs more observations and stronger calibration.

| Read | What to verify | Evidence |
|---|---|---|
| [Three comparisons](Signs.md) | Gains, binary depth, phase error and a false identification | [Tests](signs.txt), [seventh gas](seventh.txt), [Lean](Signs.lean) |
| [Finite propagation](Finite.md) | Constraints, rotation and step checks | [Source](finite.py), [268 and 512](finite.txt), [346](odd.txt) |
| [Independent series](Parity.md) | Harmonics and the sign change | [Coefficients](jets.txt), [checks](parity.txt), [Lean](Parity.lean) |
| [Exact nonlinear launch](Launch.md) | The mean expansion needs a correction | [Tests](launch.txt), [Lean](Launch.lean) |
| [The detector](Decision.md) | Sampling, gain uncertainty and error bounds | [Checks](decision.txt), [Lean](Decision.lean) |

The decision proof assumes the sign table. Its inputs are numerical predictions in specified Einstein and matter equations. The seventh case was a deliberate challenge after looking at the six. No independent blind study or empirical confirmation is claimed.

## Reproduce

Keep Draft-R595, Draft-R597, Draft-R600 and R600-reader in the same parent. Use Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Use Lean 4.37.0-rc2 with Mathlib. Leave assertions on.

    python -B verify.py
    python -B verify.py --strict --lean

The first command checks hashes and runs eight scripts. Strict replay requires identical transcripts, including floating diagnostics. The second also checks 36 supporting Lean statements in four files and compares their printed axiom dependencies. The main analytical results remain proofs on paper.
