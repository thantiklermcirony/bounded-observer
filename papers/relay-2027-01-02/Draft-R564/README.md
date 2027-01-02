# R564 · How many places survive?

**Bounded Observer · Local research edition · 2 January 2027**

[Main argument](Places.md) · [Sign test](Sign.md) · [Earlier three-record theorem](../Draft-R563/Threshold.md) · [The reader](../Draft-R563/Inside.md) · [Overview](../Where-we-stand-R564.md)

The same model that separates three records at a layer growth rate of 0.02 loses the separation for four or more. This is a prediction in a specified limit. The growth rate here is layers divided by the base-two logarithm of the ring coefficient. Below one eighth there is a size-independent ceiling on the number of limiting groups when taking the high-penalty limit first. Above that boundary a Fourier sign problem controls whether optimal positions approach a uniform distribution.

## Checks and limits

[Exact rational enclosures and partition checks](places.py) · [Results](places.txt) · [Matrix comparisons and numerical Fourier grids](fourier.py) · [Results](fourier.txt)

[Lean](Places.lean) verifies the counting inequality for positive group sizes at least one, the collapse and split implications, bounds for the three-versus-four reversal, the cell inequality and a scalar interpolation inequality. [Axiom report](Places-log.txt). The reduction from a matrix integral, the pair kernel and the continuum Fourier result on a two-dimensional slice are written mathematics, awaiting independent review. The finite grids leave the full continuum sign question open. No equilibrium simulation or physical measurement is claimed.

Keep the sibling Draft-R560 and Draft-R563 folders in the review archive. Run with assertions enabled. Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e produced the transcripts. The first command is standard-library only. For the last command use the matching Mathlib project.

~~~text
python -B verify.py --exact
python -B verify.py --strict
lake env python -B /absolute/path/to/Draft-R564/verify.py --strict --lean
~~~

Floating-point transcripts may differ on other systems. Omit the strict flag to compare them without rejecting last-digit changes. [Replay](../R564-replay.txt) · [Manifest](SHA256SUMS.txt). The previous [R563 replay](../R563-replay.txt) covers the reader, the three-color threshold and the separate audits.
