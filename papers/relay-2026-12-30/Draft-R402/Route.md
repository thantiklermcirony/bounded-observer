# When the route becomes a clock

**Daniel John Murray · Bounded Observer R402 · 30 December 2026 · Written theorem**

[Guide](README.md) · [The price of the switch](Price.md) · [Checks](route.py) · [Results](route.txt)

Suppose a control at one end of a device can reverse a sign at the other end. Initially they commute. How many different frequencies must that sign contain before it can feel the control? If it uses exactly that many, the sign's entire history has a rigid algebra. The two local return signals are linked by a factorization. An extra frequency on one side can be evidence of additional motion that has no effect on the other side.

## 1. Statement without a map of space

Let $X,B$ be initially commuting Hermitian signs in a finite system. Write $A(t)=e^{itH}Ae^{-itH}$ with one time independent Hermitian $H$, and $\tau$ for normalized trace. Put

```math
 C_A(t)=\tau(A A(t)),\quad q(t)=\tfrac14\|[X,B(t)]\|_2^2,\quad
 \mathcal D A=i[H,A].
```

Here $`\|\cdot\|_2`$ uses normalized trace. Each $C_A$ is the mean product of two sequential projective reads in a tracial preparation. It is the Fourier transform of a symmetric probability measure $\mu_A$ with finite support, since the weights before grouping are squared matrix entries divided by dimension. Count **distinct** frequencies $N_A$, including both signs and any zero.

Assume full influence at $T>0$, so $q(T)=1$. One way to force it is the least-order theorem in [Price](Price.md). Define $d$ as the first nonnegative integer $r$ with $[X,\mathcal D^r B]\ne0$. It exists by analyticity, and $d\ge1$. Equivalently $q(t)$ first appears at order $2d$ about zero. A spatial network is optional. If one is supplied, the interaction graph distance is at most $d$ by expansion of the commutators. Cancellation can make the inequality strict.

Then $N_B\ge d+1$. **If $N_B=d+1$**, all the following are forced.

1. The orbit is a family of Clifford vectors. For all real $s,t$,

```math
 \tfrac12\{B(s),B(t)\}=C_B(t-s)I.
```

2. The full influence curve is fixed by one station,
$$
 q(t)=C_B(t-T)^2.
$$
3. With the physical sign $Y=iX B(T)$,

```math
 C_X(t)=C_B(t)C_Y(t),\qquad \mu_X=\mu_B*\mu_Y.
```

Hence $N_X\ge N_B+N_Y-1$. The spectral spans add exactly. If both stations use only $d+1$ frequencies, $Y$ is conserved. Their return curves agree identically and $X(t)=-iY B(T+t)$ for every time.

No Pauli matrices, spins, nearest-neighbour generators, equally spaced frequencies or tracial form of the state in the communication run enter this implication. A finite quantum model, a common evolution, two physical questions and two saturation conditions are substantial premises. The frequency count and full influence are not established by a few approximate observations.

## 2. The last direction

Work in the real space of Hermitian matrices with inner product $\tau(AB)$. The real span of $B(t)$ has dimension $N_B$. Its complexification has one nonzero coefficient matrix for each frequency, mutually orthogonal in the complex trace inner product. Vandermonde inversion on distinct frequencies shows that $B,\mathcal DB,\ldots,\mathcal D^{N_B-1}B$ are a basis. If all commute with $X$, influence is impossible. This proves the count.

Decompose any matrix into its even and odd parts under conjugation by $X$. These are orthogonal. The first $d$ derivatives starting with order zero span an even subspace $\mathcal K$. Write $D=B(T)$. The condition $q(T)=1$ means $D$ is entirely odd, since $q$ is the squared norm of the odd part of a unit sign. Thus $C_B$ has a zero of order at least $d$ at $T$, by pairing these derivatives with $D$. At the minimum frequency count the order is exactly $d$ by Vandermonde inversion, and the whole orbit space is $\mathcal K\oplus\mathbb R D$. Consequently
$$
 B(t)=E(t)+u(t)D,\qquad E(t)\in\mathcal K,\quad
 u(t)=C_B(t-T).
$$
The odd part of $B(t)^2=I$ gives $`u(t)\{E(t),D\}=0`$. Since $u(T)=1$, its zeros are isolated and continuity gives the anticommutator identity even there. Hence $`\{B(t),D\}=2u(t)I`$. Translate both arguments by the same time to obtain statement 1. Taking the squared norm of the odd part proves statement 2.

## 3. Motion hidden from one station

The matrix $Y=iXD$ is a Hermitian sign because $X$ anticommutes with $D$. It anticommutes with $D$ and with every $E(t)$, hence with the entire orbit. Time translation shows that $Y(s)$ does so as well. Thus $Y Y(s)$ commutes with the orbit. Substituting $X=-iYD$ gives
$$
 C_X(s)=\tau\big[Y Y(s)D B(T+s)\big]
       = C_Y(s) C_B(s).
$$
For the second equality, cycle the trace to symmetrize the two orbit factors and use statement 1. The convolution follows by Fourier uniqueness. For ordered supports of sizes $m,n$, the sums of the first support with the smallest element of the second, followed by the sums of the largest element of the first with the remaining elements of the second, give $m+n-1$ strictly increasing points. No weights cancel. A single frequency for a real even return can only be zero. In that case $`\|Y(t)-Y\|_2^2=2-2C_Y(t)=0`$.

## 4. The part of the Hamiltonian that is fixed

Apply Gram–Schmidt to successive derivatives starting with $B$, with positive leading coefficients, to obtain $P_0,\ldots,P_d$. By statement 1 these are anticommuting Hermitian signs. The derivative is skew in the real inner product and raises polynomial degree by at most one. Its matrix is therefore tridiagonal,
$$
 \mathcal D P_j=b_{j+1}P_{j+1}-b_jP_{j-1},\qquad b_1,\ldots,b_d>0,
$$
with absent terms omitted. All its coefficients are determined by $C_B$, since the derivative inner products are derivatives of the two-time return. In particular $P_d=\pm D$. Direct commutation now gives
$$
 \boxed{\quad H=\frac i2\sum_{j=0}^{d-1} b_{j+1}P_j P_{j+1}+H_{\rm rest},
 \qquad [H_{\rm rest},P_j]=0\quad\text{for all }j.\quad}
$$
This is a derivation on the measured algebra. An unconstrained part of the Hamiltonian survives. The position in the list of orthogonal signs need not be a position in physical space.

If $Z$ from the preparation theorem is conserved continuously, it commutes with every $B(t)$. If also $N_X=N_B$, then $Y,Z$ form an anticommuting pair of conserved signs. This is a stationary two-level factor in a suitable basis, potentially spread across the apparatus. The hidden multiplicity is physically consequential. For example the dimension is divisible by $2^{1+\lfloor(d+1)/2\rfloor}$ under continuous conservation of $Z$, **even without** the second frequency minimum. Indeed all $P_j$ for $`j<d`$ commute with $X,Z$, and $P_d$ commutes with $Z$ but anticommutes with $X$. Removing their respective first factors $I$ and $Z$ leaves $d+1$ anticommuting signs on the remaining space. Pair them into commuting Hermitian products $`iP'_{2r}P'_{2r+1}`$. Conjugating by a member of a pair flips just its product sign. Thus all joint sectors have equal dimension.

For the exact state of [Price](Price.md), the entire communication curve is predicted under continuous conservation of $Z$,

```math
 \mathrm{Tr}\,\rho Z B(t)=g\,C_B(t-T).
```

Indeed terms in the state containing $X$ have zero trace against any $Z$-diagonal matrix, $\tau(Z B(t))=\tau(ZB)=0$ and $F=Z B(T)$. This curve already follows at the entropy minimum. Frequency economy makes its **square divided by $g^2$** the full, state-independent influence $q(t)$. Continuous conservation can be checked at the exact model level by two perfect tracial returns of $Z$ at times with irrational ratio. The generated time translations are dense and the operation is continuous.

## 5. A converse and a test for comparing clock units

Take **any** symmetric finite probability measure with $d+1$ support points for Bob, such that $C_B$ has a zero of order $d$ at $T$, and any symmetric finite probability measure for the extra motion $Y$. Both are realized jointly with the minimum-order switch, for arbitrary specified interior $c,g$.

To construct it, orthogonalize the successive powers of $i\omega$ in Bob's measure. With the symmetry condition $f(-\omega)=\overline{f(\omega)}$ these functions form a real space. Multiplication by $i\omega$ gives exactly the skew recurrence in section 4. On $d+1$ qubits numbered from zero realize

```math
 P_j=Z_0\cdots Z_{j-1}X_j,\qquad
 H_*=\tfrac12\sum_{j=0}^{d-1}b_{j+1}Y_j X_{j+1}.
```

Here the subscripted letters are ordinary Pauli matrices. The derivative recurrence gives the chosen $C_B$ for $B=P_0$. Its zero and its first $d-1$ vanishing derivatives make $B(T)$ orthogonal to $P_0,\ldots,P_{d-1}$. It is $\pm P_d$. The control label $Z=X_d$ is conserved and $`X_*=Y_d`$ fixes the first $d$ signs under conjugation and negates the last. The first noncommuting order is exactly $d$. The sign $`iX_* B(T)`$ commutes with $`H_*`$, since it anticommutes with every $P_j$.

Append to Alice an independent system with sign $V$ having the desired extra return and take $`X=X_*\otimes V`$. Such a system exists by applying the same skew recurrence construction to the extra measure, using a single stationary sign for a measure concentrated at zero. Then $Y=iX B(T)$ has precisely the extra return. $Z$ still anticommutes with $X$. The product state in the matched bases of the preparation theorem now realizes the desired means and cost. A concrete family has $C_B(t)=\cos^d(\omega t)$ and $T=\pi/(2\omega)$, with $b_j=\omega\sqrt{j(d+1-j)}$. For example these coefficients follow by restricting $d$ simultaneous unit-rate planar rotations times $\omega$ to their symmetric tensor power, in the basis of normalized weight sums.

The convolution therefore gives an exact local-data compatibility test for this model class, given the ideal hypotheses. Suppose the two frequency lists have independent unknown constant units. Any candidate conversion taking Bob's list into Alice's units must take each positive difference on Bob's side into a positive difference on Alice's. Just one such difference gives a finite list of candidates. At a fixed scale the possible support of the extra measure is contained in the intersection of the translates $`\mathrm{supp}\,\mu_X-\omega`$ over converted Bob frequencies $\omega$. Solve the finite convolution equations with nonnegative weights and symmetry, including zero weights at forbidden sums. There is at most one solution per scale, by comparing the lowest support points in a nonzero signed difference. More than one scale can pass. In particular a product of two distinct single cosines can exchange the role of its two factors. With both stations minimal and $d\ge1$, the common span fixes the conversion uniquely. These comparisons assume a shared one-parameter motion in possibly different units. They do not derive time itself.

## 6. What survives away from equality?

Let $\mathcal K$ be the first $d$ derivatives as before, all commuting with $X$. Without assuming full influence or the minimum frequency count put

```math
 R_d(t)^2=\min_{\deg p<d}\int|e^{it\omega}-p(i\omega)|^2\,d\mu_B(\omega).
```

This is the squared distance of $B(t)$ from $\mathcal K$. Projecting onto the odd part gives $q(t)\le R_d(t)^2$, the [earlier reach estimate](../Draft-R399/Reach.md). There is a second constraint at **all** times,
$$
 |C_X(t)|\le
 \sqrt{q(T+t)q(T)}+\sqrt{(1-q(T+t))(1-q(T))}
 \le R_d(T+t)+\sqrt{1-q(T)}.
$$
Decompose $X$ and $X(t)$ into their even and odd parts under $B(T+t)$. The two odd squared norms are $q(T+t)$ and $q(T)$ by time translation. Apply Cauchy–Schwarz separately. In particular $|C_X(T)|\le\sqrt{1-q(T)}$ by taking $t=-T$. The last error can be bounded by the measured-order allowance in [Price](Price.md). This check does not need the frequency count to be minimum.

When $N_B=d+1$, choose the unit last vector $P_d$ so $\tau(P_d B(T))\ge0$. Let $\eta=\sqrt{1-q(T)}$. Since $\mathcal K$ is even, its projection of $B(T)$ has norm at most $\eta$. Thus

```math
 \|B(T)-P_d\|_2\le \sqrt{2-2\sqrt{1-\eta^2}} .
```

Here $R_d(s)=|\tau(P_d B(s))|$ and $`\sqrt{q(s)}=R_d(s)\|(P_d)_{\rm odd}\|_2`$, with the last factor at least $\sqrt{1-\eta^2}$. Therefore
$$
 \left|\sqrt{q(s)}-|C_B(s-T)|\right|
 \le 1-\sqrt{1-\eta^2}+\sqrt{2-2\sqrt{1-\eta^2}}.
$$
These inequalities handle incomplete influence. A frequency of tiny but nonzero weight can change an exact count. The count itself needs independent control.

## 7. How the conclusion can fail

Use two equally weighted sectors carrying Alice's control $Z$ and Bob's sign $B=Z_B$ on distinct qubits. In each take $H=\nu Z\otimes Y_B/2$ with $\nu=1,5$ respectively. In the first use Alice's Pauli $X$. In the second multiply that sign by a spectator Pauli $X'$ rotating under $Z'$ at frequency two. Include the same spectator dimension in the first sector. The sector label can sit on Alice's side. The resulting control still anticommutes with $Z$, and $Z$ is conserved. Both sectors reverse Bob's sign between branches at $T=\pi/2$. The order minimum is attained by the state of Price. But $d=1$ and $N_B=4$. In fact
$$
 C_B(t)=(\cos t+\cos5t)/2,\qquad
 C_X(t)=(\cos t+\cos5t\cos2t)/2.
$$
At $t=\pi/4$, $C_B$ vanishes and $C_X$ does not. Also $q(t)=1/2$ while $C_B(t-T)^2=0$. The extra frequencies break both predictions. The order minimum alone does not force the reduced motion.

## Scope

[R397](../Draft-R397/Order.md) tested a larger algebraic question from chronological records. [R399](../Draft-R399/Reach.md) supplied the upper bound and the chain attaining it. Here the last visible direction and the saturation of influence force an entire Clifford orbit and a product relation between **different** local returns. The construction uses familiar [quadratic fermion dynamics](https://arxiv.org/abs/quant-ph/0404180). We make no historical priority claim. The direct graph probe in [Paths](Paths.md) changes the controls and addresses a different question. No argument here shows nature must minimize the number of frequencies or the preparation deficit.
