# A different experiment separates two identical static responses

Daniel John Murray · Bounded Observer · R382 · 29 December 2026

**Result.** On every finite connected positive-weight graph of even size at least four, two closed spin systems can agree on the full time-averaged linear response, the early expansion of a class of experiments through any preassigned finite order, and every reading of one mode made on a particular clock after a weak step. They can still give opposite signs to a local phase experiment on that very clock. Total charge stays fixed. We bound the resources of a decision with finite errors.

This brings together the exchange model in [Spin.md](Spin.md) and the spectral construction in [Clock.md](Clock.md). The latter also explains when an even slower clock makes systems exactly indistinguishable. That stronger propagator identity is a property of those chains. We do not need or assert it for the graphs below.

## 1. A closed, compensated layer

Write $B$ for the graph Laplacian and $`H_0=\sum_{i<j}q_{ij}(1-P_{ij})`$ for the exchange Hamiltonian where $P$ swaps the spins. Each layer starts in $\Omega$, the equal superposition over all sign strings of zero sum. $Z_i$ reads a sign, $Z_v=\sum_i v_i Z_i$ and $c_N=N/(N-1)$. All free dynamics and applied fields preserve total sign. In particular the uniform field is zero in this sector.

The covariance matrix of the signs is $c_N(I-\mathbf{1}\mathbf{1}^T/N)$, by permutation symmetry and the fixed sum. Applying a swap to $Z_v\Omega$ swaps the two entries of $v$. Therefore $H_0 Z_v\Omega=Z_{Bv}\Omega$. A real unit eigenmode $Bv=\lambda v$, $\lambda>0$, excites just one frequency. This step does not use translation symmetry.

## 2. Two sets of rates

Choose integer $m\ge2$ and positive odd integer $b$. Use independent layers with generator $r_jH_0$ at rates and multiplicities

$$
r_j=(b+2j)/(b+m),\qquad n_j=(b+2j){m\choose j},\qquad 0\le j\le m .
$$

The even bank keeps even $j$, the odd bank odd $j$. Each has $M_0=(b+m)2^{m-1}$ layers by the binomial identity. Repeat all counts by a common positive integer $q$ for $M=qM_0$ layers. Populations are integers. By the order-$`m`$ finite difference of a polynomial, the means of $r^k$ agree for $-1\le k\le m-2$. Indeed the difference is proportional to the alternating binomial sum of $(b+2j)^{k+1}$. The next moment differs since the leading coefficient at order $m$ gives a nonzero $`m`$th difference. Both means of $1/r$ are exactly one.

Drive all layers by the same small step $-h Z_v$ and read the average $Z_v$. Equivalently normalize the sum by $1/\sqrt M$ at both ports for the derivative. From [Onset.md](Onset.md),

$$
D_v(t)=\frac{2c_N}{\lambda}\sum_{j\text{ in bank}}
\frac{n_j}{M_0r_j}(1-\cos(\lambda r_j t)).
$$

Thus the **whole site-to-site time-averaged derivative** is $2c_N B^+$ on both banks. The initial curvature of the mode is $`2c_N\lambda\,\mathbb E r`$. For fixed bank parameters the response lives on the $1/\lambda$ time scale, consistent with the uniform silence bound. Directly, by the time $T$ below the full average is reached, while (1) in Onset bounds the time to half from below.

Choose $T=\pi(b+m)/(2\lambda)$. At all integer multiples $kT$ the mode in both banks reads

$$
D_v(kT)=\frac{2c_N}{\lambda}(1-\cos(k\pi/2)).
$$

The odd integer $b+2j$ drops out of this cosine. This statement concerns a chosen mode or eigenspace. Other eigenvalues need not share its grid. A step at a different time or a different instrument can distinguish the banks.

## 3. Early experiments with finite memory

Consider a fixed finite sequence of free intervals interleaved with rate-independent preparations, controls and measurements, including coherent memory. A probability of a complete outcome history, expanded at zero free durations, has Taylor coefficients of total degree $d$ that are polynomials in the $M$ rates of degree at most $d$. This follows by expanding each exponential of the generator, linear in the rates, and multiplying only up to total order $d$. It remains true for fixed added control Hamiltonians in an interval and sums over complete histories. Adaptive branches use their own fixed choices.

Suppose the tester gives the same probabilities under any permutation of layers for all rates, or average uniformly over unknown assignments of rates to layers. Each resulting coefficient is a symmetric polynomial. Over the reals it is expressible in power sums up to order $d$, by the fundamental theorem on symmetric polynomials and Newton's identities with weighted degree. Hence **all these coefficients match through degree $m-2$**. This covers more than scalar weak response. Keep failures in the probability table. A ratio conditioned on an event of zero limiting probability need not have this property. A known addressed rate, an intervening evolution left at nonzero duration or a growing number of queries can invalidate the comparison. Equality of finitely many coefficients does not imply agreement on an interval.

## 4. One bit per layer, with charge conserved

In each layer use $A=Z_v/\sqrt{c_N}$ and $\phi=A\Omega$. Then $`\|\phi\|=1`$, $\phi\perp\Omega$ and $H_0\phi=\lambda\phi$. Apply $e^{i\alpha A}$ at zero, a product of on-site phase rotations, and let it evolve freely for time $T$. Read every $Z_i$ once. Return the sign of the weighted record $A$, flipping an independent fair coin at zero. Write $S=\mathrm{sgn}(A)$ for its mean observable, including $S=0$ at a tie.

In the initial state $\mathbb E A^2=1$. If $P_4=\sum v_i^4$, then

$$
\mathbb E A^4=\frac{(N-1)[3(N-2)-2NP_4]}{N(N-3)}\le3.
$$

For verification, the expectation of a product of $k$ distinct signs satisfies $(N-k+1)e_k=-(k-1)e_{k-2}$ by multiplying the zero sum by $k-1$ distinct signs. Thus $e_2=-1/(N-1)$ and $e_4=3/[(N-1)(N-3)]$. In the fourth power of $Z_v$ the coefficient of 1 from even multiplicities is $3-2P_4$. The coefficient of $e_2$ is $8P_4-6$, by summing the $3+1$ and $2+1+1$ terms using $\sum v_i=0$. The remaining coefficient of $e_4$ is $3-6P_4$, since all coefficients sum to zero. Divide by $c_N^2$ and use $NP_4\ge1$.

Since $9x^2-x^4\le6\sqrt3|x|$ by factoring the difference as $|x|(|x|-\sqrt3)^2(|x|+2\sqrt3)$, we obtain $d=\langle\Omega|S|\phi\rangle=\mathbb E|A|\ge1/\sqrt3$. The diagonal matrix elements of $S$ in $\Omega,\phi$ vanish by global sign reversal.

The true final unit vector differs from $\psi=\Omega+i\alpha e^{-i\lambda r_j t}\phi$ by at most $\alpha^2\sqrt3/2$ in norm. Apply $|e^{ix}-1-ix|\le x^2/2$ before the unitary evolution. Its expected sign differs from the unnormalized form $\langle\psi|S|\psi\rangle=2\alpha d\sin(\lambda r_j t)$ by at most

$$
(1+\sqrt{1+\alpha^2})\alpha^2\sqrt3/2
\le \sqrt3\alpha^2\sqrt{1+\alpha^2}.
$$

At $T$ the sine is the common bank sign $\sigma=(-1)^{(b-1)/2+j}$. If every phase misses its target by at most $0.1$ radians then $\sigma\sin(\lambda r_j t)\ge0.995$. For $\alpha=0.3$ the signed mean is at least $2(0.3)(0.995)/\sqrt3-\sqrt3(0.3)^2\sqrt{1.09}>0.18$. This calculation uses a finite rotation.

Allow another 0.01 loss of correct-vote probability per layer **conditional on the past**. This allowance includes all preparation, pulse and classification errors beyond the phase tolerance. The conditional probability of a correct vote is at least 0.58. Sequentially couple each correct vote to an independent uniform random variable with a threshold at its conditional probability. The count dominates a binomial with success probability 0.58. Even counting a tied majority as an error, Hoeffding's bound gives

$$
\Pr(\text{error in either specified bank})\le e^{-M(0.16)^2/2}.
$$

This is a separate bound on each of the two decision errors. It is not a posterior probability. Uncontrolled common failures cannot be covered by a marginal error allowance. The phase condition may hold deterministically, or additional probability of violating it must be budgeted separately.

## 5. One finite example and its price

Take $m=5,b=3,q=2$, so $M=256$ and $T=4\pi/\lambda$.

| Bank | Rates and counts | Correct sign |
|---|---|---|
| Even | 6 at 3/8, 140 at 7/8, 110 at 11/8 | Negative |
| Odd | 50 at 5/8, 180 at 9/8, 26 at 13/8 | Positive |

The means from order $-1$ through 3 are $1,1,69/64,79/64,6081/4096$ in both. The fourth moments differ. With exact rates and eigenvalue, the fractional timing error can be at most $0.1/(13\pi/2)$, about 0.49 percent. Each error probability is below 0.03775. This requires **256 complete preparations and $256N$ site readings** for one decision. Higher matched orders cost exponentially many layers in this construction. There is no lower bound on all possible designs implied by that cost.

The count assumes known weights and rates up to the bank label, a shared clock, preparation of a correlated state, calibrated operations and aggregation of signs. For any one finite graph the nonzero weighted sums form a finite set with positive minimum absolute value. Exact zeros require a tie convention, and uncertain small sums need a certified implementation or their effect must be charged to the error budget. We have no uniform bound on classical precision or time to collect the readings.

**A different resource choice.** With full coherent control in the fixed-charge sectors, write $G=\Omega^{\otimes M}$ and $\Phi=M^{-1/2}\sum_\ell \phi_\ell$ with only layer $\ell$ excited in each term. Prepare $(G+i\Phi)/\sqrt2$. At the exact time $T$ the two possible states are $(G\pm\Phi)/\sqrt2$. Their orthogonality gives perfect discrimination with a collective projection, assuming a much stronger apparatus. Nothing in the local voting proof assumes such control.

[Exact moments and small-sector checks](twins.py) · [Output](twins.txt) · [Five Lean results](Layers.lean). Lean checks the finite-difference cancellation, the fourth moment upper bound from its formula, the scalar polynomial, the absolute moment inference and the signed threshold. The Hamiltonian reduction, tester argument, probabilistic bound and implementation remain written mathematics. No laboratory verification is claimed.
