# Bounded Observer · Measurement and observability

**R576 · 2 January 2027 · Daniel John Murray · Local evidence register**

[Current dynamics](../Draft-R576/README.md) · [Interactive five-spin model](Compass.html)

[**Try both experiments**](Turn.html) · [Conserved memory in both models](Hidden.md) · [Code](hidden.py) · [Results](hidden.txt)

The more stringent comparison keeps the same independent quantum bit in both walks. Even the complete list of frequencies at zero applied phase agrees. A 90° phase on the second mark at each tick separates them by **0% versus 75%** probability of return. This is the largest possible contrast at their common spectral gap within the calibrated family. Four complex return amplitudes, obtained with a phase reference over repeated trials, determine the unknown two-by-two unitary in that family.

## Why this belongs in the programme

Two different systems can leave the same record. This branch asks which extra measurement distinguishes them, what that measurement costs and which differences will remain invisible. Agent 3's Modular Geometry Engineering proposals motivated the comparison. A concrete outcome is the [four-copy discrimination problem](../Draft-R576/Observe.md). Work on cooling, communications and cosmology supplies additional examples and counterexamples. None is used as an assumption in the dimension or mass results.

## Start with the three-stop experiment

[**Move the two phases**](Turn.html) · [Proof](Turn.md) · [Independent implementation](turn.py) · [Checks](turn.txt) · [Binomial designs](power.py)

Two 24-state models agree on every permitted untwisted port observation and on the full first step from the specified launch. With a quarter turn on the second mark in each tick they disagree completely at the next observation. One predicts that the walker will always return. The other predicts that it will never return. Both give half at the intermediate control. Only one has a separate conserved qubit. This is a discrimination problem under specified access, not an identification of the universe's dynamics.

## The four-copy detector

Prepare a batch of four copies of the specified five-spin state. Hide the axes and signs. Score every batch, including ties, discarded preparations and early stops. The observer is given no training label on a held-out batch.

| Allowed information at strength 0.4 | Calculated success | Evidence |
|---|---:|---|
| Any three copies | 50.00% | [No information in the average states](../Draft-R576/Observe.md) |
| Four copies, fixed single-spin X readings with flags | 50.32% | [Pauli enumeration](../Draft-R576/observe.txt) |
| Four copies, any measurement separable across copies | 50.36% | [Analytical upper bound and attaining measurement](../Draft-R576/Observe.md) |
| Four copies, two fixed Bell measurements | 50.48% | [OpenQASM](../Draft-R576/pairs.qasm) · [Costs and noise](../Draft-R576/Pairs.md) |
| Four copies, optimal joint readout | 50.64% | [Conditional circuit and witness](../Draft-R576/Observe.md) · [Independent spectrum check](four.txt) |

The observations distinguish a relative orientation. The inputs are separable. The collective advantage belongs to how copies are measured. Confirm all ideal probabilities before noisy simulation. For the control, redraw axes and signs independently for each copy. Every strategy then returns to chance. An apparent advantage there indicates leakage, drift or an implementation error.

The analogous test in the main programme uses the phase of a return. [One finite system](../Draft-R576/Realize.md) passes the unmarked test through every tick yet separates at a chosen path twist after just two. [Another test](../Draft-R576/Mass.md) distinguishes two dynamics that share a site-return probability. This is a common research strategy across different mathematical models.

## What survived the checks

The proposed modular geometry studies suggested looking for differences that vanish at ordinary access. See [the five-spin example](Compass.html), [corner control](blind.py), [corner results](blind.txt), [joint measurement](four.py) and [spectrum](four.txt). The [gate test](Frame.md) also keeps a failed randomization argument and a restricted repair. [The next study](../Draft-R577/Collaboration.md) examines an independently implemented detector. These are analytical comparisons, scripts and simulations.

This public extract includes the measurement studies and their controls. It omits raw proposals, private reviews, and hardware runners. For cooling, communications and cosmological applications the proposed physical interpretation remains open. No proposal title or printed simulation success constitutes a physical observation.
