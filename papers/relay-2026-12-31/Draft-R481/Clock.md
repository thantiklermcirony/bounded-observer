# How much of a timestamp can a finite clock supply?

**Daniel John Murray · Bounded Observer · R481 · Research draft**

[Guide](README.md) · [Main paper](Main.md) · [R480 dimension theorem](../Draft-R480/Dimension.md) · [Exact checks](clock.py) · [Transcript](clock.txt)

The same two-level clock takes the [R480 walk](../Draft-R480/Cut.md) from **13 possible ages to 14** if read out first, and to **26** if the clock and system can be processed together. Changing the clock frequencies can move the boundary to 27 or remove it altogether. In each case the task is to return one unknown qubit exactly, with a flag announcing success. The success probability may depend on age and may vanish at some ages.

## 1. Model and thresholds

Encode an arbitrary logical state with an isometry $V:\mathbb C^d\to\mathbb C^D$, $d\ge2$. The known system step $U$ and clock step $W$ are unitary. The clock starts independently in the pure state $g_0$. At age $t$ the reader receives the full output of

$$
A_t\psi=U^t V\psi\otimes W^t g_0.
$$

The hidden age has positive weight $p_t$ at every tick $0,\ldots,N-1$, independently of the input. A known initial offset can be undone on both outputs. The reader must restore all inputs, including their entanglement with any external reference, with positive probability averaged over the age law. Write $m$ for the number of distinct occupied clock phases. One vector in each occupied eigenspace suffices.

**Theorem.** For generic system and clock phases and a generic encoding, a joint reader can succeed exactly in the following ranges.

| Logical and system dimensions | Allowed windows |
|---|---|
| Qubit, $D\ge3$ | $3N<2mD$ |
| $D=d$ or $D=d+1$ | $`(d-1)N<dm`$ |

The formulas agree at $d=2,D=3$. For $d=D=2$ one needs $N<2m$. Generic means almost every choice with respect to ordinary phase measure and invariant measure on isometries. The clock amplitudes may have any nonzero sizes on the indicated phases. Exact feasibility alone gives no uniform guarantee of frequent success.

For a qubit in dimension 20 the table applies to a generic encoding and spectrum. Rows two and three use the same generic two-level clock. The last two rows change the clock design. Section 3 verifies all five entries for the three named launches of the walk, using an explicit clock for rows two and three.

| Clock available to the reader | Largest number of possible ages |
|---|---:|
| Absent, or the same support at every age | 13 |
| Pure clock measured first, retaining only a classical outcome | 14 |
| Same pure clock processed jointly with the system | 26 |
| Clock recording parity of the age | 27 |
| Clock tuned to a suitable pair of system phases | Unbounded |

## 2. The test for success

A successful operation has Kraus operators $K_b$. The Choi matrix of the recovered channel on success is a positive multiple of a rank-one projector. Each vectorized product $\sqrt{p_t} K_b A_t$ must lie on that line, since the Choi contributions are positive. At least one product must be nonzero. Conversely any single solution

```math
K A_t=\gamma_t I_d,\qquad (\gamma_t)_t\ne0
```

can be scaled to a contraction and used as a successful Kraus operator. This gives probability $\sum_t p_t|\gamma_t|^2$ after scaling. A successful width implies success at every smaller width. Restrict to a subwindow containing a nonzero amplitude and absorb its starting offset by a known forward power in the reader. This works also for a reader measuring the clock first, since the two powers act separately.

Put $R=\mathrm{rank}[A_0\ \cdots\ A_{N-1}]$. Let $H$ be the rank of the constraints removing the nonscalar part of every $KA_t$. The linear space of solutions has dimension $dmD-H$. Those annihilating every launch have dimension $d(mD-R)$. Thus the attainable amplitude lists before scaling have dimension

$$
g=dR-H.
$$

Any common invertible change of output coordinates and any nonzero rescaling of individual launch matrices preserve feasibility. One must reinstate the physical norms to calculate probabilities. For a qubit with $A_t=[x_t\ y_t]$, concatenate the following matrices horizontally to calculate $H$ as their joint rank.

```math
H_t=\begin{pmatrix}y_t&0&x_t\\0&x_t&-y_t\end{pmatrix}.
```

**Mixed clock labels.** Assume a product of the conditional system state and a clock state $\rho_t$, with no accessible purification. Spectral decomposition and linearity impose the scalar condition on every vector of $`\mathrm{supp}\,\rho_t`$ at each age. If all supports coincide, fix a clock vector giving a nonzero product at some age. The same vector defines a system-only inverse valid at every age. Conversely one may ignore the clock. This proves the first row, including arbitrarily small full-rank contamination. Varying supports require a separate test.

## 3. How the reader and clock change the boundary

**Clock measured first.** With generic clock phases, any $m$ labels at distinct ages are independent. The determinant evaluating distinct monomials at independent phase variables has distinct monomial terms, hence is a nonzero polynomial. A nonzero positive measurement effect on the occupied space can therefore exclude at most $m-1$ ages. For a successful outcome the system recovery must be exact or vanish at every surviving age. The same argument applies almost everywhere to outcome densities with respect to the trace of the clock POVM. Positivity of the Choi contributions enforces the scalar constraint on each contributing outcome.

Write $L=\lfloor(2D-1)/3\rfloor$. For a generic qubit encoding and spectrum the system-only cutoff $L$ applies to **any prescribed subset** of ages. In the [R480 qubit proof](../Draft-R480/Dimension.md), replace consecutive powers by the selected powers. The two balanced launch groups and three balanced constraint groups retain maximal evaluation ranks by the same determinant argument. There are finitely many subsets per window. Thus one needs $N\le L+m-1$. A single rank-one clock outcome orthogonal to $m-1$ chosen labels attains this bound. If $`N<m`$, a projection can retain a single age.

**Periodic register.** With orthogonal labels of $t\bmod m$, a successful reader needs one class admitting recovery. Restrict a joint inverse to its label for necessity, or select that class and discard the others for sufficiency. Independent pure class labels give the same feasibility by a change of clock coordinates. Each class is a consecutive window for $U^m$ after undoing its offset. The shortest occupied class has length $\lfloor N/m\rfloor$ when $N\ge m$, and length one otherwise. For generic phases the cutoff for $U^m$ is again $L$, so the largest width is $m(L+1)-1$. At width 27, the parity reader can keep the 13 odd ages.

**Exact checks on the walk.** Use the [turning source](../Draft-R480/Turn.md) with turn $`\left(\begin{smallmatrix}3&-4\\4&3\end{smallmatrix}\right)/5`$ and each known spin $e_0$, $e_1$, $(e_0-i\sqrt5 e_1)/\sqrt6$ separately. The [20-dimensional reduction](../Draft-R480/Cut.md) preserves the full output by a fixed isometry, which extends by the identity on the clock. Set $g_0=(1,1)^T/\sqrt2$ and $W=\mathrm{diag}(1,(5+12i)/13)$ for the measured and joint readers. For parity take $W=\mathrm{diag}(1,-1)$.

| Launch sequence | Width or selection | $(R,H)$ | $g$ |
|---|---|---|---:|
| System alone, step $U$ or $U^2$ | 13 | $(20,39)$ | 1 |
| System alone, step $U$ or $U^2$ | 14 | $(20,40)$ | 0 |
| System alone, step $U$ | Any 14 of the first 15 | $(20,40)$ | 0 |
| Joint, explicit clock | 26 | $(40,78)$ | 2 |
| Joint, explicit clock | 27 | $(40,80)$ | 0 |

The first 15 clock rays are distinct. A measurement can project away age zero at width 14 and leave a successful consecutive set of 13. At width 15 each contributing outcome leaves at least 14 ages and the deletion test excludes every inverse. The $U^2$ rows give the parity boundary. The subwindow argument extends all failures to larger widths. [The spin calculation](Spin.md) treats every pure spin, mixed preparations and the stronger requirement of positive success at each age.

**Tuned clock.** Write $z_i$ for the system eigenvalues and $v_i$ for the rows of $V$ in an orthonormal eigenbasis. Choose $d$ rows forming an invertible matrix $B$. Give the clock equal amplitudes and phases $z_{i_a}^{-1}$ for the selected indices $i_a$. Selecting joint coordinates $(i_a,a)$ yields $B\psi/\sqrt d$ at every age. The contraction $\sigma_{\min}(B)B^{-1}$ then succeeds with probability $\sigma_{\min}(B)^2/d$. Cauchy–Binet gives $\sum_B|\det B|^2=1$ over the row subsets. All singular values of each $B$ are at most one. Choosing a largest determinant therefore guarantees at least $1/(d\binom{D}{d})$ per tick, or $1/380$ for the walk.

For a qubit one can improve this guarantee. Put $T_B=\mathrm{Tr}(B^\dagger B)$ for each pair of rows. Each row occurs $D-1$ times, so $\sum_B T_B=2(D-1)$. By the weighted average there is a pair with $T_B>0$ and

$$
\sigma_{\min}(B)^2 \ \ge\ \frac{|\det B|^2}{T_B}\ \ge\ \frac1{2(D-1)} .
$$

Thus a clock chosen for the known launch can guarantee **at least $1/76$ per tick** for the walk. Exact phase matching is an assumption.

More generally, let $P_\lambda$ be the spectral projectors of $U\otimes W$ and let $J$ count the distinct eigenvalues. For $N\ge J$ interpolation in the first $J$ powers forces every $K P_\lambda A_0$ to be scalar. Some product must be nonzero. Thus unbounded windows are possible exactly when some $P_\lambda A_0$ has rank $d$. Project onto that block and apply a scaled left inverse to prove sufficiency at every age.

## 4. A polynomial lemma for the joint reader

To prove the qubit claim one must account for the repeated rows of the encoding across all clock frequencies. We will use complex parameters to find nonzero minors. Section 6 explains why these witnesses imply the physical result.

Write $E_k$ for polynomials of degree below $k$, with $E_k=0$ for $k\le0$. For a monic degree-$`m`$ polynomial $C$ with distinct nonzero roots, set $\mathcal A=\mathbb C[x]/(C)$. Evaluation at those roots identifies $\mathcal A$ with $\mathbb C^m$. Use the same notation $E_k$ for its image in this quotient when working in $\mathcal A$.

**Lemma.** For $b=2$ or $3$, a generic choice of $C$ and nonzero $a_1,\ldots,a_b$, write $Q_j=C(x/a_j)\bmod C$. These are units and for either sign

$$
\dim\sum_{j=1}^b Q_j^{\pm1} E_k=\min(m,bk),\qquad k\ge0.
$$

**Proof.** It suffices to exhibit maximal rank. Take $h=\min(m,b)$ and $u_i=\lfloor im/h\rfloor$ for $`0\le i<h`$. Use

$$
C=x^m-1+\varepsilon\sum_{i=1}^{h-1}x^{u_i}.
$$

For small $\varepsilon$ the roots stay nonzero and distinct. Modulo $C$ we have

$$
Q_j=(a_j^{-m}-1)+\varepsilon\sum_{i=1}^{h-1}(a_j^{-u_i}-a_j^{-m})x^{u_i}.
$$

Divide each by its nonzero constant term. The resulting coefficient functions, including the constant 1, are linearly independent as functions of $a_j$ by distinctness of the powers before division. Their evaluation at $h$ generic choices has rank $h$. For the inverses of these normalized units the first-order terms have the opposite sign, since the quotient multiplication in the basis $1,\ldots,x^{m-1}$ varies polynomially with $\varepsilon$.

For either sign, keep the first normalized element, subtract it from the other $h-1$ elements and divide those differences by $\varepsilon$. At $\varepsilon=0$ their limits together span the monomials $x^{u_i}$. Multiplying by $E_k$ modulo $x^m-1$ now gives cyclic intervals of length $k$ whose starting gaps differ by at most one. They are disjoint for $k\le\lfloor m/h\rfloor$ and cover the cycle for $k\ge\lceil m/h\rceil$. This gives the required dimension, including $`h=m<b`$. The witnessing minor persists for small nonzero $\varepsilon$. All inverses used in the argument are regular there. This proves the lemma.

We also use one elementary interpolation identity. At $M$ distinct points $x$ with monic root polynomial $P$, the values of $E_s$ for $`0<s<M`$ have annihilator

```math
\left\{\big(e(x)/P'(x)\big)_x:e\in E_{M-s}\right\}.
```

Indeed the coefficient of degree $M-1$ in the Lagrange interpolant of any product $ef$ with $f\in E_s$ is zero. The displayed space has the required dimension. The pairing here is bilinear, without complex conjugation.

## 5. Launch rank for a qubit

Let the clock phases be the roots $w_a$ of $C$. In joint eigen-coordinates the row at $(i,a)$ is proportional to $(z_iw_a)^t v_i$, with an age-independent nonzero clock factor. Drop those factors for computing ranks. We seek

$$
R=\min(2N,mD),\qquad H=\min(3N,2mD).
$$

All product points are distinct for generic choices. Put $C_i(x)=z_i^m C(x/z_i)$. A column relation for $R$ is a vector polynomial $f\in E_N^2$ satisfying $v_i f(x)=0$ at all roots of $C_i$.

For $D=2q$, use $q$ rows each of $(1,0)$ and $(0,1)$. The two coordinates are divisible by the products $Q_1,Q_2$ of the corresponding groups of $C_i$, each of degree $qm$. This gives the asserted rank. For $D=2q+1$ add a row $(1,1)$. The relations before that row have the form $(Q_1 f_1,Q_2 f_2)$ with $f_j\in E_s$, $s=N-qm$. If $s>0$ the remaining evaluations of $Q_1 f_1+Q_2 f_2$ have rank $\min(m,2s)$ generically. To see this, take the added row phase to be 1. In each group keep one phase $a_j$ and send the others to infinity, dividing each escaping factor by its nonzero constant term so that it tends to 1. Up to harmless constants the limiting $Q_j$ are $C(x/a_j)$. The lemma for $b=2$ gives a nonzero minor, which remains nonzero for sufficiently large finite distinct phases in these complex coordinates. Hence the final dependency dimension is $\max(0,2N-mD)$.

## 6. Constraint rank for a qubit

Using the three columns in Section 2, a dependency is a triple of polynomials $F\in E_N^3$. For each launch row $v_i=(a_i,b_i)$, each root $x$ of $C_i$ must satisfy $b_i F_1(x)+a_i F_3(x)=a_i F_2(x)-b_i F_3(x)=0$. Thus $F(x)$ lies on the line generated by $(-a_i^2,b_i^2,a_i b_i)$. Any three distinct such projective points form a basis, by the quadratic Vandermonde determinant.

Write $D=3q+r$ with $0\le r\le2$ and $q\ge1$. Assign $q$ rows to each of three basis lines and express $F$ in that basis. For the remaining $r$ rows choose further distinct lines with coordinates $\lambda_{uj}$ for $1\le u\le r$, $1\le j\le3$. Every entry and every applicable two-column minor of $\lambda$ is nonzero by independence of any three lines. Let $Q_j$ be the product of the $C_i$ in basis group $j$ and $Q=Q_1Q_2Q_3$. The basis conditions give

$$
F_j=(Q/Q_j)f_j,\qquad f_j\in E_s,\qquad s=N-2qm.
$$

If $s\le0$ the dependency space is zero. If $r=0$ the dimension is $3\max(0,s)$. If $s\ge rm$ and $r>0$ each coordinate interpolates freely on the remaining $rm$ points, giving dimension $3s-2rm$. All these agree with $\max(0,3N-2mD)$.

Suppose $`0<s<M=rm`$ and put $\ell=M-s$. At a remaining point $x$ in row $u$ the conditions become

$$
f_j(x)=\lambda_{uj}Q_j(x)\gamma(x),
$$

where the common nonzero factor $Q(x)$ has been absorbed in the unknown scalar. Since $`s<M`$, these values determine each $f_j$ uniquely when interpolable. By the interpolation identity and rescaling each unknown by the nonzero weight $1/P'(x)$, the dependency dimension is $M$ minus the rank of

```math
T:E_\ell^3\longrightarrow\mathbb C^M,\qquad
T(e)_{u,x}=\sum_{j=1}^3 \lambda_{uj}Q_j(x)e_j(x).
```

It suffices to prove $`\mathrm{rank}\,T=\min(M,3\ell)`$ generically. For this matrix alone set the phases of the remaining $r$ rows equal to 1, so its output consists of $r$ copies of evaluations at the roots of $C$. As in Section 5, normalize each $Q_j$ by a nonzero scalar and send all but one phase per basis group to infinity. This leaves $Q_j=C(x/a_j)$ up to constants. The entries of $T$ are regular in these limits. Although the interpolation weights are singular at coincident points, $T$ itself contains no such weights. A maximal minor here remains nonzero after perturbing to distinct product points and finite parameters.

* For $r=1$, the image is $\sum_j Q_j E_\ell$ in $\mathcal A$. The lemma proves the rank.
* For $r=2$ and $\ell\ge m$, each $Q_j e_j$ is arbitrary in $\mathcal A$ and $\lambda$ has rank two. Thus $T$ is onto.
* For $r=2$ and $`\ell<m`$, let $c$ span the kernel of $\lambda$. All $c_j$ are nonzero. The kernel of $T$ has the same dimension as $\bigcap_j Q_jE_\ell$, since its elements satisfy $Q_j e_j=c_j y$ for a common $y\in\mathcal A$. Under the nondegenerate pairing $\sum_{C(x)=0} f(x)g(x)/C'(x)$, the annihilator of $Q_jE_\ell$ is $Q_j^{-1}E_{m-\ell}$. The lemma gives

$$
\dim\ker T=m-\min(m,3(m-\ell))=\max(0,3\ell-2m).
$$

Consequently the dependency dimension for $H$ is $\max(0,M-3\ell)=\max(0,3N-2mD)$ as required. Combining the two ranks yields

```math
g=2R-H=\min\{N,\max(0,2mD-3N)\}.
```

**Physical parameters.** The original rank minors are polynomial in the launch entries and the phase variables. The complex witnesses prove that suitable minors are nonzero polynomials. Their product is nonzero even if the witnesses differ. Restricting every phase to the unit circle preserves generic nonvanishing by the one-variable root bound applied successively. A full-column-rank launch can be orthonormalized by an invertible right factor, which preserves both ranks by conjugating the scalar equations. In particular, orthonormalizing a matrix of independent standard complex Gaussians gives the invariant distribution on isometries by left unitary invariance. This establishes the statement for almost every physical choice. A countable intersection suffices for simultaneous claims over window sizes. Special spectra can have other ranks, as Section 3 illustrates. The same maximal minors also witness the generic qubit ranks for independently chosen pure labels, since those parameters include ticking clocks.

## 7. Square encodings and one extra dimension

For each system row define $S_i\subseteq\mathbb C^N$ as the span of the $m$ lists $`((z_iw_a)^t)_{0\le t<N}`$. For $D=d$ an invertible change of logical coordinates reduces the launch to the identity. Such a change $V\mapsto VB$ sends $K$ to $B^{-1}K$, preserving the scalar equations. Each diagonal entry of the product must supply the same list $\gamma$, and every list in $\bigcap_i S_i$ is realized by using only diagonal system blocks.

For $N\le m$ all $S_i$ equal $\mathbb C^N$. For $N>m$, put $s=N-m$. Identifying polynomials with coefficient lists, the bilinear annihilator of $S_i$ is $C_i E_s$ in $E_N$, since the polynomial must vanish at all $m$ product points of row $i$. For any $d$ distinct row indices, generically

$$
\dim\sum_i C_i E_s=\min(N,ds).
$$

To verify this, let $h=\min(d,m+1)$ and choose exponents $u_j=\lfloor jm/(h-1)\rfloor$ for $`0\le j<h`$. Take $C$ monic with precisely these powers, simple nonzero roots and all indicated coefficients nonzero. Small interior coefficients added to $x^m-1$ suffice. The $d$ dilates $C_i$ span these $h$ monomials by the distinct-monomial determinant argument. Multiplication by $E_s$ supplies intervals of $s$ powers starting at the exponents. The gaps differ by at most one, so these intervals are disjoint or cover every power from 0 to $m+s-1$. When $`h<d`$ the gaps are one and coverage is automatic. This proves the formula. One can impose it on every $d$-element subset simultaneously by taking a finite product of nonzero minors.

The square case therefore has $g=\min(N,\max(0,dm-(d-1)N))$. For $D=d+1$ one may still keep just the first $d$ rows, proving sufficiency when $`(d-1)N<dm`$.

For necessity, use the same logical change to make the first $d$ rows the identity. A generic extra row has all coordinates nonzero. Rescale logical coordinates diagonally and rescale the individual system rows to keep the identity and make the extra row all ones. Such output rescalings commute with the diagonal step. Write $k_i(t)$ for the $d$-component column obtained by combining the clock components of $K$ at row $i$ with their phase factors and initial amplitudes. Every coordinate of $k_i$ is a list in $S_i$. For column $j\le d$ the equation becomes

$$
k_j(t)+k_{d+1}(t)=\gamma_t e_j .
$$

Fix output coordinate $a$. For every $j\ne a$ the $`a`$th coordinate of $k_{d+1}$ is the negative of that of $k_j$. It belongs to the intersection of the $d$ spaces indexed by all rows except $a$. When $(d-1)N\ge dm$ we have $ds\ge N$, and the dimension formula makes every such intersection zero. Thus $k_{d+1}$ vanishes. The remaining square system forces $\gamma=0$ as well. This proves the second row of the theorem, including equality at the excluded boundary.

## 8. Scope of the exact checks

[The script](clock.py) imports the [R480 step construction](../Draft-R480/turn.py) and works modulo 65,537 with $i$ mapped to 256. It checks primality, the imaginary unit and the discarded step and clock denominators. It omits common nonzero normalizations. A nonzero minor in the field certifies a nonzero complex minor after clearing denominators. Every rank in the walk table reaches its matrix size bound. The two rank tests use the qubit constraints and, independently, the complete linear system with unknowns $K,\gamma$. The latter has rank $N+H$ because the $N$ scalar columns are independent and quotienting by them leaves the nonscalar constraints. All modular updates use signed 64-bit integers with at most 20 products of residues per dot product.

The [transcript](clock.txt) also reports 315 pairs of ranks for sample dimensions. The script constructs unit phases $(1+iu)/(1-iu)$ for integer $u$ with nonvanishing reductions and repeats each encoding row across its clock frequencies. The complete system checks witnesses at the boundaries and selected interior widths. For the square case the intersection formula gives the structural upper bound on $H$ through $g$ when $R$ is maximal. The finite samples supplement the proofs in Sections 4–7.

The generic result for $d>2$ and $D>d+1$ remains open here. The explicit clock calculations in Section 3 concern the three specified launches. These feasibility calculations leave open the optimum finite-window success probabilities in general and the cost of maintaining a tuned reference.
