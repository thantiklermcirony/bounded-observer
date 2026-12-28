# How long can a small display sustain an accurate answer?

**R334 · Mathematical argument for review** · [Rational checks](rates.py) · [Output](rates.txt)

A device may store the answers to the first few questions and then forget the time. How large must it be if we insist that even a late answer be very accurate? The key is that each early state must pass a test that nearly all **later** states fail. A determinant counts how many such tests a small device can support. No backward command is required.

## The setting

Use the endpoint experiment of R334. Fix just one command, repeated without intermediate measurements or changing controls. Let $U$ be a unitary on a complex space of dimension $d$, $\rho$ a fixed density matrix, and $Q=I-E$ the effect for a wrong answer. Write

$$
q_j=\mathrm{Tr}(Q U^j\rho U^{-j}),\qquad \beta=q_0>0.
$$

Assume $q_j\le\varepsilon+C r^j$ for $1\le j\le T$, where $`0<r<1`$. In the angular example $r=q^{-1/2}$ and $C=2\sqrt3/\pi$. One can take $\beta\ge 1/2$ whenever $\varepsilon\le1/6$ by launch accuracy. A choice of the least likely initial label gives $\beta\ge2/3$ for at least one command regardless of accuracy.

## A finite bound requiring only forward observations

Choose positive integers $L,k,N$ with $(N-1)L\le T$. Define

$$
S_k=\sum_{j=1}^{N-1}(q_{jL}/\beta)^k,\qquad D_k=\binom{d+k-1}{k}.
$$

Then

$$
\boxed{\quad N\log\left(1+\frac1{1+S_k}\right)
\le D_k\log\left(1+\frac{N}{\beta^kD_k}\right).\quad}
$$

Any upper bound for $S_k$ and lower bound for $\beta$ gives a valid necessary test. The result also works for profiles with no exponential envelope.

**Mixed states.** Regard $\sqrt\rho$ as a unit vector in the Hilbert space of matrices with trace inner product. All vectors $x_i=U^{iL}\sqrt\rho$ belong to the span of $P\sqrt\rho$ for spectral projections $P$ of $U$. That span has dimension at most $d$, even when the matrix space itself has dimension $d^2$. Put $y_i=U^{iL}Q\sqrt\rho/\sqrt\beta$ and project these witnesses orthogonally onto that span. Their norms are at most one since $Q^2\le Q$. They obey

$$
|\langle y_i,x_i\rangle|^2=\beta,\qquad
|\langle y_i,x_j\rangle|^2\le q_{(j-i)L}\quad(j>i).
$$

The second inequality follows by splitting $Q$ into two square roots inside the trace and using Cauchy–Schwarz. The witnesses are a mathematical device. The observer need never implement their projections.

**Count the tests backwards.** Set $X_i=x_i^{\otimes k}$, $Y_i=y_i^{\otimes k}$ in a symmetric tensor space of dimension at most $D_k$. Starting from the identity, add the operators $`\lambda X_iX_i^*`$ in **decreasing** index order, with $\lambda=\beta^{-k}$. Immediately before adding index $i$, the positive matrix is

```math
A_i=I+\lambda\sum_{j>i}X_jX_j^*.
```

The determinant increases by a factor $1+\lambda\langle X_i,A_i^{-1}X_i\rangle$ by the rank-one determinant identity. Cauchy–Schwarz applied to $A_i^{1/2}Y_i$ and $A_i^{-1/2}X_i$ bounds this factor below by

$$
1+\frac{\lambda|\langle Y_i,X_i\rangle|^2}{\langle Y_i,A_iY_i\rangle}
\ \ge\ 1+\frac1{1+S_k}.
$$

Multiply all factors. Pad to $D_k$ dimensions with identity blocks if needed. The final trace is $D_k+\lambda N$, so the arithmetic–geometric mean bound on the eigenvalues gives the stated inequality.

## What accuracy buys by a deadline

For $\beta\ge1/2$ choose a fixed stride with $r^L\le1/2$ and $Cr^L\le1/8$. Let $M=1+\lfloor T/L\rfloor$. Whenever $N\le M$ and $(N-1)(4\varepsilon)^k\le1$,

$$
S_k\le (N-1)(4\varepsilon)^k+\sum_{j=1}^{N-1}(4Cr^{jL})^k\le2.
$$

Indeed the second sum is bounded by $\sum_{j\ge1}2^{-jk}$. Thus $D_k>N/(16k)$. Otherwise, since $x\log(1+a/x)$ increases in $x>0$, the upper side of the boxed inequality is at most

```math
\frac N{16k}\log(1+16k\,2^k)
\le\frac N{16}\log33 < N\log(4/3).
```

The middle step uses $`1+16k\,2^k\le33^k`$. Equality holds at $k=1$ and the left side grows by a factor of at most four per step.

* With $k=1$ and $\varepsilon=0$ this gives linear growth in the whole deadline.
* With $k=1$ and $\varepsilon>0$ take $N=\min(M,1+\lfloor1/(4\varepsilon)\rfloor)$. **The linear lower bound persists through a time proportional to the reciprocal error.** A diagonal-dominance argument with exponentially growing weights would lose this scale.
* For $0<\varepsilon\le1/512$ set $b=\lfloor1/(4\varepsilon)\rfloor\ge128$. If $M\ge b$, take $k=\lfloor\log_b M\rfloor$ and $N=b^k$. Using $\binom{d+k-1}{k}\le(e(d+k-1)/k)^k$ gives

$$
d>1+k\left(\frac{b}{e(16k)^{1/k}}-1\right)\ge1+\frac{kb}{32e}.
$$

Here $(16k)^{1/k}\le16$ and $b\ge32e$. Thus at very long horizons the bound grows as at least a constant times $\log M/(\varepsilon\log(1/\varepsilon))$. It multiplies a duration factor by a precision factor. It is stronger than taking the larger of independent accuracy and deadline bounds.

For a fixed tolerance below two thirds, the phase argument in R334 still applies. The small-error restrictions above are sufficient for these explicit joint estimates.

## If opposite times really are accessible

For $A_{ij}=\langle y_i,x_j\rangle$, the trace squared is $N^2\beta$ and rank is at most $d$. Cauchy–Schwarz on singular values gives

$$
d\ge\frac{N^2\beta}{N\beta+\sum_{j=1}^{N-1}(N-j)(q_{jL}+q_{-jL})}.
$$

This is a direct Welch-type bound. It assumes both tails are small to give a useful accuracy estimate. Applying $U^{-1}$ may have a completely different target. Even a real cyclic shift with a coordinate measurement can give $q_1=1/98$ and $q_{-1}=16/98$. The forward determinant bound avoids this assumption.

## A smaller approximate construction

The upper construction in R334 also admits a sharper dependence on precision. For the angular target let $\delta_j=1-p_j$ and $S=C/(1-r)$, so $\sum_{j\ge0}\delta_j\le S$. Take the same cutoff $K\ge1$ with $\delta_{K+1}\le\varepsilon/2$. Set

```math
\eta=\min\left\{\frac1{4K},\sqrt{\frac{\varepsilon}{8S}}\right\},
\qquad D=\lceil4\eta^{-2}\log(8T)\rceil.
```

For $T>K$ use the same random-phase existence argument and fix orbit vectors $x_t$ with pairwise overlaps at most $\eta$. Orthogonalise the first $K+1$ vectors. For $j\le K$ let $P_j$ project on the vectors strictly preceding $x_j$ and let $e_j$ be its normalised residual. For $t>j$, the earlier Gram inverse has norm at most two. Consequently $`\|P_j x_t\|^2,\|P_j x_j\|^2\le2j\eta^2`$ and

$$
|\langle e_j,x_t\rangle|\le\frac{\eta+2j\eta^2}{\sqrt{1-2j\eta^2}}\le2\eta.
$$

The important saving is to charge each earlier component its own remaining probability $\delta_j$. At an early time $t\le K$ the outcome distribution assigned to $e_t$ is exactly the target. For $`j<t`$ each coordinate of the earlier distribution differs from that target by at most $\delta_j$ by monotonicity. The error is thus at most $4\eta^2 S$. At late times, compare the whole distribution first to certainty for this command and then to the target. The error is at most $4\eta^2S+\delta_t\le\varepsilon$.

Choose $K=O_q(1+\log(1/\varepsilon))$ from the exponential envelope. Since $\varepsilon K^2$ stays bounded for small $\varepsilon$, the upper bound on dimension is $O_q(\log(8T)/\varepsilon)$, or the shorter exact table when that is smaller. The same single-command construction works in each of the original three sectors sharing a launch vector.

**Scope.** The resulting upper and lower bounds agree to within a factor of order $\log(1/\varepsilon)$ in the joint small-error, long-horizon regime. The exact joint optimum remains open. The endpoint tests neither determine a physical Hamiltonian nor require a memory of every late time. The accompanying script checks 224 cyclic examples in rational arithmetic, including asymmetric tails. These test the determinant argument independently of the angular target. The proof is on paper.
