# R573 · Four bits and a ruler

**Daniel John Murray · 2 January 2027 · Research edition for independent review**  
[Seven-page paper](paper/Four-Bits-and-a-Ruler.pdf) · [Main proof](Four.md) · [Finite alternative](Gate.md) · [Formal results](Odds.lean) · [Reproduction](verify.py)

Two copies of a web have the same shape and different sizes. An observer can test how fluctuations depend on size using the outcomes of four comparisons. It need not be told which copy is larger. The new restriction is on an experiment within a specific model. The experiment allows a simple volume distortion to masquerade as a change of dimension. An independent calibration would matter at least as much as a large sample.

## What changed after R572

The [previous study](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/scales-2027-01-02/Draft-R572) derived a network law for the scale part of a flat periodic gravitational Hessian. Its proposed Gaussian reading requires a contour choice. This edition asks what an observer can reconstruct from that network.

| Question | Answer and limits | Reproduced checks |
|---|---|---|
| Can two binary devices test the power law? | [Four](Four.md) gives a four-comparison minimum for a directed mean, plus a six-bit check for cancellations. | [Two meshes and four controls](four.txt) · [Exact polynomial and probability checks](minimal.txt) |
| What happens with noise or finite sources? | [Floor](Floor.md) removes a common additive variance with a third size. [Terminals](Terminals.md) derives a Gaussian law from exact replacement of independent linear links. [Gate](Gate.md) changes the comparison to work with bounded sources. | [Common noise](floor.txt) · [Replacements](noise.txt) · [Five finite failures](finite.txt) · [Five exact repairs](gate.txt) |
| Can the observer recover a ruler? | [Metric](Metric.md) reconstructs a candidate periodic metric from difference variances with calibrated gain and labels. It includes a separate Voronoi test. | [Forward check](conformal.txt) · [Inverse and falsification](inverse.txt) |
| What if readings are limited? | [Stability](Stability.md) bounds errors in a controlled jump experiment. [Hidden](Hidden.md) recovers the period metric from one repeated site in a labeled long-wave limit. | [Precision](stability.txt) · [Sparse probes](hidden.txt) |
| What if the labels disappear? | [Topology](Topology.md) gives a triangle test. [Trace](Trace.md) counts the directions it loses to hidden paths on large covers. | [Lost labels](topology.txt) · [Hidden windings](trace_check.txt) |

The geometric input is deliberately explicit. The network itself needs no coordinates. Interpreting the result as dimension uses a homogeneous Euclidean Voronoi model and an independently additive volume instrument. A change of detector gain or a different constitutive law can reproduce the signal. No claim of empirical confirmation or unique physical dynamics is made.

## A separate route through the action and the measure

The following calculations explore the same exponent with different operations. A flat background has zero Regge action even though its Hessian can be informative. These phase experiments need a nonzero amplitude. They are not independent observations of the same sample.

| Argument | What it establishes | Check |
|---|---|---|
| [Shape information](Shapes.md) | Independent angle comparisons plus one scale reading give finite Fisher volume on a fixed complex connected by edge variables. Some deliberately chosen refinements are consistent. | [Exact ranks and examples](shapes.txt) |
| [Matched bit](Record.md) | Three averages give the ratio of two homogeneities without needing a shape catalogue, for a prescribed preparation law. | [Synthetic phase readings](paired.txt) |
| [Clock](Clock.md) | Fixed amplitude singles out one power for an exponential multiplier. A certain random amplitude can mimic it. | [Calibration and Fourier checks](stress.txt) |
| [Paired controls](Sweep.md) | Comparing matched sizes eliminates the assumed scale distribution. The error from within-pair drift is explicit. A threshold variant works with more general fluctuation laws. | [Finite scan](scan.txt) |

**Where the measure question stops.** The Fisher-volume construction is an alternative to a bare length density. A probability measure integrates any unit-modulus phase absolutely at fixed complexity. That fact alone says nothing about the real exponential of a positive action. Writing volume as a reference times the dilation to the power d gives a density per log dilation proportional to sech of half the log volume ratio. Its small and large dilation powers are d/2 and −d/2. Thus the mean volume is infinite. A growing real exponential diverges on any open positive-action shape patch for d greater than two.

In four dimensions a localized oscillatory integral near a clean flat critical manifold still pays one inverse power of dilation per nondegenerate normal. The large parameter is dilation squared and each normal supplies one inverse square root by stationary phase. The positive smooth shape density from [Shapes](Shapes.md) leaves this leading power unchanged on a compact interior patch with nonzero leading coefficient. The [R572 index](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/scales-2027-01-02/Draft-R572/Global.md) then gives one extra inverse power across a two-to-four change that adds one edge and keeps the vertex count. The new radial law is the same on each side. Finiteness therefore settles neither invariance under general changes of triangulation nor the weights of different complexes.

## Evidence and replay

[Odds.lean](Odds.lean) and the [axiom report](Odds-log.txt) contain 43 declarations. The namespaces cover the following pieces.

* **Odds** checks 23 results, including the real-line integral for an arbitrary continuous bounded response, its normalization, Fisher and comparison algebra and the ratio bound.
* **Sweep** checks nine results on integrability, the exact translation identity, paired differences, drift and finite weighted sums.
* **Race** checks eight results on odds, dimension equality, squared gaps and common noise cancellation.
* **Gate** checks three identities for the bounded-source designs.

The geometric proofs, probabilistic modeling, comparison lower bounds, Gaussian fixed-point argument and physical interpretation are written mathematics. The scripts include deterministic simulations and exact enumerations. The manuscript and code were prepared with AI assistance. No outside review is implied.

With Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 run from this directory.

```sh
python -B verify.py --strict
```

The verifier checks the [file manifest](SHA256SUMS.txt) and compares all 16 computational transcripts. Floating-point outputs may differ across environments. Omit the strict flag to report numerical differences while retaining assertions and exact transcript checks. The shared geometric routines are in [tables572.py](tables572.py) and [conformal.py](conformal.py). Each transcript has a same-named Python source.

For the full formal replay use Lean 4.37.0-rc2 and built Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e`. From that environment run

```sh
lake env python -B /path/to/Draft-R573/verify.py --strict --lean
```

The formal check promotes warnings to errors and requires the saved axiom transcript. [Paper source](paper/paper.py) uses ReportLab 4.4.9, Cambria and Calibri. Run it from an empty directory to rebuild the reading copy.
