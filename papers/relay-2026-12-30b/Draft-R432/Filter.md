# A finite-time test of an entire active law

**Daniel John Murray · Bounded Observer R432 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Numerical experiment](filter.py) · [Results](filter.txt) · [Previous derivative test](../Draft-R431/README.md)

A clock that returns just a list of sampling times can miss arbitrarily fast motion. A clock that draws delays from specified distributions is different. In a finite, static unitary model one can test **all later active motion** with a single bounded random score, using correlations between one spin and at most two spins for a proposed pair law. The score may have either sign in one trial. Its exact expectation is nonnegative. The measurement design can be expensive.

## 1. The claim

Use normalized trace $\tau$, $`\|M\|_2^2=\tau(M^\dagger M)`$, an identified system of $n$ qubits and an arbitrary finite spectator. The actual generator $H$ is any Hermitian matrix on both systems. Write $\alpha_t(A)=e^{itH}Ae^{-itH}$ and $LA=i[H,A]$. The proposed generator $K$ is fixed in advance on the qubits and implicitly tensored with spectator identity. Denote its evolution by $\beta_t$. Test each of the $3n$ single-site Pauli matrices $A$, with
$$
 B_A=i[K,A],\qquad f_{AD}(t)=\tau(D\alpha_t(A)).
$$
The apparatus can prepare the normalized trace response, including the spectator, and use calibrated positive delays distributed on $[0,h]$, $h>0$. A trial for a Pauli product $D$ can prepare the state proportional to $I+D$ and measure $A$ after the delay. This uses $\tau(\alpha_t(A))=0$. The same correlation can be read with the corresponding signed two-time trace protocol. Here the word input in a response refers to the operator being evolved. The preparation in this forward-time implementation can involve two spins.

**Theorem.** There is a score $Q$ depending only on weighted averages of $f_{AA}$ and $f_{AD}$ for the Pauli strings $D$ appearing in $B_A$, and known constants, with these properties.

* $Q\ge0$, with $Q=0$ if and only if $H=K+I\otimes H_s$ for some Hermitian spectator generator $H_s$.
* For every time $T$ and every pair of active operator-norm contractions, the normalized trace response error is at most $C(K,h)(1+|T|/h)\sqrt Q$ with an explicit constant below. The estimate uses neither a bound on the actual frequencies nor a bound on the size of the unseen system.
* A proposal containing only one- and two-spin terms uses only singleton returns and one-site to at most two-site signed responses. The actual generator need not obey this restriction. The score can be estimated by pooling the outcomes. This does not imply one measurement setting, one trial or a small sample size.

## 2. Make a time average reproduce the proposal

Choose a real $C^1$ weight $w$ on $[0,h]$, zero at both ends, with

```math
 \int_0^h w(t)\,e^{i\omega t}\,dt=1
```

at zero and all energy differences of $K$. Only differences present in the proposed singleton evolutions are needed. One explicit construction takes the list $p(t)$ consisting of $1$ and the sine and cosine for each **distinct positive** required frequency. For $b(t)=t(h-t)$ form

```math
 M=\int_0^h b(t)\,p(t)p(t)^\top\,dt,\qquad
 w(t)=b(t)\,p(t)^\top M^{-1}p(0).
```

Any nonzero linear combination of the entries is nonzero somewhere inside the interval. This follows by writing the sines and cosines as exponentials and differentiating at an interior point to obtain a Vandermonde matrix with distinct frequencies. Thus $M$ is positive definite for every $h>0$. Its numerical condition can be poor. The weight can change sign. Its positive and negative parts can be sampled separately.

Set

```math
 S_A=\int_0^h w(t)\alpha_t(A)\,dt,\qquad
 D_A=-\int_0^h w'(t)\alpha_t(A)\,dt=L S_A.
```

The equality is integration by parts. If the model is right, $S_A=A$ by spectral expansion and $D_A=B_A$. Form the nonnegative score

```math
 a^2=\sum_A\|S_A-A\|_2^2,\qquad
 b^2=\sum_A\|D_A-B_A\|_2^2,\qquad Q=a^2+h^2 b^2 .
```

Here $b$ without an argument is an error norm. If $Q=0$, then $LA=L S_A=B_A$ for all singleton Pauli matrices. Their algebra contains every active matrix. Commutation with all of them forces $H-K$ to be spectator only. This proves the exact claim.

## 3. What to measure

Write $\iint$ for integration over $[0,h]^2$. Trace invariance gives $\tau(\alpha_t(A)\alpha_s(A))=f_{AA}(|t-s|)$. In particular no negative waiting time or simultaneous pair of evolutions is needed. With $B_A=\sum_D c_{AD} D$ in the Pauli basis,

```math
\begin{aligned}
 Q=\sum_A\Big[ &1+h^2\|B_A\|_2^2
 -2\int_0^h w(t) f_{AA}(t)\,dt\\
 &+\iint \big(w(t)w(s)+h^2w'(t)w'(s)\big) f_{AA}(|t-s|)\,dt\,ds\\
 &+2h^2\sum_D c_{AD}\int_0^h w'(t) f_{AD}(t)\,dt\Big].
\end{aligned}
```

Include cross-axis singleton responses when the proposal has local fields. For example $Z$ and $-Z$ have identical Pauli self-returns, yet give opposite signed rotations. Omitting those settings loses the test.

For a simple bounded estimator let $u=\int|w|$, $v=\int|w'|$. Draw one nonconstant term in the sum with probability proportional to its absolute coefficient mass, separating the two double integrals. Draw each time from $|w|/u$ or $|w'|/v$ as indicated. For a double integral draw two independent times, then wait their absolute difference once. Multiply the signed observation in $[-1,1]$ by the signs of the weights and coefficients and by
$$
 \Lambda=3n(2u+u^2+h^2v^2)+2h^2v\sum_{A,D}|c_{AD}|.
$$
Add the known constants. This random variable has expectation $Q$ and range of length at most $2\Lambda$. With $N$ independent trials, the true score lies below the estimate plus $\Lambda\sqrt{2\log(1/\eta)/N}$ with probability at least $1-\eta$ by the one-sided bounded-variable inequality. Add a separate margin for implementation or calibration bias. The candidate and protocol must be fixed before validation. Extremely large $\Lambda$ can make a correct theorem impractical.

## 4. From single spins to the entire active system

The following argument uses a mathematical copy of the active system, indicated by primes. No second register is needed in the experiment. On the enlarged system use normalized trace and define
$$
 R=\sum_{i=1}^n W_i=\frac n2 I+\frac12\sum_A A\otimes A',\qquad
 \widetilde R=\frac n2 I+\frac12\sum_A S_A\otimes A',
$$
where $W_i$ swaps the corresponding two qubits. The displayed Pauli expansion follows by acting on the four basis states. The $W_i$ are commuting Hermitian involutions. Set $g=\pi/2$ and $F(X)=\exp(ig(X-nI))$. On eigenvalues $\pm1$ of a swap, $\exp(ig(W_i-I))=W_i$. Hence $F(R)=W=\prod_i W_i$ is the full active swap. It commutes with $K+K'$.

Use $\mathcal L_J X=i[J,X]$, $\kappa=\mathrm{diam}(K)$ and $`M=\|\mathcal L_{K+K'}R\|_{\rm op}`$. Orthogonality on the copy gives

```math
 \|\widetilde R-R\|_2=a/2,\qquad
 \|\mathcal L_{H+K'}\widetilde R-\mathcal L_{K+K'}R\|_2\le(b+\kappa a)/2.
```

Indeed the contribution on the original system is one half the sum of $(D_A-B_A)\otimes A'$. The commutator with $K'$ on the difference costs at most its spectral diameter times the difference norm, by centering the spectrum.

For Hermitian $X$, set $V_s(X)=\exp(isg(X-nI))$. Duhamel gives $`\|V_s(X)-V_s(Y)\|_2\le sg\|X-Y\|_2`$ for $0\le s\le1$. The derivation rule for the exponential gives

```math
 \mathcal L_J F(X)=ig\int_0^1 V_{1-s}(X)(\mathcal L_J X)V_s(X)\,ds .
```

Subtract the corresponding integral for $R,K+K'$, whose value is zero. First replace the middle factor, then the two unitaries. For the latter changes use the known operator bound $M$ on the replaced middle factor. The coefficients $s$ and $1-s$ sum to one. Thus

```math
 \|F(\widetilde R)-W\|_2\le ga/2,\qquad
 \|\mathcal L_{H+K'}F(\widetilde R)\|_2
 \le g\big[b+(\kappa+gM)a\big]/2 .
```

Let $\gamma_T$ be the evolution under $H+K'$. Integrate the second bound and pay the first at both endpoints. For every active contraction $X$, conjugating $WX'W=X$ gives $\alpha_T(X)=\gamma_T(W)\beta_T(X)' \gamma_T(W)$. The target equals $W\beta_T(X)'W$. Subtract the two products. Unitary invariance, then Cauchy–Schwarz, gives

```math
 \boxed{\quad
 \|\alpha_T(X)-\beta_T(X)\|_2
 \le 2\|\gamma_T(W)-W\|_2
 \le g\sqrt{(2+(\kappa+gM)|T|)^2+(T/h)^2}\,\sqrt Q .
 \quad}
```

The same bound holds for the trace response against any contraction. Cap it at 2. All constants can be computed from $K$ and $h$. For example $M\le2n\kappa$ by the spectral diameter of $K+K'$ and $`\|R\|_{\rm op}\le n`$.

## 5. What this settles

The square root cannot in general be improved. For $K=Z_1 Z_2$ and $H=(1+\epsilon)K$, smooth dependence in the integrals gives $Q=O(\epsilon^2)$, while the $X_1$ return differs by $-2\epsilon T\sin(2T)+O((\epsilon T)^2)$. The times with $|\sin(2T)|=1$ also show the need for linear growth until the bound becomes trivial.

The expectation tests an entire law under the stated hypotheses. An experiment estimates it with uncertainty. A tiny average can still conceal a large generator on a rare spectator sector. The conclusion is about predictions for normalized trace observations. The test does not give a worst-case bound on an arbitrary preparation, or derive the clock, independence of waits, tensor factors, static evolution or physical law from boundedness. A finite list of delays cannot replace the continuous distributions uniformly over arbitrarily fast rivals. See [the timing comparison](Average.md) for that obstruction and a design that avoids interpolating every proposed frequency.
