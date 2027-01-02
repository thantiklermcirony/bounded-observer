# R563 · What the network lets an observer see

**Bounded Observer · Local review edition · 2 January 2027**

If a network rewards consistency strongly enough, will all its records become identical? In the original three-color model the answer changes when the number of layers grows logarithmically with the consistency penalty. A reader using those very links can detect the difference. Keeping distinct records can make an imperfection in their shared alphabet **harder** to detect.

## Read in this order

1. [Three records separate at a calculable stack height](Threshold.md) gives the main result for the original five-door whole stack. The critical ratio of layers to the base-two logarithm of the total ring coefficient is between 0.01485752 and 0.01498241. At the limiting ratio, subleading growth can select either behavior.
2. [The observer's waiting time](Response.md) connects a measurable seven-step probability to the ring action. It derives the square-root waiting scale and the noncommuting limits.
3. [How the reader works](Inside.md) specifies every allowed pulse, the initial resource, the no-false-alarm condition, the deadline for a positive signal and the long-time occupation probability. It uses protected internal storage, an initially known place and random mixing.
4. [How much reference space?](Reference.md) gives the parallel query model and exact reference dimensions. The proof separates pure and mixed sources, as well as the extra cost of a setting label.

| Check | What it can establish |
|---|---|
| [Original stack](threshold.py) · [Output](threshold.txt) | Direct open matrices, circular symbol against transfer growth, fixed perturbations of three colors |
| [Reader](station.py) · [Output](station.txt) | Direct evolution against a second spectral calculation, controls with commuting links or disabled exchange |
| [Action](rings.py) · [Output](rings.txt) | Seven-step recovery on four random networks, changes of frame, quartic limit on a fixed ray |
| [Reference](reference.py) · [Output](reference.txt) | Rational ranks and 149,824 signed permutation pairs |

## What survives the other branches

* [Growth of the complete stack](Scale.md) gives a sufficient escape rate for every fixed size from three upwards. [The alternate Weyl model](Phase.md) uses a different determinant. Its nested collisions yield a logarithmic exception for odd size. [Checks](checkphase.py) · [Output](checkphase.txt).
* [How a letter can carry its clock](Clock.md) works under the earlier timed alphabet premise. Sharing the same route matters. [Checks](clock.py) · [Output](clock.txt).
* [One prediction](Budget.md) and [a history of reports](History.md) count different resources. Perfect repeatable reports imply a sharp capacity bound in an isolated reversible workspace with fresh independent inputs and inaccessible past controls. A marginal reservoir entropy by itself misses correlations. [Single trial](budget.txt) · [Histories](history.txt).
* [Growth, locality and the gravity argument](Comparison.md) distinguishes matched counts from preservation of neighboring sites. It limits what can be concluded from the quadratic fluctuations. [Checks](comparison.txt).
* [Earlier homecoming test and related work](Sources.md) treats a distinct three-system measurement, the cost of timing and its path-length cutoff. [Previous edition](../Draft-R562/README.md).

## How to challenge this

Keep the original open determinant, do not divide out its bulk term, and fix the fifth door. Check the rank-four perturbation estimate at collisions and the relative volume of split triples. At high penalty sample **equilibrium**, with independent chains from both starts and explicit diagnostics of overlap. Test the entire scaled ring distribution and the readout. A short chain trapped in its starting sector cannot choose between these claims. At realistic sizes a finite-parameter calculation is needed before interpreting a failed fit to the limiting law. The two regimes use the same pulse rates. Changing them with the penalty can change the waiting exponent. [Scope and next tests](../Where-we-stand-R563.md).

## Reproduce

Keep the sibling Draft-R560 folder supplied in the archive. The replay verifies hashes of its seven Python reference sources before importing them. Four standard-library checks use exact finite examples. Five further scripts use numerical linear algebra. The recorded environment was Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2.

~~~text
python -B verify.py --exact
python -B verify.py --strict
~~~

Omit the strict flag to permit floating-point transcript differences while keeping assertions enabled. Lean 4.37.0-rc2 with Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e was used. From that Lake project run

~~~text
lake env python -B /absolute/path/to/Draft-R563/verify.py --strict --lean
~~~

[Fourteen checked declarations](../R563-replay.txt) cover [volume and projector algebra](Volume.lean), [threshold inequalities](Threshold.lean) and [classical history reconstruction](History.lean). Read the individual axiom reports in [Volume](Volume-log.txt), [Threshold](Threshold-log.txt) and [History](History-log.txt). The phase, operator and asymptotic arguments are written mathematics awaiting outside review. [File hashes](SHA256SUMS.txt).

No result here establishes that nature uses the stack or derives its ingredients. No physical experiment, journal submission or public release is asserted.
