# R584 · What can survival tell us about the physics inside a device?

**Daniel John Murray · Bounded Observer · 2 January 2027 · Local research draft**  
[Plain guide](../Where-we-stand-R584.md) · [Interactive examples](../R584-observers.html) · [Prior edition](../Draft-R583/README.md) · [Reproduction record](../R584-replay.txt)

A device gets paid when it transfers a bit. Its reserve is limited. Could simply lasting long enough tell us how it will behave in a different experiment? **Yes, under a specific price and renewal model, for a limited prediction time.** Two devices can keep identical service records and still give opposite answers later. The difference is accessible with control of the exposed bit alone.

Requiring every site to be the individually best such device fails in a finite model. A second, collective question has an exact large-system answer. It exposes a resource that a simple energy bill misses, the number of sites an interaction must involve. These are conditional results in finite quantum mechanics. The spacetime study separately assumes a static metric class.

## Three ways in

1. **Run a test.** Start with [the first failure](Waiting.md). Two preparations with the same single-wait observations differ in the trial at which a transfer fails. A prespecified contrast gives a one-sided test with at most 900 fresh specimens in an ideal model. The [script](waiting.py) and [transcript](waiting.txt) include exact probabilities. With a one-percent conditional error budget on the complete trial record, [a different fixed rule](Robust.md) gives bounds below one percent on both errors in 2,400 trials.
2. **Follow one physical question.** Read [why an imperfect transfer can be best](Pressure.md), [the forecast from persistence](Persistence.md) and [the time at which it can fail](Drift.md). Then read [how the conclusion changes when every site is tested](Network.md).
3. **Follow the collective alternative.** Read [the best common score](Common.md) and [how many qubits one term needs](Order.md). For a positive limiting optimum with one-third resting occupation, direct transitions must change about two-thirds of the bits. Encoding their dependence on unchanged sites raises the necessary interaction order to at least seven-ninths of the system in the limit. The optimum uses global work protection and a single wait without a repeat penalty. This differs from the local problem.

## Dependency guide

| Question | Written argument | Local checks |
|---|---|---|
| Which first-failure records are possible? | [Waiting](Waiting.md) | [code](waiting.py) · [log](waiting.txt) |
| How much error can erase the difference? | [Robust](Robust.md) | [code](robust.py) · [log](robust.txt) |
| How stable is the earlier perfect-transfer result? | [Forecast](Forecast.md) and its [energy estimate](Energy.md) | [code](forecast.py) · [log](forecast.txt) |
| What defeats prediction from ordinary readouts? | [Limits](Limits.md) | [code](limits.py) · [log](limits.txt) |
| What does maintaining a reserve select? | [Pressure](Pressure.md) | [code](pressure.py) · [log](pressure.txt) |
| Can lifetime predict an untried intervention? | [Persistence](Persistence.md) | [matrix checks](forecast.txt) · [reserve checks](pressure.txt) |
| When do identical service histories separate? | [Drift](Drift.md) | [code](drift.py) · [log](drift.txt) |
| How much can feedback improve lifetime? | [Second](Second.md) | [code](second.py) · [log](second.txt) |
| Can an observed fee replace an exact cutoff? | [Clipping](Clipping.md) | [code](clipping.py) · [log](clipping.txt) |
| How revealing is a single realized history? | [Audit](Audit.md) | [code](audit.py) · [log](audit.txt) |
| Can all local best tables coexist? | [Network](Network.md) | [code](network.py) · [log](network.txt) |
| Can two-body interactions evade that conflict on average? | [Pair](Pair.md) | [code](pair.py) · [log](pair.txt) |
| Can bounded-order terms evade it at every two-level port? | [Local](Local.md) | [code](local.py) · [log](local.txt) |
| What can a common global law achieve at all ports? | [Common](Common.md) | [fixed label](consensus.py) · [log](consensus.txt) · [rotating label](rotation.py) · [log](rotation.txt) |
| What cost hides in the unchanged bits? | [Order](Order.md) | [code](rotation.py) · [log](rotation.txt) |
| What does a finite clock resolve in a given spacetime? | [Clock](Clock.md) | [code](clock.py) · [log](clock.txt) |

## Which assumptions matter?

* The elementary waiting test needs stationarity and independence across a qubit contact, plus the specified reset and readout. It needs no price or passivity. A violation could also indicate drift or imperfect controls.
* The lifetime inference uses independent fresh specimens, a known common contact bias, restricted work extraction, specified timing and costs, and a hard cutoff or a sufficiently costly observed tail. At break-even it is an average over paid attempts. A single long survivor does not establish an expected lifetime.
* Exact incompatibility uses the local equality tables. The two approximate results with port tests place different restrictions on the interactions. The unrestricted-order mean gap in Network instead requires global control and common parameters. Common and Order solve a different, unrestricted-repeat task with that global work rule.
* The radar calculation concerns a static class, a specified moving reflector, a cadence and a frequency budget. The additional volume comparison distinguishes a focusing assumption from what the transit records supply.

## What Lean checks

These six files contain **38 named declarations**. The full analytic reconstructions, inverse problems, optimization and asymptotic theorems above remain written arguments. The coverage below is deliberately narrower.

| Scope | Lean | Axioms |
|---|---|---|
| Stationary matrix comparison, telescoping, scalar mixture inversion | [8 declarations](Waiting.lean) | [log](Waiting-log.txt) |
| Six-symbol score, distance to the null class, overlap and separation | [5 declarations](Record.lean) | [log](Record-log.txt) |
| Weighted comparison map and cancellations | [6 declarations](Embedding.lean) | [log](Embedding-log.txt) |
| Fee, loss and averaging inequalities | [8 declarations](Audit.lean) | [log](Audit-log.txt) |
| Pole coefficient, cancellation, norm and pair obstructions | [6 declarations](Network.lean) | [log](Network-log.txt) |
| Mean score, variance, flips, order and construction inequalities | [5 declarations](Common.lean) | [log](Common-log.txt) |

## Reproduce

Unpack the archive preserving the directory structure. Use Python 3.11 with NumPy 2.3.3 and assertions enabled. For the second command use a Mathlib environment matching Lean 4.37.0-rc2, replacing the path with the absolute location of the verifier.

~~~text
python -B path/to/Draft-R584/verify.py
lake env python -B path/to/Draft-R584/verify.py --strict --lean
~~~

[Verifier](verify.py) · [SHA-256 manifest](SHA256SUMS.txt)

The verifier checks the directory inventory and file bytes, then executes fifteen Python calculations. Strict mode compares every transcript. Minor floating-point differences may need investigation on other platforms. Lean mode checks each file with warnings as errors and compares its printed axiom dependencies. The examples are synthetic or analytic. No external hardware, new observations of nature or independent peer review are claimed. The BO-QVC compiler replay is a separate audit.
