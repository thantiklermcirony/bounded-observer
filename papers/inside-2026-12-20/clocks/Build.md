# Building the twelve-mode division

**20 December 2026 · A resource bound [D] · [Target table](Table.md) · [Circuit model](Gates.md)**

For the exact twelve targets, depth below nine is excluded. Finishing in nine layers would require very large amplification. Allowing more time and unconstrained amplification gives an explicit construction. The bounds concern linear canonical operations on the infinite strip. No vacuum preservation or laboratory realization is claimed.

## 1. A cost hidden by interpolation

Use the fixed units and sites of the strip. Suppose each two-site canonical matrix has Euclidean operator norm at most $B$. This norm quantifies gain in the specified quadratures. It supplies no spatial metric. Its inverse has the same norm by the symplectic inverse formula. Each layer consists of disjoint gates, hence

```math
\|E\|=\|S^{-1}\Pi S\|\le B^{2d}.
```

The same holds on a countable strip provided the gain bound is uniform. For a translation-invariant projection the norm bounds each continuous Fourier entry, including its even part. At depth nine, the even part of the endpoint entry has degree at most eleven in $x=\cos k$. Its value at $x=-1$ is fixed by interpolation on the twelve target nodes. With $\ell_j$ the Lagrange basis, [exact rational evaluation](waves.py) gives for **each** of the two entries

$$
\left|\sum_j\ell_j(-1) f_j\right|>10^{29},\qquad
\sum_j|\ell_j(-1)|<5.625\times 10^{37}.
$$

The first quantity is about $1.1652\times10^{29}$. The checker verifies that it exceeds $41^{18}$. So **at depth nine at least one gate must exceed gain 41**. Even allowing uniform absolute errors of $10^{-9}$ in the entries at the same nodes, the triangle inequality and exact comparison still force gain above 39. The ill-conditioning of extrapolation makes it inappropriate to attach this bound to an unknown optimizer. Perturbing the nodes or permitting larger entry errors could significantly weaken it.

## 2. An upper bound with no gain restriction

Give each site one extra oscillator, initially uncorrelated, to be returned exactly. A gate can be any linear canonical transformation on the modes at two neighbouring sites. The infinite-strip construction acts on local canonical observables by finite-range maps. It does not require a choice of a global Hilbert-space representation of all infinitely many oscillators.

Interpolate **each of the 32 entries of $U,Z$ separately** at degree eleven in $x$. Setting $x=(z+z^{-1})/2$ gives finite filters $c_j$ for $-11\le j\le11$ with $c_j=c_{-j}$. The identity $TQ^{\mathsf T}=I$ holds at every real wave number by the parametrization, including between samples. This construction makes no attempt to minimize the entropy between samples. It can give enormous gains there.

Replace each paired shear and swap in [the two-pass construction](Gates.md) by a filtered shear and swap between two neighbouring lines. A contribution at shift $j$ adds $c_j$ times the control position at $y-j$ to the target position at $y$. Subtract the transpose action on momenta. The contributions commute because controls and targets lie on distinct lines.

To shift a control line by one site, swap each physical mode with the auxiliary one site ahead. Swaps starting at even and odd sites use two layers. Swap physical and auxiliary modes within each site in one more layer. The physical line has shifted one step and the auxiliary line has shifted oppositely. Reversing direction implements the inverse. Visit offsets

$$
0\ \longrightarrow\ -11\ \longrightarrow\ +11\ \longrightarrow\ 0.
$$

Use each nonzero offset once for the corresponding shear. Apply the zero-offset coefficient last and combine that gate with the swap of the two physical lines. The control's conjugate momentum carries the transpose contributions back to the correct sites. Each auxiliary line returns unchanged. All disjoint pairs of lines at one stage can run in parallel.

The count is $44\cdot3+23=155$ layers per meeting, and $14\cdot155=2170$ layers in total. Thus for the specified table the interval for required depth is **9 through 2,170** in this model. Neither endpoint is known to be optimal. A bound on gain, a requirement of low energy outside the sampled band or a continuous family of target modes is a further constraint.

The [device check](device.py) recovers all 32 filters by rational interpolation, verifies every sample and tests the shifts, both quadratures, the swap and the return of the auxiliaries on even rings. The rings check the routing arithmetic. Their allowed momenta need not coincide with the target sample nodes.
