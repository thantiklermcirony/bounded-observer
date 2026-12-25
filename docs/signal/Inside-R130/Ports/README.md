[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R130/Ports/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Three energies test whether the ports see a closed system

**Daniel John Murray · Bounded Observer R130 · 25 December 2026 · Finite inverse problem**

[Exact checks](../../../../papers/signal-2026-12-25/Inside-R130/Ports/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R130/Ports/check.txt) · [Formal steps](../../../../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean) · [Axiom reports](../../../../papers/signal-2026-12-25/Inside-R130/Ports/Ports-log.txt)

Two different networks can give the **same result at every site, at every energy**, even when one contains eight groups of four mutually connected sites and the other contains none. The missing observation is how two sites respond when driven together. There is a second problem. Even if one measures every coherent combination at two energies, an extra coupled site can remain invisible.

Here is a way to test both possibilities. For $d$ labelled ports, **$d^2+d$ scalar threshold readings recover a candidate complex Hermitian operator and its unknown site gains. A further $d$ readings test whether that candidate really describes the entire space reached from the ports.** The test allows finite rivals of arbitrary dimension, with arbitrary overlaps between their ports. It requires a common control law and exact readings above an energy bound. It cannot exclude a completely disconnected sector.

The key is to change the direction of the drive as well as its energy. Choose those changes so that the proposed system would respond with *the same internal vector* on all three occasions. A sum of measured differences then equals a sum of squared distances between actual internal responses, even though the observer sees none of those vectors.

## Measurement contract

Let $H$ be finite Hermitian, $H\le \Lambda I$, and let $D$ map $d$ complex control coefficients to physical vectors. The same $H,D$ govern every query. One can prepare a known coefficient vector $v$ with calibrated relative amplitudes and phases and tune a positive strength $t$ in

$$
H+t(Dv)(Dv)^\dagger .
$$

For a prescribed $x>\Lambda$, measure the value of $t$ that brings the highest energy to $x$. Write $T_x=xI-H$ and $M_x=D^\dagger T_x^{-1}D$. The reading is

$$
 f_x(v)=1/t=v^\dagger M_x v .
$$

Indeed, after multiplication on both sides by $T_x^{-1/2}$ the threshold condition is that $I-tww^\dagger$ first acquires a zero eigenvalue, with $w=T_x^{-1/2}Dv$. This also proves uniqueness for $Dv\ne0$. An inaccessible drive with $Dv=0$ has no such finite threshold. Each reading counts one exact calibrated threshold value. Locating one experimentally could take many trials. This extends the single moving line in R129 Edge under a different measurement contract.

The candidate has independent orthogonal port vectors of unknown lengths and their span is invariant under $H$. Denote the Gram matrix by $G=D^\dagger D$, the normalized port frame by $U=DG^{-1/2}$ and the operator in that frame by $A=U^\dagger H U$. For this candidate,

$$
 K_x=M_x^{-1}=G^{-1/2}(xI-A)G^{-1/2},\qquad L=G^{-1}.
$$

Thus $K_x$ is affine with positive diagonal slope $L$. A rival need only obey the measurement contract above. The proof checks the candidate's orthogonality and invariance against those rivals.

## How to recover the candidate

Pick three energies $`\Lambda<l<m<u`$. Set $h=u-m$, $a=(u-m)/(u-l)$ and $b=(m-l)/(u-l)$. Thus $a+b=1$ and $al+bu=m$.

1. At $m$ read $e_i$ and, for every $`i<j`$, both $e_i+e_j$ and $e_i+\mathrm i e_j$. Subtracting both site readings from the two pair readings gives $`2\mathrm{Re}(M_m)_{ij}`$ and $`-2\mathrm{Im}(M_m)_{ij}`$. These $d^2$ numbers give $M_m$. Require it to be positive definite and put $K=M_m^{-1}$.
2. At $u$ read the $d$ single sites, giving $y_i$. Find a positive diagonal matrix $L$ satisfying $\mathrm{diag}((K+hL)^{-1})=y$.
3. Compute $G=L^{-1}$ and $A=mI-G^{1/2}KG^{1/2}$. Require $A\le\Lambda I$. Failure of any requirement excludes this family of closed candidates. Put $K_x^\circ=K+(x-m)L$ and $Y=(K_u^\circ)^{-1}$.

There is at most one solution in step 2. If $P=K+hL_1$ and $Q=K+hL_2$ fit, $R=P-Q$ is diagonal. Then

$$
 0=\mathrm{tr}\big[R(Q^{-1}-P^{-1})\big]
   =\lVert P^{-1/2} R Q^{-1/2}\rVert_F^2 .
$$

Hence $R=0$. One way to find the solution is to minimize $-\log\det(K+hL)+h\sum_i y_i L_{ii}$ over nonnegative diagonal $L$. The displayed fit is precisely the interior stationarity equation. The objective goes to infinity with the largest diagonal entry for positive $y_i$ and is strictly convex by the positive quadratic second variation. Reject a boundary minimum.

If every rival is known to have real symmetric responses, real pairs suffice and the first count becomes $d(d+1)/2$. For a general positive Gram matrix, measure all $d^2$ readings at each of $m,u$ and set $L=(M_u^{-1}-K)/h$. Require $L>0$ and the same bound on $A$. The following test is unchanged.

## The last $d$ readings

For $j=1,\ldots,d$ form

$$
 z_j=Y e_j,\qquad p_j=K z_j,\qquad v_j=K_l^\circ z_j.
$$

Read $v_j$ at $l$. Calculate the single sum

$$
 S=\sum_j\big[a f_l(v_j)+b f_u(e_j)-f_m(p_j)\big].
$$

The central terms are computed from the already known $M_m$. Under the common control law, **$S\ge0$ and $S=0$ exactly when the candidate is correct on the entire port-generated space.** A negative value contradicts at least one input to the exact test. A positive value rules out the fitted closed model. It does not by itself distinguish other possible causes, such as overlapping ports or additional coupled degrees of freedom.

### Proof without a dimension bound

Suppress $j$ and define the physical response vectors

$$
 w_l=T_l^{-1}Dv,\qquad w_m=T_m^{-1}Dp,\qquad w_u=T_u^{-1}De_j .
$$

We have $av+be_j=p$ and $aT_l+bT_u=T_m$. Write $`\|w\|_T^2=w^\dagger T w`$. Expanding two squares gives

```math
 a f_l(v)+b f_u(e_j)-f_m(p)
 =a\|w_l-w_m\|_{T_l}^2+b\|w_u-w_m\|_{T_u}^2 .
```

The cross terms combine because $aT_l w_l+bT_u w_u=T_m w_m$. All weights and energy forms are strictly positive. Every response triple must therefore coincide if the total vanishes.

Let $W$ contain the middle responses as columns. Their equations and the upper equations now give

$$
 T_m W=DKY,\qquad (T_m+hI)W=D,\qquad D^\dagger W=M_m K Y=Y.
$$

Subtract the first two and use $(K+hL)Y=I$ to get $W=DLY$. Since $Y,L$ are invertible,

$$
 D^\dagger D=G,\qquad T_mD=DKG.
$$

Consequently the port span is invariant and its normalized operator is exactly $A$. Hermiticity makes the complement invariant too. Conversely the proposed Gram matrix and restricted operator give $w_l=w_m=w_u=DLz_j$ directly. This proves the claim.

The argument uses positivity above a known bound. Following an arbitrary interior line would lose the sign of the squares. It uses the same linear map $D$ for **all** superpositions. A device whose gain depends on the requested combination falls outside the theorem.

## Which counts are sharp?

**Recovery with the promise.** Hermitian $K$ and positive diagonal $L$ have $d^2+d$ independent real parameters on the open region with strict upper energy bound. Each fixed threshold query is a smooth scalar on that region. Even a deterministic adaptive strategy cannot identify every point with fewer queries. Start on a connected open chart. If the next scalar is constant, keep the chart. Otherwise choose a point where its differential is nonzero and fix that response on a local level set of codimension one. The next query is fixed on that set because the preceding responses agree. Repeat on connected subcharts. Fewer than $d^2+d$ steps leave positive dimension. The same argument applies to the real and unrestricted Gram counts with their respective parameter dimensions.

**Verification after two anchors.** Even if the *whole matrices* at $m,u$ are given, fewer than $d$ further scalar thresholds cannot certify a strictly bounded candidate against arbitrary finite rivals. Follow the candidate transcript. For each further query $(x_i,v_i)$ impose one linear orthogonality condition on $r$,

$$
 r^\dagger (K_{x_i}^\circ)^{-1}v_i=0.
$$

With fewer than $d$ queries there is a common nonzero $r$. Choose $c<\Lambda$ and a small $\delta>0$. The rival inverse response is

```math
 K'_x=K_x^\circ-\delta\frac{(x-m)(x-u)}{(x-c)(m-c)(u-c)}rr^\dagger .
```

Both anchors match identically. At every extra query the difference kills the candidate solution vector, so the solution and scalar reading agree. This includes adaptive queries along that transcript.

To see that the rival is physical within the contract, use

$$
 -\frac{(x-m)(x-u)}{(x-c)(m-c)(u-c)}
 =-\frac1{x-c}+\frac1{m-c}-\frac{x-m}{(m-c)(u-c)} .
$$

Form a block pencil with top block $`K'_x+\delta rr^\dagger/(x-c)`$, off-diagonal block $`-\sqrt\delta\,r`$ and last diagonal entry $x-c$. Its Schur complement is $`K'_x`$. The whole pencil is affine $xP-Q$ with positive slope for small $\delta$, since its top slope is $L-\delta rr^\dagger/((m-c)(u-c))$. It stays positive at $\Lambda$ by strictness and continuity. Taking $H'=P^{-1/2}QP^{-1/2}$ and $D'=P^{-1/2}\binom{I}{0}$ realizes the claimed response with a coupled extra dimension. The new ports can overlap. Taking $r=e_1$ preserves orthogonality and already shows that two complete anchors can fail.

This proves sharpness of the last $d$ measurements **after two anchors** for the stated rivals. Global optimality of $d^2+2d$ over all ways to interleave energies remains open.

## What the observer can and cannot name

A simultaneous unitary change of physical coordinates leaves the experiment unchanged. The operator $A$ is unique in the normalized frame supplied by the controls. If a physical site is known only as a ray, the conversion to a different site phase convention conjugates $A$ by a diagonal unitary. Loop products survive that change. If the ports are arbitrary overlapping mixtures, orthonormalizing them gives a reproducible coordinate system, with no automatic identification of spatial neighbours. The claim about graph edges requires known site-local ports. Energy origin and units are fixed by the contract. A completely decoupled operator below the bound can always be appended.

Two exact failures of individual site measurements illustrate the distinction.

* **Loop orientation.** Take a three-site Hermitian matrix with zero diagonal and $A_{12}=A_{23}=1$, $A_{31}=\mathrm i$. Complex conjugation preserves all diagonal resolvent entries for real $x$ and reverses the gauge-invariant loop product from $\mathrm i$ to $-\mathrm i$. Even every real superposition misses the difference. At $x=3$ the drive $e_1+\mathrm i e_2$ reads $1$ in one case and $7/9$ in the other.
* **Graph connectivity.** Use the 16 vertices of $\mathbb Z_4^2$. The rook graph joins distinct vertices in a common row or column. The Shrikhande graph joins differences $\pm(1,0),\pm(0,1),\pm(1,1)$. In both, the adjacency matrix satisfies $A^2=4I+2J$ and $AJ=6J$ for the all-ones matrix $J$. Thus $(xI-A)^{-1}=(xI+A+2J/(x-6))/(x^2-4)$ above 6. Every individual site has exactly the same response in the two graphs. The numbers of four-cliques are eight and zero. At $x=7$ the pair $(0,0),(1,1)$ driven together gives $22/45$ and $8/15$.

## If the ports reach beyond their own span

A positive test can motivate a larger candidate. There is a finite way to check that too. Suppose a proposed visible response has $r$ distinct bright energies $\lambda_k\le\Lambda$, meaning

$$
 M_x=\sum_{k=1}^r\frac{R_k}{x-\lambda_k},\qquad
 R_k=D^\dagger P_k D\ge0,\quad R_k\ne0
$$

with $P_k$ the spectral projections. Use $2r+1$ distinct anchors above the bound. Read all sites at each anchor and complete the coherent pairs at just $r$ of them. This costs $rd^2+(r+1)d$ scalar readings. It is a verification bound for a proposed support size, with no size bound on the rival.

Sum the site readings to obtain the transform of the positive trace measure. The rational function

$$
 F(s)=\frac{\prod_k(s-\lambda_k)^2}{\prod_j(x_j-s)}
$$

is nonnegative below the bound and a linear combination of $1/(x_j-s)$ by partial fractions. Its integral vanishes for the candidate, hence for a matching rival. The rival can have bright weight only at the proposed energies, since a positive matrix with zero trace vanishes. The $r$ full matrices then fix every residue. Indeed, multiplying the difference by $\prod_k(x-\lambda_k)$ gives an entrywise polynomial of degree at most $r-1$ with $r$ zeros. This also gives a constructive check by fitting the rational trace and then solving for the residue entries.

Exactly what is identified? At energy $k$ the columns of $P_kD$ have Gram matrix $R_k$. Two such lists are related by an isometry of their spans because the squared norm of every linear combination agrees. Taking the orthogonal sum identifies $H,D$ up to a unitary on the space reached by polynomials in $H$ applied to the ports. Spectral projection onto each distinct energy is itself a polynomial in $H$ on a finite spectrum. The minimal visible dimension is $`\sum_k\mathrm{rank}\,R_k`$.

**Even when every state is visible this need not select a hidden graph.** Place the two ports on the first block of a four-site system with zero diagonal blocks and off-diagonal block $B$. Compare

```math
 B=\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad
 B'=B\frac15\begin{pmatrix}4&3\\-3&4\end{pmatrix}
   =\frac15\begin{pmatrix}4&3\\1&7\end{pmatrix}.
```

Both blocks are invertible, so one application of $H$ reaches the two remaining dimensions. The first graph is a path and the second a four-cycle, with positive edge weights and equal site energies. A rotation acting only on the unlabelled block relates them. All coherent port data coincide for all allowed energies. A physical identification of the remaining sites would require additional local structure.

## What survives finite precision

If the true sum on the chosen drives is bounded by $\epsilon$, positivity alone gives

```math
 \sum_j\|w_{u,j}-w_{m,j}\|^2\le
 \frac{\epsilon}{b(u-\Lambda)} .
```

For example, with fixed realized drives and absolute reading errors bounded by $\eta_l,\eta_u$ and central matrix operator error $\eta_m$, add $`d(a\eta_l+b\eta_u)+\eta_m\sum_j\|p_j\|^2`$ to the computed sum to bound the true one. The interpolation of the drives must still hold. This controls response differences. It cannot place a uniform bound on unseen couplings without further restrictions on the spectrum.

In the two-site example $`K_x^\circ=\left(\begin{smallmatrix}x&-1\\-1&x\end{smallmatrix}\right)`$, take $(l,m,u)=(2,3,4)$ and $\Lambda=3/2$. The extra mode above with $r=e_1,\delta=1,c=0$ yields $S=1/300$. Moving the same coupling to $c=-100$ gives $17/245840100$. As $c\to-\infty$ its correction at fixed energies tends to zero like $|c|^{-3}$ while the coupling in normalized coordinates approaches unit strength. Exact rigidity coexists with this poor sensitivity.

## Scope and verification

Run `python check.py` with standard Python 3. The program checks 432 two-site cases with rational arithmetic, the single-query evasion, the triangle and both graphs. It uses small exactly representable Gaussian integers for the triangle products. [Ports.lean](../../../../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean) checks the load identity, expansion, sign, equality test, sum over probes, one-sided error step, recovery of the Gram and action from the displayed response equations, and the scalar factor and null-direction steps of the rival. The spectral interpretation, calibration, dimension counts, block realization and examples remain mathematical arguments or computations here. Individual Lean dependencies are in [Ports-log.txt](../../../../papers/signal-2026-12-25/Inside-R130/Ports/Ports-log.txt).

The larger subject includes [Burgarth and Maruyama on indirect Hamiltonian identification](https://arxiv.org/abs/0903.0612), which uses prior knowledge of coupling topology. The convexity background includes [Hansen and Pedersen on operator Jensen inequalities](https://arxiv.org/abs/math/0204049). The certificate here follows by expanding two quadratic forms. No priority claim is made. This result describes what an observer can identify **given** finite Hermitian dynamics and calibrated coherent controls. Deriving those physical inputs remains a separate question.
