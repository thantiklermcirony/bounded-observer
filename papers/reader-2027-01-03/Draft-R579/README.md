# R579 · Can the observer tell a response from a memory?

**Daniel John Murray · Bounded Observer · 2 January 2027 · Local research edition**

[Plain-language overview](../Where-we-stand-R579.md) · [Agent 3 review](Review.md) · [Previously in R578](../Where-we-stand-R578.md) · [Run the checks](#reproduce)

Two mechanisms can produce identical ordered records if the observer always switches settings. A finite converter can also hide a different incoming signal in correlations between its outputs. We work out what to change in each experiment and when a common law of motion can be inferred. The quantum tests are simulations. The physics arguments are conditional theorems in finite models.

## Choose a question

| Question | Result | Conditions that matter |
|---|---|---|
| [Is the response to this setting or the previous one?](Fresh.md) | Two explicit laws agree on every forced switch. Repeats distinguish them. A single-attempt reader tests for an immediate difference. | Fresh fair assignment, chronological records and an explicit missing-response rule |
| [What must we save?](Paired.md) | One more integer per block determines the exact paired evidence. A sharp lower bound is available when that count is missing. | Prespecified pairing, complete blocks and a conditional null |
| [How many shots?](BellCost.md) | 348 fixed pairs versus 150.996 on average for one sequential rule. [Dependence](Coupling.md) changes the cap needed for 99% power. | Ideal planning probabilities, per-pair monitoring and specified false-alarm rate |
| [Can a two-state receiver fix a sender's speed?](Contact.md) | After $d$ transfers the sender's reachable active part inherits the receiving quadratic form. A silent part can survive. | A $d$-dimensional closed memory, full joint conservation, independent preparation and a receiver with two or more independent directions |
| [Can we see what was hidden?](Totals.md) | A dimension-only bound tests for silent inputs from the spread of whole-run totals. [An independence test](Silent.md) gives an exact finite exclusion in another regime. | Calibrated signs, the contact decomposition and closed transfers |
| [What does it cost to hide a change?](Memory.md) | At least $2^k$ memory levels and a matching construction for half the mass moved to the centre in a three-level example. | $k$ independently spaced settings, unchanged energy marginal and a common preparation |

## Supporting results

1. [Fixed apparatus](Fixed.md) gives a finite interpolation bound when the converter can spend stored energy. [Moving apparatus](Slopes.md) exhibits ways to conceal a speed change. [Several conserved directions](Moving.md) identifies the form shared by two individually quadratic sectors.
2. [Repeated exchange](Carrier.md) shows when a memory can be eliminated for support transfers of equal rank. [Entropy](Entropy.md) gives related bounds for correlations and imperfect transfer.
3. [Fronts](Edges.md), [moving detectors](Neutral.md), [recoil](Recoil.md) and [a concrete interaction](Vertex.md) examine a separate route to a common quadratic kinetic law and a rest term. It assumes a finite affine Hermitian generator, an occupation rule, access to specified transitions and a sign condition at unbounded scales. A finite cutoff can hide failure. A kinematically allowed transition can also have zero amplitude. The example supplies one nonzero interaction.

## Reproduce

Extract the complete bundle with the sibling folders intact. The two native circuit checks read the [R577 exports](../R577-Circuit-followup/qasm3_exports). The file [verify.py](verify.py) verifies [the manifest](SHA256SUMS.txt), invokes the numerical tests, optionally reproduces the two seeded native simulation checks and can compare the Lean compiler transcripts. Leave the extracted directory free of additional files. The retained logs of the separate earlier runner are identified in [the review](Review.md) and only checked as files.

~~~text
python -B verify.py --strict
python -B verify.py --strict --qiskit
lake env python -B /path/to/Draft-R579/verify.py --strict --qiskit --lean
~~~

The numerical checks used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. The optional circuit checks used Qiskit 2.6.3, qiskit-qasm3-import 0.6.0 and Aer 0.18.4. Set QISKIT_PYTHON to a separate Python executable if needed. Use a built Mathlib checkout with Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. No provider access is required. Strict mode requires identical printed output. [Replay report](../R579-replay.txt).

The eight Lean files cover 49 declarations in [Fresh](Fresh.lean), [PairCounts](PairCounts.lean), [EdgeBudget](EdgeBudget.lean), [Contact](Contact.lean), [Memory](Memory.lean), [Moving](Moving.lean), [Edges](Edges.lean) and [Recoil](Recoil.lean). These verify selected steps. The reductions from physical premises, full probability arguments and many extensions remain written mathematics.

## What would change the larger conclusion?

Exhibit a physically closed observer that can reliably exchange records across different propagation laws while evading the simultaneous conservation condition, or show why every such observer must supply it. The existing two-speed repair example already rules out an inference from finite record repair alone. This edition gives no universal dynamics, unique particle spectrum, gravitational dynamics or derivation of experience. Its contribution is a collection of specific implications, counterexamples and measurement designs that can now be checked independently.
