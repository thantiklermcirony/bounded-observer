# A phase sign can disappear below one part per billion

[Recovery](../Recovery/README.md) · [Lean](Blind.lean) · [Replay](check.py) · [Results](results.txt) · [Noise](../Robust/README.md)

The fastest clock can be a poor instrument for testing its own memory. The two ends of its binomial energy distribution each have probability $2^{-h}$. A return measurement depends very weakly on their relative phase.

Keep the [energy-label premise](../Recovery/README.md) and require a perfect yes probability at launch. Suppose the two orthogonal input states $(|0\rangle\pm|h\rangle)/\sqrt2$ have identical output states. Minimize the maximum absolute error in the return probability over the entire phase circle. At any depth $h\ge1$ with binomial weights, the answer is

$$
\boxed{4^{1-h}} .
$$

At depth 16 this is $`1/1\,073\,741\,824`$, about **0.931323 parts per billion**. This is an absolute probability difference. It gives no sample size by itself.

## Proof

Let $B=\Lambda(|0\rangle\langle h|)$. Erasing the sign gives $B+B^\dagger=0$. Sandwich this identity between the orthogonal output label projections for 0 and $h$ to obtain $B=0$.

Only this endpoint term and its adjoint could supply frequency $h$. The observed probability therefore has no such harmonic. The ideal probability $|\sum b_k z^k|^2$ has leading harmonic $`2d\mathrm{Re}\,z^h`$ with $d=b_0 b_h$. The squared-norm identity in the recovery theorem shows that with perfect launch the observed minus ideal probability is nonnegative. Write it as

```math
\Delta(z)=a+\sum_{j=1}^{h-1}\mathrm{Re}(c_j z^j)-2d\mathrm{Re}\,z^h .
```

Average over the $h$ roots of $z^h=1$. Each intermediate power averages to zero, so $a-2d\ge0$. Average next over the roots of $z^h=-1$. The mean is $a+2d\ge4d$. At least one point attains that much. This lower bound works for any positive weights.

For binomial weights, use the two tagged filters in the recovery theorem with $d_0=-1$, $d_h=1$ and all interior $d_k=0$. They route the two energies into opposite tags and erase their phase sign. The excess is $4^{-h}|z^h-1|^2$, whose maximum is exactly $4d$. This proves attainment.

## What changes the answer?

The [speed theorem](../../R89/Clock/README.md) fixes these small weights at the least energy range times duration for perfect arrival through $h$ stages. For equal weights on the same energies the same proof gives a larger minimum $4/(h+1)^2$. The equal-weight clock does not saturate the original speed theorem for $h>1$.

One could prepare the two endpoint superpositions directly and test if they remain distinguishable. That changes the input family and assumes control over their relative phase. With imperfect launch, the difference of the two grid averages still implies an absolute error at least $2d$ somewhere. Sharpness in that case is open. Using both grids requires both phase directions or an independent justification of conjugation symmetry. The counterexample hides the sign in both directions.

[Lean](Blind.lean) checks unit-root coefficient bounds, Fourier cancellation and the grid lower bound given the real expansion and nonnegative first grid. The channel reduction and attaining instrument are written proofs.
