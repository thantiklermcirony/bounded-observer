# Blank memory, waiting and the cost of a law

**Daniel John Murray · R393 · Mathematical research draft**

[Time interval theorem](Layers.md) · [Finite checks](access.py) · [Output](access.txt) · [Reader costs](Reader.md)

Two Hamiltonians can agree to extraordinary accuracy on everyday experiments and disagree about the free energy of an entire system. Can a more ingenious observer expose them? The first result uses one controlled comparison and allows an arbitrary quantum system. The second optimizes over reversible experiments with a given number of opportunities to interrogate specified clocks.

## 1. One controlled comparison on an arbitrary system

Use $C,\mathcal Z,\rho,H,\beta$ from [Layers](Layers.md), with no requirements on question pairs and no stationarity. Let $n\ge1$ be the scale of interest. Add a register of dimension $D$ initialized in one pure state with zero Hamiltonian during waits. Let $J$ embed the system with this register blank and $V$ be any known unitary on both. Compare
$$
 A_t=(U_t\otimes I)VJ,\qquad B_t=VJ U_t
$$
using a coherent control in equal superposition. Correct one arm by a known phase $e^{iud}$, $t=\beta u/n$. The probability at the nominally dark port is

```math
 p(u)=\tfrac14\|(A_t-e^{iud}B_t)\sqrt\rho\|_2^2 .
```

Here $`\|\cdot\|_2`$ is the Hilbert–Schmidt norm. The control and the ability to perform both orders are supplied. This is a variant of an established way of comparing energy changes by [interferometry](https://arxiv.org/abs/1301.7030). No total work measurement or energy-conserving implementation of $V$ is assumed.

Let $w(u)=2/[\pi(1+u^2)]$ on $u\ge0$, and $`\bar p=\int_0^R w(u)p(u)\,du`$. This is the weighted probability **without** renormalizing after truncation. We obtain the finite bound
$$
 \boxed{e^{-(C+2)/n}\ \le\ e^{-d}D^{1/n}+2\sqrt{\bar p}+\frac4{\pi R}.} \tag{1}
$$
For fixed $d$, a phase indicating an energy drop of $nd/\beta$ costs at least $d-(\log D)/n$ in initial free energy per unit as $n$ grows, with vanishing port errors and growing $R$. The blank register itself contains $\log D$ nats of purity relative to a uniform register.

**Proof.** For each eigenvector $a$ of $\rho$ of weight $r_a$, form two distributions on energies $E_h$ by measuring energy in $|a\rangle$ or in $VJ|a\rangle$ (including degeneracy and tracing out the register in the latter). Average both with weights $r_a$. Use the same $L=\log r_a+\log\mathcal Z+\beta E_h$ in each. The first distribution has mean $C$ and $\mathbb E_0 e^{-L}=1$. The second satisfies $\mathbb E_1 e^{-L}\le D$ since $VJJ^\dagger V^\dagger\le I$ and the partition sum with the register is $D\mathcal Z$. Write $\phi_s(u)=\mathbb E_s e^{-iu L/n}$. Taking diagonal entries of $A_t-e^{iud}B_t$ against $VJ|a\rangle$, with phases $(r_a\mathcal Z)^{-iu/n}$ and weights $r_a$, gives
$$
 |\phi_0(u)-e^{-iud}\phi_1(u)|\le 2\sqrt{p(u)}.
$$
Use the half-Cauchy transform and Jensen as in equation (2) of [Layers](Layers.md). This proves (1). Neither eigenvectors of $\rho$ nor thermal measurements need to be available to the observer.

**A concrete prediction.** For $n$ tracial independent clocks with $H_{\rm free}=-g\sum_iY_i$, map the full sign basis injectively into the $k$-plus layer times a register of dimension
$D=\lceil 2^n/\binom nk\rceil$. Ranking input words and taking quotient and remainder produces such a map. Extend that permutation of basis subsets to a full unitary. With $d=G(2k-n)/n$,
$$
 p(u)=\tfrac12[1-\cos(Gu/n)^n].
$$
The input phase averages away on this scale. For each fixed $u$ this tends to zero. If $2k/n-1\to q$, then $\log D/n\to I(q)$. Any system matching this whole comparison, at vanishing port error on every fixed bounded range of $u$, must therefore pay at least $Gq-I(q)$ per clock in the limit. The required time resolution is of order $\beta/n$.

## 2. Optimize over bounded experiments

We compare actual dynamics with a **specified** reference. Both run on the same $d_0=2^n$ dimensional space with initial state $I/d_0$. No hidden register comes with the source. The reference has labelled Pauli axes and Hamiltonian $H_{\rm free}$. The challenger $H$ can be any Hermitian matrix on that space. Independent sites are part of the comparison target here. See [Infer](Infer.md) for the separate question of how site claims can be justified.

The observer has a pure workspace of dimension $D_n\ge4$ including controls and retained records. It may make $M_n\ge1$ calls to the unknown wait unitary, each at any delay in $[0,T]$, separated by arbitrary common unitaries. Delay choices controlled by a finite register are allowed, with no other hidden evolution during waits. All run-dependent information, randomness and entropy outlets before the final measurement must be included or coherently retained. The final measurement is arbitrary. The design may know both candidates. The resource restriction is on memory and queries, leaving circuit complexity, precision, clock preparation and total elapsed time separate. Readout feedback fits if implemented reversibly with all its records included. A supply of uncounted fresh blank labels changes this problem.

Let $\Delta_n$ be the maximum total variation of output laws over these experiments. Suppose
$$
 \frac{\log(D_n M_n)}{n}\longrightarrow b\ge0.
$$

**Theorem.** Among all sequences with $\Delta_n\to0$ the least possible limiting initial price per clock is precisely

```math
 \boxed{R_G(b)=\max_{I(q)\le b,\ 0\le q\le1}\{Gq-I(q)\}.} \tag{2}
```

Every such sequence has at least this liminf. One family attains the limit with exactly the reference initial local rates and the reference energy span. This is the same function as in [Layers](Layers.md). Here the argument measures the observer's resources, with no specified speed at which $\Delta_n$ must vanish.

### A. How a difference can hide

If two waits coincide off a common subspace of rank $r$, their difference including the workspace has rank at most $D_n r$, even for a coherent choice of durations. By telescoping products the two completed unitaries differ by rank at most $M_nD_n r$. For a final event with effect $E$, the difference of the two pulled-back effects has norm at most one and its compression to the kernel of the unitary difference is zero. Its positive eigenspace therefore has dimension at most $M_nD_n r$ by the dimension formula for an intersection. The input has largest eigenvalue $1/d_0$. It follows that
$$
 \Delta_n\le \min(1,M_nD_n r/d_0). \tag{3}
$$
The bound includes arbitrary coherent feedback in this model. For a general input one may instead use the sum of the largest $\min(M_nD_n r,\dim)$ eigenvalues, by maximizing a projection expectation.

Use $H_a$ of [Layers](Layers.md). Only words with $|S|>a$ differ. If $b<\log2$, take $a$ rounded up with the correct parity near $nq_{b_n}$ where $b_n=(\log(D_n M_n)+\sqrt n)/n$. For large $n$, $b_n<\log2$. The exponential moment bound $\Pr(|S|>a)\le2e^{-nI(a/n)}$ follows by optimizing $\cosh(t)^n e^{-ta}$. Thus $\Delta_n\le2e^{-\sqrt n}$ and the limiting price is $R_G(b)$. For $b\ge\log 2$ just use the reference.

### B. How any sufficiently widespread difference can be found

Fix a wait and put $W=U_{\rm free}^\dagger U$. One unknown call followed by a known unitary realizes either $I$ or $W$. Write $D'=\lfloor D_n/2\rfloor$ and reserve a control qubit. On the remaining $d_0D'$ dimensional space the eigenvalues of $W$ are each repeated $D'$ times. For a fixed chord length $0<\eta<1$, choose a maximal family of disjoint eigenvector pairs whose eigenvalues differ by at least $\eta$. Write $\ell$ for the number of pairs.

The occupied input is a uniform mixture of $d_0$ orthogonal labels. Select $\min(d_0,M_n\ell)$ of them, assigning each once to a round with at most $\ell$ assigned in any round. Begin the control in equal superposition. In a round map the assigned labels to distinct chosen pairs, one member in each arm. Map all other occupied labels to the same unused eigenvectors in both arms. For $s$ assigned labels this takes $d_0+s\le d_0 D'$ vectors. Each arm's map extends to a unitary. Apply the relative wait and undo the maps. Each occupied label returns to itself with a phase. Its two phases differ only in the assigned round. A final dark-port test therefore gives
$$
 \Delta_n\ \ge\ \tfrac{\eta^2}{4}\min(1,M_n\ell/d_0). \tag{4}
$$
Neither clock inversion nor a controlled version of the unknown evolution is needed. The mappings and the reference inverse can be costly to implement.

If $\Delta_n\to0$, then $\ell=o(d_0/M_n)$. All unpaired eigenvalues have pairwise distance less than $\eta$ by maximality. Choosing one of them as $c$ gives a unit phase with at most $2\ell/D'$ eigenvalues of $W$ outside the $\eta$-disc about $c$, counted with multiplicities on the source. This statement is uniform in the chosen delay for each fixed $\eta$.

### C. Return to the price

Take $q>0$ with $`I(q)<b`$ and a layer with $2k/n-1\to q$. Its rank $d_0 p_k$ greatly exceeds $d_0/(M_nD')$. The normalized trace of $W$ on this layer is within $\eta+o(1)$ of $c$, since the projection onto exceptional eigenvectors has trace on the layer at most its rank. The same estimate applies on the full space. More generally the mean absolute diagonal discrepancy on any such layer in any basis is at most $\eta$ plus twice the exceptional rank divided by the layer rank.

At $t=\beta u/n$ the full normalized trace of $U$ therefore differs from $c\cos(Gu/n)^n$ by at most $\eta+o(1)$, working in the reference sign basis. The normalized trace on the layer differs from $c e^{iGu(2k/n-1)}$ by the same bound. First hold $u$ fixed and then let $\eta\downarrow0$. In the notation of [Layers](Layers.md), with $\phi$ the full mixture and $m=n$, the common scalar from $\rho$ and $\mathcal Z$ cancels in modulus. Thus
$$
 |\phi(u)-e^{-iuGq}\phi_k(u)|\longrightarrow 0.
$$
This conclusion uses no limit for the absolute phase $c$. Integrate against $w(u)$ by dominated convergence, since the differences are at most two. Equation (2) of [Layers](Layers.md) used exactly this comparison, giving here
$$
 e^{-(C+2)/n}\le e^{-Gq}p_k^{-1/n}+o(1).
$$
Hence $\liminf C/n\ge Gq-I(q)$. Continuity, optimization over $q$ and nonnegativity of relative entropy complete the proof of (2).


## 3. An exact finite experiment

Take $n-a$ a positive multiple of four. Let $`j=(|S|-a)_+/2`$ in the sign basis of [Layers](Layers.md). Replace the correction in $H_a$ by

```math
 H_{\rm odd}=H_{\rm free}+2g\,f(j),\qquad
 f(0)=0,\quad f(j)=2\lfloor(j-1)/2\rfloor+1\quad (j\ge1).
```

Every nonzero correction is an odd multiple of $2g$. The difference from $H_a$ has norm at most $2g$, so its price differs by at most $4G$ in total. The correction is even in $S$, preserving every initial local half-rate. The maximum energy is $g(2n-a-2)$ at $S=-n$, the minimum $-g(a+2)$ on the positive side, giving span $2gn$. Taking thresholds rounded to these multiples preserves the limiting prices. The absolute deficit in each local score at any delay is at most $2\Pr(|S'|>a)$.

Let $r$ count words with $|S|>a$ and suppose $r\le d_0/2$. At $`t_*=\pi/(2g)\le T`$, following the unknown wait by the inverse reference gives the identity or the reflection with negative space exactly those $r$ words. The inverse is a known product of single-site sign operations up to phase. For $D\ge4$ pure workspace dimension and $M$ calls the optimal output distance is exactly
$$
 \boxed{\Delta=\min(1,MDr/d_0).} \tag{5}
$$
For the upper bound apply (3) at **all** delays. For attainment, encode each occupied label as an equal superposition of its own two orthogonal basis vectors. The $d_0$ pairs are disjoint. Assign $\min(d_0,MDr)$ labels once each to rounds with at most $Dr$ per round. In any round with $s$ assigned labels, permute one member of each assigned pair into the negative space. Put every other member of the occupied pairs into the positive space. There is room because $D(d_0-r)\ge2d_0$. Complete the permutation arbitrarily on unused directions. Apply the relative wait, invert the permutation, and repeat. Measuring the antisymmetric superposition within each original pair flags exactly the assigned fraction in the modified model. It never flags the reference. This proves attainability, including a final partially filled round.

For $n=64,a=32$ the dimension fraction is $449447027155058/2^{64}$. The first perfect distinction requires **10,261 calls with two blank bits**, or **one call with sixteen blank bits**. Fifteen blank bits do not suffice in one call. These are exact integer counts in the model. They leave the lab's implementation of permutations and external schedule unpriced. The eight-clock case $a=4$ needs four calls with two blank bits. [The calculation](access.py) checks this case as a sequence of isometries, retaining the full mixed input, and verifies more sizes by counting. Sequential unitary discrimination with freely prepared inputs has a substantial literature, including [Duan, Feng and Ying](https://arxiv.org/abs/quant-ph/0601150). The constraint here is a tracial source with a limited initial blank space and no fresh resets.

## 4. What is physically established?

The same scarcity of exceptional states appears twice. It limits what local readings can certify and what a memory-limited experiment can reach. In the second ideal model, doubling the number of calls buys the same increase in **logarithmic reach** as one extra blank bit. Neither assertion equates the physical costs of a memory bit and an elapsed wait.

[Inside](Inside.md) gives an autonomous variant at bounded interaction strength. The lower bound does not identify a unique dynamics even when the full initial price is forced. The experiment assumes arbitrary known reversible controls and counts only pure workspace and calls. In a universe that includes its own observers, the ability to construct those controls and time the waits has to be justified. [Reader](Reader.md) tackles an autonomous task under specified sources. Its price and this one cannot simply be added.
