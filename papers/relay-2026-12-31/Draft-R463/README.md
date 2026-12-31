# How long can a quantum clock keep a stop?

**Daniel John Murray · The Bounded Observer · R463 · Local research draft, 30 December 2026**

One instruction says to stop with probability one half. Keeping an early stop effective when nothing is reset can be costly. At the second and thousandth ticks, agreement within 0.001 on the chance of exactly one use already requires **at least 988 clock levels** under the fixed reversible rule below. A thousand levels suffice. The same numerical claim does not extend to arbitrary clocks.

![A clock attaining the best average and losing ground at its final inspection](Stop.svg)

## Read in this order

1. [The discrete rule](First.md) caps the [R462 wait](../Draft-R462/Ticks.md) and realizes it through any prescribed horizon. The finite dilation itself has a known precedent.
2. [The central result](Budget.md) gives the exact maximum average survival at fixed first reading. [The formal scope](Formal.md) separates the 16 checked statements from the written deductions.
3. [One tick too late](Overrun.md) solves a different optimization at two inspection times. [A phase test](Probe.md) reads survival without a long shift register and gives a finite experimental decision rule.
4. [Continuous coupling](Static.md) addresses a separate physical model. Exact operation fails for the unknown family specified there, while a protected register and finite bandwidth permit approximation with growing resources. [Stability](Robust.md) proves separate necessary growth of bandwidth and frequency count under first-inspection accuracy.
5. [Prior work and remaining assumptions](Context.md) explains how the constructions relate to known results. [The overview](../Where-we-stand-R463.md) places them in the programme.

## Reproduce the checks

| Program | Transcript | Check |
|---|---|---|
| [stop.py](stop.py) | [stop.txt](stop.txt) | Exact channels, Gram tests and the initial weaker bound |
| [budget.py](budget.py) | [budget.txt](budget.txt) | Equality constructions and random controllers |
| [overrun.py](overrun.py) | [overrun.txt](overrun.txt) | Last-reading costs, rank reduction and candidate controllers |
| [probe.py](probe.py) | [probe.txt](probe.txt) | Phase extraction, missing reference, routing and test risks |
| [static.py](static.py) | [static.txt](static.txt) | Known-axis errors and a finite autonomous approximation |
| [robust.py](robust.py) | [robust.txt](robust.txt) | Finite-angle bounds and spectral continuation |

From this directory, keep the adjacent guides and studies in place. Use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 for matching transcripts. The prepared formal project is described in [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Lean](Capacity.lean) · [Axiom reports](Capacity-log.txt)

All six calculations use synthetic models. The proposed experiment has not been conducted. No independent review is claimed.
