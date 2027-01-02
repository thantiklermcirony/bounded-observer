# R569 · Preparing, using and losing a reference

**Bounded Observer · 2 January 2027 · Local research edition**  
[Plain-language guide](../Where-we-stand-R569.md) · [Five-page paper](paper/Inside.pdf) · [R568](../Draft-R568/README.md) · [Replay](../R569-replay.txt) · [Hashes](SHA256SUMS.txt)

A matched pair let the R568 observer read two quantities with zero state-dependent noise on one preparation. Here we ask where that pair could come from, what else it can store and what becomes of the old record. The short answer is that the original reversible trips suffice **given coherent control, conjugate and one-sided routing, enough time and a supply of clean memory**. The old input moves into the controller. This is a conditional route to a reusable reference, not a source of free initialization.

## A route through the evidence

| Start here | Claim and limit | Finite evidence |
| --- | --- | --- |
| [Blank](Blank.md) | A contraction on traceless matrices permits transfer of any input into the controls. Nearly minimal output memory. Application to the five doors uses the expansion in Decay. | [Circuit](blank.py) · [Results](blank.txt) |
| [Stream](Stream.md) | A forward-only controller sees a fresh-register limit. A reversed ordering detects shared origin. Opening both registers permits near-capacity classical storage and returns the blank. | [Decoder](stream.py) · [Results](stream.txt) |
| [Horizon](Horizon.md) | Four prescribed pulses suffice for the leading storage rate via a growing-word argument. The simpler random-table route in Stream is independent of this proof. | [Enumeration](reduction.py) · [Results](reduction.txt) |
| [Decay](Decay.md) | The unobserved return channel has gap of order $q/\beta$ under the stated estimates. Direct pointer loss can precede loss of useful reference information. | [Graph checks](decay.py) · [Results](decay.txt) |
| [Mirror](Mirror.md) | Paired trips can recognize the matched vector. Preparing it from arbitrary input needs more access. | [Reflection](mirror.py) · [Results](mirror.txt) |
| [Synthesis](Synthesis.md) | Answer to the third reader. At fixed dimension and fixed moment order, coherent repeated loops improve the synthesis scale. Growing dimension needs a separate bound. | [Full moment test](synthesis.py) · [Results](synthesis.txt) |

## Two different ways to lose access

| Question | Result | Finite evidence |
| --- | --- | --- |
| [Two](Two.md) | Exact joint error with two specified hidden preparations. For equal slots and orthogonal unit tests it is asymptotic to $1/(2\sqrt{\pi n})$. | [Instrument](two.py) · [Results](two.txt) |
| [Labels](Labels.md) | Order $\sqrt n$ hidden cyclic labels on orthogonal sectors suffice and are necessary to recover the order of the system-only error in the spin example. | [Spin checks](labels.py) · [Results](labels.txt) |
| [Selection](Selection.md) | Extends the sharp order to the actual five-door observables under their conditional moment estimates, with independent trace carriers and calibrated sectors. | [Frame checks](selection.py) · [Results](selection.txt) |

A hidden preparation label is an input to these three notes. The physical distribution of hidden paths in Decay is a different problem. No equality of the two noise mechanisms has been assumed.

## The open stack and the web

| Question | Result | Finite evidence |
| --- | --- | --- |
| [Cut](Cut.md) | The midpoint of one open stack supplies independent mode occupations in a suitable basis. A site restriction and a calibrated split give different access to correlations. | [Slater checks](cut.py) · [Results](cut.txt) |
| [Orbit](Orbit.md) | The group-averaged occupation contrast characterizes positive classical rate per $q^2$ modes for the specified Gaussian states and allowed actions. One raw pulse creates macroscopic contrast at cost of order $D$. | [Quadrature](orbit.py) · [Results](orbit.txt) |
| [Layer](Layer.md) | Unequal times reveal order. The gap excludes a direct identification of this layer clock with the massless continuation for the stated insertions. | [Time checks](layer.py) · [Results](layer.txt) |
| [Join](Join.md) | The other reader's concern about positive weights gives a quantitative obstruction for independent loop factors. The R567 adjacency detector survives. Its tuned prize fails the specified permutation test. | [Exact counts](join.py) · [Results](join.txt) |

The pair in Stream has Hilbert dimension $q^2$. The site in Orbit has $4q^2$ fermion modes. The two capacity scales concern different physical resources. The calibrated midpoint complement is also distinct from an assumed clean routing controller.

## Formal and reproducible scope

[Inside.lean](Inside.lean) and its [axiom log](Inside-log.txt) cover 16 finite supporting statements. These include word displacement, invariant inputs, mixture costs, bounds given projection weights, a scalar variance decomposition, the Gram loss, one amplification plane, the deletion arithmetic given its charges, the positivity obstruction and a contrast bound. The full probability, operator, geometry, asymptotic and control arguments remain written proofs. The numerical examples are finite checks, with synthetic matrices or quadrature where stated. No experiment on the physical universe or independent referee verdict is claimed.

The [verifier](verify.py) checks all manifest entries. With Python assertions enabled run it in this directory. For the third command run from a compatible Mathlib project and pass the absolute path of this verifier.

~~~text
python -B verify.py --exact
python -B verify.py --strict
lake env python -B /path/to/Draft-R569/verify.py --strict --lean
~~~

The replay used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The exact option runs join and reduction. All other checks keep their assertions even without strict matching of floating text. The [paper source](paper/Inside.tex) uses the [figure](paper/Routes.pdf) made by [routes.py](paper/routes.py) with ReportLab 4.4.9. In the paper directory run the figure script and then pdflatex twice. Rebuild in a copy if preserving the supplied file hashes.

The archive retains R560–R568 unchanged. The open theoretical dependencies include the choice of ensemble, the source and upkeep of usable control and memory, a common physical time, spacetime dynamics, matter selection, and tests capable of distinguishing the candidate in nature.
