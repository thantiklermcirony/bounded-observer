# R389 · Can comparisons supply their own clock?

**Daniel John Murray · The Bounded Observer · 29 December 2026 · Research draft**

Start with [the three measurements](Four.md). A change that no two ordinary readings of the pair reveal becomes visible after a third intervention, even if the observer throws the middle answer away. Then follow the first two rows for the general theorem. The last three rows ask how far a finite instrument, an irregular signal or several laboratories can carry the argument under different assumptions.

| Study | What follows | What must be supplied |
|---|---|---|
| [Time](Time.md) | A unique additive duration after one unit is chosen. The order either has regular ticks or admits a dense real-valued scale. | An order with a beginning, repeatability onto every tail, refinable detection, some change in every interval, finite counts at each resolution. |
| [Motion](Motion.md) | One fixed Hamiltonian per kind represents all visible exchange trajectories. | Dense order, the specified common finite comparison model, and replay of the full coherent comparison statistics. |
| [Three readings](Four.md) | Two candidate laws agree on every ordinary two-reading trial. A third intervention separates them by 25 percentage points. | A tracial preparation, repeatable projective exchange readings and two calibrated starts. |
| [A small reader](Reader.md) | Three qubits and at most ten arrivals per trial recover two nonparallel fields up to common rotation and rate scale, from exact probabilities. | A stable Poisson counter, initialized recording hardware, repeated trials and known exchange operations. |
| [An irregular bell](Noise.md) | For nonperiodic visible motion, ideal data recover both motion and the law of the gaps up to the stated freedoms. A sharp family needs arbitrarily many carriers. | Fixed underlying motion, one common independent random gap per step with a nonatomic component, and unbounded access across finite experiments. |
| [Several laboratories](Patches.md) | Five laboratories can generically recover relative duration units in the specified network. Four can retain a continuous ambiguity. | One stable shared splitting per pair, short-delay access and the local field conditions in the paper. |

These are distinct experiments. The small reader assumes a particular distribution of waiting times. The general motion argument uses a richer comparison operation. No step here derives a Poisson process from the clock theorem. A recovered time unit need not synchronize two clock origins or supply the distance between them.

## Which claims are formal?

[Pack](Pack.lean) proves the interval and transport lemmas. [Time](Time.lean) constructs the real clock from counts and proves bounds and uniqueness. [Derive](Derive.lean) obtains the count hypotheses from the comparison predicates and proves the dense case. [All](All.lean) handles adjacent cuts and gives the combined existence and uniqueness theorem, **All389.clock**. The 24 named statements are intermediate steps and conclusions in one mathematical argument. Their dependency reports appear in [Pack](Pack-log.txt), [Time](Time-log.txt), [Derive](Derive-log.txt) and [All](All-log.txt).

The extension to Hamiltonians, the statistical arguments, the network proof, identifiability claims and experimental interpretations are written mathematics. The scripts provide exact finite examples and numerical checks within the stated models. They supply no measurements of nature.

## Reproduce

Extract the full review archive, keeping the sibling directories Draft-R373, Draft-R376, Draft-R383, Draft-R386 and Draft-R388. Use Python 3.11.9 with NumPy 2.3.3 and assertions enabled. For the last command use the [pinned Lean environment](../Draft-R383/README.md). In Draft-R389 run

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
~~~

The [verifier](verify.py) checks the [manifest](SHA256SUMS.txt), sibling links and 24 saved declaration reports. The second invocation reruns [duration](timecheck.py), [the interventions](four.py), [the reader](reader.py), [the bell](noise.py) and [the network](patches.py). The final invocation also recompiles all four Lean modules in a fresh directory with warnings treated as errors. The earlier kernel digest checks the environment. The clock argument imports only Mathlib and its own local modules.
