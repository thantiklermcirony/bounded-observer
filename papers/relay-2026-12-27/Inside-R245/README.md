# Can a finite detector carry an exact light cone?

**Daniel John Murray · The Bounded Observer · R245 · 27 December 2026 UTC · Draft for independent review**

[Explore the four tests](index.html) · [Eight-page paper](Detector.pdf) · [Source](Detector.tex) · [Review of R225](Review.md) · [Reproduce the results](Checks.md)

A clock face shows where the hand finished. A record of the journey can also say how many turns it made. On a finite periodic grid those two descriptions can produce **different answers to the same proposed test of causal geometry**. That is one reason to be precise about the information the observer is allowed to keep.

There is a second problem. Even perfect agreement on a finite menu of readings can hide the wrong geometry. We can build a detector to do exactly that. We can also say how to catch it once its resources are specified.

## One experiment to understand the result

Start with a stationary pure quantum state in a system of at most thirteen dimensions. Measure the magnitude of a commutator response at a reference position. Then use one fixed translation step to measure 24 positions in each direction. Assume the same system and readout throughout, including a common normalization. Count the reference as a 49th reading.

* Suppose the reference reads 1.000 and all the other magnitudes are at most 0.030. Each absolute error, including that of the reference, is bounded by 0.010.
* The finite model requires a true offset magnitude of at least $0.990/24 = 0.04125$ somewhere. The measurements allow at most $0.040$. That model is excluded.
* This numerical example uses hypothetical data. The [interactive test](index.html#search) lets you vary the error bound. Reaching the boundary only removes this particular exclusion.

Why 24? A stationary pure reference gives at most two signed frequency differences per other level. Along any line with at most $d$ effective modes, the table of responses indexed by differences of $d+1$ consecutive positions has rank at most $d$. If every noncentral response were smaller than the reference divided by $d$, the table would be invertible. The contradiction gives the bound. [Lean](Record.lean) checks this argument. [Explicit systems](leak.txt) attain equality.

Choosing the line to force a failure of the four-sign test needs more information. The two occupied frequencies must be independent, their increments known before reduction modulo a turn and the displacements accessible. Page 8 explains the choice. Rejecting the dimension bound alone establishes no particular geometry.

## Read by question

| Question | Result | Evidence |
|---|---|---|
| Does R225 require the whole universe to be infinite? | It assumes a real translation model. The same mathematical setting could arise as a limit. A finite local register places no bound on the number of sites. | [Review](Review.md), paper pp. 1 and 7 |
| Can a stationary detector with finite spectral weight satisfy the exact sign rule? | Only if the occupied frequencies span at most one direction. A bound on the highest frequency is unnecessary. | Paper p. 2, analytical proof |
| How much can a finite model imitate? | A finite list of integrable linear readings of a positive branch can be matched exactly. An explicit 13-dimensional system matches 80 selected readings including dependencies. The next radial test gives 20 against 24. | Paper p. 3, [checks](moments.txt) |
| What has to grow with resolution? | Under the stated Lorentz support and Laurent hypotheses, spectral variation on suitable shells grows at least as the energy scale to the power $n-2$. | Paper pp. 4–5, conditional analytical proof |
| Do finite periodic records always fail? | The same 81-point example has zero or 65,280 negative products out of 360,000 under two conventions. Neither supplies the additive real pairing assumed by R225. | Paper p. 6, [enumeration](grid.txt) |
| Does finite exchange select a universal propagation speed? | We construct one-speed and two-speed limits. The latter has a negative product of $-3/16$. | Paper p. 7, [calculation](limit.txt) |
| Can a finite search have a guaranteed signal? | With a mode bound, two-sided sampling gives a sharp relative threshold and an error test. | Paper p. 8, [Lean report](Record-log.txt), [calculations](leak.txt) |

## What remains to be derived

The [finite exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) allows matrix realizations of both constructions. For the limit we supply a translation grid, four coordinates, a prepared state, propagation laws, rising gain and a sampling prescription. The fact that a single cone is possible leaves a precise question. **Which condition on physically realizable moving clocks and their interactions excludes the two-speed example?**

A useful next test would include a clock whose speed lies between the two fronts. A slow excitation then has a negative frequency in that clock's reading. Account for the preparation, recoil, restoring the controls and any work retained. The question is whether the entire cycle could gain usable work. A negative frequency in a chosen coordinate system alone leaves that question open.

No laboratory data were used. The analytical results await specialist review. The [verification guide](Checks.md) distinguishes the statements formalized in Lean from the proofs on paper and the finite simulations.
