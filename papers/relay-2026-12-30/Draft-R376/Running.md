# One clock that keeps its memory

**R376 follow-up · 29 December 2026 · Working proof for review**

[Two-reading result with fresh clocks](Same.md) · [Exact and numerical checks](running.py) · [Results](running.txt)

A clock can alternate fast and slow intervals, yet a detector can report the very same agreement probabilities after one and two rings as it would with a constant hazard. Here is a three-setting test which works even when the clock carries its state through each ring. It does not need a second clock or a reset between rings. A specific symmetry of the clock motion between rings remains an input.

## Observed test

Use the stationary sharp detector of the [earlier note](Same.md) independently of a continuously running finite classical clock. Read at a typical ring, then again after one, two or three more rings, with no intervening sign read. Let $a,b,c$ be the respective **mean products** of the two signs. The comparison is across ensembles with the same initial state. A typical ring means a randomly sampled event in stationarity, with the post-event clock distribution below. There is no assumption that the successive intervals are independent.

Under the conditions below,

```math
 \boxed{\,5-8a+8b+4c\ \ge\ 0\,}.
```

Equality is equivalent to a constant ring hazard at all clock states and a measured qubit rotating at the same frequency. The corresponding chances of agreement are $3/4,1/2,3/8$. The clock can retain other internal activity. The readings determine a ratio, leaving the absolute time unit open.

## The clock model

Use the inner product weighted by a strictly positive stationary probability $\pi$. Between rings the unmarked clock motion has reversible generator $Q$. The nonnegative matrix $J$ gives rates of marked transitions, including possible events that leave the state unchanged. With $k=J\mathbf1$, assume $`J^*\mathbf1=k`$. Thus incoming and outgoing marked flux balance in each state. The marked jumps may be directional. The full generator is $`Q+J-\mathrm{diag}\,k`$ and the generator conditional on no ring, without normalization, is $`-K=Q-\mathrm{diag}\,k`$. Require $K$ positive definite. At a typical event the post-event state has probability $\pi_i k_i/\bar k$ with $\bar k=\langle\mathbf1,k\rangle$. This follows by summing stationary incoming event flux.

Pass to real orthonormal coordinates so transpose is the adjoint on real matrices. Define

$$
 u=K^{1/2}\mathbf1/\sqrt{\bar k},\qquad
 V=K^{-1/2}JK^{-1/2},\qquad
 H=K(K-iwI)^{-1},\qquad U=2H-I .
$$

The vector $u$ is unit, $Vu=V^Tu=u$, and $V$ is a contraction. Indeed Cauchy–Schwarz with nonnegative weights $\pi_iJ_{ij}$ gives $|\langle f,Jg\rangle|^2\le\langle f,\mathrm{diag}(k)f\rangle\langle g,\mathrm{diag}(k)g\rangle$. Both diagonal forms are bounded by the corresponding $K$ forms since $-Q$ is positive semidefinite. Also $U$ is symmetric unitary, and $H$ is a symmetric contraction.

At frequency $w$ the characteristic function of the total wait through $j$ rings equals

$$
 u^T H(VH)^{j-1}u.
$$

To see this, start in the post-event distribution, use the integrated next-ring kernel $D J$ with $D=(K-iwI)^{-1}$, and sum over the final clock state. This gives $\langle k,D(JD)^{j-1}k\rangle/\bar k$, which is the displayed expression. Take real parts for the three signed correlations at $w$, denoted by $a_w,b_w,c_w$. Average against the independent spectral probability $\nu$ of the stationary target, as established in [the previous note](Same.md).

## The positive remainder

Use ordinary complex transpose $T$ for the bilinear products in this derivation. Norms still use the Hermitian inner product. Write $Uu=x+i y$ with $x,y$ real and $`\|x\|^2+\|y\|^2=1`$. Put

```math
 \delta_w=2+4(b_w-a_w)=1+\mathrm{Re}\,u^T U V Uu .
```

The contraction bound gives $\delta_w\ge0$. Let $e=VUu+\overline Uu$, $g=V^T Uu+\overline Uu$. Expanding the squared norms and transposing the scalar $u^TU V Uu$ gives $`\|e\|^2,\|g\|^2\le2\delta_w`$. Since $H\overline U=\overline H$,
$$
 H V H u=\tfrac12(i y+H e),\qquad
 H V^T H u=\tfrac12(i y+H g).
$$
Substitute the first identity into $u^T H V(H V H u)$. Use the transpose of the second identity on the term $u^T H V H e$, and $`\mathrm{Im}\,e=Vy-y`$ on the resulting cross term. This yields

```math
 4c_w=-\|y\|^2+2 y^T(I-V)y+\mathrm{Re}\,g^TH e .
```

The middle term is nonnegative and the last is bounded below by $-2\delta_w$. Consequently

```math
 1+4c_w+2\delta_w\ \ge\ \|x\|^2
 =\sum_{\lambda\in\mathrm{spec}\,K}\|P_\lambda u\|^2
       \left(\frac{\lambda^2-w^2}{\lambda^2+w^2}\right)^2.
```

Averaging proves the announced inequality and bounds this mean squared mismatch directly by the three observed correlations. In particular, if each signed mean has a simultaneous error of at most $\epsilon$, the score error is at most $20\epsilon$. This is an error propagation statement. A dependent record needs its own concentration argument.

## Equality and failure of the shorter comparison

Zero requires that the spectral distribution of $K$ on $u$ and the independent distribution of $w$ coincide in value almost surely. Hence they are both supported on one positive number $\lambda$. Since $K$ is invertible, $Ku=\lambda u$ implies $K\mathbf1=\lambda\mathbf1$, so $k_i=\lambda$ in every state. Conversely this hazard produces exponential waits independent of past event times by the conditional survival from every state. The cosine target gives $a=1/2,b=0,c=-1/4$ and attains equality. The argument that the cosine implies a rotating measured qubit uses faithfulness, sharpness and the quantum semigroup, as in [section 2](Same.md#2-one-observed-quantity-bounds-two-uncertainties).

There is a useful intermediate conclusion. If $\delta=2+4(b-a)=0$, then $e=0$ for almost every $w$. Thus $Vx=-x$ and $Vy=y$, so $u^Tx=0$. But

```math
 u^Tx=\sum_\lambda \|P_\lambda u\|^2\frac{\lambda^2-w^2}{\lambda^2+w^2}
```

is strictly decreasing on $[0,\infty)$, from one towards minus one. Only one frequency can be present. The first two correlations already force the cosine response under these hypotheses. If $V$ has no eigenvalue $-1$, they also force $x=0$ and a constant hazard.

The extra ring matters when the clock can alternate. Let $Q=0$ and let every ring switch between two states with hazards $l,1/l$, at target frequency one. The stationary weights are proportional to the reciprocals of the hazards, so the two states are equally likely at event times. Averaging products of the two alternating exponential transforms gives
$$
 a=1/2,\qquad b=0,\qquad c=-\frac14\left(\frac{2l}{l^2+1}\right)^2 .
$$
For $l=2$ the first two probabilities match the constant-hazard values exactly. The third agreement probability is $`42\%`$ instead of $`37.5\%`$.

## Limits

[The computation](running.py) checks the alternating example exactly and compares direct and transformed formulas on 800 seeded finite clock models, half with directional marked jumps. This follow-up is a written derivation, outside the nine Lean lemmas of the pilot. No physical clock was tested. Reversibility of the motion between rings, the post-event preparation, independent target motion and the measurement model are essential hypotheses of the argument. Whether weaker hypotheses suffice is open. A finite directional countdown of the kind used in the pilot can evade ordinary tests by leaving this class.
