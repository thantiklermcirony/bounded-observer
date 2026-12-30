# Can a few local questions test a law on every spin?

**Daniel John Murray · Bounded Observer R433 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Previous timing test](../Draft-R432/Filter.md) · [Calculation](walk.py) · [Results](walk.txt)

A proposed pair law can predict a complicated many-spin observable even at short times. We can estimate its contribution by sampling a single sequence of its interactions. On average the final Pauli string in the test below occupies at most **two sites**. Some trials use more. The statistic has a fixed range, needs no frequency list, and vanishes in expectation exactly when the proposed active motion is correct. The price is access to occasional larger product correlations.

## 1. A sharp bound from one average

Let the active system consist of $n$ identified qubits. Use normalized trace $\tau$ on the active system times any finite spectator. Take the same assumptions as [R432](../Draft-R432/Filter.md). There is an arbitrary time-independent Hermitian $H$ and a preselected Hermitian candidate $K$ on the active system, extended by spectator identity. Write $\alpha_t(A)=e^{itH}Ae^{-itH}$ and $\beta_t(A)=e^{itK}Ae^{-itK}$. Here $K$ may initially be any active generator.

Choose $A$ uniformly from the $3n$ single-site Pauli matrices and independently $t$ uniformly on $[0,h]$. Define the mean deficit
$$
 \bar q=\mathbb E_{A,t}\big[1-\tau(\alpha_t(A)\beta_t(A))\big].
$$
A single term inside this expectation is one half the squared normalized Hilbert–Schmidt distance between two Hermitian unitaries. For **every** active operator-norm contraction $X$,

```math
 \boxed{\quad
 \|\alpha_T(X)-\beta_T(X)\|_2
 \le \min\{2,\ 3\sqrt{n\bar q}\max(1,|T|/h)\}.
 \quad}
```

The same inequality holds for the absolute response error against any contraction, by trace Cauchy–Schwarz. There is no spectral restriction on $H$. Zero mean is equivalent to $H-K$ acting only on the spectator. In the forward direction differentiate the identity for all active matrices. The opposite direction follows from commutation.

### Proof

Let $U=e^{-itK}e^{itH}$ and expand $U=\sum_P P\otimes U_P$ on active Pauli strings including identity. Set $`e(t)=\sum_{P\ne I}\|U_P\|_2^2`$. For a contraction $X$,

```math
 \|\alpha_t(X)-\beta_t(X)\|_2=\|[U,X]\|_2\le2\sqrt{e(t)}
```

since the identity component commutes. Each occupied site of $P$ anticommutes with two singleton axes. For a fixed axis the resulting nonzero strings are orthogonal. Thus the sum of squared errors for the $3n$ singleton axes is $`8\sum_P|\mathrm{supp}\,P|\,\|U_P\|_2^2`$. The uniform mean of $e$ over the window is at most $(3n/4)\bar q$.

Now $e(t)$ is a positive combination of $1-\cos(\omega t)$ with nonnegative weights. This step concerns the full echo error, which need not equal the singleton deficit. For clarity, take $d=2^n$ and let $V$ embed active matrices by tensoring with identity. The squared Frobenius norm of the linear map $\alpha_t V-V\beta_t$ equals $2d^2 e(t)$ by summing the commutator identity over all Pauli strings. Each nonidentity string anticommutes with half of them. In orthonormal eigenbases of the two commutator maps, its entries are $V_{ij}(e^{it\lambda_i}-e^{it\mu_j})$. Squaring gives the asserted combination as in [R427](../Draft-R427/Echo.md).

For $0\le a\le1$ and $x\ge0$,

```math
 1-\cos(ax)\le3(1-\mathrm{sinc}\,x).
```

On $[0,\pi]$ use monotonicity and $\sin(ux/2)\ge u\sin(x/2)$ integrated after squaring over $0\le u\le1$. Beyond $\pi$ use $3(1-1/\pi)>2$. For $a\ge1$ apply the same inequality at $ax$, then use that $`(1-\mathrm{sinc}\,x)/x^2`$ decreases on $x>0$, proved in [R427, Section 1](../Draft-R427/Echo.md). This gives the factor $3a^2$. Set $a=|T|/h$, $x=|\omega|h$, and sum over frequencies. Combining the inequalities proves the bound.

**Sharpness.** Let $K=0$, $H=xZ_1/(2h)$ and $X=X_1$. Then $`\bar q=2(1-\mathrm{sinc}\,x)/(3n)`$ and the error is $2|\sin(ax/2)|$. The normalized difference itself is a Pauli direction, so a contraction response attains this error. For every fixed $a\ge1$ the ratio to the uncapped bound tends to one as $x\to0$. Thus the factor three, the square root in $n\bar q$ and the long-time growth are necessary for this scalar statistic. We do not assert sharpness at every time inside the window.

## 2. A bounded estimator with a short typical question

Now suppose $K=\sum_P k_P P$ contains fields and pairs only, dropping any scalar. Choose a known positive upper bound $J$ on the sum of $|k_P|$ incident to any one site. Put $`0<q=2Jh<1`$. The following design requires no implementation of $e^{-itK}$, simultaneous reference system, knowledge of the true generator or enumeration of all final strings.

1. Draw $A,t$ as above and independently a nonnegative depth $d$ with probability $(1-q)q^d$.
2. Begin with signed string $R=A$. At step $j=0,\ldots,d-1$ choose each term $P$ anticommuting with $R$ with probability $|k_P|/[J(j+1)]$. Give the remaining probability to stopping with contribution zero. The probabilities fit because the current string occupies at most $j+1$ sites. Count a term overlapping more than one site only once.
3. After choosing $P$, replace $R$ by $i\mathrm{sign}(k_P)P R$. It is again a signed Hermitian Pauli string. It can gain at most one occupied site per step.
4. If the path survives, obtain $`Y\in\{-1,1\}`$ with mean $\tau(R\alpha_t(A))$. For example prepare the density $(I+R)$ divided by total dimension, including maximally mixed spectator, wait $t$, then measure $A$. One can prepare the active state by mixing product eigenstates uniformly subject to the signed parity constraint. Leave untouched sites maximally mixed. No path requires physically applying the sampled interactions.
5. Return $Z=(t/h)^dY/(1-q)$ on survival and $Z=0$ on early stop. The score is $1-Z$.

**Unbiasedness.** With a dead path interpreted as zero, the next expected signed string given $R$ is $i[K,R]/[2J(j+1)]$. This uses the factor two in the commutator of anticommuting Pauli strings. By linearity the expected string after $d$ steps is $\mathcal L_K^d A/[(2J)^d d!]$. Multiplication by the depth probability and survivor weight gives
$$
 (1-q)q^d\frac{(t/h)^d}{1-q}\frac{\mathcal L_K^d A}{(2J)^d d!}
 =\frac{t^d}{d!}\mathcal L_K^d A .
$$
Summing recovers $\beta_t(A)$. The bounded random variable satisfies $\mathbb E(1-Z)=\bar q$ and $|Z|\le1/(1-q)$. A single score can be negative. The equality case applies to its exact expectation.

The expected number of occupied sites requested, counting zero on a dead path, is at most $\mathbb E(d+1)=1/(1-q)$. At $h=1/(4J)$ that is two, with $|Z|\le2$. A request involving more than $k$ sites has probability at most $q^k$. This is an average over **scheduled** trials including early stops. It is different from the strict two-site limit in [R432](../Draft-R432/README.md). Only the active inputs used to encode a parity are counted here. Resetting unused sites, clock operation and sampling are additional resources.

## 3. What a finite observer must retain

For a fixed candidate and fixed test, the number of scheduled trials and the sum of $Z$ suffice for a range-based confidence bound. A reader who later asks which edge failed may need a richer record. The experiment illustrates the same distinction as [a preselected count threshold](../Draft-R423/Record.md).

For independent trials with $B=1/(1-q)$, the estimate $1-\mathrm{mean}(Z)$ differs from the true mean by at most
$$
 B\sqrt{2\log(2/\eta)/N}
$$
with probability at least $1-\eta$ by the bounded-variable inequality. Add any known calibration or arithmetic bias. To bound all the indicated observations for $|T|\le T_0$ within $\epsilon$, put
$$
 \theta=\epsilon^2/[9n\max(1,T_0/h)^2].
$$
Accept the candidate for that purpose if the estimate plus the error allowance is at most $\theta$. In the ideal unbiased design, $N\ge8B^2\log(2/\eta)/\theta^2$ suffices for an allowance at most $\theta/2$. With the same confidence a correct law then passes and any pass certifies the prediction tolerance. The bound protects every later contraction at once since all are controlled by the same scalar. It can be pessimistic.

**A finite cap.** Returning zero for $Z$ whenever $d>D$ gives a bias no larger than
$$
 B(1-q)\sum_{d>D}\frac{q^d}{d+1}\le Bq^{D+1}/(D+2).
$$
This uses $\mathbb E(t/h)^d=1/(d+1)$ under an independent uniform wait. It limits the requested parity to $D+1$ sites and at most $D$ updates. Rounding a score to a grid of spacing $\rho$ costs at most $\rho/2$ in the average if each rounded score is then accumulated exactly. A finite implementation must additionally control the delay distribution, setting probabilities and the relation between the scheduled delay and the recorded weight. Merely digitizing the waits leaves the aliasing obstruction of [R432](../Draft-R432/Average.md).

## 4. Context and limits

Random Pauli comparisons have precedents in [Flammia and Liu](https://arxiv.org/abs/1104.4695). Local and global unitary comparisons are studied by [Khatri and collaborators](https://arxiv.org/abs/1807.00800). For a different short-time method using cluster expansions see [Wild and Alhambra](https://arxiv.org/abs/2210.11490). The argument here combines the spectator projection from [R427](../Draft-R427/Echo.md), the time average from [R409](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/relay-2026-12-30/Draft-R409/Random.md) and the local coefficient bound from [R432](../Draft-R432/Pulse.md). We make no priority claim.

Only the proposal needs the given pair description. Even a large error in the actual generator can affect only a rare spectator sector. The guarantee is for normalized trace predictions under a common calibrated clock, stationary Hamiltonian, identified qubits and independent preparations. It does not bound general interventions, a hidden initial preparation or the error in the actual Hamiltonian. The remaining physical question is how an internal apparatus can implement the required distribution of waits without assuming precisely the timing standard it is meant to build.
