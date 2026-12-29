# Can an observer see a phase around a closed path?

**Daniel John Murray · Bounded Observer R405 · 30 December 2026 · Conditional reconstruction**

[Shared apparatus](Ports.md) · [Root theorem](Root.md) · [Checks](cycles.py) · [Output](cycles.txt)

A wave can return along different paths. If the amplitudes arrive out of phase, the total returned weight can change even though each individual connection has the same strength. **One return probability per connected component can test whether every phase can be removed**, given the magnitudes of the connections. With just three ports, a single table of arrival probabilities at one time recovers even those magnitudes and the phase around the triangle, up to reversal. These claims require a specific relation between the ports and the measured wave.

## 1. Assumptions and readings

Use the common finite apparatus of [Ports, section 2](Ports.md). At every port $v$ assume a stationary pure launch under the free hidden term, equality in the shared bound and the **same** departure scale $\mu_v=1$ in a common time unit. Thus there is one positive semidefinite Hermitian matrix $M$ on the ports, with unit diagonal. The needed probability laws are

```math
 a_v(t)=[\cos^2(t\sqrt M)]_{vv},\qquad
 p_{wv}(t)=|[\cos(t\sqrt M)]_{wv}|^2.
```

The first is the probability of agreement with the retained pair. The second is the joint probability of agreement and arrival at port $w$ given launch $v$. These are unconditioned probabilities. Resolving $w$ takes an additional measurement. The results below also apply whenever these two laws hold independently of how they were obtained.

Write $C=I-M$, $A_{ij}=|C_{ij}|$ and join distinct ports when $A_{ij}>0$. A diagonal unitary changes the phases assigned to individual basis vectors and leaves both readings invariant. The product of the edge phases $C_{ij}/A_{ij}$ around a closed walk is invariant under this change. We ask whether some choice of phases makes $C$ equal to $A$.

## 2. The return deficit

Define

```math
 F_t(x)=\cos(2t\sqrt{1-x})=\sum_{n\ge0}c_n(t)x^n,\qquad
 D_v(t)=[F_t(A)]_{vv}-(2a_v(t)-1).
```

Use the entire power series even when $I-A$ has negative eigenvalues. The comparison is a computable number and need not itself be a physical probability.

For $`0<t\le1`$ and $n\ge1$,
$$
 \frac{(2t)^{2n}}{(2n)!}\left(1-\frac{t^2}{n+1/2}\right)
 \le c_n(t)\le\frac{(2t)^{2n}}{(2n)!}. \tag{1}
$$
Indeed expand the cosine in powers of $1-x$ and collect the coefficient of $x^n$. Starting with the upper bound displayed in (1), successive terms alternate with ratio of magnitudes $t^2/[(j+1)(n+j+1/2)]$ at step $j=0,1,\ldots$. The first two terms bound the sum from below.

Since $`2a_v-1=[F_t(C)]_{vv}`$, ordinary matrix multiplication now gives

```math
 D_v(t)=\sum_{n\ge1}c_n(t)
 \sum_{\substack{W:v\to v\\ |W|=n}}
 \left(\prod_{ij\in W} A_{ij}\right)(1-\cos\phi_W)\ge0, \tag{2}
```

where the product includes repeated traversals and $e^{i\phi_W}$ is the product of the edge phases in traversal order. Reverse walks cancel the imaginary parts. Absolute convergence follows from the entire series on a finite matrix.

**Equality at just one such time is equivalent to removability of every phase in the component containing $v$.** To see the quantitative statement, choose a spanning tree rooted at $v$. Let $d_i$ be the number of tree edges from $v$ to $i$ and $P_i$ their product of magnitudes, with $P_v=1$. Rephase along the tree to make every tree edge positive. For each remaining undirected edge $ij$ count the walk out to $i$ along the tree, across to $j$ and back along the tree, and its reverse. These walks use different off-tree edges for different pairs. Keeping only their terms gives

```math
 \boxed{D_v(t)\ge
 \sum_{\substack{ij\ {\rm off\ tree}\\ i<j}}
 c_{d_i+d_j+1}(t)P_iP_j A_{ij}\,|1-e^{i\phi_{ij}}|^2.} \tag{3}
```

Here $\phi_{ij}$ is the residual phase in the tree convention. Every coefficient is positive, proving necessity. Sufficiency follows by conjugating $F_t(C)$. A small measured upper bound on $D_v$ therefore bounds each phase mismatch. Long walks and weak connections can make that bound very loose. A single return does not generally recover all individual phases.

## 3. Finite calibration from ordinary launches

Let $R_v=\sum_{w\ne v}|M_{wv}|^2$. Under the shared equality this follows from $\gamma_v=1-1/m-(1+1/m)R_v$, with $m=d^2-1$ for visible dimension $d$. If it is unavailable, the bound $R_v\le n-1$ for $n$ ports follows from the two-by-two principal minors of $M$.

For a finite calibration pulse $h>0$ and $w\ne v$,
$$
 \left|A_{wv}-\frac{2\sqrt{p_{wv}(h)}}{h^2}\right|
 \le\frac{h^2}{12}\sqrt{(1+R_v)(1+R_w)} . \tag{4}
$$
For a real scalar $u$, $|\cos u-1+u^2/2|\le u^4/24$. By the spectral theorem the matrix remainder is $h^4 M T M$ with $`\|T\|\le1/24`$. Apply Cauchy–Schwarz to its $wv$ entry and use $`\|Mv\|^2=1+R_v`$ for each basis vector. Taking absolute values of the amplitudes cannot increase their difference.

Apply (4) to simultaneous probability intervals, intersect the two directions, clip magnitudes to $[0,1]$ and keep the diagonal zero. This yields entrywise bounds $A^-\le A\le A^+$. For $a_v^-\le a_v\le a_v^+$, positivity in (1) gives

```math
 [F_t(A^-)]_{vv}-(2a_v^+-1)\le D_v(t)\le
 [F_t(A^+)]_{vv}-(2a_v^--1).
```

A strictly positive lower endpoint rules out the positive-edge representation. For (3) use lower magnitudes along the chosen walks and the upper deficit. A vanishing lower magnitude gives no constraint from that walk. Finite precision rarely certifies an exact missing edge.

In the [synthetic triangle](cycles.txt) the magnitudes are $0.46,0.42,0.36$ and the cycle angle is $0.85$ radians. With $h=0.06$, $t=1$, the exact row sums $R_v$ and illustrative absolute probability errors of $10^{-9}$, the interval at port zero is approximately $[0.002352,0.003585]$. The true model value is about $0.003138$. The supplied precision is demanding. This calculation gives an interval conditional on it.

## 4. Three ports give a stronger inverse

### Known edge magnitudes

Suppose the component is a triangle, with product of magnitudes $p>0$ and cycle angle $\phi$. With the three row sums known, each squared edge magnitude follows directly, for instance $A_{12}^2=(R_1+R_2-R_3)/2$. A single $D_v(t)$ then determines $\cos\phi$. In fact for two choices of angle,

```math
 |D_v(t;\phi)-D_v(t;\psi)|
 \ge \frac{p\,t^6}{9}|\cos\phi-\cos\psi|,\qquad 0<t\le1 . \tag{5}
```

To prove this, put $x=\cos\phi$. A closed walk winding $k$ times has phase $k\phi$ because each edge has the same net oriented traversal count. For $|k|=1$ the derivative of $1-\cos(k\phi)$ with respect to $x$ is $-1$. The two length-three walks alone supply a negative slope of magnitude at least $2p c_3(t)\ge 8pt^6/63$. For $|k|\ge2$ the absolute slope is at most $k^2$, since $|\sin(k\phi)|\le |k\sin\phi|$, extended by continuity. Such walks have $n\ge6$, $|k|\le n/3$, and weight at most $p^2\le p$. There are at most $2^n$ walks of length $n$ from a fixed vertex. Their total possible opposing slope is bounded by

```math
 p\,t^{12}\sum_{n\ge6}\frac{8^n n^2}{9(2n)!}
 < p\,t^{12}/400.
```

The ratio of successive terms is at most $0.06$ starting at six. This convergent bound also justifies termwise differentiation. The net slope has magnitude greater than $p t^6/9$ throughout, giving (5). Simultaneous complex conjugation of the matrix preserves every recorded probability, so the signs of the two orientations cannot be separated by these observations.

### Unknown edge magnitudes

**For three ports, the full table $p_{wv}(h)$ at one known $`0<h\le1`$ identifies $M$ up to diagonal rephasing and complex conjugation.** No derivative or extra pulse is needed for this inverse once the assumptions in section 1 hold.

Write $B=\cos(h\sqrt M)$ and $X=I-B$. The table gives all entry magnitudes of $B$. Its diagonal is positive since $B_{vv}\ge1-h^2M_{vv}/2\ge1/2$. Thus the diagonal and all off-diagonal magnitudes of $X$ are known. Every eigenvalue of $M$ lies in $[0,3]$ by positivity and trace. It follows that $0\le X<2I$ and

```math
 h^2 M=g(X),\qquad g(x)=\arccos^2(1-x),\qquad \mathrm{Tr}\,g(X)=3h^2 .
```

The inverse uses the principal branch, valid because $h\sqrt3<\pi$.

The trace and second elementary symmetric coefficient of $X$ are fixed. Write these as $s_1,s_2$ and let $b=\det X$. If any off-diagonal magnitude vanishes, the remaining graph of $X$ has no cycle and diagonal rephasing suffices. Otherwise $b$ is a known constant plus twice the product of the three off-diagonal magnitudes times the cosine of the remaining cycle angle of $X$. The allowed $b$ form an interval. Indeed the one- and two-dimensional principal minors of $X$ and $2I-X$ are fixed, and their determinants are affine in $b$ with opposite slopes.

On that interval $`\mathrm{Tr}\,g(X)`$ is strictly increasing in $b$. Here is a proof that also covers repeated eigenvalues. The identity $g(x)=4\arcsin^2\sqrt{x/2}$ gives positive series coefficients for $0\le x<2$ by integrating the binomial series for the inverse sine derivative. Its first three terms are $2x+x^2/3+4x^3/45$. For the eigenvalues $\lambda_i$ of $X$, differentiate the formal generating series while holding $s_1,s_2$ fixed.

```math
 \frac{\partial}{\partial b}\sum_{k\ge1}
       \frac{\mathrm{Tr}\,X^k}{k}z^k
 =\frac{\partial}{\partial b}\big[-\log(1-s_1 z+s_2 z^2-bz^3)\big]
 =z^3\prod_i (1-\lambda_i z)^{-1}.
```

Its coefficients are nonnegative, and the coefficient at degree three is one. Each trace power is therefore nondecreasing, with $`\mathrm{Tr}\,X^3`$ increasing at rate three. Summing the positive series shows that increasing $b$ by $\epsilon>0$ increases $`\mathrm{Tr}\,g(X)`$ by at least $4\epsilon/15$.

The trace condition now fixes $b$ uniquely. Make two off-diagonal entries real positive and solve for the cosine of the third phase. Both orientations yield conjugate matrices. Applying $g(X)/h^2$ recovers $M$ with the same ambiguity. On arbitrary proposed data one must also verify the physical domain and the recovered unit diagonal. A nearly missing edge makes the angular reconstruction sensitive to errors. The [script](cycles.py) performs the inverse on 15 exact synthetic tables using only their probabilities and the time.

## 5. Why arrival readings matter

The following connected rivals agree on every ordinary launch experiment that has access only to the visible system and independent references. Use twelve ports and define

```math
 C=\frac23\begin{pmatrix}0&B\\B&0\end{pmatrix},\qquad
 B=\frac{\mathbf1\mathbf1^\top}{6}+\frac34 zz^\top.
```

Use either
$$
 z=(2,2,-1,-1,-1,-1)^\top/\sqrt{12}
 \quad\text{or}\quad
 z=(2,-2,1,1,-1,-1)^\top/\sqrt{12}.
$$
Both vectors are unit and orthogonal to the constant vector. Both matrices $M=I-C$ are positive definite. The first $B$ has strictly positive entries. The second has a negative product around the four-cycle through ports $0,7,2,8,0$ in zero-based indexing. Both graphs have every cross edge.

For the normalized constant direction and for $z$, take the symmetric and antisymmetric combinations across the two halves. They have eigenvalues $\pm2/3$ and $\pm1/2$ respectively for $C$. The remaining eigenvalue is zero. All diagonal spectral weights match at each named port because the coordinate squares of the two choices of $z$ agree. Thus the two examples give identical $a_v(t)$ at every time, as well as identical $R_v$.

For the stronger claim choose a concrete realization from [Ports](Ports.md). With $m=d^2-1$ use a root label $0$, vector labels $i=1,\ldots,m$, free term $K=0$ and
$$
 V_i=(|i\rangle\langle0|+|0\rangle\langle i|)\otimes\sqrt{M/m}.
$$
Launch label zero at a chosen port. Every spectral projection of $M$ commutes with this Hamiltonian and with every operation confined to the visible system and independent references. In each spectral sector the dynamics on the visible system and labels depends only on that eigenvalue. Tracing out the port removes cross terms between sectors. Hence even adaptive visible histories are mixtures with the same weights in both examples. The argument assumes classical port selection at launch and no subsequent port access.

Resolving the arrival changes the conclusion. At $t=1$ the joint probabilities $p_{7,0}$ are approximately $0.01368634$ and $0.00054589$. The [checks](cycles.txt) construct the two Hamiltonians, verify the cosine law and compare the spectral weights. These rates distinguish the specified rivals. The result identifies when a positive-edge description is compatible with this class of dynamics. Additional physical hypotheses are needed to identify a spatial geometry, a source of the phases, or a mechanism selecting the shared equality.
