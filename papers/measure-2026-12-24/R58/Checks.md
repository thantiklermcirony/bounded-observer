# Reproducing R58

[Overview](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Run in the extracted Inside-Write directory with assertions enabled. Use the first command for the calculations. Use the second to include Lean and the offline simulation. The third independently repeats the earlier R57 checks. The outer verifier pins the entire earlier package through its manifest.

```text
python -B verify.py
python -B verify.py --display --lean
python -B Baseline/verify.py --display --lean
```

The local run used Python 3.12.14, python-flint 0.9.0, mpmath 1.3.0, SymPy 1.14.0, Node 24.22.1, Lean 4.37.0-rc2 and Mathlib at `6ab08a033f29692d52a38863426c26b85ddbd89e`. Set PATH and LEAN_PATH to the compiler and built libraries. Keep file bytes and line endings intact. Installed dependencies are excluded. No network is used by the verifier. Last-digit formatting of numerical transcripts can depend on the platform.

* [Gate](Gate/results.txt), [gravity](Gravity/results.txt), [retention](Retention/results.txt), [delayed use](Use/results.txt) and [late access](Reach/results.txt) each have a Python replay. [Simulation checks](Demo/results.txt) compare three grids. Grid agreement offers a check on the equations implemented in the display.
* Lean covers [nine retention statements](Retention/Retention.lean), [six about use](Use/Use.lean) and [six about aperture scaling](Reach/Length.lean). Axiom output is compared with the logs and restricted to propext, Classical.choice and Quot.sound. The earlier [R57 checks](../R57/Checks.md) are separate.
* The existence, energy, field propagation, quantum and statistical arguments remain written proofs for independent scrutiny. This is a partial formalization. The verifier checks artifact integrity and reproducibility. It cannot certify that the physical inputs describe our universe.
