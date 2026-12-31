# NASA MXMCPy · Preserve every correction in a multilevel estimate

**Submitted for review · 1 January 2027 in Melbourne**

[Reported problem](https://github.com/nasa/MXMCPy/issues/9) · [Optimizer at the tested revision](https://github.com/nasa/MXMCPy/blob/5b5d0d74106f8701d951d00aa64a8b06d0dc8666/mxmc/optimizers/mlmc.py#L100-L161) · [Patch with five regression cases](https://github.com/nasa/MXMCPy/pull/11/files) · [Independent reproduction](reproduce.py) · [Additional checks](check_allocations.py)

The issue reporter, **BaranAzizoglu**, documented a biased estimate and suggested enforcing a minimum sample count. This contribution reproduces the result and implements a constrained allocation that preserves already feasible allocations. [Pull request #11](https://github.com/nasa/MXMCPy/pull/11) is open for review.

## Why this one

An inexpensive model supplies a starting estimate. Adjacent differences correct that estimate until it represents the most detailed model. The software can discard a difference that varies very little, even if that difference has a large mean. A record of its variance alone cannot establish that it contributes nothing.

In the reported synthetic case, the model means are 100, 95 and 85. The three required terms have means 5, 10 and 85. Averaging a sample with its sign reversal removes the random contributions exactly. This is a deterministic check of bias.

| Budget of 120 | Unchanged main | Patched |
|---|---:|---:|
| Samples by level | 7, 0, 26 | 7, 1, 26 |
| Actual cost | 110 | 113 |
| Paired estimate | 90 | 100 |
| Optimizer variance | 0.181319 | 0.181419 |
| Estimator variance | undefined | 0.181419 |
| Budgets missing a correction, 16 through 1000 | 761 of 985 | 0 of 985 |

This is evidence of a numerical error in a research library. There is no evidence here of an affected NASA mission or a particular published result.

## What changed

For each selected level the allocator must fund at least one draw. Each correction costs the sum of two adjacent model costs per draw. The cheapest model contributes its own cost at the coarsest level. If that minimum exceeds the budget the patch returns the package’s existing invalid result with zero cost and infinite variance. Automatic model selection can still consider a smaller set.

For a feasible budget, minimize the continuous objective $\sum_i V_i/n_i$ subject to $\sum_i c_i n_i\le B$ and $n_i\ge1$. With several outputs the existing optimizer uses the largest variance for each level. For free levels the stationary condition gives $n_i=\mu\sqrt{V_i/c_i}$. Fix any count below one at one, deduct those costs and recalculate the scale for the remaining levels. Raising an undersampled count to one can only lower the remaining scale, so fixed levels stay fixed. A zero-variance term gets one sample even when every term is constant. Round free counts down as in the existing optimizer. This may leave budget unused. It makes no claim of an exact integer optimum.

## Reproduce

Use Python 3.9 with the [project dependencies](https://github.com/nasa/MXMCPy/blob/5b5d0d74106f8701d951d00aa64a8b06d0dc8666/requirements.txt). The recorded runs used Python 3.9.25, NumPy 1.21.6 and SciPy 1.7.3. Put the checkout root on PYTHONPATH or install it in a dedicated environment.

1. Run `python -B reproduce.py` with the [original code](https://github.com/nasa/MXMCPy/tree/5b5d0d74106f8701d951d00aa64a8b06d0dc8666). A nonzero exit detects the missing correction.
2. Repeat with [the proposed revision](https://github.com/thantiklermcirony/MXMCPy/tree/6f90b310c3e7a61a30a909a3b2318515ae3a2409). The command should succeed.
3. Run `python -B check_allocations.py` with the proposed revision for 1,920 additional cases. Compare with [the three outputs](results.txt). The 629 previously feasible allocations in this check were preserved.

Five regression cases failed before the change and passed after. All 36 targeted tests passed. The full suite went from 434 to 439 passes with the same eight OutputProcessor covariance failures on Windows. Those failures are still unresolved.
