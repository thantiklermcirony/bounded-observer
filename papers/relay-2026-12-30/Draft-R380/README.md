# Can a finite device hide its memory?

**Daniel John Murray · Bounded Observer · R380 local review · 29 December 2026**

[Read the illustrated paper](Question.pdf) · [Earlier six-call result](../Draft-R379/README.md) · [Why reliability matters](../Draft-R378/README.md)

The device is allowed any initial state and a hidden memory of dimension at most D. It applies the same joint unitary at each call. The observer knows the port and can control when a pulse is applied. Is there one experiment whose answer probability separates every such device from a channel that completely dephases or replaces the qubit independently at every use?

**Yes, with a number of calls growing linearly in D.** Up to D calls any single binary question can be fooled. At most 4D−2 calls suffice with a monitor for dephasing, and 8D−2 suffice for either target without that monitor. The observer's preparation, protected storage and access to a qubit remain substantive assumptions. Exact thresholds in this full class remain open.

## Follow one argument end to end

| Question | Argument | Reproduction |
|---|---|---|
| Does the founding law constrain interference? | [Timing, sections 1–2](Timing.md) and [Lean](Frame.lean) | [22 dependency reports](Frame-log.txt), [direct test](placement.py) and [output](placement.txt) |
| What does recording changed bits buy? | [Timing, section 3](Timing.md) | [Monitor](monitor.py) and [output](monitor.txt) |
| How long can a finite clock fool a chosen observer? | [Lower bounds, including a failed construction](Lower.md) | [Code](lower.py) and [output](lower.txt) |
| Can an observer run the test repeatedly without resetting the hidden memory? | [Reader and resource count](Reader.md) | [Exact binomial calculation](rounds.py) and [output](rounds.txt) |
| Can we remove the protected interference register? | [One-qubit echo, with different resource and initial-state conditions](Echo.md) | [Code](echo.py) and [output](echo.txt) |
| Can one click be impossible for every finite device under the cap? | [One-sided tests and earlier work](Prior.md) | [Integer checks](prior.py) and [output](prior.txt) |

The six-call result in R379 requires four exact initial uses and a minimal maximally mixed reservoir. R380 drops those promises. The first possible one-sided event at 14 calls for D = 4 in the binary case has a stronger success condition than merely separating the two means. The two appearances of 14 do not prove optimality of a general binary test.

## Inspect and replay

A plain Python run verifies [file digests](SHA256SUMS.txt), note links, declaration lists and recorded proof dependencies, then recalculates the probability thresholds. Add NumPy for the other five computational reports. To recompile the Lean file, supply a trusted built copy of the [pinned formal workspace](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal), with Lean and Lake on PATH. Extract the whole edition so the relative references work. Run from this directory with assertions enabled.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_WORKSPACE
```

[The verifier](verify.py) compares stdout exactly. Python 3.11.9 and NumPy 2.3.3 were used. Other library versions may change numerical formatting. Rebuild the paper by copying [the illustration script](draw.py) and [TeX source](Question.tex) into a temporary directory, running the script with ReportLab, then running pdfLaTeX twice with Latin Modern and the listed packages.

## What remains to check

The original representation theorem is used in Front380.from_law. Frame380.single_device checks the arbitrary-state forward-word inequality. The circuit model, lower-bound constructions, maximum modulus reduction, use of repeated settings and alternative protocols need independent review. A counterexample consistent with all the assumptions would be material. A device with access to the schedule or fresh hidden inputs tests a different model. No laboratory results or new fundamental dynamics are claimed.
