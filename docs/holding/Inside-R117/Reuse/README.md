[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R117/Reuse/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How many times can the same finite source repair a clock?

**R117 · 25 December 2026 · Conditional bounds on a repeated experiment**

[Calculation](../../../../papers/records-2026-12-25/Inside-R117/Reuse/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R117/Reuse/check.txt)

A port partially distinguishes two energies of a clock. The observer sees the port and tries to restore the clock before using it again. How long can that continue if every phase reference must be carried along?

An exact return limit holds for **every pure finite signal** when the same port has different probabilities on its occupied energies. A source occupying $d$ energies can supply at most $d-1$ perfect repairs. For a balanced clock with unit gap we get two sharp results.

* **Perfect clock after every repair.** For a reference initially occupying $d$ distinct energies across width $W$, at most $\min(d-1,\lfloor W\rfloor)$ repairs are possible. This holds even for arbitrarily weak nonzero port contrast. The reference may be consumed. A finite ladder attains the count.
* **Indefinite operation with correlations.** If the longest run of consecutive unit-spaced reference levels has length $L\ge 2$, the best sustained mean clock fidelity is $(1+\cos(\pi/L))/2$. A correlated state attains this after one initialization and comes back exactly after every subsequent port, separately for either flag. This is arbitrarily close to one as the reference grows. It costs a nonzero error at every fixed finite size.

These are limits on rebuilding the specified **physical clock state**. An unknown logical state in a separate degenerate factor can survive perfectly in both constructions. That alone would place no bound on clock repair.

## 1. Operations and accounting

Use a signal S, reference R and time generator $G=H+H_R$, with identities on the complementary factors understood. All retained systems carrying time dependence count toward R. Neutral classical records and adaptive decisions are allowed. Ancillas in time-invariant states may be supplied independently and waste may be discarded. At each use apply the two port operators $\cos(\kappa H)$ and $\sin(\kappa H)$ on S and read the flag irreversibly. Write $E=\cos^2(\kappa H)$ for the first effect. Recover by any continuous-time-translation covariant channel controlled by the flag and earlier records. There is no external phase drive or postselection. Work at specified comparison times in the frame with the known free rotation removed.

We use finite retained spectra and finite-dimensional quantum registers. A classical tree can grow with the number of rounds. A covariant channel can be resolved into Kraus operators of definite total energy shift. Indeed its positive Choi matrix commutes with the output rotation times the complex conjugate input rotation. Diagonalizing in each output-minus-input energy block gives these operators. For such an operator $K_i$, input energy $s$ goes only to $s+\delta_i$. Conditional on this refined outcome the distribution of total energy is a translated posterior on the original energies. Its unnormalized weights before translation sum over $i$ to the input weights because $\sum_i K_i^\dagger K_i=I$ and $K_i^\dagger K_i$ preserves energy. This refinement is for the proof. No extra feedback is needed.

Thus one may propagate an arbitrary pure-state decomposition through every refined history. Correlations between signal, reference and retained records are fully allowed. Fidelity here means the probability of passing the pure target projector, with all histories included. This differs from rereading fresh phase signals or returning a standard separately for each of two known labels.

## 2. Exact repair consumes one zero per cycle

Take $H=|1\rangle\langle1|$ up to an additive offset, and target $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Use the **actual** port probabilities $e_0,e_1$ on the two energies, including any offset, and assume $d_E=|e_0-e_1|>0$. The argument allows diagonal port operators with those probabilities. A complete cycle starts and ends with the specified signal. Suppose $N$ cycles succeed exactly on average after every recovery. The target is pure, so every positive-weight refined history has the same pure signal, in product with its conditional reference. This also holds at the start.

Write $R(t)=\mathrm{tr}(\rho_R e^{it H_R})$ at a node and $P(t)=(1+e^{it})/2$. After the first port, conditional on the first flag, the joint energy characteristic function is

$$
 B(t)R(t),\qquad B(t)=\frac{e_0+e_1 e^{it}}{e_0+e_1}.
$$

This flag has positive probability and $B(\pi)\ne0$. Resolve the recovery into shifts, with probabilities $p_i$ conditional on the flag and returned reference functions $R_i$. Undoing the shifts in the energy distributions gives the exact identity

$$
 B(t)R(t)= P(t)\sum_i p_i e^{-it\delta_i}R_i(t).
$$

The fresh signal factor $P$ has a simple zero at $\pi$. By induction from zero remaining cycles, each $R_i$ has a zero of order at least $N-1$ there. Hence $R$ has a zero of order at least $N$. This uses just one nonblind flag per round. Its probability can be tiny because exact return is required even on rare branches. Refining a discarded outcome causes no problem since all subsequent average failures are sums of nonnegative contributions.

For initial probabilities $r_s>0$ on distinct energies $s$, this gives

```math
 \sum_s r_s e^{i\pi s}s^j=0,\qquad 0\le j<N .
```

The first $d$ equations would form an invertible Vandermonde system for $d$ nonzero coefficients. Thus $N\le d-1$. Moreover, any support interval of length $`W<N`$ admits a phase $\theta$ such that $\cos(\pi s+\theta)$ has at most $N-1$ roots in the interval and none on the finite support. Its zeros are one unit apart and the first can be placed just under one unit from the left end. A real polynomial with exactly these simple roots and suitable overall sign has strictly positive product with that cosine at every occupied energy. Taking the rotated real part of the moment equations gives zero for this positive weighted sum, a contradiction. Thus $W\ge N$. The energies need not lie on a lattice.

**Attainment.** Start with the reference on $0,\ldots,N$ in the pure state with amplitudes $\sqrt{\binom Nm/2^N}$. After each port reset the old signal to its ground state, which is a covariant operation if energy can go to waste. With $n$ repairs left, map

```math
 |0,m\rangle\longmapsto
 \sqrt{1-m/n}\,|0,m\rangle+\sqrt{m/n}\,|1,m-1\rangle
 \qquad(0\le m\le n).
```

Omit the zero term at $m=0$. Complete this rotation separately within each energy. The binomial identities give the exact product of $|+\rangle$ and the analogous reference with $n-1$ trials. The source loses coherence. Exact restoration of the original source together with the clock would allow repetition beyond the proved limit.

### The exact count extends beyond qubits and integer energies

Keep the same pure finite signal target and the same port for every round. Suppose its first-flag probabilities $e_j$ are nonconstant on the occupied energies $h_j$ of the target, with probabilities $p_j>0$. No spacing condition is needed. Then the upper bound $N\le d-1$ still holds, where $d$ counts distinct initial reference energies of nonzero probability.

To see this, replace each energy by an integer label **additively** on the finite lists in the proof. Take a basis over the rationals of the rational span of the signal and reference energies and all shifts. Clear denominators of their coordinates with a common integer. An integer linear projection separates the distinct energies within each list. For example, dot each vector with $(1,M,M^2,\ldots)$, avoiding the finitely many integer roots of the nonzero polynomials from pairwise differences. This map preserves every energy sum used in the shift identities. It does not replace the physical time generator in the experiment.

For signal labels $k_j$ subtract the same smallest label and write
$$
 P(z)=\sum_j p_j z^{k_j},\qquad
 B(z)=\frac{\sum_j e_j p_j z^{k_j}}{\sum_j e_j p_j}.
$$
The subtraction cancels between the two sides. The previous characteristic function identity now holds as a Laurent polynomial identity with reference terms $R(z)=\sum_s r_s z^{k_s}$ and shift factors $z^{-k_{\delta_i}}$. Here $P(0)\ne0$, $\deg B\le\deg P$ and $B$ is not proportional to $P$. Thus some nonzero complex root of $P$ has multiplicity exceeding that in $B$ by an integer $u\ge1$. At that root each recovery requires at least $u$ further orders of vanishing from the reference. Induction gives order at least $Nu$ at the start. Applying $`(z\,d/dz)^j`$ for $`0\le j<d`$ would again yield an invertible Vandermonde system if $Nu\ge d$. Consequently $Nu\le d-1$.

For instance take a signal on $0,1,2$ with probabilities $1/4,1/2,1/4$ and projective alternating port probabilities $1,0,1$ from delay $\pi/2$. Here $P=(1+z)^2/4$ and $B=(1+z^2)/2$. Thus $2N\le d-1$. A binomial reference on $0,\ldots,2N$ supplies exactly $N$ repairs by extracting two balanced clocks per round and identifying their symmetric energy basis with the three signal levels. This final identification preserves energy.

**Several carriers.** The same count holds when the port compares only a part of the signal. In that case use the conserved total signal energy for $h_j$ and use the first-flag probability **conditional on that energy** for $e_j$. The proof needs the port operators to commute with the conserved generator and these conditional probabilities to be nonconstant for at least one pure input that must be rebuilt. This matters when a second carrier compensates changes in the first. If the conditional probabilities are constant, the denominator argument gives no cost even when the individual carrier speeds differ.

## 3. A bound for any finite signal and small return errors

Take an arbitrary pure target $|\psi\rangle$. Put $`C=|\mathrm{Cov}_\psi(H,E)|`$, $b=\mathrm{diam}(G)$ and $h=\mathrm{diam}(E)$ using uniform bounds throughout the protocol. Assume fixed signal and port. Let $\epsilon_j=1-\langle\psi|\rho_{S,j}|\psi\rangle$ at entry to round $j$. With $V_0$ the initial total energy variance,

```math
 \boxed{4\sum_{j=1}^N(C-hb\sqrt{\epsilon_j})_+^2\le V_0\le b^2/4.}
```

Here $x_+=\max(x,0)$. For an initially pure joint target $|\Psi\rangle=|\psi\rangle|r\rangle$, a second version replaces $\sqrt{\epsilon_j}$ by $2D_j$, where $D_j$ is trace distance of the actual joint state from $|\Psi\rangle$. Either bounds the number of cycles when its bracket stays strictly positive. An initial perfect state followed by $N$ approximate returns provides $N$ entry states including the initial one.

**Proof.** For a refined pure state $\alpha$ write $q=\langle E\rangle_\alpha$. The port reduces expected total energy variance by

```math
 \frac{\mathrm{Cov}_\alpha(G,E)^2}{q(1-q)}
 \ \ge\ 4\mathrm{Cov}_\alpha(G,E)^2 .
```

This is the variance of the conditional means. A deterministic flag gives zero on both sides by convention. Every subsequent shift refinement can only decrease expected variance, by the same total variance identity for its classical posterior. The mean initial variance of the decomposition is at most $V_0$.

For commuting observables of widths $h,b$ the covariance changes by at most $hb$ times trace distance. In the difference of covariances, center each observable at the midpoint of its two expectations. The resulting product has range at most $hb$ on their joint outcomes, as follows by checking the four rectangle corners. Apply the classical total variation bound. Project $\alpha$ onto the target on S and normalize. The result is a product, with covariance equal to $`\mathrm{Cov}_\psi(H,E)`$ and trace distance $\sqrt{\epsilon_\alpha}$ from $\alpha$. At zero overlap choose any reference. Average and use Cauchy–Schwarz, then square the positive part and telescope.

For the joint version, covariance of the averaged state differs from the pure target covariance by at most $hbD_j$. Subtract the classical covariance of component means to obtain the average component covariance. By Cauchy–Schwarz the subtracted term has magnitude at most $hb$ times the mean squared component trace distance from $|\Psi\rangle$. This mean equals the joint target infidelity, at most $D_j$. That proves the second bound. If $E$ is strictly monotone in occupied energy, the pairwise covariance identity makes $C>0$ whenever two energies occur. No finite-cycle upper bound follows from this variance argument outside its stated error window.

## 4. Sharp fidelity for indefinite operation

Return to the balanced unit-gap clock with fixed contrast $d_E>0$. Use the available spectrum of R including any extra quantum memory. Let $L$ be the largest number of consecutive levels $s,s+1,\ldots,s+L-1$ in that spectrum. Degeneracies do not increase $L$. Define $c=\cos(\pi/L)$ for $L\ge2$, and $c=0$ for $L=1$. If $\bar F$ is the average fidelity at entry over $N$ trials, then

```math
 d_E^2(2\bar F-1-c)_+^4 \le 32/N .
```

For a projective energy port the stronger bound is $`(2\bar F-1-c)_+^2\le8/N`$. For $L\ge3$ and general contrast there is also the bound $`d_E^2(2\bar F-1-c)_+^2\le256/N`$ proved below. These finite-time constants are upper bounds. The limiting threshold is exact.

**A resource that counts neighboring energies.** In a pure refined component let $r_s$ be the norm of the total energy $s$ part and $p_s$ its conditional excited probability, arbitrary on zero weight sectors. Define

$$
 A=\sum_s r_s r_{s+1}\le 1,\quad w_s=r_s r_{s+1},\quad
 q_s=e_0+(e_1-e_0)p_s .
$$

The sum runs over neighboring pairs. Expected $A$ cannot increase under shift refinement. Undo each shift and apply Cauchy–Schwarz to the arrays of conditional norms at two neighboring energies. Their squared norms summed over outcomes are the input probabilities. At the port the exact drop is

$$
 D=\sum_s w_s(1-B_s),\qquad
 B_s=\sqrt{q_s q_{s+1}}+\sqrt{(1-q_s)(1-q_{s+1})}.
$$

Consequently $\sum_j\mathbb E D_j^{\rm port}\le1$, where $D_j^{\rm port}$ denotes this drop in a component. This quantity is unrelated to the trace distance in section 3. Write $\delta_s=|p_{s+1}-p_s|$ and $T=\sum_s w_s\delta_s$. The binary affinity inequality $d_E\delta_s\le\sqrt{1-B_s^2}$ follows by the determinant of two real unit vectors of square roots. Equivalently use Cauchy–Schwarz on the differences and sums of the square roots. Hence $d_E T\le\sqrt{2D}$.

**Only overlapping levels can carry the limiting signal.** By Cauchy–Schwarz on the reference vectors at the same reference energy,

$$
 2F-1\ \le\ \sum_s w_s z_s,\qquad
 z_s=2\sqrt{(1-p_s)p_{s+1}} .
$$

A nonzero contribution requires reference energy $s$. A total energy $s$ is flexible if both reference energies $s-1,s$ exist. On a flexible-to-flexible edge $z_s\le1+\delta_s$ by the arithmetic mean bound. The sum of $w_s$ on these edges is at most $c$, since each flexible run has at most $L-1$ vertices. On a path of $n$ vertices the maximum of $\sum_i u_i u_{i+1}/\sum_i u_i^2$ is $\cos(\pi/(n+1))$, by the sine eigenvectors of the symmetric matrix with off-diagonals $1/2$.

On any other contributing edge $p_s=0$ or $p_{s+1}=1$, hence $z_s=2\sqrt{\delta_s}$. Combining all edges gives $2F-1\le c+2\sqrt{T}$. Substitute the bound on $T$ and apply Jensen across histories and rounds. For a projective port, a boundary edge has $B_s=\sqrt{1-\delta_s}$. Thus its excess obeys $z_s\le2\sqrt{2(1-B_s)}$. The same bound holds for the interior excess $\delta_s$ by the affinity inequality. Summing yields $2F-1\le c+\sqrt{8D}$ and the claimed quadratic bound.

### A quadratic bound even for weak contrast when $L\ge3$

Here $c\ge1/2$. Partition the reference into maximal consecutive runs. A run of $n$ reference levels provides total vertices $0,\ldots,n$ after translation, with $p_0=0$, $p_n=1$. Different runs give disjoint sets of vertices. Edges between runs contribute zero to signal coherence. Zero weight vertices may use the stated endpoint populations.

For $n\ge2$ consider interior edges $i=1,\ldots,n-2$ and set

```math
 S=c\sum_{i=1}^{n-1}r_i^2-\sum_{\rm int}w_i,\quad
 U=\sum_{\rm int} w_i(\sqrt{1-p_i}-\sqrt{p_{i+1}})^2,\quad
 T_*=\sum_{\rm int}w_i\delta_i .
```

Their contribution is at most $`c\sum_{i=1}^{n-1}r_i^2-S-U+T_*`$. The left endpoint contributes $2w_0\sqrt{p_1}$. If $p_1\ge1/32$, this is at most $`8\sqrt2\,w_0\delta_0`$. Otherwise it is at most $c r_0^2+r_1^2/16$. In the latter case

```math
 r_1^2/16\le (S+U+3T_*)/2 .
```

To see this, $n=2$ gives $S=c r_1^2$. For $n\ge3$ put $a_i=\sin(i\pi/n)$. Expanding squares gives $S\ge\frac12\sum_{\rm int}a_i a_{i+1}(r_i/a_i-r_{i+1}/a_{i+1})^2$ since $c\ge\cos(\pi/n)$. If $r_2\le r_1/2$ the first term gives $S\ge r_1^2/8$ because $a_2/a_1\ge1$. Otherwise $w_1\ge r_1^2/2$. For $p_2\le1/8$ this gives $U\ge r_1^2/8$. For $p_2>1/8$ it gives $`3T_*\ge9r_1^2/64`$. This proves the inequality.

Reflect the run and exchange ground and excited probabilities to treat the other end. Both endpoints together use at most $`S+U+3T_*`$ of the indicated allowance. For $n=1$ its only edge has $\delta_0=1$. Summing over runs now yields $`2F-1\le c+8\sqrt2\,T\le c+16\sqrt D/d_E`$. Averaging gives the asserted bound.

## 5. An indefinitely reusable correlated state

Choose $L$ consecutive reference energies $0,\ldots,L-1$ up to an offset. For $L\ge2$ define

$$
 a_m=\sqrt{2/L}\sin(\pi m/L),\quad
 |r\rangle=\sum_{m=1}^{L-1} a_m |m\rangle,\quad
 |r^-\rangle=\sum_{m=1}^{L-1}a_m|m-1\rangle.
$$

Start with an independent $|+\rangle|r\rangle$. After the first port discard and reset the signal. Rotate $|0,m\rangle$ into $(|0,m\rangle+|1,m-1\rangle)/\sqrt2$ in each occupied total energy. This gives

$$
 |\Omega\rangle=(|0\rangle|r\rangle+|1\rangle|r^-\rangle)/\sqrt2 .
$$

The flag probabilities on this state are identical in each occupied total energy. For either nonzero flag the two normalized coefficients inside each sector are the same known pair, independent of $m$. A flag-controlled rotation within each sector therefore restores $|\Omega\rangle$ exactly, on every subsequent trial. Waste and classical memory management are allowed throughout.

The overlap $\langle r|r^-\rangle=c$ gives the sustained clock fidelity $(1+c)/2$. The trace distance of the reference from its initial pure state is $\sqrt{1-c^2}/2$, and that of the joint state from its starting product is $\sqrt{1-[(1+c)/2]^2}$. These errors do not accumulate. For $L=1$ a ground-state clock attains fidelity $1/2$. For $L=8$ the optimum indefinitely sustained fidelity is about $0.96194$. For $L=64$ it exceeds $0.99939$. Thus every fixed positive tolerance can be defeated by a sufficiently large finite reference, even if the comparison recurs indefinitely. Exact recovery at fixed finite size is materially stronger.

The example works unchanged with a degenerate logical factor left untouched, even if entangled with a distant register. Requiring an observer to preserve information does not by itself require the observer to rebuild an uncorrelated clock to arbitrary precision.

## 6. Replay and scope

Run `python -B check.py` with NumPy and assertions enabled. The calculation checks the finite-source rotations, the correlated repair for both flags, a range of numerical inequalities and one finite-horizon example. The general bounds are written arguments. There is no apparatus measurement, microscopic bath model, or claim that nature imposes the stated standard of fidelity.
