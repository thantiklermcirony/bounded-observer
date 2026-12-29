# What can two observers discover about what lies between them?

**R366 · Local research notes · Daniel John Murray · 29 December 2026**

[Try the comparison](index.html) · [Read the programme overview](../Where-we-stand-R366.md) · [Earlier work on distance](../Draft-R365/Distance.pdf)

Two devices can agree on every measurement available to them, transmit a real message, and still fail to locate a link inside the apparatus. The mathematical question is which features they can recover across **every** explanation consistent with their accessible experiments.

| What is available? | What follows in the stated pairwise qubit model? |
|---|---|
| Only the two ends, arbitrary reproducible hidden input | A direct link is detectable. A hidden qubit frozen in one state can conceal a shared neighbour. |
| Only the ends, full-rank hidden input, ideal repeated probes | [A direct link and a shared neighbour can be recognized](Horizon.md). Three links can look exactly like four. |
| The same probes with a maximally mixed hidden input | A fourth-order calculation recognizes a shared neighbour independently of the number of hidden qubits. |
| A calibrated static field on one particular internal site | [A specific indistinguishable pair separates](Access.md). The model probabilities become 92.90% and 15.66% on the specified test. |
| Product preparations and bounded static control on every intermediate site | [The full shortest-path distance is recoverable](Access.md) with no pulses during a run. The general finite test can be expensive. |

Begin with [the two networks](Access.md) and then read [the proof of the first ambiguity](Horizon.md). The numerical comparison uses the pure input. The full-rank theorem uses a different preparation. The definition of a link depends on a specific division into qubits. This is a result about experimental access in a model. No fundamental spacetime, universal physical dynamics or account of experience has been derived.

### Reproduce

Extract the complete archive. From this directory run the following with Python 3.11 or later, assertions enabled.

~~~sh
python -B verify.py
python -B verify.py --numeric
~~~

The first command checks files, source links and [the exact integer certificate](decision.py). The second adds the [five-qubit comparison](hidden.py), [spectral and preparation checks](horizon.py), [static recovery checks](static.py) and [interactive chart verification](curves.py). Each script has a corresponding text log. Tested with Python 3.11.9 and NumPy 2.3.3. Slight differences can occur across platforms. The offline chart uses embedded data.

### Checks and limits

- The [failed control](horizon.txt) shows why one must difference the two preparations. A single preparation alone can leave unwanted dynamics in the inferred moment. Testing only the final trace would miss the error in an intermediate state.
- The [probability intervals](decision.txt) are exact bounds in the two chosen models. The setup was selected using calculations on those models. The calibration allowance and fresh-trial assumptions remain to be established in a real apparatus.
- R366 contains written mathematics and code checks. There are no new Lean results or laboratory measurements in this folder. The 31 Lean declarations listed in the [previous study](../Draft-R365/README.md) support parts of R365 only. Independent review remains necessary.
