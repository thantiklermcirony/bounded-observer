# Why combining the two traces preserves every frequency

**R272 · Main inference result · Daniel John Murray**

[Guide](README.md) · [Pulse protocol](Port.md) · [Site reconstruction](Path.md) · [Sampling](Stability.md) · [Numerical fit](fit.py)

A fixed final filter can distort a time series, even reversing a measured sign. In the free path model there is a way to combine two **forward** experiments so that no physical mode of the endpoint can disappear.

## 1 · What is measured

Use the endpoint Majorana $X$, common deadline, initial state $\rho$, positive final effect $G$ in the initial frame, and blank weight $w_0>0$ in [Port](Port.md). The real cross term of two pulses against the blank is

```math
C(t,s)=\mathrm{Re}\,\mathrm{tr}(G X(t)X(s)\rho)/w_0.
```

Times here are integer indices in units of $\delta$. Fix center index $J$ and collect

```math
g_j=\frac{C(J+j,J)+C(J,J-j)}{2},\qquad 0\le j<L .
```

Choose $J=L$, deadline $2L$, and keep the state and the final effect fixed across the scan. At zero the known result is one. Only chronological pairs appear for positive $j$. A total of $2(L-1)$ nontrivial pulse timings is required. Each needs repeated interference measurements. One additional control readout basis per timing suffices for conditional frequencies.

## 2 · Protected real coefficients

The formal expression extends to signed $j$. The two anticommutators, at the upper and lower pair of times separately, give

$$
\frac{g_j+g_{-j}}2=f(j\delta).
$$

The finite bipartite path has energies symmetric about zero. Under $`\delta\|h\|<\pi`$ the $n$ distinct sampled roots $z_\alpha=e^{-i\delta E_\alpha}$ are closed under conjugation. The linear evolution of a single Majorana gives

$$
g_j=\sum_\alpha c_\alpha z_\alpha^j,\qquad
f(j\delta)=\sum_\alpha w_\alpha z_\alpha^j,
$$

where a zero coefficient is initially allowed in $g$. Reality pairs coefficients by complex conjugation. For the root one the coefficient is real. Thus the even part of $g$ has coefficients $`\mathrm{Re}\,c_\alpha`$. Uniqueness of a finite exponential sum on distinct roots gives

```math
\boxed{\mathrm{Re}\,c_\alpha=w_\alpha>0.}
```

The strict inequality follows because every eigenvector of a connected path has nonzero endpoint component. The unknown state and filter can affect the imaginary parts. They cannot remove a mode from this combined series. The first trace alone lacks this guarantee. In the exactly mixed shortcut in [Port §4](Port.md), a single contrast already gives the whole return.

## 3 · Invert without one step of backward propagation

For known size bound $N\ge n$ use $L\ge2N$. Form two $N$-square matrices $H_0=(g_{i+j})$, $H_1=(g_{i+j+1})$, starting indices at zero. The first has rank $n$. Its leading $n$-square block factors as a square Vandermonde times the nonzero coefficient diagonal times the transpose of that Vandermonde. The other block has an extra diagonal of roots. The generalized eigenvalues give all roots. Solve for $c_\alpha$, keep their real parts and use the [path inversion](Path.md).

This proof uses exact population traces. It removes the backward continuation in the [first protocol](Port.md) at the cost of more timing pairs. It makes the number of visible modes equal the actual path length in the model. In a general graph it gives only the dimension of the visible cyclic subspace if the corresponding spectral symmetry and endpoint conditions hold.

## 4 · Numerical implementation

The sampled [fit](fit.py) uses a taller data matrix with approximately half the samples per row. Estimate rank by counting singular values above $10\sqrt{L/M}$, for $M$ survivors per control basis. Reject rank zero, rank above the supplied bound or rank too large to shift the retained vectors. The column space in exact data is the span of the geometric sequences. Restricting them to all rows except the first instead of all except the last multiplies the columns by the roots. In another basis of this span the shift is similar to the diagonal of roots. Estimate its eigenvalues by least squares, use their phases, and solve the complex linear fit. Reject implausible moduli, failed frequency symmetry checks or nonpositive recovered weights. Normalize the weights and orthogonalize the energy powers.

The use of shifted signal subspaces is established in [Roy and Kailath's ESPRIT method](https://doi.org/10.1109/29.32276). The cutoff and rejection thresholds here are numerical choices, with no universal guarantee. The feature being tested is the two-order identity that protects the real coefficients despite an unknown common filter. See [all attempts and failure counts](fit.txt). This is an exploratory simulation. A rank estimate accepted by the code can be wrong.
