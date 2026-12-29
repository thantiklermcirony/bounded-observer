# R371 · What can distant clocks weigh?

**Daniel John Murray · Bounded Observer · Local research draft · 29 December 2026**

[Paper](Clocks.pdf) · [Energy cost](Price.md) · [Internal clock](Clock.md) · [Previous overview](../Where-we-stand-R370.md)

A static clock difference between two places depends on what changed and on how the surrounding material responds. In one example every first-order clock difference agrees for two models whose source changes differ by a factor of two. A calibrated local pulse distinguishes them. A separate theorem gives a way to estimate a source from a distant band and says exactly which physical bounds it needs.

## Three questions with different answers

| Question | Result | Evidence |
|---|---|---|
| Can a source be hidden by a prepared current? | In a model charging half the quadratic energy to each endpoint, some positive source can be hidden out to arbitrary distances at bounded cost precisely when the conductance walk is transient. For bounded charge, a real current cannot maintain the cancellation indefinitely. | [Variational proof](Price.md), [finite clock](Clock.md), [earlier challenge](../Draft-R365/Boundary.md) |
| Does joint equilibrium hide a change? | Testing the adjusted field against the source change gives at least the bare response. A particular interval can still show zero clock gradient. There is a sharp upper bound on the fraction of silent links in a path. | Pages 3 and 10–12 of [the paper](Clocks.pdf) |
| What lets a distant observer recover the source? | With a stable linear response and a uniform gap, finite-duration calibration and clock differences in a band suffice to the stated accuracy. The bound can be too large to be useful. Narrow-gap examples require particular care. | Pages 4–9 and 13–14 of [the paper](Clocks.pdf) |

The models share a question about local energy. They make different assumptions. The optimal flow in the first row is a prepared assignment. Its existence alone says nothing about which equilibrium a reciprocal system will select. The quantum clock in the first row implements its own local coupling. It is separate from the material chain in the second and third rows.

### How this follows R370

[The earlier paper](../Draft-R370/Boundary.pdf) reconstructed the available generator under explicit interface and genericity assumptions. Knowing the generator for equal clock rates still leaves open the interaction with unequal rates. R371 assumes specific local operators for that interaction. This study compares candidate extensions of the same uniform dynamics. The designed chains need not obey the earlier reconstruction theorem's genericity conditions.

### Scope of the proofs

| Lean module | Statements | Checked step |
|---|---:|---|
| [Capacity](Capacity.md) | 16 | Finite flow, cost and capacity bounds, including zero-test edges |
| [Reciprocal](Reciprocal.md) | 17 | Equilibrium inequalities and conversion of assumed approximation bounds to signal bounds |
| [Blind](Blind.md) | 15 | Pointwise and variational quarter-path solution, Poincaré estimate, stability and uniqueness |

Each note links its source and axiom report. The infinite-network duality, spectral response, finite-time locality argument, quantum realization and general sharp fraction are written mathematics awaiting independent review. All results concern specified models. The graph, stiffness, rate coupling, calibration and physical preparations are supplied. A theory of gravity would have to account for them, for dynamical geometry and for the observed matter sector.

### Computation guide

- [price.py](price.py) · [Results](price.txt). Exact rational checks on branching networks and high-precision checks of the small-budget formula and the endpoint on a ray.
- [clock.py](clock.py) · [Results](clock.txt). A pairwise qubit clock measures a signed local contribution. The full tree is evaluated by reducing to each clock and its incident edges. The sign counts are synthetic.
- [shell.py](shell.py) · [Results](shell.txt). Tests the path equations, both signatures, the calibration and the 24-trial decision bound. The large chains use the one-excitation reduction. The full matrices are checked through six edge qubits.
- [irregular.py](irregular.py) · [Results](irregular.txt). Tests complex interactions on 48 small weighted networks. Each stiffness is rescaled so the response ratio is 0.65. Numerical ground-state differences are compared with the spectral formula. The script checks a tighter truncation error using the known matrices and independently verifies the paper's analytic 100,000-link bound.
- [Editable source](Clocks.tex) · [Vector illustrations](draw.py). Copy these into an empty build directory, run `python draw.py` with ReportLab, then run `pdflatex -no-shell-escape Clocks.tex` twice. The distributed PDF is checked by digest. A rebuild can differ in metadata.

### Reproduce

Keep the sibling study folders in place for the cross-references. Use Python with assertions enabled. The reference run used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. The first command uses the standard library. The latter commands add the numerical checks and then strict Lean compilation.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean /path/to/formal
```

The [verifier](verify.py) checks file hashes, local Markdown links, declaration counts and saved axiom reports. The Lean option recompiles these three modules and checks their output using Lean 4.37.0-rc2 with warnings treated as errors and Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e in the [pinned project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal). Numerical output is compared as text and can depend on the numerical libraries.

AI-assisted research. The local calculations are reproducible checks of examples and hypotheses. No equipment was operated and no experimental counts were collected.
