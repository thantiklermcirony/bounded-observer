[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Rates/Finite.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The exact finite optimization

[Definition of the test](README.md) · [Algorithm](../../../../papers/records-2026-12-25/Inside-R118/Rates/optimize.py) · [Numerical replay](../../../../papers/records-2026-12-25/Inside-R118/Rates/optimize.txt)

Use [the repeated-sign example](Copies.md) with $N$ signals and clock width $M$ in unit gaps, and require exact return of the negative input. We can optimize over **every** finite clock and conserving dilation in this task by a semidefinite program. The following gives the equivalence, two small closed cases and one exact family.

## 1. Gram matrices

The clock may use the unit ladder $0,\ldots,M$ by the residue argument. Let $r_j$ be its initial probabilities, free nonnegative variables summing to one. The negative input returns as a product with a waste vector $v$. Energy conservation fixes $`\|v_e\|^2=r_e`$ by cancellation. Work on one signal vector per occupied energy and two label coordinates with $\alpha=(1,0)$, $\beta=(\lambda,\sqrt{1-\lambda^2})$.

This restriction loses no optimum. For any extra output component orthogonal to the selected signal vector within energy $i$, move its amplitudes isometrically into that selected vector with label $\alpha$ and an extra orthogonal waste subspace tagged by $i$ and the removed component. This keeps every sector norm and cross term with the remote output. The moved terms previously had zero target projection and cannot reduce its norm now. The same operation handles unused label coordinates. Total energy is unchanged.

Let $u_{e,i,b}$ be the unknown near output waste vector at waste energy $e$, signal energy $i$ and label $b=0,1$. For each $e=-N,\ldots,M+N$ use a positive semidefinite Gram matrix of $v_e$ and all $u_{e,i,b}$. The origin allows a fixed stationary offset to realize apparent negative indices. Vectors with $e+i$ outside $[0,N+M]$ are zero. At each total energy $n$, impose

```math
 \sum_{i,b}\|u_{n-i,i,b}\|^2=\sum_i p_i r_{n-i},\qquad
 \sum_i(-1)^i\sqrt{p_i}\langle v_{n-i}|u_{n-i,i,0}\rangle
       =\sum_i(-1)^i p_i r_{n-i}.
```

Maximize

```math
       \sum_e \left\|\sum_{i,b}\sqrt{p_i}\,\beta_b\,u_{e,i,b}\right\|^2 .
```

All expressions are linear in the Gram entries. Taking real parts preserves positivity and all needed equalities since the data are real. Conversely any feasible matrices give vectors with precisely the required input and output Gram matrices at each total energy. Isometric extension within each sector supplies a conserving dilation. This proves equivalence. At a sector with only one possible incident signal energy the two inputs are parallel and the near vectors are forced by the remote ones. The code eliminates these dependencies before solving.

The [27 numerical checks](../../../../papers/records-2026-12-25/Inside-R118/Rates/optimize.txt) compare solver outputs with the separate polynomial floor and binomial construction. They include a constraint residual check. The decimal answers themselves are numerical estimates. The equivalence proof does not depend on solver accuracy.

## 2. One signal and three clock energies

Take $N=1,M=2,\lambda=0$. The objective and feasible set are invariant under reversing the ladder and signal energies, since the negative sign vector then only acquires a common minus sign. Convex averaging permits $r=(a,b,a)$, $2a+b=1$. In every total energy the part of the near vector parallel to the remote one has label $\alpha$, orthogonal to the target label. The total remaining squared norm is
$$
             \sum_n \frac{2r_{n-1} r_n}{r_{n-1}+r_n}
                   =\frac{4ab}{a+b}=\frac{4b(1-b)}{1+b}.
$$
Zero denominators contribute zero. The two nonzero contributions are equal at energies 1 and 2. Align their perpendicular parts with the corresponding target components using one common waste energy 1. This attains the norm bound. The maximum is $12-8\sqrt2$ at $b=\sqrt2-1$ by completing the square. Thus the least error is $8\sqrt2-11=0.3137084989\ldots$. [Lean](../../../../papers/records-2026-12-25/Inside-R118/Bridge.lean) checks the square identity. The product-overlap error bound from the simple binomial construction is 0.5 here. For clarity, with the binomial weights $(1,2,1)/4$ and the simple sector rotation the near projection has waste amplitudes $(\sqrt{2}/6,2/3,\sqrt{2}/6)$ in energy order. Its squared norm is $5/9$, so the signal-only error is $4/9$. Requiring that same clock state as well gives the stricter joint error $1/2$. Optimizing the operation at these fixed weights already brings signal error down to $1/3$. Optimizing both weights and operation gives $8\sqrt2-11$.

## 3. One clock gap and any number of signals

Take $M=1$ and arbitrary $N\ge1$, $0\le\lambda<1$. In this case the binomial clock with equal weights and the [one-sided rotation](README.md) are exactly optimal, even when the final clock can change.

Reflect all signal and clock energies and average the two Gram solutions as above. The negative input acquires the common phase $(-1)^N$, absorbed into its restored signal. The near target is unchanged under reflection. Choose a maximizing symmetric solution, so $r_0=r_1=1/2$. Project its near output onto $G\beta$ to get a waste vector and normalize that vector to $\eta$. We may take nonzero fidelity since the displayed construction already gives it. Write $`d_e=\|\eta_e\|^2`$ and $h_e=\langle v_e|\eta_e\rangle$. These quantities inherit the symmetry, because the unnormalized projected inner products and squared norms are linear in the Gram entries. Thus $h_0=h_1=b/2$ real, $|b|\le1$, with all other $h_e=0$.

Let $w_n=2^{-(N+1)}\binom{N+1}n$, $x_n=|1-2n/(N+1)|$, and $`v'_n=(P*d)_n`$. The target product has mass $`v'_n`$ in sector $n$. Its cross term with the remote vector is $\lambda b$ times the original cross term. Separating the remote direction and applying Cauchy–Schwarz on the complement gives

```math
 \sqrt F\le\sum_{n=0}^{N+1} w_n
 \left[\lambda b x_n^2+\sqrt{1-x_n^2}
                 \sqrt{v'_n/w_n-\lambda^2 b^2 x_n^2}\right].
```

For fixed $b$ take the concave tangent in $`v'_n`$ at $w_n$. Twice its slope is
$$
 D_n=\sqrt{(1-x_n^2)/(1-\lambda^2 b^2 x_n^2)} .
$$
Extend $D_n$ by zero outside the interval. It is symmetric and increases toward the middle. Its expectation under an integer translate of the fair $N$-bit binomial is largest at shifts 0 and 1. To verify this, decompose $D$ into nonnegative layers of nested central intervals. For each interval, sliding the symmetric unimodal binomial one step away from either central placement loses a boundary weight at least as large as the one gained. Since $v'$ is a mixture of translates, $`\sum D_n(v'_n-w_n)\le0`$. Thus the right side cannot improve on $v'=w$ for that $b$.

With $v'=w$ it increases with $b$ up to 1. Indeed for $z=\lambda b$, differentiation of $z x^2+\sqrt{(1-x^2)(1-z^2 x^2)}$ gives $x^2[1-z\sqrt{(1-x^2)/(1-z^2 x^2)}]\ge0$ for $|z|<1$. The upper bound at $b=1$ is exactly the attained joint overlap from the sector rotation. This proves the equality at finite $N$.
