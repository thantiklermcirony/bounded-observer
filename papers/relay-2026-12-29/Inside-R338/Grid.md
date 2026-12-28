# If the underlying law is periodic instead of affine

**Bounded Observer · R338 · A finite extension and its limit**

[Guide](README.md) · [Return test](Return.md) · [Numerical audit](grid.py) · [Output](grid.txt)

A periodic frequency matrix is generally nonlinear in the angle. The ten-setting theorem for affine dependence would be the wrong calibration. There is a replacement if we know the range of the law.

## Two probabilities per setting suffice with a range bound

Suppose the accessible Hermitian family is

$$
H(\theta)=\sum_{|k_i|\le L_i} H_k e^{i k\cdot\theta},\quad H_{-k}=H_k^\dagger .
$$

These may be Bloch momenta or actual boundary phases. The cuts must be physically accessible. The family must be defined on a fixed space in a common basis with the stated degree, even if measured in other bases. A projection onto an angle-dependent band can invalidate this promise.

Use $4L_i+1$ equispaced angles along axis $i$, on the product grid, with the width bound from [Return](Return.md). The centered square is scalar everywhere exactly when the two-wait tests pass at every grid point. In that case the measured values $q$ on the grid recover the centered squared dispersion everywhere.

**Proof.** Centering $H$ gives $K$ of the same degree. Both $q=\mathrm{Tr}(K^2)/D$ and $F=K^2-qI$ have degrees at most $2L_i$. All frequencies in that box are distinct modulo the respective grid lengths. Discrete Fourier inversion recovers every coefficient of $q$ and proves all coefficients of $F$ vanish if their grid values do. The return probabilities themselves need not be band limited. Only their exact equality and the inferred squared frequency are used.

With $M$ grid points and normalized Hilbert–Schmidt norm, Parseval gives an error bound even without measuring any eigenvectors,

```math
\sup_\theta\|F(\theta)\|_2\le\sqrt{M}\left(\frac1M\sum_{\rm grid}\|F\|_2^2\right)^{1/2}.
```

Apply Cauchy–Schwarz to the sum of $M$ Fourier matrices and then Parseval. The [centered estimate](Return.md) bounds each summand from two measured probabilities. No claim of optimal constants or minimum grid size is made.

At a zero of $q$, the centered matrix vanishes by Hermiticity. Along a small displacement $h\xi$ the leading square law is $(\partial_\xi K)^2=\frac12\xi^t(\nabla^2q)\xi I$. Hence the quadratic form for the local cone can be reconstructed from the periodic data. At a positive minimum this conclusion about the derivative alone generally fails because the second derivative of the matrix contributes.

## Why the range promise cannot be deleted

For any finite list of angles $\theta^{(j)}$ in positive dimension, the product

$$
f(\theta)=\prod_j\sum_i(1-\cos(\theta_i-\theta_i^{(j)}))
$$

vanishes on the list and is positive elsewhere on the torus. Compare $Z\otimes I$ with $Z\otimes I+\epsilon f I\otimes Z$, using Pauli $Z$. They match every tested matrix and every waiting time there. Away from the list the second centered square has a nonzero term $2\epsilon f Z\otimes Z$ for $\epsilon\ne0$. The added amplitude can be arbitrarily small while remaining nonzero and the energy width bounded. This is the periodic counterpart to the hidden nonlinear control. A finite range for each candidate separately is insufficient. What matters for exact certification is a **known common bound** or another restriction on the family.

## Known smoothness still buys an approximate conclusion

Assume $`\|K(\theta)\|_{\rm op}\le B`$ and that $K$ is Lipschitz with known constant $L$ in specified control units. A mesh with covering radius $h$ then gives

```math
\sup_\theta\|F(\theta)\|_2\le\max_{\rm mesh}\|F\|_2+2BLh.
```

Expand the difference of the squares as two products and use that removing the trace is an orthogonal projection in the normalized Hilbert–Schmidt norm. This controls the square on the whole domain, not its derivatives. Small fast ripples can still matter at a crossing. Range, differentiability bounds and the physical ability to couple to the unseen paths are different resources.
