# What does a record keep?

**Daniel John Murray · Bounded Observer programme · R100 · 24 December 2026**  
Working research · Ongoing · [Interactive figures](Explore/index.html) · [Verification](Checks.md) · [R99](../R99/README.md) · [Earlier programme index](../R95/History/index.html)

Imagine receiving the same weather warning twice. If two independent stations measured the storm, confidence can rise. If both screens display one station's report, the second screen adds no evidence. Neither two screens nor two identical numbers tell you which happened. You need to know how the record was made.

This edition asks when a measurement can be turned into a classical record without losing any prediction a later reader could make. It follows two routes, one from a finite quantum model to a physical resource bound, the other from real measurement histories to a proposed intervention. Both ask which distinctions survive a particular act of recording.

## The result to try first

[Move the controls](Explore/index.html). Two independent reports with the same 80% reliability, given equal prior odds and both saying plus, give 16 to 1 odds. Reading a second copy gives 4 to 1. Multiplication of weights, addition of log odds and the bounded bias formula agree. With a known second likelihood you can work backwards. You cannot recover missing evidence simply by changing coordinates.

There is a more consequential difference in the quantum model. A reader receives one meter now, a clue later and must predict the result of a third meter. A reader obliged to measure now can keep an unlimited classical notebook. The rules allow any measurement on that first qubit.

| Equipment and timing in the three-meter model | Best success unless marked as an example |
|---|---:|
| Clue alone | 68.000% |
| Measure now, retain the entire classical answer | **71.200%** |
| Wait, conserve additive charge, spend a two-level phase reference | 70.526% |
| Wait, spend three equally weighted levels and use simple axes, example | **71.360%** |
| Wait with freely chosen axes | **73.051%** |
| Wait and return any finite phase standard exactly for every sign, clue and outcome under additive charge | **68.000%** |

The comparison changes if charge can wrap around. When only even versus odd is conserved, a reusable two-level reference suffices for the unrestricted axes. This counterexample isolates the role of the conservation law. The scores above are deductions under the model. They have not been measured in these experiments.

## A second route from the laboratory

We reanalyzed **600,000 shots** in three layouts of [Google Quantum AI’s Sycamore repetition experiment](https://zenodo.org/records/11403595). At one recurring neighbourhood, site (9,3), the first two answers carry a dependence on the next two that a single classical bit with a common later readout cannot reproduce inside the stated pooled tolerances. **Three classical labels and one qubit can give exactly the same fitted tables.** The lower and upper bounds are checked by integer arithmetic. The inference concerns the table at one boundary. It does not locate the memory in hardware.

* [The archive study](Evidence/README.md) includes a reserved archive check in a third layout. The three-label fit survived with refitted input weights. A stronger attempt to transfer the conditional future frequencies failed. Simply copying one earlier table performed better.
* [A separate check inside fixed preparations](Matching/README.md) averages over every legal matching of three groups of shots. The residual persists over five partition sizes. A deliberately dependent control produces a misleadingly strong result, so the sampling assumptions matter.
* [An experiment to distinguish two descriptions](Game/README.md) asks the question after the record has been stored. Under full access, a classical label can be copied early without loss. A fully controllable isolated qubit compatible with the same rank residual must lose something in a specified game when measured early. For calibrated questions the constructed qubit models gain **1.21–1.41 percentage points** by waiting. The uniform lower bounds over compatible qubits are much smaller. The intervention has not been run. This is a different game from the three-meter example above.

The two descriptions are examples of why successful fits alone cannot identify the physical process. The [source archive, data transformations and attribution](Evidence/README.md) are included for checking.

## Follow the mathematics in order

| Section | What follows | Extra premises |
|---|---|---|
| [1 · Starting law](../R96/Origin/README.md) and [laboratory interface](../R98/Foundation/README.md) | A finite quantum representation and a squared Euclidean comparison of the matrices that represent trips. | The positivity postulate on returns at every finite multiplicity. Physical systems, accessible operations and preparation still need to be identified. |
| [2 · Chance](Chance/README.md) | A finite comparison argument fixes the 44 event weights of five tables with 76 addition identities. It also gives a precision bound. | Probability conservation, tagged-event invariance, coherent controls and transfers across equivalent implementations. |
| [3 · Selection](Select/README.md) | A future squared forecast selects a reading. Hidden common noise can defeat an inference about the original source. | An accessible future experiment and a choice of loss. |
| [4 · Minimum memory](Select/Decision.md) | An algebra of optimal binary decisions determines the exact memory cost. A classical record preserves all those decisions precisely under a commutation criterion. | Finite quantum channels with specified access and the stated class of payoffs. |
| [5 · Late clue](Delay/README.md) | Exact early and late scores for the model, with a [scoring program](Delay/score.py) allowing correlated meters in new trials. | A trusted qubit and common experimental settings, fixed later clue and no leaked information. |
| [6 · Equipment](Cost/README.md) | Three occupied charge levels are necessary and sufficient to beat even the unrestricted early score. | Additive charge conservation, aligned reference, free control within charge blocks, consumption permitted. |
| [7 · Exact return](Reuse/README.md) | For any two pure signal qubits, label probabilities achievable while returning the finite standard conditionally can be simulated by measuring charge and randomizing. | Continuous phase covariance with distinct charges, independence at input and exact conditional return. |
| [8 · Repeated use](Reference/README.md) | Sharp disturbance and repeated-use results for phase signs. Sixteen coherent examples of one sign and sixteen unrelated signs have different costs. | Explicit resource and memory rules for each task. |
| [9 · Clock and spectrum](Clock/README.md) | In a particular closed device four record statistics determine its spectrum up to origin and scale. An energy and time constraint can force an informative reading. | A specific Hamiltonian and two comparison loops. Rewiring a loop can favor a blind reading. |

The selection question was sharpened by sections 5–7 of the project's private working manuscript *From phase-sensitive dressed states to readable quantum records*. The results here are self-contained. That manuscript is separate. The mathematical literature behind each analysis is linked in its chapter. No priority or independent peer review is claimed.

## What this closes and what it leaves

Given a specified ensemble, physical access and a family of future decisions, we can answer **when one classical record suffices**, identify the minimum quantum memory in the idealized setting, and quantify a price for the equipment in explicit examples. Neither entropy nor perfect agreement by itself supplies that answer.

The next physical question is whether maintaining an observer's own record forces a particular family of comparisons or a particular dynamics. A model in which one circuit chooses an informative reading and a rewired one chooses a blind reading leaves that selection open. The starting law has not selected the actual Hamiltonian, matter content, interactions, gravity or cosmology. These results also leave the emergence of living observers and subjective experience open. They use ordinary quantum mechanics in the operational calculations. They supply no empirical preference for a complete theory of nature.

[Verification guide](Checks.md) · 30 new Lean statements with axiom reports · 10 computational replays · [Prior proof inventory](../R99/Checks.md)

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
