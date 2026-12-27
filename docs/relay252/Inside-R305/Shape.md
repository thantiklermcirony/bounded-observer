[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Shape.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# How much can a single answer reveal?

Daniel John Murray · R305 · 27 December 2026 UTC · [Guide](README.md) · [Measurements](Read.md) · [Quantum memory](Memory.md)

These are arguments on paper. They concern **complex Haar-random encodings** known to the observer. They require no locations or spatial dimension. They do require a specified factorization of the measured system, a finite Hilbert space and a distribution on bases. A fixed physical process may give very different answers.

## 1 · The extremal posterior

Use natural logarithms. For a unit vector $v\in\mathbb C^K$ define

$$
 F(v)=\sum_i p_i\log(Kp_i),\quad p_i=|v_i|^2,\qquad M(v)=\max_i p_i .
$$

Set $0\log0=0$, $L=\log K$, $\mu=1-\gamma$ with $\gamma$ Euler's constant, and

$$
 C_K(\alpha)=\alpha L+\alpha\log\alpha+(1-\alpha)\log(1-\alpha)+(1-\alpha)\mu .
$$

Let $P$ be the orthogonal projection onto a Haar-random subspace of dimension $D$, $1\le D\le K$, and $\alpha=D/K$. As $K$ grows, with probability tending to one,

```math
 \boxed{\max_{v\in\mathrm{ran}\, P,\ \|v\|=1} F(v)
 = C_K(\alpha)+o(1),\qquad
 \max_{v\in\mathrm{ran}\, P,\ \|v\|=1} M(v)=\alpha+o(1).}
```

The errors are uniform in the dimension. Moreover every normalized column $`v_i=Pe_i/\|Pe_i\|`$ attains $F(v_i)=C_K(\alpha)+o(1)$ simultaneously, and $|\langle e_i,v_i\rangle|^2=\alpha+o(1)$. Columns of norm zero have probability zero. The entropy statement has **additive** error in nats, even when the leading term grows. The upper estimates below fail with probability at most $\exp(-cK/L^4)$ for all sufficiently large $K$ and some absolute $c>0$. Hence the same estimates hold for expectations, by boundedness by $L$ or one.

## 2 · Two concentration tools

A uniform unit vector in $\mathbb C^m$ is the first column of a Haar unitary. We use the following bound for an $A$-Lipschitz real function on $U(m)$ in Hilbert–Schmidt distance, on either side of its mean,

$$
 \Pr(|f-\mathbb Ef|>u)\le 2\exp[-m u^2/(12A^2)] .
$$

See [Meckes and Meckes, Corollary 17](https://arxiv.org/pdf/1210.2681#page=13). It applies also to the sphere with chord distance by taking the first column. In any real normed space of dimension $b$, a subset of the unit ball has an internal $\eta$-net of size at most $(1+2/\eta)^b$, by disjoint balls around a maximal separated set.

For a uniform vector the squared coordinates are independent standard exponentials divided by their sum. A single coordinate in dimension $m\ge2$ has moment $\mathbb E p^s=\prod_{j=1}^{m-1}j/(j+s)$ for $s>-1$. Differentiation at one gives $\mathbb E F=\log m+1-H_m=\mu+o(1)$ when $K=m$, with $H_m=\sum_{j=1}^m1/j$. Also $\mathbb E\sum_i p_i^2=2/(m+1)$. The same formulas at $m=1$ follow directly.

The unit-ball Lipschitz bound for $F$ is $O(L+1)$. The clipped function on any subset of coordinates $T$,

$$
 F_{B,T}(v)=\sum_{i\in T}p_i\log\min(Kp_i,B),\qquad B=L^{10},
$$

has bound $O(1+\log B)$ for large $K$. Indeed, on $Kp_i<1$ the sum of $p_i\log^2(Kp_i)$ is at most $4/e^2$ by maximizing each term. At larger entries the log is at most $\log B$. The amplitude gradient on either smooth part has squared norm bounded by $4\sum_i p_i(1+|\log\min(Kp_i,B)|)^2$. Integrate along line segments, using continuity at the joins. Taking $B=K$ gives the full bound. The same proof for $F$ on a smaller sphere uses its own dimension in the logarithm.

## 3 · Sparse coordinates cannot carry too much

Put $\delta=L^{-2}$ and $m=\lfloor K/B\rfloor$. With the stated probability, simultaneously for every coordinate set $S$ of size at most $m$,

```math
 \|\Pi_S P\Pi_S-\alpha I_S\|_{\rm op}\le\delta
```

on that coordinate space. For fixed unit $x$ the quadratic form $\langle x,Px\rangle$ has mean $\alpha$ by invariance and Lipschitz constant at most two in the Haar rotation. A $1/4$-net on each unit sphere suffices at tolerance $\delta/2$, since replacing a maximizing unit vector costs at most half the operator norm. There are at most $\exp(O(mL))$ net points even counting all supports. Their logarithm is $O(K/L^9)$ against a negative exponent of order $K/L^4$.

For $`v\in\mathrm{ran}\,P`$ take $`S=\{i:Kp_i>B\}`$ and $`s=\|\Pi_S v\|^2`$. Then $|S|\le m$ and $s\le\alpha+\delta$ by the projection norm bound. It also follows immediately that $\max M=\max_i P_{ii}=\alpha+O(\delta)$, by Cauchy–Schwarz and the normalized columns.

## 4 · Small and large subspaces

**If $\alpha\le L^{-1/3}$.** For the clipped sum on all coordinates, the mean on the ambient sphere is at most $\mu+o(1)$ since clipping only lowers it. Concentrate at tolerance $L^{-1/10}$ on the images of a fixed $L^{-2}$-net of the $D$-dimensional unit sphere. Its log size is $O(D\log L)$, dominated by $K L^{-1/5}/(1+\log L)^2$. Transfer from the net by the clipped Lipschitz estimate. Restoring the removed part increases the sum by at most $sL\le\alpha L+1/L$. Since $\alpha\log\alpha$ and $(1-\alpha)\log(1-\alpha)$ tend to zero uniformly in this case, we get the asserted upper bound.

**If $L^{-1/3}<\alpha<1$.** A unit vector with $`F(v)<C_K(\alpha)`$ already satisfies the upper bound. For every other vector the contribution on $S$ is at most $sL$, and outside $S$ is at most $\log B$. Since $C_K(\alpha)\ge\alpha L-\log2$,

$$
 \alpha-\frac{\log B+\log2}{L}\le s\le\alpha+\delta .
$$

In particular $s>0$ eventually. Set $x=\Pi_S v/\sqrt s$ and $`w=Px/\|Px\|`$. The overlap $`\langle w,v\rangle=\sqrt s/\|Px\|`$ is positive real, so

```math
 \|w-v\|^2\le 2(\alpha+\delta-s)/(\alpha+\delta).
```

On the complement $T=S^c$, clipping is exact on $v$ and changes between $v$ and $w$ by at most $O(\log L)\sqrt{O(\log L/(\alpha L))}=o(1)$. This clipping step is important. The full Lipschitz constant would lose the constant term.

For fixed $S$ and fixed unit $x$ supported there, $\Pi_T w$ conditional on its length is uniform in direction on the complement by invariance under all rotations of $T$. Write $`t=\|\Pi_T w\|^2`$. For $A=\Pi_S P\Pi_S$ the mass $1-t$ equals $x^\dagger A^2 x/(x^\dagger A x)$ and is within $\delta$ of $\alpha$. Thus with $u$ the normalized tail,

```math
 F_{B,T}(w)\le t\log\!\left(\frac{Kt}{K-|S|}\right)+t F^{(K-|S|)}(u),
```

where the superscript uses that dimension instead of $K$. The right side is zero at $t=0$. Concentrate the last factor within $L^{-1/2}$ of its mean, giving a negative exponent of order $K/L^3$. Take a union over the supports and internal $L^{-4}$-nets of their unit spheres, of total log size $O(K/L^9)$. To extend from these fixed points to the chosen $x$, use the clipped sum and the normalization bound $2L^{-4}/\sqrt{\alpha-\delta}$ on the change of $w$. The right side on every net point is bounded by $(1-\alpha)\log(1-\alpha)+(1-\alpha)\mu+o(1)$ by uniform continuity of $t\log t$ on $[0,1]$. The bound therefore holds simultaneously even for $S,x$ chosen after seeing the projection.

The contribution on $S$ is at most $sL+s\log s$, since the distribution on it has nonnegative entropy. We have $sL\le\alpha L+1/L$ and $s\log s=\alpha\log\alpha+o(1)$. Adding the tail proves the claim. At $\alpha=1$ the maximum is $L$ directly.

**Rigidity.** For a near maximizer repeat the preceding estimate with $F(v)\ge C_K(\alpha)-o(1)$, adding $o(1)/L$ to the allowed shortfall in $s$. When $\alpha$ stays bounded away from zero, retain the subtracted term $`s H((p_i/s)_{i\in S})`$ in the last estimate. A vector within $o(1)$ of the maximum must have $(\alpha-s)L=o(1)$ and that conditional entropy $o(1)$. The largest normalized head entry tends to one since $H(q)\ge-\log\max q_i$. Hence for some $i$ the squared overlap with $Pe_i/\sqrt{P_{ii}}$ tends to one. The conclusion is about directions up to phase, with no uniqueness of the optimizing measurement.

## 5 · Matching columns and many possible subspaces

For $`D<K`$, the $`i`$th normalized column has mass $p=P_{ii}$ on $i$. Its remaining direction $z$ is uniform on the $(K-1)$-coordinate sphere, by rotations fixing $e_i$. The exact decomposition is

$$
 F(v_i)=pL+p\log p+(1-p)\log(1-p)
 +(1-p)\big(\log(K/(K-1))+F^{(K-1)}(z)\big).
$$

Apply the sparse bound and union the full tail concentration over all $K$ columns. This proves the matching lower statement including very small ranks. At $D=K$ the columns are the coordinate vectors.

For a family of physical subspaces rotated by the **same** Haar encoding, the upper bound still holds simultaneously if before the draw they admit operator-norm $L^{-4}$ nets of projections with log cardinality $o(K/L^4)$. Union the exceptional probabilities. A unit vector in a nearby subspace is within $2L^{-4}$ of a unit vector in the net subspace by normalized projection. Apply the full Lipschitz bound. This argument needs no independence between the subspaces. It does not give a uniform normalized-column estimate on arbitrarily small projections onto every member of a continuous family.

## Relation to other work

[Singh, Zhang and Pati, Theorem 2](https://arxiv.org/pdf/1509.08939#page=4) study high coordinate entropy throughout small random subspaces. [Adamczak, Latała, Puchała and Życzkowski](https://arxiv.org/pdf/1412.7065) develop bounds on submatrices of random unitaries and entropic uncertainty. [Random positive operator valued measures](https://arxiv.org/abs/1902.04751) treats related random measurement models. The calculation here uses simultaneous sparse bounds followed by a conditional tail estimate to retain the additive term across ranks. No priority is claimed. The small-rank and large-rank estimates are asymptotic. Their conservative error terms do not provide an accuracy guarantee for a particular ten-qubit encoding.
