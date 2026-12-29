# Can an instrument tell its own timing error from a different spectrum?

**Daniel John Murray · The Bounded Observer · R390 · Written proofs and exact calculations**

[Checks](alias.py) · [Output](alias.txt) · [Poisson reader](../Draft-R389/Reader.md) · [Shared random delays](../Draft-R389/Noise.md) · [Earlier race limits](../Draft-R376/Limits.md)

If a measurement waits for a signal, the probability it reports depends on the clock and on the object. With one moving qubit and stationary memory, two different rotation rates can give **exactly the same result for every experiment triggered by one stream of signals**, even when that clock is known. In the finite example below, changing only how the signals are compared gives a perfect distinction on the retained trials with a specified initial state.

There are two models in this note. The first is finite and reversible over any specified trial horizon, with a discrete fundamental step. The second assumes continuous time and finite Markov clocks coupled to reservoirs. It gives a general reconstruction from a finite menu of order and sign records. Neither model assumes a spatial metric. Each assumes that independent copies can be prepared.

## 1. A hidden step and a perfect distinction

One qubit is idle and the other has an unknown splitting giving a relative phase $\theta$ per hidden step. A clock waits one, two or three steps, equally likely, independently between rings. Consider $\theta=\pi/2$ and $\theta=\pi$. Across one interval the diagonal entries of the moving qubit's density matrix are unchanged. Its coherence acquires the mean multiplier

$$
\frac{e^{i\theta}+e^{2i\theta}+e^{3i\theta}}{3}=-\frac13
$$

in both cases. Either convention for the sign of the phase gives the same answer. Thus the two channels on the one moving slot agree, including on states entangled with stationary memory. Using independent intervals, induction gives the same distribution of **every adaptive record** obtained by applying fixed instruments only at the start and at numbered rings. Intervening rings may be ignored. This assumes one moving slot, no ongoing reference motion in the memory and no other record of the interval. Multiple moving copies seeing one shared gap can reveal higher harmonics, as in [R389](../Draft-R389/Noise.md).

**Change only the clock access.** Start three independent copies together. Make an initial exchange sign reading and another at the second arrival, counting only the first ring of each copy. Retain trials in which all three arrivals are distinct. This occurs with probability $6/27=2/9$ and forces the second arrival to be at exactly two steps. The event can be checked after the sign has been recorded.

For a maximally mixed pair, the mean product of signs after $j$ steps is $q(j)=|\mathrm{Tr}(U^j)/2|^2=(1+\cos(j\theta))/2$, where $U$ advances the moving qubit. This follows by tracing the product of an exchange and its conjugate under $U^j\otimes I$. At two steps the means are **0 and 1**. With a singlet prepared at launch the probability of the negative exchange sign at readout is also $q(j)$, directly from the singlet overlap. Thus on that preparation a retained trial resolves the two ideal alternatives exactly. Thirteen independent trials have probability $(7/9)^{13}<0.04$ of retaining none. The clock laws in this example are identical. No observation of just the clocks distinguishes the objects.

## 2. A general way to expose the step

Suppose waits have support in $1,\ldots,K$ hidden steps with both endpoints present and probabilities $p_j$. Start two independent clocks A and B. Accept if A completes $K$ intervals no later than B completes its first. This requires precisely the path $(1,\ldots,1)$ in A and a wait of $K$ in B. Its probability is $p_1^K p_K$. In the degenerate case $K=1$ this is certain. When only an upper bound on $K$ is known, the greatest count possible before or at B's first arrival identifies $K$ from exact probabilities.

* A third independent clock's first arrival within this accepted block, compared with the ticks of A, gives all the $p_j$.
* The object can be interrogated at selected counts of A and the results retained only on acceptance. Concatenating independently prepared accepted blocks exposes any finite experiment on the fundamental step grid. All tests use only order, ties and counts. The cost can grow exponentially.
* Aliases $\theta\mapsto\theta+2\pi l$ remain even with perfect selection and arbitrary repetitions, for integer $l$. Times between steps are unavailable in this construction.

**How finite is the device?** For a fixed finite horizon supply registers containing independent gap draws, a blank record, and a finite cyclic position register. At each step use the position and gap registers to compute reversibly which clocks ring. A controlled sign record on a fresh bit acts by $P_+\otimes I+P_-\otimes X$, where $P_\pm$ project onto the exchange sectors. Keep the record bits and all used timing information. An unused auxiliary calculation can be uncomputed. Apply the same unknown single-step object unitary at every step and advance the position. A fixed order of operations implements the launch and arrival conventions above, with the launch measurement in the preparation. The resulting joint step is one permutation of positions with unitary blocks, hence unitary. All tests and the rule for accepting trials are independent of $\theta$. The internal control acts on timing information that the observer cannot query directly.

A finite diagonal mixture over tapes or a purification with untouched labels supplies the stated probabilities. Enough unused positions permit a finite interval for inspecting the stored record. Exact indefinite latching in a closed finite reversible system is not claimed. This is a discrete autonomous device with independent input tapes and trusted internal controls. A Hermitian logarithm of its step exists, but need not split into the unknown free Hamiltonian plus a fixed additive apparatus. The construction does not solve that continuous coupling problem.

## 3. A continuous law with no calibrated reference clock

Now let a fresh gap $T$ be the time until absorption of a continuous-time Markov chain with at most $K$ transient states. The transient generator $Q$ and initial distribution $\alpha$ are unknown. Absorption occurs almost surely. The survival and Laplace transform are

$$
S(t)=\alpha e^{Qt}\mathbf1,\qquad
\phi(s)=\mathbb E e^{-sT}=\alpha(sI-Q)^{-1}(-Q\mathbf1).
$$

This standard [phase-type construction](https://www.sciencedirect.com/science/article/abs/pii/S0167715211002859) allows directed stages, loops, unequal rates and repeated poles. Each new interval and each copy starts independently. One realization uses transitions at fixed rates, each absorption writing a mark and preparing the next phase from $\alpha$. Finite counters suffice for each setting. An open system supplies fresh fluctuations. This is a stronger physical assumption than finiteness alone.

Use a stationary target with sharp binary readings, independent of the clocks, having a fixed-delay mean sign product

$$
f(t)=a_0+\sum_{j=1}^d a_j\cos(\omega_j t),\qquad
a_j\ge0,\quad \sum_{j=0}^d a_j=1 .
$$

The bound $d$ need only cover the number of distinct positive frequencies. A finite autonomous Hamiltonian with a tracial input and a sharp exchange satisfies this formula by expanding the trace of the two observables in the energy basis. Each weight sums squared matrix entries with that energy difference. The target may keep running before the first reading. Its state at that reading must be stationary and independent of the qualifying events.

**Result.** Order and sign probabilities from a finite menu determine the entire gap law and the visible frequencies with their weights, up to the same overall time unit. No time stamp, exponential reference, real-pole restriction, or upper bound on frequency is needed.

For $m=1,\ldots,\max(1,2K-2,2d)$ use $m+1$ independent clocks. For each $m$ let $D_m=\binom{K+m-1}{m}$ and take $0\le n\le 2D_m-1$. The following is a sufficient menu, without a claim of minimality.

1. One clock completes $n$ fresh gaps by time $A_n$, with $A_0=0$. The other $m$ run continuously from the start. Require all of them still to be waiting for their first ring at $A_n$.
2. Read the target sign at that event and again at the earliest ring of the $m$ survivors. These are order-triggered operations. A failed qualifying event can terminate the trial immediately.
3. Record the success probability $p_{m,n}$ and the **unconditional** expected sign product $b_{m,n}$, scoring zero on failures.

The apparatus must resolve first arrivals and count the qualifying stream. No intermediate reading of the target is made. A persistent residual interval is essential. Restarting every clock at the first reading would erase the effect.

### Why finitely many settings suffice

Write $Q_m$ for the sum of copies of $Q$ acting on the $m$ tensor factors, so $e^{Q_m t}=(e^{Qt})^{\otimes m}$. Write $M=\mathbb E e^{Q_m T}$. The transient state row after qualification, including its probability, is $\alpha^{\otimes m}M^n$ by independence. Consequently

```math
p_{m,n}=\alpha^{\otimes m}M^n\mathbf1,\qquad
b_{m,n}=\alpha^{\otimes m}M^n v,
\quad v=\int_0^\infty f(t)e^{Q_m t}(-Q_m\mathbf1)\,dt.
```

The row is symmetric under permutation of the surviving clocks. The counts of clocks in each transient state index a space of dimension at most $D_m$. Both unconditioned sequences have linear representations of that dimension. Two candidate descriptions with the stated state bound have difference sequences of dimension at most $2D_m$ by taking the direct sum. Cayley–Hamilton implies that agreement on the first $2D_m$ values forces agreement everywhere. Equivalently the generating functions have denominators of degree at most $D_m$ and numerators of degree less than $D_m$ by the matrix resolvent. The finite coefficients thus determine these rational functions uniquely. Applying this reasoning to the conditional ratio alone would be invalid.

### The reference obtained from the records

For some $\lambda>0$, integer $h\ge0$ and $c>0$,

$$
S(t)\sim c t^h e^{-\lambda t}.
$$

To see this, remove unreachable states and order the transient communicating classes in block triangular form. For each irreducible diagonal block the exponential at each positive time is strictly positive by adding a scalar multiple of the identity before expanding the exponential series. Its leading exponent is therefore real, simple and strictly dominant in real part by Perron–Frobenius. Use the greatest such exponent $-\lambda$ over all blocks. Survival includes the positive probability of reaching a maximizing block by some fixed time and remaining there thereafter. That contribution alone is bounded below by a positive multiple of $e^{-\lambda t}$ for large $t$. In the matrix exponential expansion the entire leading polynomial thus cannot cancel, and its highest nonzero coefficient must be positive. This permits repeated and nonreal subleading exponents.

Set $r_m=\phi(m\lambda)$ and $h_m(t)=e^{m\lambda t} S(t)^m$. Tilting the competitor's gap law by the density factor $e^{-m\lambda T}/r_m$ gives

```math
p_{m,n}=r_m^n\,\mathbb E_* h_m(A_n).
```

Under the tilted law the gaps remain independent and have positive mean $`\mu_*`$ and all moments. Since $h_m(t)\sim c^m t^{mh}$, the expectation is asymptotic to $`c^m(n\mu_*)^{mh}`$. Indeed the normalized sum obeys the law of large numbers, and its powers are uniformly integrable by the next moment and Jensen's inequality. The bounded case $h=0$ follows directly by bounded convergence. Hence

$$
\lim_{n\to\infty}\frac{p_{m,n+1}}{p_{m,n}}=\phi(m\lambda).
$$

On qualifying trials the probability the residual minimum exceeds $t$ is $\mathbb E S(A_n+t)^m/p_{m,n}$. The same tilt gives the limit $e^{-m\lambda t}$ since $h_m(A_n+t)$ has the same leading asymptotic for fixed $t$. Thus the residual minimum converges in law to an exponential of rate $m\lambda$. As $f$ is bounded and continuous,

$$
\lim_{n\to\infty}\frac{b_{m,n}}{p_{m,n}}
=a_0+\sum_j a_j\frac{m^2}{m^2+(\omega_j/\lambda)^2}.
$$

Both limits are properties of the finite-dimensional sequences already determined above. They are mathematical extrapolations from exact probabilities. No laboratory has to wait for an infinite event sequence.

### Recovering both functions

The transform of $\lambda T$ is $\phi(s\lambda)$, a strictly proper rational function with denominator degree at most $K$. It has a pole at $-1$ by the survival asymptotic, or by integrating the survival exponential polynomial. Two candidate normalized transforms agree at zero automatically and at the measured positive integers up to $2K-2$. Their cross-multiplied difference has degree at most $2K-1$ and also vanishes at $-1$ since both denominators vanish there. Those $2K$ distinct roots force identity. This recovers the distribution, leaving freedom in how its hidden states are arranged.

The second limit as a function of $m^2$ has denominator degree at most $d$ and tends to 1 at infinity. Its cross-multiplied difference has degree at most $2d-1$. Agreement at the first $2d$ positive squares forces identity. Poles and residues give each visible positive frequency in units of $\lambda$ and its weight. When $d=0$ the response is known. Hidden modes with zero weight are outside the conclusion. Even knowing every visible frequency need not identify the full Hamiltonian.

## 4. Two continuous rivals and the cost of finding the difference

Take the same one moving qubit and one idle qubit. On each fresh gap draw an exponential rate from the indicated two-point mixture. Both sources have slowest rate 1.

| Model | Rates | Probabilities | Splitting $\omega$ |
|---|---|---|---:|
| A | 1 and 3 | $1/2,1/2$ | 1 |
| B | 1 and 4 | $1/6,5/6$ | 2 |

In each case $\mathbb E e^{i\omega T}=7/10+2i/5$, using $\ell/(\ell-i\omega)$ conditional on rate $\ell$. The one-slot argument in section 1 now proves equality of all ordinary count-triggered histories under these two different spectra and clock laws. With one surviving clock, qualification through $n$ events changes each mixture weight in proportion to $\phi(\ell)^n$. The mean product of the exchange signs on successful trials is

| Qualifying count | A | B |
|---|---:|---:|
| 0 | $17/20$ | $17/20$ |
| 1 | $33/40$ | $33/40$ |
| 2 | $273/340$ | $111/140$ |
| Limiting value | $3/4$ | $3/5$ |

For the third row the qualification probabilities are $17/64$ and $21/80$. The [script](alias.py) checks the channel equality, both survivor mixtures and the reconstruction of the normalized waiting transforms by rational arithmetic. It also checks Erlang clocks with two successive stages of rate 1. In that case $S(t)=(1+t)e^{-t}$, so $p_{m,n}$ and $b_{m,n}$ are a polynomial in $n$ times $(1+m)^{-2n}$. The calculation isolates the highest powers by finite differences and checks 64 further exact predictions of the inferred recurrences.

**Where this stops.** The procedure identifies what varies in a specified independent copy model. Shared fluctuations in clocks and matter can preserve all relative records. The state cap, restart rule, trusted event and sign operations, and the independence of clocks and object are additional physical inputs. The exponential reference in section 3 is recovered statistically. It is not a functioning clock built for free. Qualification can be extremely rare, and exact rational identification can be unstable near cancellations. A finite menu is no bound on the number of trials needed for reliable reconstruction.

[Earlier work](../Draft-R376/Order.md) used the next label in stationary merged streams to test rate balance. [R376's race arguments](../Draft-R376/Limits.md) required all race sizes in the unrestricted joint inverse problem. The additional operation here is to **keep the losing clocks running** after a counted prefix. Within the finite Markov and spectral assumptions this recovers a common time scale up to an overall choice of unit. These are written mathematical arguments and synthetic checks. No physical measurement or priority claim is made.
