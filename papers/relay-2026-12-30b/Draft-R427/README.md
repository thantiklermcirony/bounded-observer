# What can an observer reconstruct from a table of returns?

**Daniel John Murray · Bounded Observer R427 · 30 December 2026 · Research draft**

[Overview](../Where-we-stand-R427.md) · [Earlier study](../Draft-R426/README.md) · [Replay](../R427-replay.txt)

A return here is a complex normalized trace of a sequence of operations. Measuring that quantity, including its phase, is part of the experimental contract. The following results concern finite matrices. No positions, metric or list of tensor factors is given at the start. The declared list of primitive operations **is** given.

## The argument in five steps

| Question | What settles it | Where to check |
|---|---|---|
| Could the motion alone tell us what counts as one operation? | A path and a star both minimize the number of links for the same two drifts and ten common switches. An additional cost test distinguishes them. | [Choice](Choice.md) · [Exact check](choice.py) · [Log](choice.txt) |
| Suppose the list spans the full matrices on each allowed group. Where are the parts? | Returns through length three recover the distinguishable parts, allowed groups and all longer returns. Two letters can fail. | [Projected Jacobi identity](Jacobi.md) · [Scrambled reconstruction](rebuild.py) · [Log](rebuild.txt) |
| Can we check this completeness assumption? | Through length four suffices in a finite trace realization. A pair agreeing through length three separates on the fourth. This checks the supplied span. An unoffered operation can still exist. | [Recognition](Normalizer.md) · [All families through four qubits](jacobi.py) · [Log](jacobi.txt) |
| Does the actual motion use only these directions? | Additional signed measurements at short waits recover the visible part. Curvature detects missed active terms. Even all singleton records can miss how they are grouped. | [Drift](Drift.md) · [Calculation](drift.py) · [Log](drift.txt) |
| How can we test a fixed candidate? | With a calibrated comparison, randomizing a shared wait avoids false passes from exact recurrences. Splitting the inverse into halves helps locate errors. Every lower-order input can still miss a full interaction. | [Echo](Echo.md) · [Calculation](echo.py) · [Log](echo.txt) |

The recognition argument uses established ideas from observable algebras and Hamiltonian locality. See [Normalizer, Section 7](Normalizer.md) and [Echo, Section 6](Echo.md) for prior work. Claims concern identifiability from specified data. No claim of priority or experiment on hardware is made.

## Reproduce

[Local.lean](Local.lean) and [its log](Local-log.txt) check the support separation step, commutator identities under projection and two scalar bounds. [Echo.lean](Echo.lean) and [its log](Echo-log.txt) check weighted transfer, simultaneous zero sums, event and conditioning inequalities and rejection logic. These eleven statements support the written proofs. They do not formalize the complete matrix reconstruction, the analysis of motion or a theory of nature.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
