# R509 · The second comparison

**Daniel John Murray · Bounded Observer · 31 December 2026 · Ongoing research**

[Interactive experiment](R509-comparison.html) · [Papers and code](Draft-R509/README.md) · [Proof ledger](Draft-R509/Kernels.md) · [Reproduction](R509-replay.txt)

Imagine two instruments that agree on every possible first reading. Could an observer tell them apart? Yes, if the observer can use what comes back from the measurement.

## A prediction to test first

Give each instrument two pairs of quantum bits. The first pair reads 00 and the second 11. One instrument compares the pairs as wholes. The other compares the corresponding bits separately and combines the answers. Each returns one pair and a sign. Compare that survivor with a fresh 00.

| Chance of a plus report | As a whole | Separately |
|---|---:|---:|
| First comparison | 50% | 50% |
| Second comparison | **75%** | **62.5%** |

These are predictions for two specific measurement procedures in standard quantum mechanics. [The experimental note](Draft-R509/Experiment.md) explains why their first sign statistics match on every input, how to tell them apart, and how a joint measurement can produce entanglement from a different mixture of initially separable inputs. That ability comes from the joint apparatus. Simply deleting local records afterward does not supply it.

### Replay the experiment

Open the [whole pair](R509-whole.qasm) and [separate signs](R509-local.qasm) circuits or run `python -B R509-circuits.py` with Python 3.10 or newer. The [source](R509-circuits.py) replays the emitted gates with integer amplitudes and restores their common normalization exactly. Compare the [expected output](R509-circuits.txt) with the independent [density matrix calculation](Draft-R509/transfer.py). The replay checks a small subset of [OpenQASM 2](https://eu-de.quantum.cloud.ibm.com/docs/en/qiskit/interoperate-qiskit-qasm2). It is a simulation before any hardware mapping, gate errors or readout noise.

In the two direct circuits, start all nine qubits in zero. Qubits 0–1 carry the survivor, 2–3 are discarded and 4–5 supply the final reference. The first report is plus when classical bits 0 and 1 agree. Bit 1 stays zero in the whole-pair procedure. The second report is plus when bit 2 is zero. No later gate uses the first two readout qubits, so all three can be read at the end. Pool both first signs for the direct test.

Run `python -B R509-circuits.py --emit schedules` to write a new directory with both direct circuits and two sets of 64 settings for the mixture experiment. The three labels in each filename specify the three pairs in order. The labels z0, z1, x0 and x1 mean 00, 11, ++ and --. Within each set, average the joint probabilities with equal weights **before** conditioning on a first plus. The direct circuit also occurs once in each mixture. There are 130 schedules and 128 distinct gate sequences across the two experiments.

## What this tells us about the programme

The outside reader asked whether the observer could establish the conditions for measurement from inside the world being measured. R507 worked with a known comparison rule. R508 characterized it using known inputs. R509 asks what follows when neither the states nor the instrument are calibrated in advance.

The observer needs independent preparations, a stable device, control of which records meet, the ability to retain and reuse the outputs and a bound on the number of independent distinctions in the experiment. With those conditions, there is a **finite test** of the algebra that the recorded signs obey. Passing the exact test forces the resulting probabilities for every larger comparison tree.

The most interesting consequence is about what can be prepared. If the fitted algebra has the specified complex matrix structure with at least three levels, **every quantum state in that description can be approached by mixing and comparing the original records**. The observer can choose which comparisons to keep and repeat. The recipe needs no additional rotation gate. It can demand a great many copies. At two levels there is a genuine exception. Even when the data span all four matrix directions, the observer may only reach an octant of the ball of possible states.

[The main proof](Draft-R509/Reconstruction.md) starts with real linear combinations of records. A concrete example uses two full-rank mixed sources, nine independent directions and 405 synthetic settings. Each setting requires at most twelve source inputs per trial. The example is mathematically exact and very sensitive to measurement errors. [The threshold study](Draft-R509/Threshold.md) gives an explicit case where a small change in source noise reverses the result of repeated sharpening.

## What an observer could still get wrong

Any fixed finite test admits a sufficiently large classical imitation. [The rival constructions](Draft-R509/Hidden.md) show how. Even perfect agreement on all comparison histories identifies only the structure accessible to those comparisons. It need not identify the physical carrier, its hidden degrees of freedom or how the records are encoded.

The [motion and composition paper](Draft-R509/Motion.md) constructs a trace law on record words, explains when a joint comparison lets product inputs generate entangled states and gives the form of reversible motion with further symmetry and continuity assumptions. The particular Hamiltonian, the interaction strengths, spacetime and gravity remain open. The conditions for living and experiencing observers have not been derived here.

The [separate calibration tests](Draft-R509/Score.md) start with a dimension-bounded quantum carrier and include [error bounds](Draft-R509/Robust.md) on the returned branches. There are 28 supporting Lean statements, two kernel comparisons, an altered-statement check and six synthetic replays. The central state-space reconstruction and the physical interpretations remain written proofs awaiting outside review. No laboratory data were taken.

**Next target.** Identify what makes the observed product structure and the bound on accessible distinctions unavoidable in a world of interacting records. The present test can recognize this structure and derive consequences from it. It leaves the reason for that structure open.
