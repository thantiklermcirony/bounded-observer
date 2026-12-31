# R506 · Can a moving observer tell what really moved?

**Daniel John Murray · 31 December 2026 · Ongoing research**

[Interactive example](R506-moving.html) · [Paper and reading order](Draft-R506/README.md) · [What Lean checked](Draft-R506/Kernels.md) · [Reproduction](R506-replay.txt)

Imagine a row of instruments reporting the same reading. Did nothing change, or did the reference they all share change with them?

We asked what follows if an observer can add any finite number of similar instruments and get consistent answers on discarding one. We found both a route to a unique prediction and a precise reason why more agreement can fail to settle it.

## The result to try first

Two real quantum bits move. The observer records how often a local reading changes, how often both change together, and how often their relative sign changes. These three initial rates constrain a fourth reading. What would a bit do beside a memory protected from the motion?

In one [worked example](Draft-R506/Trial.md#3-at-short-times-the-bounds-are-exact), three internal rates fit laws predicting **16.48% to 34.94%** for the chance that the protected comparison changes after one unit of time. Every value in that interval is possible. We can arrange the laws so **every internal experiment gives the same results in distribution**, regardless of the number of exposed systems, their initial correlations or the duration.

The range becomes one prediction in two distinct situations. One is that simultaneous changes have no first-order rate. The other is that all the isolated changes are already accounted for by the relative reading. The paper gives the exact equations, a separate fixed-duration test and an error allowance for finite samples. These are predictions of models. There was no hardware trial.

## What can be derived before choosing the motion?

A positive rule assigns legitimate probabilities to the states under consideration. A completely positive rule also works when that system is correlated with a separate untouched record. That distinction is the mathematical version of asking whether an observer can safely include a memory in its description.

* For real two-level systems, [consistency at every finite size](Draft-R506/Records.md) with interchangeable systems gives at least one such extension. Time consistency can remove choices that were possible at a single snapshot.
* In every finite dimension, one two-level part can suffice to fix the full extension. Test the same four ordinary preparations on two independently chosen inputs. If the chance that **both** fail to return vanishes faster than the elapsed time, the continuous extension exists and is unique. The limiting condition is sufficient. A short experiment alone cannot prove it.
* Where several continuous extensions exist, [the difference is confined to particular common disturbances](Draft-R506/Jumps.md). Some of them can hide from every allowed internal record. [Three examples](Draft-R506/Stress.md) show why testing only one system can miss the distinction.

The strongest version uses [ordered checkpoints without an external clock](Draft-R506/Order.md). Add up the joint-failure probabilities across the pieces of a passage. If every passage can be split so that this sum becomes arbitrarily small, the full motion beside a protected record is fixed. Even a single finite list gives a bound on the disagreement between any two possible completions. This argument assumes consistent composition when passages are joined. It does not derive the order of events.

A different route asks whether the protected memory itself can be justified. [A finite survival test](Draft-R506/Memory.md) checks ordinary labels and coherent combinations of them. Under the specified positive joint model perfect survival forces an unchanged memory and a channel acting on the other system. With errors we bound the visible marginal. That weaker conclusion leaves room for unnoticed errors in correlations.

**The [minimum memory test](R506-minimum.md)** needs only two overlapping preparations for a real two-level memory under exact survival. Two orthogonal labels can miss complete dephasing. Precision matters. In one synthetic channel the mean failure across the two overlapping test states is just 0.0103%, yet the broader four-state test gives 2.0103%. The [supplementary calculation](R506-minimum.py) checks the bound and the example. Run `python -B R506-minimum.py` beside this overview and compare [its separate transcript](R506-minimum.txt).

## What this means for the wider programme

The useful change is a move from assuming that a memory works alongside an operation to identifying conditions under which this follows. The result concerns the compatibility of a specified motion with records. It leaves many possible visible motions, including doing nothing.

The model already includes real matrix state spaces, the tensor composition of similar systems, a probability rule and reliable interventions. The continuous hierarchy additionally assumes no signalling on discarding slots, permutation symmetry and a common memoryless law through time. The ability to require consistency at every finite size is an idealization. A [separate finite analysis](Draft-R506/Majority.md) explains what can be bounded with a fixed supply of records.

The programme remains open on deriving those starting structures, selecting the dynamics and matter of our universe, connecting them to gravity and cosmology and accounting for the emergence and experience of observers. A complete account must pay for protecting, renewing and separating its records inside the world whose laws it describes.

## Connection to the founding law

The [founding equivalence](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) concerns a complex-valued loop function on a monoid with reversal and a finite quantum trace representation. The [tensor theorem](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean) draws conclusions about joint records under further assumptions on the accessible readings. R506 takes a different starting point to test what those assumptions cost. It does not follow from the founding equivalence as written. The open step is to derive which preparations and joint interventions are available to a physical observer from the same rules that give the trace representation.

The archive includes 25 supporting Lean statements, five integrated numerical transcripts, the separate minimum-memory calculation and an offline interactive example. The channel representation and full extension results are written proofs with [their formal scope listed separately](Draft-R506/Kernels.md).
