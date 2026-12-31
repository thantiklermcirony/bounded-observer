# R492 · From near restoration to the full observable table

**Written proof · [Guide](README.md) · [Numerical checks](bins.py) · [Transcript](bins.txt)**

At [exact pure return](../Draft-R491/Lock.md) invariant signal measurements suffice. Here is a quantitative version for an entire ensemble of inputs and all outcomes, with both reference damage and a small conservation error. Constants may be loose. They depend on signal energies and reference span. No lower bound on individual reference probabilities or level spacing in the reference is needed.

## Model

Use units $\hbar=1$. Work in finite dimensions throughout. Take any ensemble on a fixed finite spectrum $E_1,\ldots,E_r$ with prior weights. Decompose mixed inputs into pure ones if necessary and include the square root of each refined probability in the corresponding column of a matrix $U$. Thus $`\|U\|_2=1`$, with subscript 2 the Hilbert–Schmidt norm here. Use an independent pure reference $\eta$ whose occupied energies lie in an interval of width at most $W$. Include all other initialization in a fixed energy eigenstate and absorb its origin into the residual energy scale.

Let $V$ be an isometry on signal and reference with generators $H_{\rm in}=H+G$ and $H_{\rm out}=K+G$, using tensor sums and with discarded systems kept in $K$. Assume

```math
 \|H_{\rm out}V-VH_{\rm in}\|_{\rm op}\le\delta .
```

The output question is any finite measurement on the residual system commuting with $K$. This includes a stationary pointer. Let $O=V(U\otimes\eta)$, $X$ its partial inner product with $\eta$ and $Z=X\otimes\eta$. Write $`\epsilon=\|O-Z\|_2^2=1-\|X\|_2^2`$. This is the mean probability of failing a return test onto the initial pure reference. It is not trace distance.

**Claim.** For each such measurement there is a measurement on the original signal commuting with $H$ whose prior-weighted mean total variation error from the actual conditional distributions is at most

```math
 \min\{1,\ \epsilon/2+\sqrt{C(2\sqrt{\epsilon}+r t\delta)}\}.
```

Here $t>0$ is any number with $t(\max E_i-\min E_i)<\pi$ and $rtW\le\pi/3$. The explicit construction below gives $C$ independent of the number of messages, outcomes, reference levels and residual dimension. With exact conservation this is a fourth-root stability law. A three-level example in [the sharpness study](Sharp.md) rules out any larger universal power.

## 1. Control of weighted spectral moments

Put $\theta_i=tE_i$ modulo $2\pi$. For every integer $|k|\le r$ write $b_k=\langle\eta|e^{iktG}|\eta\rangle$. Factoring out the phase of the interval midpoint gives $|b_k|\ge\cos(rtW/2)\ge\sqrt3/2$. The inverse used below is safe even for very dense spectra.

For any trigonometric polynomial $f(\theta)=\sum_{|k|\le r} f_k e^{ik\theta}$ define $N(f)=2\sum_k|f_k|/\sqrt3$ and $B=2\sqrt{\epsilon}+rt\delta$. Then

```math
 \|X^\dagger f(tK) X-U^\dagger f(tH) U\|_1\le N(f)B.
```

The subscript 1 is the trace norm. For a single frequency insert $Z$ and the full output phase rotation. Replacing $Z$ by $O$ costs at most $2\sqrt\epsilon$ in trace norm by the product bound for Hilbert–Schmidt matrices. The difference of the two intertwined rotations has operator norm bounded by $|k|t\delta$, by integrating the derivative of $e^{isH_{\rm out}}V e^{-isH_{\rm in}}$ between zero and $kt$. The resulting input and product expressions both have factor $b_k$. Divide by that factor and sum. No exact conservation of an irrational coordinate has been assumed.

## 2. A positive partition on the circle

Use
$$
 S(\theta)=\prod_j(1-\cos(\theta-\theta_j)),\qquad
 L_i(\theta)=\prod_{j\ne i}\frac{1-\cos(\theta-\theta_j)}{1-\cos(\theta_i-\theta_j)},\qquad
 f_i(\theta)=L_i(\theta)(1-L_i'(\theta_i)\sin(\theta-\theta_i)).
$$
These have degree at most $r$. The values of $f_i$ at the nodes are the Kronecker deltas and all node derivatives vanish. Choose $\chi_i$ the indicator of the nearest node in circular distance with ties resolved by index. For $r\ge2$, let $s$ be the smallest circular separation,

```math
 D_i=\frac{\pi^2\sum_k k^2|(f_i)_k|}{4(1-\cos(s/2))^{r-1}} .
```

Then $|\chi_i-f_i|\le D_i S$. Indeed, at distance $a$ from a closest node the numerator is at most $`a^2\|f_i''\|_\infty/2`$ by Taylor. The corresponding factor of $S$ is at least $2a^2/\pi^2$ and every other distance is at least $s/2$. For one node take $f_1=\chi_1=1,D_1=0$.

Write $A_i=U^\dagger\Pi_i U$, $B_i=X^\dagger\chi_i(tK)X$. Since $S$ is nonnegative and vanishes at all signal nodes,

```math
 \|A_i-B_i\|_1\le(N(f_i)+D_iN(S))B .
```

To see this, the error from replacing $f_i$ by $\chi_i$ is bounded by $D_i\mathrm{Tr}(X^\dagger S(tK)X)$ by expanding in residual energies and using positivity of the individual Gram contributions. The sum of the coefficients in parentheses over $i$ defines $C$. This argument imposes no bound on energies of the discarded outputs. Distant energies folded into the same cell cause no issue because the residual measurement already commutes with $K$.

## 3. A single simulating measurement for all inputs

Within each bin put the signal and residual column families into a common space by isometries so they are represented by $\sqrt{A_i}$ and $\sqrt{B_i}$. This is possible because their respective Gram matrices agree with those of these representatives. Enlarge the bins to accommodate unused dimensions. Extend the residual measurement arbitrarily on the complementary subspaces in each bin and pull it back via the signal isometries. The signal measurement commutes with $H$. It can depend on the ensemble and the device, never on the unknown label.

For positive matrices $A,B'$ put $P=\sqrt A$, $Q=\sqrt{B'}$. In an eigenbasis of $P-Q$ with eigenvalues $d_j$, the diagonal entries of $A-B'$ are $d_j(P_{jj}+Q_{jj})$ with $P_{jj}+Q_{jj}\ge|d_j|$. Thus

```math
 \|\sqrt A-\sqrt{B'}\|_2^2\le\|A-B'\|_1.
```

Summing proves that the two embedded column families differ in Hilbert–Schmidt norm by at most $\sqrt{CB}$. For paired subnormalized columns $x,y$ the half trace norm difference of their rank-one matrices is at most $`(\|x\|+\|y\|)\|x-y\|/2`$. Cauchy–Schwarz over all columns gives an aggregate half-distance at most $\sqrt{CB}$. The discarded failure contribution to the output is positive, of total trace $\epsilon$, adding at most $\epsilon/2$. The cross terms vanish upon tracing out the reference. Finally combine refined columns back into their original labels by convexity. This proves the stated decision bound.

The same total variation bound controls the gain for any payoff taking values between zero and one. It gives no guarantee for a mixed reference, for an energy spread that grows without bound, or for an unaccounted drive outside the defect estimate.
