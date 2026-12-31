# Recharging a test without a reset operation

**Daniel John Murray · Bounded Observer R453 · Written proof for review**

[Main theorem](Main.md) · [Rate](Rate.md) · [R452 layers](../Draft-R452/Layers.md) · [Numerical check](reset.py) · [Results](reset.txt)

A decaying qubit left to itself can emit only once. A laboratory can keep energy in reserve. Here the change in the port opens motion into a fresh memory layer, returning the port and its reference close to their most sensitive joint state. No outside reset or switch is needed. The laboratory must have a sufficiently large spectral width and enough memory. It is an allowed test in a worst-case comparison.

## 1 · A laboratory driven by departures from one ray

Use the centered representation and maximizing purification $u$ from [Rate](Rate.md) with $R>0$. Combine the port and its finite reference as a cell. Suppress identities on the reference. Choose an orthonormal basis $v_b$ of the orthogonal complement of $u$ diagonalizing $S$ there. The latter subspace is invariant since $Su=Ru$. Let $q\ge2$ and $J\ge1$. Memory words have length at most $J$ with letters $(b,j)$, $1\le j\le q-1$. Start at $u$ and the empty word.

For each parent word $w$ of length below $J$ and each $b$ make one block with the $q$ orthogonal states

```math
 v_b\otimes|w\rangle,\qquad u\otimes|w(b,j)\rangle,\quad 1\le j<q .
```

All blocks are disjoint. A child ready vector of one block is orthogonal to the nonready parents of the next. Let $G$ give each block the Fourier eigenbasis and energies $2\pi j$, $`0\le j<q`$, as in R452. Set $G=0$ on all remaining directions. Choose laboratory Hamiltonian $C=G-H_0$. Its width is at most $2\pi(q-1)+\mathrm{width}(H_0)$. The subtraction uses the known target generator. It is a fixed test, independent of the source being examined.

## 2 · A controlled comparison of jump histories

Between jumps the target amplitude evolves by $N_s=\exp[(-iG-S/2)s]$. The empty ready launch is stationary up to the norm factor $e^{-Rs/2}$. On a block, the damping $S$ is $R$ on the children and some $s_b\in[0,R]$ on the parent. Compare the true propagation from a parent with
$$
 \text{child projection of }\ e^{-Rs/2}e^{-iGs}v_b|w\rangle.
$$
Write $r(s)=q^{-1}\sum_{j=0}^{q-1}e^{-2\pi i j s}$. Before projecting, variation of constants with the true contractive propagator on the left costs at most $(R/2)\int_0^s |r(x)|dx$. Indeed only the parent damping differs. Projection costs at most $|r(s)|$. This holds in operator norm on the whole parent space because different blocks are orthogonal. For $0\le s\le1$, $\int_0^1|r|^2=1/q$, so the error is bounded by
$$
 e(s)=|r(s)|+R/(2\sqrt q).
$$
Keep the jump labels coherently in an auxiliary direct sum for the comparison. The amplitude map $v\mapsto\bigoplus_a J_a v$ has norm $\sqrt R$. It maps every ready word into the parent subspace with squared norm multiplied by $R$ because $\langle u,J_a u\rangle=0$ and $Su=Ru$. In the comparison replace each interval after a jump by the projected propagation above. For exactly $n\le J$ jumps with post-jump lengths $s_1,\ldots,s_n$, telescope along this comparison trajectory. Prefixes on the comparison side are ready before the next jump. Suffixes on the true side are contractions between jump maps. Thus

```math
 \|\Psi-\Phi\|\le R^{n/2}\sum_{i=1}^n e(s_i),\qquad
 \|\Psi\|,\|\Phi\|\le R^{n/2}.
```

Here $\Psi,\Phi$ include all label strings and are unnormalized density amplitudes for these jump times. This inequality makes no statement that a true trajectory advances one layer per jump. A component left behind can move again.

The probability discrepancy for any terminal effect, including effects controlled by labels and times, is at most $2R^n\sum_i e(s_i)$ at these times. The time simplex has volume $1/n!$ and each post-jump length in the normalized simplex has density at most $n$. By Cauchy-Schwarz its expected $|r|$ is at most $\sqrt{n/q}$. The total discrepancy summed over counts 1 through $J$ is at most

```math
 \Delta_q=\frac{2}{\sqrt q}\sum_{n=1}^\infty\frac{R^n}{n!}\,n(\sqrt n+R/2)
 \le \frac{2e^R}{\sqrt q}(R+3R^2/2).
```

The bound is uniform in the chosen finite $J$. No tail estimate for the true state is needed below since we retain only positive contributions from the counts we use.

## 3 · Many directions are required

Let $`p_a=\|J_a u\|^2/R`$ and ignore zero probabilities. Each comparison jump deposits the normalized letter vector proportional to $J_a u$ in the $b$ index of the next word, along with the $q-1$ dimensional Fourier child vector $w(s)$ of [R452](../Draft-R452/Layers.md). Conditional on the labels, this is an ordered product in the word register. Its squared scalar prefactor is $e^{-R}R^n\prod_i p_{a_i}$, excluding the norms of the child vectors. The ideal comparison uses Poisson rate $R$ and independent labels, with the possibly subnormalized word responses.

For the density integrated on the time simplex, enlarge to the cube as a positive upper bound and average the normalized $b$ letters. This gives an operator norm at most $e^{-R}(R/q)^n$. The original simplex density has trace at least $\Pr(\mathrm{Pois}(R)=n)(1-n^2/q)$ by the same return estimate as R452. These word layers are mutually orthogonal. The effects excluding the projected supports of any simulator of private dimension $m$ and initial rank $r$ therefore give, for $q>R$,

```math
 mr\ \ge\ e^R(q/R)^k(1-R/q)
 \left[T_{k-1}(R)-\epsilon-\Delta_q-(R+R^2)/q\right]_+ .
```

To see this first use only layers $k$ through finite $J$, from the matching counts. Charge $\Delta_q$ once for the replacement. Sum the geometric upper bound for the lost ranks and take the supremum over finite $J$ at the same width. The target test can depend on the simulator. The laboratory requires memory growing with $q$ and $J$.

For a fixed source readout reporting times and these centered jump labels, [R452's overlap argument](../Draft-R452/Marked.md) applies to the comparison measure. Use the Poisson and independent label law as the dominating measure and the product of normalized $b$ letters and subnormalized Fourier child vectors as the keyed vector. Its norm is at most one. Postselect the set where its comparison accepted measure exceeds the actual simulator accepted measure. The comparison acceptance differs from the true target on this set by at most $\Delta_q$ when restricted to the selected counts. This gives

```math
 m\ \ge\ e^R(q/R)^k
 \left[T_{k-1}(R)-\epsilon-\Delta_q-2(R+R^2)/q\right]_+^2 .
```

For this variant the record refers to a chosen centered representation. The exponent itself is invariant across such representations.

## 4 · A bandwidth and coupling test

Let $P$ project onto the entire laboratory ready launch, $Q=I-P$. Replace $C$ by $G+aQ-H_0$. Write $U=W-\mathrm{width}(H_0)$ and $`L=2\pi(q-1)<U`$. Every $a\in[-U,U-L]$ is allowed. The reference no-jump amplitude from the initial vector is unchanged. Every comparison interval after a jump picks up just the scalar $e^{-ias}$ because the whole active block lies in $Q$. The norm estimates are unchanged. Summing the contributions through $J$ for $Q$ gives a lower bound on the reference departure probability of
$$
 1-e^{-R}-T_J(R)-\Delta_q-(R+R^2)/q .
$$
Thus one can demand a response within $o(1)$ of $1-e^{-R}$ across this band by choosing $q,J\to\infty$ with $q=o(W)$. By the integrated bound in [Supply](../Draft-R452/Supply.md), where $H_0$ is included in the source-side remainder with a minus sign, any fixed simulator has

```math
 \liminf \|V\|^2/W\ge -\log(e^{-R}+\epsilon)/\pi
```

for $\epsilon<1-e^{-R}$. Indeed the off-diagonal norm is at most $`\|V\|+\|H_0\|`$ and $H_0$ stays fixed. At the positive extreme the gapped operator is $G+aQ$ and the remaining generator has half-width at most $`K+\|H_0\|`$. The conservation argument of [R452](../Draft-R452/Main.md) therefore gives $\liminf K/W\ge\sqrt{1-e^{-R}-\epsilon}/2$. These bounds use a fixed source across laboratory settings. They do not require its launch to be stationary.

## 5 · Sharper finite loss on the tested layers

The preceding proof is sufficient for the exponents. Its error bound charges the parent component as though it could interfere with all useful paths. For the selected layer effects there is a smaller remainder.

Consider a single block after removing the uniform offset. Write $f(t)$ for the true parent amplitude from that parent. Section 2 before the child projection implies $`\|f\|_{L^2[0,1]}\le(1+R/2)/\sqrt q`$. Reverse the integral comparison, with the uniformly damped Fourier evolution on the left. At time $s$ each Fourier component of the unprojected difference, up to a phase, is

```math
 \frac{R-s_b}{2\sqrt q}\int_0^s e^{-R(s-t)/2}f(t)e^{2\pi ijt}\,dt .
```

Extend the integrand without the oscillatory factor by zero from $s$ to 1. Bessel's inequality for the $q$ integer frequencies bounds the Euclidean norm of all these components by $R(1+R/2)/(2q)$. Projection to the children does not increase it. The same estimate applies with an offset multiplying the block by a phase.

At each jump the memory word length is unchanged. During one following interval it can increase by at most one, since the blocks are disjoint and $S$ preserves them. Reaching layer $n$ after exactly $n$ jumps therefore requires reaching the child space after every jump interval. On this projection we may insert those projections at the intermediate cuts in the amplitude calculation. The path telescoping argument now costs at most $nR^{n/2}R(1+R/2)/(2q)$ in vector norm on that layer. After converting to probabilities and summing the simplex volumes, one may replace $\Delta_q$ in the lower tests of Sections 3 and 4 by
$$
 e^R R^2(1+R/2)/q .
$$
For Section 4 retain only the positive contributions to $Q$ in the matching top layers. This sharper estimate does not assert small error on arbitrary coherences between layers.
