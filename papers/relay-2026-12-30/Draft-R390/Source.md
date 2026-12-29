# A changing signal can force a clock inside its source

**Daniel John Murray · Bounded Observer · R390 · Written proof with finite certificates**

[The two motions](../Draft-R389/Four.md) · [Replay and motion](../Draft-R389/Motion.md) · [Calculation](source.py) · [Output](source.txt)

The changing example of R389 passes every two-reading check and fails a three-reading check. Could a **single fixed Hamiltonian** acting on more than the visible pair explain its records? Yes at any fixed regular resolution. The complete family of ordinary sign records even forces a particular spectrum in the larger system.

Let one turn take $2\pi$ in the chosen units and take $\hbar=1$. For $4\mid N$, inspect any subset of ticks $0,1,2,\ldots$, with $N$ ticks per turn. Repeated turns are allowed. Match the joint probabilities of all signs, including the effects of unread interventions. The experiment uses one pair throughout each run. No coherent path comparison or choice of input state is needed.

| Required of the source | Consequence |
|---|---|
| Fixed finite Hamiltonian and one fixed projective sign with the ordinary projection update, any initial state | At least $15N+1$ dimensions and an energy span of at least $N-1$. Both bounds can be reached together. |
| The sign is the exchange of two visible four-level carriers, with an unread auxiliary system | At least $N$ auxiliary levels. Exactly $N$ suffice with a pure initial auxiliary state independent of the tracial pair. |
| The whole initial state is stationary, including any hidden system | Impossible already at the two starts of the three-reading test. |
| Exact agreement at every real time and every finite length | No finite source of this kind exists. |
| Approximation at arbitrary real times with at most $M$ readings | A single finite Hamiltonian works for every such schedule, with an explicit error bound in section 6. |

A clock here is an internal degree of freedom with distinguishable successive phases. The experimenter supplies the schedule of observations, including which ticks to skip. The bounds concern **the source**. They do not count the apparatus that asks the questions or establish a fundamental energy scale in nature.

## 1. The data that force the cost

Use exactly the varying example of [R389](../Draft-R389/Four.md). For bit pairs $ab,cd$, define

```math
H_{ab,cd}=(-1)^{ac+bd}/2,\qquad U(t)_{ab,cd}=H_{ab,cd}e^{it(b+c+ad)},\qquad W(t)=U(t)H^\dagger .
```

With $S$ the exchange on the two carriers and $C(t)=W(t)\otimes I$, the initial-picture sign is $F(t)=C(t)S C(t)^\dagger$. Put $h=2\pi/N$. In this picture apply the projections $(I\pm F(nh))/2$ in chronological order to $I/16$, retaining each sign. A candidate source has one unitary step $V=\exp(-ihK)$ and one fixed sign $A$. Its initial-picture signs are $A_n=V^{-n}AV^n$. No stationarity of its initial state is assumed. If that state commutes with $K$, every joint probability is invariant under a common shift. This contradicts [the R389 table](../Draft-R389/Four.md), which changes from $1/4$ to zero.

Three features of the target do the work. The [checker](source.py) verifies each by finite arithmetic.

1. There is one direction always giving plus. In the binary ordering its unit vector is
$$
v=(1,1,1,1,\ 1,1,-1,-1,\ 1,-1,1,-1,\ 1,-1,-1,1)^T/4 .
$$
Write $D=vv^\dagger$, $R=I-D$. On the 15-dimensional space $R$ the sign has nine positive and six negative directions. Throughout this paper a projection also denotes its range when the meaning is clear.
2. The response on $R$ distinguishes all starting phases. In ordinary unnormalized trace,
$$
\mathrm{Tr}\big(F(t)F(t+\pi/2)F(t+\pi)\big)=1-\sin t. \tag{1}
$$
Each signed read acts on an operator $X$ by $(FX+XF)/2$ after summation over the outcomes weighted by their signs. Starting in a normalized trace state, the mean product of three signs is the real part of the normalized triple trace. Subtract the always-positive line. The two triples beginning at $t$ and at $t+\pi/2$ therefore have means $-\sin t/15$ and $-\cos t/15$ in $R/15$.
3. Unread randomized inspections can erase all memory within $R$. Let
$$
\Phi(X)=\frac1N\sum_{j=0}^{N-1}\frac{X+F(jh)XF(jh)}2,\qquad
\mathcal P(X)=D\mathrm{Tr}(DX)+R\mathrm{Tr}(RX)/15 .
$$
In operator norm on the Hilbert–Schmidt space,

```math
\|\Phi^{128}-\mathcal P\|<1/16 . \tag{2}
```

Hence the only operators commuting with all grid signs are the span of $D,R$. Indeed a commuting operator is fixed by $\Phi$, and (2) forces its component orthogonal to this span to vanish. In particular the tuple on $R$ is irreducible. An invariant proper subspace would give a commuting projection there.

These facts also imply that the target law is a mixture of weight $1/16$ on all plus and $15/16$ on the tracial active sector. The active sector and the positive line persist through every intervention.

## 2. A directly testable bound for independent preparations

Suppose every measured history distribution agrees to total variation error at most $\delta$, uniformly over all finite schedules. With a tracial pair and arbitrary **independent** auxiliary state on $r$ levels,

$$
r\ge N(1-8\delta/3). \tag{3}
$$

Choose a starting offset $j$ uniformly from the $N$ ticks. Leave the source alone until then. The tester trying to guess $j$ receives no offset. Everything it does from that point is relative to the first reading. It succeeds only if the first reading is minus and it then guesses $j$ correctly.

In the target, minus has probability $6/16$ and places the state in $R$. Apply unread readings, each at a uniformly chosen relative tick in a fresh turn. Irrespective of the offset this applies $\Phi$ repeatedly because a shifted grid is the same grid. By (2) the state approaches $R/15$. Measure a triple from section 1. Repeat the erasure before each new triple on the **same** carriers. The two empirical means identify the phase with arbitrarily high probability.

For an explicit finite version choose $0<\eta<1$, $s=\sin(\pi/N)$ and take
$$
m=\left\lceil1800\log(8/\eta)/s^2\right\rceil,\qquad
k=\left\lceil\log_{16}(8m/\eta)\right\rceil .
$$
Use $m$ triples of each type and $128k$ unread random readings before each. With ideal erasures the two empirical means each have error at most $s/30$ except with combined probability at most $4\exp(-ms^2/1800)\le\eta/2$ by the independent bounded-sign tail bound. The two-dimensional error is then less than half the minimum spacing $2s/15$. By (2) and the trace norm bound by $\sqrt{15}$ times Hilbert–Schmidt norm on $R$, trace distance from the erased state is below $2\cdot16^{-k}$ after each erasure, whatever the preceding recorded results. Summing the conditional errors costs at most $\eta/2$. Thus success has probability at least $(6/16)(1-\eta)$.

In a candidate let $E_j$ be the effect for first getting minus and then guessing $j$. These positive effects sum to at most the fixed negative projection $P_-$ because the later protocol is common to all offsets. Every evolved candidate state satisfies $\rho_j\le I/16$. Therefore

```math
\frac1N\sum_j\mathrm{Tr}(\rho_j E_j)\le\frac{\mathrm{Tr}\,P_-}{16N}
=\frac{6r}{16N}.
```

Randomization averages deterministic schedules, so the same error promise applies to success. This gives $r\ge N(1-\eta-8\delta/3)$ at the finite length above. Let $\eta$ decrease to zero for (3). The inequality uses unconditional probabilities.

## 3. Even an arbitrary initial state needs a cyclic set of sectors

Here is a separate **exact** argument. It drops the independent preparation and permits any finite dimension and fixed sign.

**Recover arbitrary words.** Some unbounded sequence $q$ has $V^{qN}\to I$, by taking positive differences among arbitrarily close powers in the compact unitary group, or multiples of an exact period. Any list of nonnegative labels $n_1,\ldots,n_\ell$, even out of order, can be inspected in order at $n_i+iqN$ for large $q$. Target operators are unchanged by the extra turns. Candidate operators converge to $A_{n_i}$. Thus agreement holds for all words in the labelled projections, including unread outcomes, also after a common starting shift $j$.

**Remove dependence on the unknown starting state.** Choose finitely many labels generating the matrix algebra of all $A_n$, including the first $N$. Average their unread measurement maps with strictly positive weights. Each unread map is the orthogonal projection on the operators commuting with that sign. Their average is positive as a Hilbert–Schmidt operator with spectrum in $[0,1]$. Its powers converge to the projection onto the joint commutant, since a vector fixed by the average must be fixed by every constituent.

Decompose the adjoint-closed family into minimal invariant subspaces. Off-diagonal state blocks make no contribution to measurement traces. Within an irreducible restriction every commuting matrix is scalar, by taking spectral projections of its Hermitian parts. Thus the limiting unread operation replaces each diagonal block by its normalized trace state times its weight. For the target the limit uses precisely the two sectors in section 1.

**Identify the trace laws.** Insert arbitrarily many such unread operations before each repetition of any chosen word. In the limit the trials are conditionally independent given the block. For each two distinct probability tables among the finite lists of target and candidate blocks, select one word on which they differ. Repeated trials of this finite separating list recover the table with probability tending to one by the law of large numbers. Equality of all finite trial laws forces equality of their limiting distributions.

For every offset $j$, some candidate block must realize the normalized active trace law at that offset. The all-plus law must also occur. The $N$ active laws are distinct by (1). Compare them using the same relative labels, with the candidate state advanced by $V^j$.

**Count the dimensions.** In the active trace law the minus fraction is $6/15=2/5$. Each matching block has dimension a multiple of five. For a word $u$, write $X_u$ for the product of its projections in time order with the latest on the left, $B_u=X_u^\dagger X_u$. Reading the reverse of $u$ followed by $w$ has tracial probability $\tau(B_u B_w)$ by cyclicity. The matrix of these probabilities is a Gram matrix of rank at most the square of the block dimension.

For the four quarter phases and words of length at most four, the [checker](source.py) certifies rank at least 120 on $R$. Every shifted law includes those absolute phases, by choosing the appropriate labels. Therefore dimension ten is too small. Each active block uses at least fifteen dimensions and at least six minus directions. With the all-plus block the dimension is at least $15N+1$. For the ordinary swap with an auxiliary system, $6r\ge6N$.

**The spectrum forced by the records.** For each active law take the span of all irreducible restrictions with that trace law. Spans for distinct laws are orthogonal. Indeed the orthogonal projection from one irreducible restriction to another intertwines all signs. If nonzero it is a scalar times a unitary equivalence, by applying the commuting-matrix argument to its two squared moduli. That would give identical trace laws.

Conjugation by $V$ advances the labels by one in $V^\dagger A_nV=A_{n+1}$. The algebra generated by the shifted labels is a subalgebra of the same finite dimension and hence the original algebra. Thus $V$ sends each active span into the next, preserving irreducibility. Cycling the dimension inequalities gives equality. Take an eigenvector of $V^N$ in the first span. Its first $N$ translates are mutually orthogonal. On their span $V$ acts as the cyclic shift with a phase on wrapping. Its eigenvalues contain $N$ equally spaced phases. For $V=e^{-ihK}$ this requires $N$ energies distinct and equally spaced modulo $N$ with spacing one. The energy span is at least $N-1$.

In fact, an orthonormal eigenbasis of $V^N$ on the first active span generates at least fifteen mutually orthogonal cycles, since different translates belong to orthogonal spans and equal translates preserve inner products. If the total energy span is exactly $N-1$, each cycle must use the same equally spaced levels from the minimum to the maximum, each level with multiplicity at least fifteen. For a larger span the phase conclusion only fixes the cycle spacing modulo $N$.

For $r=N$ each active span is a single fifteen-dimensional irreducible restriction, exhausting all minus directions. In an active block, agreement at identical phases a turn apart makes their signs equal, since normalized trace of their squared difference is zero. Hence $V^N$ commutes with the signs there and is scalar. Its phase is common across the orbit. The other $N$ dimensions always give plus.

**Finite horizon for exact exclusion.** For a proposed candidate dimension $d$, it suffices to match all words of at most $d^2+256N-1$ ticks. The alphabet is skip, plus, minus. Each symbol applies the corresponding unnormalized update then advances the source one tick. The candidate has a linear state of dimension $d^2$ and the target keeps $N$ labelled matrix slots of dimension $16^2$, cycling the phase each tick. In their direct sum the spans reachable from the joint initial vector by words of length at most $k$ stop growing by $k=d^2+256N-1$. Equality of two consecutive spans gives invariance under all three updates. The trace difference is a linear functional, so vanishing up to that length implies vanishing forever. This is an exact finite exclusion criterion with a potentially very large number of tests.

## 4. A source reaching both bounds

Use a rotor with basis $|j\rangle$ for $`0\le j<N`$. On its Fourier modes with amplitudes $e^{ikjh}/\sqrt N$ take the generator $K_0$ with eigenvalues $k=0,\ldots,N-1$. One tick sends $|j\rangle$ to $|j+1\bmod N\rangle$. Define

$$
B=\sum_j |j\rangle\langle j|\otimes C(jh),\qquad
K=B^\dagger(K_0\otimes I)B,\qquad A=I\otimes S .
$$

Start in $|0\rangle\langle0|\otimes I/16$. In the frame given by $B$, evolution simply shifts the rotor and the fixed sign at phase $j$ is $F(jh)$. The localized rotor stays localized at each inspection. This reproduces every history. The energy span is $N-1$. For an unrestricted sign one may use this shifted frame on the $15N$ active dimensions and replace the always-positive part by a single unmoving plus direction, with initial weight $1/16$ there. This attains $15N+1$.

**The original three readings need only $N=4$ in this construction.** One tick takes $\pi/2$. Read at ticks $0,2,4$ or $1,3,5$ and discard the middle answer. The same fixed 64-dimensional source gives mismatch probabilities $1/4$ and zero. Four auxiliary levels are proved necessary for the **full quarter-grid family**. The two triples alone have no such lower bound here. The source generates the changing comparison under a fixed coupling. It has no input telling it which ticks will be inspected.

## 5. What the finite certificates check

The entries of $W$ are polynomials of degree at most three in $z=e^{it}$ with denominator four. The checker constructs $16F(t)=\sum_{\ell=-3}^3 G_\ell z^\ell$ with integer matrices. It multiplies out the coefficients of $F(t)v$ and of the triple trace at $z,iz,-z$ to verify the fixed line and (1).

For (2), conjugation by $F(t)$ has frequencies up to six. The uniform grid average for all $N\ge8$ therefore selects exactly its constant coefficient. The four-point case is evaluated separately. The checker represents $\Phi-\mathcal P$ on vectorized matrices at exact integer scale $L_0=15\cdot 2^{19}$. The initial norm is at most one since $\Phi$ is a positive contraction on operator space and fixes the range of $\mathcal P$. Seven successive squarings give $\Phi^{128}-\mathcal P$. Rounding real and imaginary entries back to the scale after each product contributes Frobenius error at most $256\sqrt{2}/(2L_0)<1/40000$. If the preceding operator error is $e$, the new one is at most $2e+e^2+1/40000$. Starting from zero, seven steps leave this bound below $1/16-1/20$. The final rounded Frobenius norm is below $1/20$ in both cases. Integer ranges are checked before products and summation.

For the history rank the checker starts at $R$ and repeatedly applies $X\mapsto PXP$ with any of the eight quarter-phase sign projections. These are exactly the operations adjoining a first reading to an effect. It clears powers of two and reduces the Gaussian integer entries modulo 257 with $i\mapsto16$ since $16^2=-1$ there. A nonzero minor after reduction was nonzero before it. Successive lower bounds are 5, 21, 89 and 120. Only a lower bound on the complex dimension of the span is used.

## 6. Finite approximation for arbitrary real schedules

The impossibility of exact agreement on all grids does not require a large discrepancy in short experiments. Keep section 4's Hamiltonian and exchange, with $n=L+6M+3$ levels in place of $N$ (divisibility is unnecessary here). For up to $M$ readings, prepare a pure rotor state independent of the tracial pair. Put the following amplitudes on Fourier modes $3M,\ldots,3M+L-1$ and zero elsewhere,

```math
a_j=\sqrt{\frac2{L+1}}\sin\frac{(j+1)\pi}{L+1},\qquad 0\le j<L .
```

Let $f(\theta)=\sum_j a_j e^{i(3M+j)\theta}$. For any sign event and any real schedule $t_1,\ldots,t_m$ with $m\le M$, let $p(\theta)$ be its ideal probability when all times are shifted by $\theta$. The finite source gives **exactly**

```math
\int_{-\pi}^{\pi} |f(\theta)|^2 p(\theta)\,\frac{d\theta}{2\pi} . \tag{4}
```

In the shifted frame, the initial wave for a pure input $\psi$ is $f(\theta)C(\theta)\psi$. The initial dressing adds frequencies from zero through three. Translation by time $t$ replaces the argument by $\theta-t$. Each projection multiplies by a matrix with frequencies between $-3$ and $3$. Hence all intermediate frequencies stay in $0,\ldots,n-1$ and evaluation on the $n$ sites loses nothing. The final squared norm is its circle integral by Fourier orthogonality. Following each starting angle through the translations gives the shifted word of projections acting on $C(\theta)\psi$. Averaging over a tracial input cancels the initial unitary pointwise, proving (4).

Every event probability $p$ is a real trigonometric polynomial of degree at most $6M$. The [Bernstein inequality](https://arxiv.org/abs/1903.10801) applied twice to $p-1/2$ gives $`\|p''\|_\infty\le18M^2`$. The density in (4) is even. Its cosine mean is $\sum_{j=0}^{L-2}a_j a_{j+1}=\cos(\pi/(L+1))$ by the sine recurrence and zero boundary values. Using $\theta^2\le(\pi^2/2)(1-\cos\theta)$ on this interval and Taylor's theorem, the total variation error is bounded uniformly by

$$
\min\left(1,\frac{9\pi^4 M^2}{4(L+1)^2}\right).
$$

The order of the limits matters. One finite source achieves any requested tolerance at fixed reading count. Increasing the number of readings indefinitely allows hidden phases to become distinguishable. [Direct propagation](source.txt) checks the grid construction and (4) on selected schedules. The simulated errors do not establish optimality of the bound.

## 7. Scope and related ideas

The comparison resembles [deterministic programming of sharp observables](https://arxiv.org/abs/1412.0419) and [finite autonomous clocks](https://arxiv.org/abs/1607.04591). The proof uses ordinary sequential sign histories at one input. The lower bound allows the candidate to change its hidden state after each reading. It does not presume interchangeable clock programs or a known tensor factor for the general bandwidth result. The finite linear span calculation is related to [realization questions for quantum processes](https://arxiv.org/abs/2209.11225).

The failure of stationarity seen by the pair can arise from a nonstationary internal clock in a closed system with a fixed law. The price grows with resolution under these stated comparisons. The construction leaves the initial phase, measurement resources and the origin of the Hamiltonian unexplained. These are model results for review, without a physical test or a Lean proof.
