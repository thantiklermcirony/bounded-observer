# When does repetition justify confidence?

**Daniel John Murray · Bounded Observer R540 · Local research edition · 1 January 2027**

Thirteen reports can agree for a simple reason. They may all inherit the same limitation. How much can a reader establish about the whole set by inspecting only part of it?

In one specified quantum model, even agreement with every seven-batch product state permits accuracy below the preselected 97.5% threshold. Eight suffices in the exact model. Nine makes the count test about 5.73 times more tolerant of error. A source that knows the selected eight can pass every check on those eight and every individual batch, yet hold the best allowed reader to 92.49%.

1. [Read the assumptions, construction and sharp result](Evidence.md). The threshold concerns how much joint information is established across experiments. It is not the success rate obtained by reading just eight batches.
2. [Check the error budget and sampling limits](Tolerance.md). Measuring a histogram finely enough can be expensive. A direct full read has a simple advantage when it is available.
3. [Inspect the formal statements](Threshold.lean). The proofs check the critical count projections and upper certificates, row inequalities, averaging, total variation, score thresholds and two algebraic steps in the shared-list example.

| Reproduction | Source | Transcript |
|---|---|---|
| All thirteen sharp bounds and witnesses | [evidence.py](evidence.py) | [Exact table](evidence.txt) |
| Four matched error thresholds | [robust.py](robust.py) | [Exact weights](robust.txt) |
| Source that knows the audit list | [selector.py](selector.py) | [Counts](selector.txt) |

## What was supplied

The preparation family, sign calibration, covariance, ordering, energy span and accessible systems are premises. The count proof does not require a spatial metric. It uses labelled positions, a comparison procedure and a statement about how inspection choices relate to the evidence. The complete reduction from quantum states and the sampling argument are paper proofs. The scores have not been tested on a device. This is AI-assisted work awaiting outside review.

The combined research edition contains the underlying reader construction in Draft-R539/Stream.md and Draft-R539/Repeat.md. Draft-R532 and Draft-R533 discuss how the question is chosen. The present note gives the assumptions and argument needed for this example in place.

## Replay

Use a trusted copy, Python 3.11 and the standard library.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The second command requires a built copy of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal), Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. The verifier compares the 17 frozen [questions](Questions.in) to the recompiled solution, then requires both checkers to reject a change from 97.5% to 99% in the nine-batch target. The questions were extracted from the same source. This tests proof checking and statement matching. It cannot establish the physical premises.

[Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Comparison driver](compare.py) · [Lean log](Threshold-log.txt)
