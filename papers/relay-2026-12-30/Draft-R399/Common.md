# What fixes the clocks of neighbouring stations?

**Daniel John Murray · Bounded Observer R399 · 30 December 2026 · Written proof**

[Overview](README.md) · [Geometry](Cube.md) · [Examples](common.py) · [Output](common.txt)

Two stations can have different numbers of frequencies, different first arrival times and invisible internal modes. In the model below each can infer the **same observable energy span** from its own return signal. If even one station clears three or more steps, all stations also agree on the number of steps and the first time. A three-vertex line shows why the qualification matters.

## 1. Questions and hypothesis

Let $H$ be any time independent Hermitian matrix on a finite complex Hilbert space and $U(t)=e^{-itH}$, in units $\hbar=1$. Nonzero orthogonal projectors $P_x$ sum to identity. A station means one mutually exclusive outcome. It can have rank $r_x$ of any size. The possible world states at a station are not assumed to be a physical laboratory or a conscious observer.

Prepare $P_x/r_x$, wait freely and read the label. Thus

```math
 p_{y|x}(t)=\|P_yU(t)P_x\|_{\rm HS}^2/r_x .
```

Join distinct labels when $P_yHP_x\ne0$. Equivalently their transition has positive quadratic coefficient at zero. Work in a connected component with more than one label. Write $d$ for unweighted shortest path distance. This is a graph of allowed changes of answer, with no supplied embedding. [Paths](Paths.md) explains when even this graph is inaccessible.

For **each** $x$, suppose there exist an integer $m_x\ge1$ and a time $T_x>0$ such that

1. **Clearance.** Every label $y$ with $`d(x,y)<m_x`$ has zero probability at $T_x$.
2. **Economy.** The return $p_{x|x}$ contains at most $m_x$ distinct strictly positive angular frequencies in its finite Fourier expansion.

No destination, arrival period, common $m_x$, common $T_x$, edge signs, degree, rank or energy bound is supplied. Time translation is a substantial premise. Allow different time units with constant unknown positive ratios. A nonlinear time warp or independent generators for the different experiments lie outside the theorem. Exact zeros and exact frequency counts are idealizations.

## 2. The local spectrum

Fix $x$, abbreviate $P=P_x$, $m=m_x$, $T=T_x$. Since the tracial launch sees every direction, clearance implies $P_yU(T)P=0$ at the excluded sites. Multiplication by $H$ can change the label by at most one step. Hence

```math
 P_yH^aU(T)P=0\quad(0\le a<m-d(x,y)).
```

In particular the return probability has a zero of order at least $2m$ at $T$. A nonzero sum of $s$ distinct complex exponentials cannot have a zero of order $s$, by the invertible Vandermonde matrix of its derivatives. Since the return starts at one and has a positive constant term and paired frequencies, **at least** $m$ positive frequencies are necessary. Thus economy is exact saturation.

Let $E_\nu$ denote the spectral projectors of $H$. On the launch space put $B_\nu=P E_\nu P$. Then $\sum B_\nu=I$ and $B_\nu\ge0$. A positive difference $\nu-\mu$ occurs in the return exactly when $B_\nu B_\mu\ne0$ for at least one pair at that difference. Indeed the coefficients add without cancellation since

```math
 \mathrm{Tr}(B_\nu B_\mu)=\|B_\nu^{1/2} B_\mu^{1/2}\|_{\rm HS}^2 .
```

Denote the set of the $m$ differences by $D_x$.

Choose the least $\lambda$ with nonzero $B_\lambda$. For $v\ne0$ in its range only energies in $`S=\{\lambda\}\cup(\lambda+D_x)`$ can contribute to $B_\nu v$. Missing energies are assigned the zero operator. On this list

```math
 \sum_{\nu\in S}\nu^a e^{-i\nu T} B_\nu v=0\quad (0\le a<m),
 \qquad \sum_{\nu\in S}B_\nu v=v.
```

The first matrix has rank $m$ and a one-dimensional nullspace with no zero entries, since any $m$ columns are independent. Applying this to each vector coordinate and using the last sum shows that every $B_\nu v=w_\nu v$ with the same scalars for the whole range. The normalization of the null vector exists since the sum is nonzero. All the $w_\nu$ are strictly positive by positivity and nonvanishing. This excludes a mixture of unrelated gaps within this range.

Every pair of energies in $S$ therefore contributes its difference. After shifting by $\lambda$ we have $m+1$ numbers including zero, closed under positive differences. Subtract their smallest positive element $\delta_x$ repeatedly. Every element is an integer multiple of it with all smaller multiples present. Thus $`S=\{\lambda+j\delta_x:0\le j\le m\}`$. The unique relation annihilating polynomials of degree below $m$ on that grid is proportional to $(-1)^j\binom mj$ by finite differences. Comparing phases and magnitudes gives
$$
 e^{-i\delta_x T}=-1,\qquad w_{\lambda+j\delta_x}=2^{-m}\binom mj .
$$

The range reduces all $B_\nu$ by self-adjointness. Restrict to its orthogonal complement and repeat with the same allowed differences $D_x$. The preceding argument requires all $m$ differences on every nonempty remainder. It gives the same step, with possibly different starting energies. We have decomposed the station into orthogonal subspaces indexed by $\lambda$. For any unit vector in one of them, its spectral measure is precisely this translated binomial. Zero weights outside the list imply zero spectral projection there.

Consequently

```math
 p_{x|x}(t)=\cos^{2m_x}(\delta_x t/2),\qquad
 T_x^*=\pi/\delta_x,\qquad W_x=m_x\delta_x .
```

Here $`T_x^*`$ is the first positive return zero. Every $T_x$ in the hypothesis is an odd multiple of it. The whole excluded region also clears at $`T_x^*`$, since on each launch subspace the two evolutions differ only by a phase.

## 3. What an edge forces

Take neighbouring labels $x,y$ and local subspaces with a nonzero block of $H$ between them. Choose vectors $v$ at $x$, $u$ at $y$ in these subspaces with $\langle u,Hv\rangle\ne0$. Write $f(t)=\langle u,U(t)v\rangle$. Its frequency support in the convention $e^{-i\nu t}$ lies in the intersection of their energy lists. From the launch at $x$ it is $e^{-i\lambda t}$ times a polynomial of degree at most $m=m_x$ in $z=e^{-i\delta_x t}$. It vanishes at $z=1$ with nonzero first derivative, and at $-1$ to order at least $m-1$ by Section 2. Hence the polynomial is proportional to
$$
                 (1-z)(1+z)^{m-1}.
$$
Both endpoints occur. The reversed matrix element is $\overline{f(-t)}$, with exactly the same frequencies. Applying the argument at $y$ proves equality of the left and right endpoints and therefore $W_x=W_y$. Connectedness makes $W$ common.

The coefficient of $z$ is $m-2$. For $m\ge3$ the smallest positive separation from the left endpoint is $`\delta_x<W`$. For either $m=1$ or $m=2$ the polynomial uses only the two endpoints. Thus **either every label has the same $m\ge3$, or every label has $m_x$ in $`\{1,2\}`$**. In particular, if every label clears its immediate neighbours, $m$ is common. Omitting the missing middle coefficient for $m=2$ would give a false general theorem.

Each local starting energy $\lambda$ connects only to that same start. The diagonal blocks preserve these subspaces too, since $PHP=\sum\nu B_\nu$. The resulting global sectors reduce $H$ and all the labels. Let $C$ act as $\lambda+W/2$ on each sector. It commutes with $H$ and every $P_x$. Its phases cancel in every sequence of free waits and projective label reads. More general internal controls need not respect $C$. The total spectral width of $H$ can exceed $W$ without bound.

## 4. All pairs when $m$ is common

Set $g=W/(2m)$, $\theta=gt$ and $A=(H-C)/g$. The spectrum of $A$ is $-m,-m+2,\ldots,m$. Write $E$ for its top spectral projector and $K=2^m E$. With $d=d(x,y)$ the block of $e^{-i\theta A}$ from $x$ to $y$ is

```math
 F_{yx}(\theta)=
 \begin{cases}
 K_{yx}(-i\sin\theta)^d\cos^{m-d}\theta & d\le m,\\
 0 & d>m .
 \end{cases}
```

Indeed each entry is homogeneous of degree $m$ in sine and cosine by the centered spectrum. There is a zero of order at least $d$ at zero by graph support, and order at least $m-d$ at $\pi/2$ by clearance. The first condition removes the monomials of sine degree below $d$, the second those of cosine degree below $m-d$. On the surviving term the coefficient of $e^{-im\theta}$ is $2^{-m}$ times the displayed block constant. This proves the formula including the possibility of complete cancellation. In particular $K_{xx}=I$, $A_{xx}=0$ and $A_{yx}=K_{yx}$ on edges.

Let $`B_x=2^{m/2} E|_{\mathcal H_x}`$ map into the top eigenspace of dimension $q$. These are isometries. With $\Pi_x=B_xB_x^\dagger$,
$$
 K_{yx}=B_y^\dagger B_x,\qquad \sum_x\Pi_x=2^m I_q .
$$
Thus $D_{yx}=K_{yx}^\dagger K_{yx}$ is a positive contraction. With $a_{yx}=\mathrm{Tr}(D_{yx})/r_x$ and $s=\sin^2\theta$,
$$
 p_{y|x}(t)=a_{yx}s^d(1-s)^{m-d}\quad(d\le m),\qquad
 r_x a_{yx}=r_y a_{xy}.
$$
For every launch vector normalization and the independence of $s^k(1-s)^{m-k}$ give
$$
 \sum_{y:d(x,y)=k}D_{yx}=\binom mk I_{r_x}.
$$
To see independence divide by $(1-s)^m$ on the interior and compare powers of $s/(1-s)$. **The distance distribution is binomial for every input at the launch site.** A particular site in a shell can be dark even when the shell is certain. [Threshold](Threshold.md) supplies examples. [Cube](Cube.md) identifies when the full geometry follows.

## 5. Complete test for mixed one- and two-step stations

Here normalize $J=2(H-C)/W$, $u=Wt/2$. Then

```math
 J^3=J,\quad J_{xx}=0,\qquad
 (J^2)_{xx}=
 \begin{cases}I&m_x=1,\\ I/2&m_x=2.\end{cases}
```

Also $`(J^2)_{yx}=0`$ on edges. For $m_x=1$ this follows on all off-diagonal blocks since $I-J^2$ is a projection vanishing on that launch. For $m_x=2$ use clearance at $u=\pi$ in

```math
 e^{-iuJ}=I-i\sin u\,J+(\cos u-1)J^2.
```

Conversely these block conditions on Hermitian $J$, with a commuting label-preserving offset, suffice. The diagonal amplitudes are $\cos u$ and $(1+\cos u)/2$ respectively. They have the required squared frequency counts, and the same formula verifies clearance at $u=\pi/2$ and $\pi$ respectively.

The path on three vertices with each edge $1/\sqrt2$ and zero diagonal realizes $J$. Its middle clears in half the time of either end. Arbitrarily large examples exist. Take the bipartite matrix with off-diagonal rectangle $[V\ V]/\sqrt2$ for any dense unitary $V$ of size $b$. Then $J^2$ on the smaller side is identity and on the larger side is the two-by-two array of identical blocks $I_b/2$. The graph is $K_{b,2b}$. The exception survives arbitrarily many stations.

## 6. What is inferred

If physical elapsed time is $s_x$ times the local reading, the locally inferred number $`\pi m_x/T_{x,\mathrm{local}}^*`$ equals $s_xW$. Ratios calibrate rates. There is no absolute unit, synchronization of time origins, invariant velocity, spacetime dimension or gravitational field in this conclusion. [Measurements](Readings.md) separates ideal identification from finite experimental tests.

The frequency assumption does not require [R398's energy-width hypothesis](../Draft-R398/Copies.md). In the common case the centered model attains the two-time R398 bound on each active sector. Idle offsets can make the full width arbitrarily larger. The earlier result supplies a converse route under global width saturation and uniform clearance. For historical context see the references in [Cube](Cube.md). These are conditional mathematical statements, with no priority claim or physical validation.
