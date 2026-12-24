# A battery can keep its entire energy histogram while losing its phase

**R79 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Local research**

[Calculation](check.py) · [Results](results.txt) · [Lean](Return.lean) · [Compiler](Lean-log.txt) · [R78 memory test](../Memory/README.md)

A nine-level reference can return exactly the same energy probabilities after every use of a meter. In the example below the first phase response is **0.51320**. After 100 uses it is **0.04746**. The meter still reads the energy axis as accurately as before. This is an explicit calculation for one apparatus. The decay curve is an experimental prediction conditional on its implementation.

There is also a general limit. With a finite nondegenerate ladder as the only reusable phase reference, steady sensitivity to the phase of independent input qubits is impossible under the rules below. Correlations with old records are allowed. We bound the sum of squared responses over any finite number $m$ of uses by a constant times $\sqrt m$ for fixed ladder size. This forces the average to vanish. Convergence of the infinite sum remains open in general.

## 1. What has to come back?

Here the signal energy is $H_S=|1\rangle\langle1|=(I-Z)/2$ in gap units. This choice differs from the [R78 battery task](../../R78/Terminal/README.md), where $X$ was the energy axis. A phase between two states of exactly the same energy is outside the present obstruction.

A single device reports two classical signs $s,t$. As in R78, let $a,b,v$ be half the difference of the means of $s,st,t$ on opposite eigenstates of $Z,Y,X$, respectively. Define $r=\sqrt{b^2+v^2}$. The result concerns the two components that compare different signal energies. The instrument can produce any four effects $E_{st}$ consistent with the specified dynamics. We make no diagonal-filter assumption here.

The reference energies are $0,\ldots,N$, with one state per level and $N\ge1$. The input is independent of the reference. Dynamics conserve total energy. Pointer labels are invariant under time translation. We permit fresh uncorrelated ancillas in states commuting with their Hamiltonians and discard all outputs except the reference after each use. A record may persist in isolation and be correlated with the reference. Only the ladder takes part in the next operation. Any further memory fed back into the apparatus would have to be modelled too. The instruments can vary according to a schedule fixed independently of previous outcomes.

The return test compares the reduced reference before and after one use on an **unlabelled maximally mixed signal**. A uniform random choice of either eigenstate on any chosen axis realizes that marginal. Keep the choice secret from the apparatus. Requiring return on every signal is stronger. Requiring return after each measurement outcome is stronger still.

## 2. A simple energy witness when the signal and ladder exchange energy alone

First allow auxiliary systems only at fixed energy. The output contains a qubit with the same gap. Set

- $p=\Pr(1\text{ out}\mid0\text{ in})$,
- $w=\Pr(0\text{ out}\mid1\text{ in})$,
- $d=(p+w)/2$.

The corresponding mean energy changes of the reference are $-p$ and $+w$. The difference between the two final mean reference energies is $2d$. This can be estimated without measuring the reference before the interaction.

Let $z_{st}=\langle0|E_{st}|1\rangle$. The components of $(v,b)$ are signed sums of $`\mathrm{Re}\,z_{st}`$ and $`-\mathrm{Im}\,z_{st}`$. Hence $r\le\sum_{st}|z_{st}|$. Resolve each effect by the output signal energy. Positivity bounds each off-diagonal magnitude by the geometric mean of its two diagonal entries. Summing at each final energy and applying Cauchy–Schwarz gives
$$
r\le \sqrt{(1-p)w}+\sqrt{p(1-w)}\le\sqrt{(p+w)(2-p-w)}.
$$
Consequently
$$
\boxed{d\ge (1-\sqrt{1-r^2})/2.}
$$

| Required responses | Minimum mean drift with the input sign retained | Minimum separation of the two final mean energies |
|---|---:|---:|
| $b=v=1/2$ | 0.1464466 | 0.2928932 |
| $b=v=1/\sqrt3$ | 0.2113249 | 0.4226497 |

Values are rounded in gap units. They are necessary conditions. If the returned states on the two energy inputs each have trace distance at most $\tau$ from the initial state, $d\le N\tau$ since the reference energy lies in $[0,N]$. Even perfect cancellation of the unlabelled drift fails this two-input check. When other systems can exchange energy, the measured reference drift alone need not obey this bound.

## 3. A meter that defeats every unlabelled population check

Write $q=1/\sqrt3$. Within each total energy $j=1,\ldots,N$ consider the ordered basis $|0,j\rangle, |1,j-1\rangle$. Use the two-dimensional effects

```math
E^{(j)}_{st}=\tfrac14[I+q(sZ+tX+stY)].
```

They have rank one. For each outcome choose a bra whose outer product gives this effect, using the same phase convention in every sector. The first bra entry is $\sqrt{(1+sq)/4}$ and the second is $tq(1-is)$ divided by four times the first. Map the bra to the balanced state $(|0,j\rangle+|1,j-1\rangle)/\sqrt2$. At $j=0,N+1$ keep only the available bra entry and prepare the sole state at that energy. For each outcome take the coherent direct sum of the sector maps. The four operators satisfy completeness and commute with total energy. An isometry writing their labels into a degenerate pointer extends to a unitary separately within each energy sector. Every trial consumes a fresh blank record.

Start from the pure reference with equal positive amplitudes on all $N+1$ levels. A maximally mixed input gives each interior sector two equally populated alternatives. The balanced output restores those populations exactly, while the end sectors keep their initial populations. The uniform reference histogram is therefore invariant. The labelled changes in section 2 have $p=w=N/[2(N+1)]$.

Let $`c^{(j)}_n`$ denote the real nonnegative adjacent reference coherence at levels $n,n+1$ after $j$ unlabelled uses, with $`0\le n<N`$. Initially $`c^{(0)}_n=1/(N+1)`$. The four effects on the next signal have the same formula as the sector effects with the coefficients of $X,Y$ multiplied by $`C_j=\sum_n c^{(j)}_n`$. Thus
$$
a_j=q,\quad b_j=v_j=qC_j,\qquad c^{(j+1)}=T c^{(j)} .
$$
The nonzero entries of $T$ are
$$
T_{n,n}=\tfrac12+\tfrac{\sqrt2-1}{4}(\mathbf1_{n=0}+\mathbf1_{n=N-1}),
\qquad T_{n,n+1}=T_{n+1,n}=\tfrac14.
$$
To see the recursion, trace the output signal. Each fixed input and output energy contributes the product of the two adjacent preparation amplitudes times the input probability $1/2$. Inside the ladder each product is $1/2$. On a boundary a sole state contributes amplitude one on one side of a surviving pair. This replaces $1/4$ by $\sqrt2/4$ in the corresponding diagonal term.

| Reference levels | First $b=v$ | After 10 uses | After 100 uses | Uses until half the initial response |
|---:|---:|---:|---:|---:|
| 5 | 0.461880 | 0.236798 | 0.000696 | 11 |
| 9 | 0.513200 | 0.385761 | 0.047462 | 28 |
| 17 | 0.543388 | 0.475920 | 0.235052 | 81 |
| 33 | 0.559855 | 0.525098 | 0.399307 | 262 |

**Exact total response for this device.** Set $P_n=2n(N-1-n)+N(2+\sqrt2)$. Direct substitution including both ends gives $(I-T)P=\mathbf1$. Thus $P^\top c^{(j)}-P^\top c^{(j+1)}=C_j$. The nonnegative sum of the $C_j$ is bounded by the initial weighted value. It follows that $C_j$ and then $P^\top c^{(j)}$ tend to zero. Summing the polynomial in $n$ gives
$$
\boxed{\sum_{j=0}^\infty\frac{v_j}{v_0}
  =\frac{(N-1)(N-2)}3+N(2+\sqrt2).}
$$
For the nine-level meter this is 41.31371 initial-response equivalents. Weak late responses contribute fractions. This is a sum of contrasts, not a count of independent successful runs.

## 4. Even arbitrary stationary energy supplies cannot make the response permanent

We now allow energy exchange with arbitrary initially stationary, independent ancillas. Write

```math
c_n=|\rho_{n,n+1}|,\qquad C=\sum_n c_n\le1,\qquad
\delta=\sum_n(c_n-c'_n)_+,\qquad K=\lfloor(N+1)^2/4\rfloor .
```

Primes describe the unlabelled returned reference. The upper bound on $C$ follows from positivity and the arithmetic mean inequality. The deficit $\delta$ compares the magnitudes entry by entry. It obeys $`\delta\le\|\rho-\rho'\|_1`$ by testing the difference against the partial one-step shift with phases chosen to align its adjacent entries.

**Two bounds.** For one use and for $m$ successive uses, respectively,
$$
\boxed{r^2\le 4NK\delta+4(3NK+1)\sqrt{2\delta},}\tag{1}
$$
$$
\boxed{\sum_{j=0}^{m-1}r_j^2\le 4NK+4(3NK+1)\sqrt{2m}.}\tag{2}
$$
In particular, **exact return of all adjacent magnitudes already implies $b=v=0$**. Even if the ladder can change on every use, the average squared response vanishes. The bounds permit sparse exceptional uses. They are weak for large $N$ and give no optimal scaling claim.

Each $r_j$ uses the unconditional reference marginal at step $j$. It is the response estimated by running independent repetitions of the protocol and averaging over all earlier records. The input mixture is always the same, regardless of the axis used to estimate that response. Feedback from a separate memory, postselection and a fresh coherent source would change the assumptions.

### 4.1 Transfer amplitudes

For initial signal $i=0,1$ and reference level $n$, group all amplitudes by transfer index $k$ such that the returned level is $n+i+k$. Denote their vector norm by $A_i(n,k)$. Include the pointer and all hidden output indices, and label mixtures of ancillary energy eigenstates by orthogonal spectators. Conservation means a fixed hidden index uses the same $k$ at every input. Thus $\sum_k A_i(n,k)^2=1$, and a forbidden returned level gives zero. This also follows by choosing definite-energy-transfer Kraus operators of a covariant channel.

Interference in a recorded effect can only pair equal total input energies, hence $|0,n+1\rangle$ with $|1,n\rangle$. Cauchy–Schwarz for the pointer and hidden indices, with the same $k$ on both sides, gives
$$
r\le \sum_{st}|z_{st}|\le\sum_{n,k} c_n A_0(n+1,k)A_1(n,k). \tag{3}
$$
For unlabelled inputs define
$$
T_{nik}=\tfrac12 A_i(n,k)A_i(n+1,k),\qquad
y_\ell=\sum_{n+i+k=\ell} c_n T_{nik}.
$$
Here $T_{nik}$ denotes weights in the general proof and is distinct from the tridiagonal matrix in section 3. The same inner-product argument gives $`c'_\ell\le y_\ell`$. All nonzero terms have $`0\le \ell<N`$. Write
$$
D_i(n)=\sum_k[A_i(n+1,k)-A_i(n,k)]^2,\quad
\lambda=C-\sum_\ell y_\ell=\tfrac14\sum_{n,i}c_n D_i(n),\quad
L=C-C'.
$$
In particular $0\le\lambda\le L\le\delta$. Put $h=\sqrt{2L}$.

A quick stronger estimate is available if every $c_n>0$. With $R=\sum_n1/c_n$, any amplitude whose shift $i+k$ is nonzero must vanish at one extreme of the ladder. Telescope to that extreme and apply weighted Cauchy–Schwarz. At any input level the squared norm over all such $k$ is at most $R\sum_n c_nD_i(n)$. In each product of (3) at least one shift is nonzero. Partition the products by which shift is nonzero, use Cauchy–Schwarz on each part, then square. This gives $r^2\le8C^2 R\lambda\le8C^2R L$. For nine levels and the initial state of section 3 this requires at least $1/864$ loss of total adjacent coherence on the first use. The general argument below covers zeros as well.

### 4.2 A common portion must move to adjacent offsets

At each $n,k$ split $T_{n0k},T_{n1k}$ into two copies of their minimum $Q_{nk}$ and the two nonnegative remainders. Define
$$
f_k(n)=c_n Q_{nk},\qquad M=\sum_{n,k}f_k(n),\qquad B=\sum_k\max_n f_k(n).
$$
The paired copies are shifted by $k$ and $k+1$. Their total common weight obeys
$$
r^2/4-h\le M\le NB. \tag{4}
$$
For the first inequality, in (3) put $u=A_0(n+1,k)^2$, $w=A_1(n,k)^2$. Cauchy–Schwarz gives $r^2\le(\sum c_n\min(u,w))(\sum c_n\max(u,w))$ with sums over $n,k$. The second factor is at most $2C\le2$. Replace $u/2,w/2$ by $T_{n0k},T_{n1k}$. The weighted absolute change of their minima is at most the sum of the individual changes, bounded by
$$
\tfrac12\sum_{n,i}c_n\sqrt{D_i(n)}
 \le \sqrt{2C\lambda}\le h.
$$

### 4.3 A potential that detects the two shifts

Extend every sequence by zero to all integers. For any nonnegative sequence of finite support put
$$
M_d(f)=\sum_i \min_{i\le j\le i+d} f_j,\qquad
F(f)=\sum_{d\ge0} M_d(f).
$$
This is the sum of the smallest entry on every finite interval. It is translation invariant, monotone and superadditive. For sequences supported on $N$ consecutive sites,

```math
F(g)-F(f)\le K\sum_i(g_i-f_i)_+,\qquad F(f)\le K\sum_i f_i .
```

Indeed each site belongs to at most $K$ intervals within that window.

If $\tau f$ is the translation by one site, then
$$
F(f+\tau f)\ge 2F(f)+\max_i f_i . \tag{5}
$$
To prove this, $M_0(f+\tau f)=2M_0(f)$. For $d\ge1$,
$M_d(f+\tau f)\ge M_{d+1}(f)+M_{d-1}(f)$.
In every candidate sum $f_j+f_{j-1}$ both indices belong to the expanded interval and at least one belongs to the contracted interval. Summing over lengths gives the excess $`M_0(f)-M_1(f)=\sum_i(f_i-f_{i+1})_+\ge\max_i f_i`$.

Splitting into the translated pieces of section 4.2 can reduce the potential. We bound this cost before applying (5). Let $P_n$ list all split weights, with two copies of each $Q_{nk}$ and the two remainders for each $k$. Its sum is $1-\ell_n$ where $\ell_n=\sum_i D_i(n)/4$. The map taking two entries to this four-entry split has $\ell^1$ Lipschitz constant at most three. Moreover
$$
\sum_n\min(c_n,c_{n+1})\sum_{ik}|T_{n+1,i,k}-T_{nik}|
 \le \sum_{n,i}c_n\sqrt{D_i(n)}\le 2h.
$$
The first sum stops at $N-2$. Factor out $A_i(n+1,k)/2$ in the difference, use the triangle inequality through level $n+1$ and then Cauchy–Schwarz in $k$. Thus the analogous weighted variation of $P_n$ is at most $6h$.

On $[a,b]$ put $\mu=\min_{a\le n\le b}c_n$. Summing over split components $j$ gives

```math
\sum_j\min_{a\le n\le b}(c_n P_{nj})
\ge \mu\left[1-\tfrac12(\ell_a+\ell_b)
-\tfrac12\sum_{n=a}^{b-1}\|P_{n+1}-P_n\|_1\right].
```

For each component, twice its minimum is at least its two endpoint values minus its total variation. Sum over intervals. Each site and each adjacent pair is covered by at most $K$ intervals and $\sum c_n\ell_n=\lambda$. The loss in splitting is at most $K(\lambda+3h)$. Translation of each piece preserves its potential. Superadditivity and (5) applied separately to the paired copies give
$$
F(y)\ge F(c)+B-K(\lambda+3h).
$$
Finally $y\ge c'$ with excess mass $L-\lambda$. Substituting (4) and $F(y)\le F(c')+K(L-\lambda)$ yields the one-step inequality
$$
r^2\le4N[F(c')-F(c)+KL]+4(3NK+1)\sqrt{2L}. \tag{6}
$$

For (1), use $F(c')-F(c)\le K(\delta-L)$. For (2), telescope (6), with $\sum_j L_j=C_0-C_m$, $F(c^{(m)})\le K C_m$ and $\sum_j\sqrt{2L_j}\le\sqrt{2m}$. The argument needs no independence of the reference from older isolated records. It uses independence of each new signal and each fresh ancillary supply from the reference.

## 5. What to measure and what is established

Hide a uniformly random input sign from the meter on each use. On independently restarted sequences estimate $a,b,v$ at predetermined lengths, accounting for every launch. A second set of runs ends in energy measurements of the reference. Compare the histogram averaged over the hidden inputs and then the conditional means labelled by the input energy. Section 3 predicts a fixed unlabelled histogram, a nonzero labelled separation and a specific decrease of $b,v$. If using extra phase-calibrated sources to prepare the inputs, prevent their phase settings or coherent control systems from reaching the apparatus through a side channel. The bound assumes the discarded labels remain inaccessible during reuse.

The general impossibility of broadcasting coherence from a bounded quantum reference is established in [Lostaglio and Müller](https://arxiv.org/abs/1812.08214) and [Marvian and Spekkens](https://arxiv.org/abs/1812.08766). The latter also develops an approximate trade-off. [Bartlett, Rudolph, Spekkens and Turner](https://arxiv.org/abs/quant-ph/0602069) study reference degradation and quadratic longevity in particular models. The calculations here concern the R78 observables, including a direct interval argument for mixed states on a nondegenerate ladder. We make no priority claim.

[Return.lean](Return.lean) checks the scalar energy bounds, interval and splitting inequalities, implications of the one-step estimates, telescoping, and the polynomial used in the explicit example. The channel reduction, norm estimates and portions of the finite sums use the written arguments above. [check.py](check.py) checks interval inequalities on 3,279 small packets, the intermediate estimates on 250 covariant channels, the instrument matrices over 108 updates and the exact response budget by an independent linear solve. These are simulations. The results leave open which Hamiltonian and reference degrees of freedom a particular physical apparatus uses.
