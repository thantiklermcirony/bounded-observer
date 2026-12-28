# How many orders can a fixed detector miss?

**Daniel John Murray · The Bounded Observer · R319 · Mathematical result for review**

[Guide](README.md) · [Waves](Bands.md) · [Vacuum](Vacuum.md) · [Arithmetic](Parity.lean) · [Replay](parity.py) · [Results](parity.txt)

An observer samples a field through a fixed combination of its channels. When that reading becomes very accurate, do the other channels also have to agree? In the following family the answer depends on how many channels the observer can compare.

**Theorem.** In the fixed-link model below, suppose the bare vacuum has zero quadratic response at the two-derivative order to an axial clock variation. For a fixed real unit vector in $d$ field channels, the first nonzero error in the sum of the tangential static tests is of order $k^{2m}$ with

$$
 1\le m\le \min(d,\lfloor 2R\rfloor),
$$

where $k$ is the wave number of the clock pattern and $R$ is the maximum sampling radius in lattice steps. The dimension bound is attained for every $d$ using just $R=d/2$. Yet summing over a complete orthonormal set of detectors always reveals an error at order $k^2$. These are results for coefficients at second order in a weak source. They are not bounds for an arbitrary detector, nonlocal processing or a wave in an unknown spacetime.

## 1. One law for the samples, several field channels

Take $d$ identical copies of the same free Maxwell array, with canonical link momenta and face curls. Retain the physical row space of the curl in each copy. At a cell replace the scalar multiplier of half the squared field by a real symmetric matrix acting on the copies. Every cell keeps its own three-dimensional orientation. Electric and magnetic fields enter separately. Take vertex rates $N_j=1+P\sqrt2\cos(kj)$ in layers $j$ normal to direction 1, with $k=2\pi/L$, $L>2$. All spatial lengths are one.

For a cell of type $c$ centred at $z$, give its $d$ components the matrix

```math
 A_c(z)=\sum_x Q_{c,x}\,N_{z+x},\qquad
 Q_{c,x}\succeq0,\qquad \sum_x Q_{c,x}=I_d.
```

The sampling offset $x$ follows axis 1, and $|x|\le R$. All matrices are fixed as $L$ varies. Offsets are integers for $E_2,E_3,B_1$ and half-integers for $B_2,B_3,E_1$. Positivity means that increasing a sampled rate cannot decrease the local form on **any** real field vector. It allows negative off-diagonal entries. The ground-energy subtraction, electromagnetic modes and diagonal treatment of the physical directions are held fixed. There are no other contributions to the energy.

Write

$$
 G_c(k)=\sum_x e^{ikx}Q_{c,x},\qquad D_c=\sum_x xQ_{c,x}.
$$

The [vacuum calculation](Vacuum.md) implies that all six $D_c$ must be a single common matrix $D$ to give the zero two-derivative response. The result below needs only that matrix equality. It places no commutativity requirement on the weights.

For imposed flux the tangential effective multiplier is $(\overline{A_c^{-1}})^{-1}$. Minimize the convex energy at fixed mean to get a constant conjugate force, then solve for the mean. The normal multiplier is the arithmetic mean, identically $I_d$. Expanding the inverse twice about $P=0$ gives the tangential excess over the continuum $P^2$ coefficient $-I_d$,

$$
 H_c(k)=I_d-\mathrm{Re}(G_c(k)^\dagger G_c(k)).
$$

Here the real part is entrywise. The two opposite Fourier components both contribute. For real $u$ the error is $`\|u\|^2-\|G_c(k)u\|^2`$. The [wave calculation](Bands.md) explains how to read a matrix response. Diagonal entries need not be velocities of individual eigenmodes.

## 2. The part the detector cannot retain

For each type let $U_c$ send a vector $u$ to the stack of vectors $Q_{c,x}^{1/2}u$. It is an isometry. Write $T_c$ for multiplication by $x$ on the stack, $\Pi_c=U_cU_c^\top$ and

$$
 B_c=(I-\Pi_c)T_cU_c,\qquad
 V_c=B_c^\top B_c=\sum_x x^2 Q_{c,x}-D^2 .
$$

Projection gives the exact equality

```math
 u^\top H_c(k)u=\|(I-\Pi_c)e^{ikT_c}U_cu\|^2.
```

Thus $H_c$ is positive semidefinite. The first coefficient is $k^2 V_c$. The norms represent the part of a modulated input outside the image of the original $d$ channels in this mathematical construction. No additional propagating channels in the stack are assumed.

Fix a real unit vector $u$ independent of the pattern wavelength. Consider the four tangential types $\mathcal T$. Let $m$ be the first positive integer for which some $B_cD^{m-1}u\ne0$ among them. Since $T_c U_c=U_cD+B_c$, iteration gives $T_c^j U_cu=U_c D^j u$ up to $j=m-1$. The leading term of the sum is consequently

```math
 \sum_{c\in\mathcal T}u^\top H_c(k)u
 =\frac{k^{2m}}{(m!)^2}\sum_{c\in\mathcal T}\|B_cD^{m-1}u\|^2+O(k^{2m+2}).
```

Odd powers vanish by conjugation. If all the first $d$ tests vanished, the nonzero span of $u,Du,\dots,D^{d-1}u$ would be invariant under $D$ by the characteristic polynomial. Every $B_c$ would kill that span. Take an eigenvector $v$ of the symmetric restriction. Each $U_cv$ would be a nonzero eigenvector of $T_c$ at the very same eigenvalue. Integer and half-integer supports are disjoint. This proves existence and $m\le d$.

**Radius.** The probability measures $u^\top Q_{c,x}u$ all have the same moments through degree $2m-1$. For degrees through $2m-2$ split the power of $T_c$ between two factors with exponents at most $m-1$. At degree $2m-1$ leave one $T_c$ between the two factors and use $U_c^\top T_c U_c=D$. In both cases the answer is $u^\top D^j u$ at degree $j$. Two such measures from the opposite grids are different. On $n$ distinct nodes a signed measure is determined by its first $n$ moments starting with degree zero, by interpolating the individual point indicators. The union therefore contains at least $2m+1$ nodes. Their spacing is at least $1/2$, so $2R\ge m$.

## 3. No escape for all the channels

In a real eigenbasis of $D$, a detector eigenvector with eigenvalue $a$ sees an ordinary scalar distribution of offsets of mean $a$ in each sampling rule. Draw independently from an integer and a half-integer distribution of this mean. Their squared difference is at least $1/4$ and its expectation is the sum of the two variances. Pair each tangential electric type with a tangential magnetic type. Summing the result over the eigenbasis gives

$$
 \boxed{\sum_{c\in\mathcal T}\mathrm{tr}(V_c)\ge d/2.}
$$

Trace is basis independent. The bound is attained by integer samples at zero and equal samples at the nearest two half steps, acting identically on each channel. For any fixed complete orthonormal set at least one member has summed leading error at least $1/2$. A nonzero projection of that size need not be present in the one detector a user has chosen.

There is a second useful restriction. If the sum of the four $V_c$ has rank $s$, the conditions $B_c D^j u=0$ for all $c$ at any fixed $j$ impose at most $s$ independent linear constraints. The first $m-1$ such groups leave a nonzero vector whenever $`(m-1)s<d`$. It follows that $s\ge1$ and $2R\ge\lceil d/s\rceil$. Direct sums of the construction below in $s$ groups as equal in size as possible attain this radius, with total leading rank exactly $s$.

## 4. A sharp construction for every dimension

Set $x_n=(n-d)/2$ for $n=0,\ldots,2d$. On each parity separately use probabilities $p_n=2^{1-2d}\binom{2d}{n}$. One such distribution is on integers and one on half-integers, with the assignment reversed at odd $d$. For $0\le j\le d$ let

```math
 L_j(n)=\frac{[t^j]\,(1-t)^n(1+t)^{2d-n}}{\sqrt{\binom{2d}j}} .
```

These are normalized symmetric Krawtchouk polynomials, with the [standard generating function](https://dlmf.nist.gov/18.23.E3). Set $v(n)=(L_0(n),\ldots,L_{d-1}(n))^\top$ and $Q_{x_n}=p_n v(n)v(n)^\top$ on the appropriate grid. Use the same rule at all cells of that grid type. All the matrices are positive semidefinite.

Here are direct proofs of the identities needed. Write $w_n=\binom{2d}n/2^{2d}$. Under $w$ the mean of the product of the two generating functions at $t,s$ is $(1+ts)^{2d}$. With an extra factor $(-1)^n$ it is $(t+s)^{2d}$. Hence the $L_j$ with $`j<d`$ are orthonormal on either parity. The degree-$`d`$ polynomial has squared norm 2 on the even indices, vanishes on the odd indices and is orthogonal to every lower degree on both. Equivalently the probability measures on the two parities agree on every polynomial of degree less than $2d$, by taking the alternating finite difference of order $2d$.

Thus $\sum Q=I$, and the moments $D$ coincide because the highest degree in $x_n L_i(n)L_j(n)$ is $2d-1$ for $`i,j<d`$. The stack representation can now use a single scalar entry $\sqrt{p_n}v(n)^\top u$ at each node. The odd stack has dimension $d$ and no missing direction. The even stack has dimension $d+1$ and its single missing direction is $\sqrt{p_n}L_d(n)/\sqrt2$. Multiplication by $x$ increases the polynomial degree by at most one. Only $L_{d-1}$ can contribute to the leading loss. Its coefficient along $L_d$ in $xL_{d-1}$ is $-\sqrt{d(d+1)}/4$, by comparing leading powers of $n$ in the generating function. Consequently the only nonzero eigenvalue of the even-grid variance is $d(d+1)/8$. The summed leading rank is one. Its trace $d(d+1)/4$ is larger than the trace minimum for $d>1$.

**Exact reading of the first channel.** For the unit vector $u_0$ of the constant polynomial $L_0=1$, the odd-grid error is zero. On the even grid the error is the squared modulus of the missing component. To evaluate it insert the phase into the generating function. With $\theta=k/4$ one has

$$
 \sum_n w_n e^{ikx_n}(1-t)^n(1+t)^{2d-n}
      =(\cos\theta-i t\sin\theta)^{2d}.
$$

With the extra parity sign the right side is $(-i\sin\theta+t\cos\theta)^{2d}$. The two coefficients at degree $d$ are identical. Adding them restricts to even indices with the correct doubled weights. Dividing by $\sqrt{2\binom{2d}d}$ and squaring gives the **exact** result per affected tangential type

$$
 \boxed{u_0^\top H_{\rm even}(k)u_0
    =\frac{2\binom{2d}d}{4^d}\sin^{2d}(k/2).}
$$

There are two such tangential types. This formula is exact in $k$ for the weak-source coefficient. In dimension one the affected type reads $\sin^2(k/2)$. In dimension two it reads $3\sin^4(k/2)/4$. The second channel carries the missing leading error. A fixed change of sign of a polynomial basis vector does not affect these results.

## 5. What was put into this symmetry?

The construction above tests profiles depending on one coordinate. The same detector can pass these tests along all three coordinate axes using $d^3$ channels. Use one tensor factor per axis with the appropriate integer or half-integer measure for that coordinate of the cell. Multiply a vertex rate by the tensor product of its three effects and sum over vertices. For an axial profile the two unused factors sum to identities. The detector $u_0\otimes u_0\otimes u_0$ is fixed under permutations of the axes and the simultaneous internal changes of basis that implement reflections, since $L_j(2d-n)=(-1)^j L_j(n)$. The construction is cubic. This does not establish isotropy for arbitrary wave vectors or explain the dimension of space.

This family adds independent propagating fields and extends the radius. Neither resource is free. At flat lapse all channels have light modes. Thus the example falls outside the bounded local matter hypotheses of R318. The cost of a measured combination at nonzero $P$ can include mode conversion. The static coefficient is not a claim of invisibility in all experiments. It says exactly how high an order of this particular measurement a fixed detector can miss. The trace argument shows why every channel that carries a signal has to be included when asking for a common law.

The [calculation](parity.txt) checks integer polynomial identities, projection errors and radius counts. The [Lean file](Parity.lean) checks supporting algebra. The spectral argument and the construction for general dimension remain paper proofs.
