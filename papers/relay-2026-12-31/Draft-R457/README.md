# R457 · How much memory must be close enough to use?

**Daniel John Murray · Bounded Observer · 30 December 2026 · Local research draft**

A source can have enough memory in total while having too little within reach of a particular reading. The full joint law of the readings reveals the difference.

| Question | Written argument | Calculation and transcript |
|---|---|---|
| What must happen to rare answers? | [Main theorem](Main.md) | [Exact counts](rare.py) · [Log](rare.txt) |
| What can a Hamiltonian move across a cut? | [Eigenvalue growth and sharp qubit constant](Boundary.md) | [Matrices](boundary.py) · [Log](boundary.txt) |
| Can conditioning defeat the test? | [Disjoint regions and an exact relaxation](Guard.md) | [Certificates](guard.py) · [Log](guard.txt) |
| Does any circuit reach the fast limit? | [Explicit tiles and gate synthesis](Tile.md) | [Integer allocation](tile.py) · [Log](tile.txt) |
| Why avoid a sharp continuous light cone? | [Propagation control](Challenge.md) | [Spin lines](light.py) · [Log](light.txt) |
| Where are the two memory bounds different? | [Graph](Time.svg) | [Bisection](rates.py) · [Log](rates.txt) |

Read the [plain-language summary](../Where-we-stand-R457.md) and [related literature](Context.md). The preceding [energy result](../Draft-R456/README.md) concerns a different restriction.

## Scope of the checks

[Speed.lean](Speed.lean) and the [declaration log](Speed-log.txt) contain 26 checked statements. They include the finite product comparison, feasible scale inequalities, weighted log identity, count separation given moment bounds, slope and colouring estimates, five conditional affinity inequalities with their numerical probabilities supplied, and aggregation of their losses. The log identity assumes the pointwise tilt formula. The operator estimates, quantum causality, support and probability arguments, full asymptotics and exact unitary construction are written proofs for review. The code does not simulate a hundred thousand qubits. It verifies the inequalities excluding the stated outputs.

## Replay

Keep the six study directories together with their sibling summaries and receipts. From this directory use Python 3.11.9, NumPy 2.3.3 and the optional Lean and Mathlib environment specified in [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

The [verifier](verify.py) checks the [manifest](SHA256SUMS.txt), local links and declaration reports. The options run calculations and recompile Lean. Numerical output is compared at printed precision and may vary with library versions. No experimental measurements enter this study.
