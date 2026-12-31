# R468 · Which observations can establish global handedness?

**Daniel John Murray · The Bounded Observer · 31 December 2026 · Local research draft**

[Plain language](../Where-we-stand-R468.md) · [Main theorem](Main.md) · [Interactive model](Records.html) · [Sources and limits](Context.md)

Open the interactive model in a browser after extracting the archive. It requires no network access and collects no data.

![The records we keep](Records.svg)

## Read in three passes

1. **What could fool an observer?** [Two laws](Pair.md) agree on the axes. [A finite device](Selection.md) can reproduce the target on every accepted trial. [The success ceiling](Ceiling.md) and [the cost of extra shifts](Depth.md) quantify the missing trials.
2. **What can be proved?** [The upper bound](Threshold.md) supplies a finite grid. [Local concentration](Concentration.md) and [exact interpolation](Jets.md) prove why the other side of the boundary fails. For context see [R467](../Draft-R467/README.md) and [R257](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-28/Inside-R257/Web.md).
3. **What could be tested?** [Two fixed experiments](Tests.md) cover global degree under a speed promise and a separate frequency test counting losses. Neither experiment has been run on physical hardware.

## Reproduce

Keep the study directories together. Use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and the prepared Lean project described in [R452](../Draft-R452/README.md). The verifier sets single-thread numerical libraries and checks saved transcripts.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Lean](Twist.lean) · [Axiom reports](Twist-log.txt)

| Check | Script | Output |
|---|---|---|
| Eight corners and the common first-order response | [tick.py](tick.py) | [log](tick.txt) |
| Local matrix and gradient matching | [jets.py](jets.py) | [log](jets.txt) |
| Weighted scale estimates and interpolation | [levels.py](levels.py) | [log](levels.txt) |
| Displacement moments and degree integrals | [propagate.py](propagate.py) | [log](propagate.txt) |
| Settings and exact binomial tail comparisons | [design.py](design.py) | [log](design.txt) |
| Postselected eight-state device | [selection.py](selection.py) | [log](selection.txt) |
| Eleven-setting bound with several success labels | [ceiling.py](ceiling.py) | [log](ceiling.txt) |
| Larger shift allowances and exact loss bounds | [depth.py](depth.py) | [log](depth.txt) |

## Formal scope

The 22 statements in Lean check the target's normalization and coordinate derivative arithmetic, the flip contrast and score bounds, the sign and grid margins, the shell count, weighted finite Cauchy–Schwarz, the nested-layer geometric sum, the reconstruction margin, the polarization identity, a contrast-cost inequality and the scalar algebra of the eleven-setting proof. In the last proof scalar identities apply to real and imaginary coordinates. The full Fourier estimates, topology, jet-group argument, experimental assumptions, statistical conclusions and circuit constructions remain mathematical arguments for review. The eight scripts include both floating-point examples and exact rational comparisons. Their outputs cannot validate the physical model.
