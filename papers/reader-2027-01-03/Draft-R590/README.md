# R590 · What can a moving observer settle?

**Local research edition · 2 January 2027 UTC · Conditional results and synthetic tests**

[Overview](../Where-we-stand-R590.md) · [Interactive examples](../R590-crossings.html) · [Strict replay](../R590-replay.txt) · [Previous edition](../Draft-R589/README.md)

## Two ways to read this edition

To follow the experiment, start with a travelling record. Recover the clock and the ordering of events. Then let one freely falling probe cross two stations. To audit the logic, start with the rightmost column below. Each row states what the next deduction costs. Some are alternative arguments with different premises.

| Question | Result and reproduction | Physical assumption still needed |
|---|---|---|
| Can a counter read a causal interval? | [Two directed streams](Grid.md) · [871 meetings](grid.txt) · [112 local Aer checks](diamonds.txt) | Reversible crossing counters, calibrated initial tags, two discrete directions |
| Does a material clock imply equal propagation speeds? | [A finite Hamiltonian counterexample](Matter.md) · [Small runs](matter.txt) | Prepared moving bodies, accessible channels and finite-time bounds |
| What would force one quadratic cone? | [Square theorem](Cone.md) · [5,760 comparisons](compare.txt) | Affine reachability and agreement of specific ratios in either order |
| How can a finite observer bound its error? | [Boundary enclosures and impostors](Finite.md) · [Two controls](finite.txt) | Precise margins, sampling coverage and conditioning |
| How could the observer learn dimension? | [Pair ordering fraction](Relativity.md) · [Checks](relativity.txt) | Uniform event sampling, homogeneous cone or a sufficient joint comparison symmetry |
| Can one clock recover gravitational curvature? | [Exactly one invisible direction](Gravity.md) · [Echo checks](gravity.txt) | Smooth Lorentzian geodesics and ideal relay calibration |
| What extra observation would expose it? | [Local angles](Triangle.md) · [Angle tests](triangle.txt) or [three radar fixes](Radar.md) · [Noise tests](radar.txt) | A free path crossing stations later, controlled shrinking experiments |
| What if all curvature inputs are available? | [Trace-free source](Source.md) · [Exact ranks](source.txt) | Algebraic response and conserved scalar completion on trial metrics |
| Can physical sources replace those trials? | [Ten spatial patterns](Reach.md) · [Independent ranks](reach.txt) | Realizable independent contrasts of total stress and bounded scaled curvature response |

There is no inference here from a finite causal graph to a smooth four-dimensional spacetime. A comparison protocol, its physical realization and its truth in nature are three different claims. An independent measurement of the ordering fraction is needed to use it as evidence. The construction neither fixes the particle content and couplings nor derives cosmological initial data, life or subjective experience.

## Reproduction

The self-contained numerical tests use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 on the main interpreter. Run with assertions enabled. Use a second Python for Qiskit 2.6.3, qiskit-aer 0.18.4, qiskit-qasm3-import 0.6.0 and NumPy 2.4.6. Set the environment variable QISKIT_PYTHON to its executable path. Omit the Qiskit flag to skip only the Aer circuit script. No cloud credentials are used.

    python -B verify.py --strict --qiskit

For the Lean checks use the matching Mathlib checkout and Lean 4.37.0-rc2. Run from the checkout with the path to this verifier, keeping QISKIT_PYTHON set.

    lake env python -B path/to/Draft-R590/verify.py --strict --qiskit --lean

The verifier checks the [SHA-256 manifest](SHA256SUMS.txt), numerical transcripts and requested axiom logs. Without the strict flag it reports floating output differences after running the assertions. The 19 Lean declarations cover the specific algebra in [Grid](Grid.lean), [Compare](Compare.lean) and [Angles](Angles.lean). The geometric classification, continuum limits, physical modeling and matrix ranks remain outside Lean. Source and transcripts are paired by filename. QASM examples use ideal gates. This experiment is independent of the earlier BO-QVC noise and folding audit.
