# What can a finite reader establish about a whole field?

**Daniel John Murray · The Bounded Observer · R473 · 31 December 2026 · Local research draft**

[Plain-language guide](../Where-we-stand-R473.md) · [Try the comparison](Horizon.html) · [Review series](../R452-R473.md)

[The preceding study](../Draft-R472/Index.md) excludes an exactly passive fourth exchange when the global overlap index is nonzero. The missing question was whether the same connected device can carry a global imbalance and behave like a passive clock on the entire part one observer can test. The construction here answers yes. It gives an exact time limit for a particular experiment.

## Follow the evidence

| Question | Written proof | Answer within the stated model |
|---|---|---|
| When can a travelling observer detect a changing clock? | [Local](Local.md) | Exact optimal success at each budget, with and without a phase reference |
| If even the size of each change agrees, can one recognize a full turn? | [Turns](Turns.md) | Two overlapping comparisons give the first possible uniform advantage on a promised family |
| How many trials make that useful? | [Trials](Trials.md) | A sharp binary sample count conditional on a specified error bound |
| What if the sites cannot be addressed? | [Orders](Orders.md) | A different exact bound using the order of shifts and phase calls |
| Is the hidden imbalance part of the same register? | [Field](Field.md) | The links generate every matrix on the register. The gapped index has magnitude one or zero according to the winding |
| How much local physics can agree? | [Wave](Wave.md) | The same local histories and the same Dirac limit with prescribed mass and vector fields are compatible with different global indices |

Start with the two experiments in [Horizon.html](Horizon.html). In the second, every unsigned increment is the same. Let the budget grow from 105 to 106. The curves apply to one known pair. The much weaker one-trial guarantee in [Turns](Turns.md) covers **all** permitted sign arrangements.

The times are counts of allowed queries. The physical walk gives a separate bound in ticks. Inferring a global property depends on knowing the allowed field class. The geometry, unitary operations, prepared input, controls and external fields are assumptions. The study supplies no independent selection of dimension, dynamics of the fields, masses or particle content.

## Replay

Keep all review directories together. Use Python 3.11.9, NumPy 2.3.3 and the prepared [R452 Lean environment](../Draft-R452/README.md). The offline experiment needs only a browser. The verifier checks digests and stored axiom reports by default. The second command replays all six calculations and rebuilds the selected formal statements with warnings as errors. The printed floating-point transcripts were made with one BLAS thread and can be sensitive to library versions.

~~~text
python -B verify.py
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Rebuild record](../R473-replay.txt)

| Source | Check |
|---|---|
| [Reach.lean](Reach.lean) | [15 selected statements](Reach-log.txt) on path budgets, attainable areas and thresholds |
| [Profile.lean](Profile.lean) | [14 selected statements](Profile-log.txt) on prefix counts, overlap and decision inequalities |
| [local.py](local.py) | [Travel costs, both calibrations and coherent witnesses](local.txt) |
| [turns.py](turns.py) | [Exact profile counts, inserted site and paired alternatives](turns.txt) |
| [counts.py](counts.py) | [Rational verification of the sample boundary](counts.txt) |
| [orders.py](orders.py) | [Finite aliases, orderings and random reader circuits](orders.txt) |
| [lattice.py](lattice.py) | [Finite matrix inertia, orientation, free limit and seam examples](lattice.txt) |
| [wave.py](wave.py) | [Four first-order corrections and a varying field](wave.txt) |

The Lean checks cover the listed algebraic and counting steps. The quantum history expansion, trigonometric inequality, analytical index and propagation arguments are written proofs. The numerical examples use generated inputs. The device and statistical designs have not been tested on hardware.
