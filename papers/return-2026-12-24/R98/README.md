# What must an observer remember?

**Daniel John Murray · Bounded Observer programme · R98 · 24 December 2026**  
Ongoing research · Local edition

[Explore the measured counts](Observed/index.html) · [Try two simulated observers](Demo/index.html) · [Read the combined theorem](Bridge/README.md) · [Reproduce the work](Checks.md) · [R97](../R97/README.md) · [R96](../R96/README.md) · [Search R57–R94](../R95/History/index.html)

**Can a description of the present tell us everything we need to predict the next observation?** That depends on where we draw the boundary. A qubit may sit in a resonator that still carries information about a recent measurement. Declaring the qubit to be the entire record makes a claim we can test.

We took a published experiment with 5,111,808 shots across 39 delays. In a comparison using 72 distinct circuits per delay, the qubit alone with fixed subsequent tests falls short at ten measured delays from **500 to 860 nanoseconds**. At 500 ns the root-mean-square error in the 72 underlying final probabilities is bounded below by **6.361 percentage points** under the stated sampling assumptions. Later inconclusive readings do not establish that all traces of memory have vanished.

[Rudinger and colleagues](https://arxiv.org/pdf/2103.03008#page=4) performed the experiment and already identified the short-delay problem. They studied residual photons in the resonator as a physical explanation. This retrospective reanalysis of [their data](https://doi.org/10.5281/zenodo.5146074) connects the programme's return law to a specific failed description and quantifies how much that description misses. Ordinary quantum mechanics accommodates a larger system and its environment.

## 1 · From one rule to a test with real counts

| Read in order | What it establishes |
|---|---|
| [Return law and the experimental boundary](Foundation/README.md) | A squared distance between operations follows from the return rule. Two-step factorization can hide noncommutation. The outcome interpretation and record size must be explicit. |
| [Hardware and original data](Hardware/README.md) | Which raw counts entered the tests, what can cancel and how the conclusion changes when statistical assumptions are weakened. |
| [The numerical certificate](Certificate/README.md) | A 500 ns matrix and a box of admissible errors. Every matrix in the box is incompatible with all normalized qubit descriptions of the specified type. |
| [One combined Lean theorem](Bridge/README.md) | From the original law with identity weight two, normalized histories and common later tests to exclusion of that box. No fitted gate matrices are required. |
| [Minimum prediction error](Residual/README.md) | A separate test gives simultaneous lower bounds for all 39 delays with at least 99.8% coverage for these tables, assuming independent shots within each delay. It needs at least five linear coordinates counting normalization where the test rejects, or a change in the fixed-test assumptions. |
| [What the first four delays predict](Memory/README.md) | A rotating state subject to a fading shift gives a signed contrast error of 0.01658 across the other 35 delays, versus 0.04361 for a direct exponential at the reported lifetime. Remembering the prefix improves the full score. The static benchmark wins on the long-delay block. |

The 500 ns formal certificate and the 39-delay statistical bound are distinct arguments. They reuse observations. They are not independent replications. The fitted forecast is exploratory and uses the published physical interpretation.

## 2 · Can a record reveal its own measuring scale?

A source can appear weak because the detector is insensitive. For a single register, even every possible relabeling can fail to distinguish those explanations. Interaction changes what can be learned. These results are deductions and simulated checks.

| Construction | Reach and cost |
|---|---|
| [Blind selector](Blind/README.md) | A one-parameter ambiguity survives. One can move noise to the other side of the switch while preserving every tested rate. Two faithful copies of the same classical tag offer a remedy. |
| [Reversible addition](Shift/README.md) | Six frequencies can recover a source and a detector from two independent three-valued records. A reused tag breaks the independence argument. |
| [Self-calibration through quantum interaction](Scale/README.md) | Independent inputs and local marginal readout can determine the physical inner product, including purity. The gate can itself be unknown. Reversibility and rank tests are essential. |
| [Remaining freedom](Orientation/README.md) | With the stated dimension bound, full rank, bracket and interaction conditions, the physical realization is determined up to a common unitary or antiunitary choice of basis. |

## 3 · Two changes to the proposed physical mechanism

* [Unequal routes](Routes/README.md) removes the assumption of equal weight on all 264 directed changed paths. Seven conditional frequencies suffice for the stated family and relative gains. Resolving the 264 weights themselves takes 268 readings generically. A faithful selector is still needed.
* [Separated banks](Locality/README.md) challenges the shared-excitation model. A restriction enforced instantaneously across spacelike separation conflicts with independent local access and no-signalling. Six readings on one bank still work with independent local mediators. This limits where the earlier Hamiltonian could apply.

## 4 · What remains

These results constrain the information that must reach a future test. They do not select the fundamental carrier of that information. The larger objective still requires a dynamics that accounts for observed particles and interactions, spacetime and gravity, cosmology and the emergence and experience of observers under a common set of inputs.

The sharpest next empirical question is whether a small additional physical record, such as a calibrated resonator variable, predicts the **whole** future table on an independent run. A prospective test should vary the preceding preparation and reset intervention separately, hold later pulses fixed, and freeze the forecasts before reading the new counts.

[Verification scope](Checks.md) · 19 new Lean statements · 11 calculation suites · two offline interactive displays. The numerical data table is included with [source credit and license](Hardware/README.md).

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
