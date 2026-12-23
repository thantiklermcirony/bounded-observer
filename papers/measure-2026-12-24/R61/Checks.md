# Reproducing R61

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Earlier edition](../R60/Checks.md)

Run in the extracted Inside-Drive directory with assertions enabled.

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The default checks every listed file and local link, the pin for the R60 edition and six new Python transcripts. The extended run adds the five new Lean files and the offline Node display tests. The last command repeats R60 separately. It contains the earlier pinned editions. No network is required during verification.

Use Python 3.12.14, NumPy 2.3.5, SymPy 1.14.0, mpmath 1.3.0 and Node 24.22.1 for the recorded environment. Earlier editions use python-flint 0.9.0. Use Lean 4.37.0-rc2 on PATH and the compiled Mathlib environment at commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on LEAN_PATH. Installed dependencies are outside the package. Transcript comparison is exact after trimming, so platform-specific rounding can matter.

| Test | Files | Boundaries |
|---|---|---|
| Spherical means | [Results](Aperture/results.txt) · [12 Lean statements](Aperture/Aperture.lean) | Symbolic and rational bounds plus numerical angular and displaced-sphere integration. The coarse grid misses a diagnostic tolerance. The finer grid passes. |
| Signed curvature | [Results](Curvature/results.txt) · [9 Lean statements](Curvature/Curvature.lean) | The algebra of transport, reference energy and inference. The geometry and weak expansion are written proofs. |
| Reaction | [Results](Exchange/results.txt) · [12 Lean statements](Exchange/Exchange.lean) | Local current and stress identities. |
| Quantum controller | [One station](Quantum/results.txt) · [Sharp limits](Quantum/sharp.txt) · [6 Lean statements](Quantum/Quantum.lean) | Matrix replay and finite inequalities. The limiting optimization and collective measurement arguments are on paper. |
| Dust versus wave | [Results](Unmask/results.txt) · [6 Lean statements](Unmask/Unmask.lean) | Moment identities, local derivative and margin calculations for the specified streams. |
| Display | [Notes](Demo/README.md) · [Node tests](Demo/test.js) · [Transcript](Demo/results.txt) | The displayed limits and interface. No simulated nonlinear Einstein evolution. |

The 45 new Lean statements are compiled with warnings as errors. The verifier matches their names to printed axiom lists and to archived transcripts. The only listed dependencies are propext, Classical.choice and Quot.sound. The full Cauchy problem and the physical validity of the models are outside these formal checks. No value of the unknown small-data threshold is certified.
