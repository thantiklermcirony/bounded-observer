# One trigger, a local record and the price of preparing a world

**Daniel John Murray · Bounded Observer · R386 · 29 December 2026 · Local research edition**

[Explore the two distributions over time](Counts.html)

Start with [What can a count predict?](Count.md). In a model of events with prerequisites, demanding that a combined count predict the change of its mean selects the free clock's transition strengths when a solution exists. Predicting the outcome distribution imposes a stricter condition. A concrete failure appears in a three-direction box. The model assumes a particular kind of quantum evolution. The count test is an additional physical hypothesis.

## The thread through the five notes

| Question | What the argument establishes in its model | Where to check |
|---|---|---|
| Why use these couplings? | One rate remains free when two instruments can predict their mean from a total. Fluctuations can expose information omitted by that total. | [Count](Count.md) · [code](count.py) · [output](count.txt) |
| Can an instrument begin with one local change? | A closed square of blank sensors and a local record line replace the synchronized clocks in [R385](../Draft-R385/Local.md) at zero orienting field and a cap of one plane of contacts. | [Corner](Corner.md) · [code](corner.py) · [output](corner.txt) |
| Can the result be made easier to read? | A second closed design reverses the copying and has a stronger guaranteed contrast in a shorter reading window. It uses specially folded wiring and a calibrated exposure. | [Fold](Fold.md) · [code](fold.py) · [output](fold.txt) |
| What if activation times are random? | With supplied local memoryless reservoirs, the full sensor and field range of [R384](../Draft-R384/Scale.md) admits a single-trigger device. Recording the branch in those reservoirs can erase the signal. | [Jumps](Jumps.md) · [code](jumps.py) · [output](jumps.txt) |
| Can we skip preparing the target? | At fixed weak access one medium can be imitated cheaply in the large-size limit. In the other, even a particular two-bit test forces preparation time proportional to the side length. | [Preparing](Preparing.md) · [code](preparing.py) · [output](preparing.txt) |

The two closed constructions assume even side at least 256, zero selection, the graph and fields of the earlier studies, one prepared local trigger and ideal final inspection. A clock is built into the dynamics. Engineering its stationary hardware still takes resources. The open comparison spends an environment able to absorb information indefinitely. No equivalence between those resources is claimed.

## What Lean checks

* [Count.lean](Count.lean) checks six implications including the two-copy affine law, the three-move discrepancy and a finite-time consequence of a Taylor remainder. [Report](Count-log.txt)
* [Growth.lean](Growth.lean) checks five identities on a real inner product space. Given raising and lowering relations, it derives the action on count levels, their squared norm recurrence and termination. [Report](Growth-log.txt)
* [Corner.lean](Corner.lean) checks five selected implications including a comparison with a variable error term and the numerical record budget. [Report](Corner-log.txt)

The operator realizations, physical hypotheses, propagation, spin estimates and remainder of the paper proofs require independent review. The calculations are synthetic. No field of side 256 with spin 512 was simulated. The small tests distinguish exact enumeration from numerical evolution.

## Replay

Keep Draft-R382 through Draft-R385 next to this directory. Use Python 3.11.9 and NumPy 2.3.3 for the numerical logs. The formal replay uses the pinned environment in the [R383 guide](../Draft-R383/README.md). Run inside Draft-R386 with Python assertions enabled.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

[Verifier](verify.py) · [File digests](SHA256SUMS.txt). The first command checks saved reports and hashes. Only the final command invokes the Lean compiler. These tests do not establish a physical theory of everything.
