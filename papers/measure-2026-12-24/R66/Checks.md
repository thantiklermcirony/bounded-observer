# Checks and scope

[Overview](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Earlier edition](../R65/Checks.md)

From the extracted Inside-Cone directory, with the dependencies available, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks the SHA-256 manifest, local links, the R65 pin and six Python calculations against the transcripts below. The second adds the browser logic test under Node and six Lean files with warnings treated as errors. The third repeats R65. Each earlier package checks its own immediate predecessor's files. These checks use no network service.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. The older R62 replay additionally uses SymPy 1.14.0 and mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on LEAN_PATH. Installed runtimes and libraries are separate. Transcript comparison is exact after trimming, so investigate any difference in versions or formatting.

| Note | Calculations | Lean statements |
|---|---|---|
| [The ninth reading](Return/Nine.md) and [continuous recurrence](Return/README.md) | [Rational grids, gains, ripples and bounds](Return/results.txt) | [11](Return/Return.lean) |
| [Fields and angular speeds](Constraint/README.md) | [Launch data, impulses and smooth cores](Constraint/results.txt) | [12](Constraint/Constraint.lean) |
| [Causal limits](Causal/README.md) | [Circuits, phases, packets and oscillators](Causal/results.txt) | [13](Causal/Causal.lean) |
| [Material velocity](Medium/README.md) and [active excursion](Medium/Control.md) | [Velocity, Ricci and wave band](Medium/results.txt) | [14](Medium/Medium.lean) |
| [Local receiver](Patch/README.md) and [bounds](Patch/Bounds.md) | [Arb enclosures, trajectories, timing and error](Patch/results.txt) | [6](Patch/Patch.lean) |
| [Preparation costs](Array/README.md) | [Disjoint edges, dependency graph and overlap](Array/results.txt) | [6](Array/Array.lean) |
| [Offline experiment](Demo/index.html) | [51 tolerances and 999 probe settings](Demo/results.txt) | [Node logic test](Demo/test.js) |

**Formal scope.** There are 62 theorem declarations in six files in this edition. The verifier checks names, counts, exact transcripts, dependency lists and absence of explicit proof placeholders. The only reported axioms are propext, Classical.choice and Quot.sound. The proof of the discrete threshold and a real-line functional equation are in [Return](Return/Return.lean). Many other theorems check parts of written arguments, including algebraic consequences of bounds. The collection does not formalize a single theory of nature. Each source directory contains its own Lean-log.txt.

**Calculation scope.** [Patch](Patch/Bounds.md) uses outward-rounded intervals for the calibration integrals and finite parameter estimates, with analytical and numerical checks of the nonlinear model. [Return](Return/Nine.md) uses exact rationals for finite examples plus floating-point diagnostics. Other calculations include finite circuits and floating-point integrations. The comparison with active scalar control uses written operator estimates. Simulations do not establish the asymptotic bounds on their own. The Node test executes the embedded script with a simulated document. Open [the display](Demo/index.html) directly in a modern browser. No part of this archive is an experimentally observed confirmation.
