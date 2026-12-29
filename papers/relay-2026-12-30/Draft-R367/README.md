# The world beyond one switch

**Daniel John Murray · Bounded Observer · R367 · 29 December 2026 · Research in progress**

[Read the paper](Port.pdf) · [Try the timing experiment](index.html) · [Programme overview](../Where-we-stand-R367.md) · [Reproduction record](../R367-replay.txt)

An observer has access to a single qubit. Two buttons let time pass, but neither is labelled in seconds. Can the observer discover their timing ratio, identify the hidden parts of the apparatus, learn how they interact, and then operate one of them?

**Yes for a generic class of finite pairwise qubit models with phase-sensitive comparisons.** The paper proves this conditionally. It also gives cases in which even all the records fail to settle the graph. The model supplies repeatable operations, either a way to compare histories coherently or an ideal local detector under the conditions on pages 11–12 and a physical meaning for the first qubit. The clock result supplies a relative scale. It does not identify an absolute unit.

### Read in this order

| Question | Argument | Check |
|---|---|---|
| When are the observations sufficient? | Pages 2–3 generalize [R348](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Inside-R348/Returns.md) to several waits. | [Mixed.lean](Mixed.lean) · [log](Mixed-log.txt) |
| Can two waits calibrate each other? | Page 4 and [the arithmetic](Ratio.md) show why three independent gaps suffice. | [Interval calculation](timing.py) · [output](timing.txt) · [Lean](Ratio.lean) · [log](Ratio-log.txt) |
| Which hidden parts are forced? | Pages 5–6 and [component isolation](Island.md). Compare the [ambiguity at R366](../Draft-R366/Horizon.md). | [Reconstruction](readback.py) · [output](readback.txt) · [Lean](Island.lean) · [log](Island-log.txt) |
| Can the original switches act there? | Pages 7–8 give the general control proof and an explicit hidden flip. | [Rank certificate](control.py) · [output](control.txt) · [Gate calculation](reach.py) · [output](reach.txt) |
| What if all initial contacts commute? | [A separate route and three obstructions](Commuting.md) | [Examples](commuting.py) · [output](commuting.txt) |
| What survives finite time and noisy readings? | [A weaker statement about two probes](Stability.md) | [Simulated trials](stability.py) · [output](stability.txt) |
| Can one yes-or-no detector recover the comparisons? | Pages 11–12 give a two-schedule construction using the original switches. | [Binary data only](ordinary.py) · [output](ordinary.txt) |
| Which small changes affect the records? | [Local response and an invisible extra qubit](Response.md) | [Sensitivity calculation](sensitivity.py) · [output](sensitivity.txt) |

### Scope of the evidence

The three Lean modules check 23 statements. The seven variable-schedule statements use [Stop](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Inside-R347/Stop.lean) and [Return](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Inside-R348/Return.lean). The other sixteen concern phase arithmetic, linear isolation, cross products and the scalar-square obstruction. The full reconstruction theorem, propagation of control and physical interpretation are written arguments. The source in this folder includes AI-assisted derivations and testing. Independent mathematical review and experimental data are outstanding.

The six-network reconstruction uses a tracial history table, estimates joint phases numerically and searches for the duration ratio in [0.5, 3] with angular frequency magnitude at most 40 per first wait. Those ranges are simulation inputs. A special example on page 8 has an exact error bound **given the ideal generator**. This is stronger than the floating-point approximation for that example and does not certify the uncertainty of an arbitrary fit.

The first real-axis spectral projection lost accuracy on the four-site cycle. The current implementation uses both quadratures in a complex Schur decomposition. A floating-point bracket routine produced an impossible 256th traceless direction on four sites. The replacement works directly on the 255 traceless Pauli coordinates and checks independence by integer arithmetic modulo 1009. The sample count in the noisy test applies to that separate protocol only.

The binary script uses simulated joint probabilities, not sampled frequencies. Three fixed calibration comparisons determine the absolute detector components. Simultaneous complex conjugation of every operation leaves the observed binary probabilities invariant. The new result assumes ideal Lüders measurement without hidden disturbance and is a written corollary, not a Lean theorem.

### Reproduce

Extract the complete review copy to retain earlier modules and guides. Run inside this folder with assertions enabled.

~~~sh
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_PROJECT
~~~

The first checks digests, reading links, declaration logs and interval cases. The second runs all eight scripts and matches the text logs. Tested with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Floating-point differences may trigger a strict text mismatch. The third verifies [the pinned project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal), Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and the earlier source files. It compiles all five local modules in a temporary directory and checks the logs with warnings treated as errors.

To typeset from [source](Port.tex), copy it and [the diagram script](draw.py) into an empty build folder. Run Python with ReportLab installed on the diagram script and then pdfLaTeX twice on the manuscript. The interactive page is self-contained and needs no server.
