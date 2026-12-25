# What finite recoil can hide from a soft-gravity argument

**R170 · A stability theorem for the total source and a sharp apparatus obstruction**

[Overview](README.md) · [Formal scope](Checks.md) · [Exact arithmetic](recoil.py) · [Transcript](recoil.txt)

Suppose a collision seems to disobey a common energy and momentum law. The measuring device also took part. How accurately would we need to account for it before attributing the discrepancy to the particles?

There are two distinct answers. Soft probe directions that become nearly useless for separating the incoming and outgoing contributions can stay informative about their **sum**. But a laboratory carrying a finite reserve can absorb a systematic discrepancy for many consecutive trials, with no change in its ordinary energy or momentum. We exhibit a reversible model attaining the budget bound.

The programme's *A ruler from recoil* and *The second target* already derived a common quadratic dispersion from additive source charges and small collisions. The latter used a moving target to access a first-order change. Here we give a finite-direction test of the source premise, propagate errors through a noncollinear calibration, and allow hidden charge to accumulate over a bounded sequence. No gravitational sensor, microscopic interaction or source law is inferred from bounded memory alone.

## 1. Separate a soft hypothesis from a physical reading

[Hertzberg and Sandora, equations 15–21](https://arxiv.org/pdf/1704.05071#page=4) use soft spin-two factorization and gauge consistency to restrict dispersion. Their argument invokes directional cancellation in a rotationally invariant setting. We specify a rank condition for that step and keep the apparatus in the sum. See also [the separate two-polarization locality argument](https://arxiv.org/abs/2005.01744). These are background results with their own field assumptions.

Let there be $d\ge2$ spatial labels. Work with one resolved, nonzero hard transition. A leg has velocity $v$ and $w=(1,v)$. Take $q=\lambda(1,-n)$ in the soft channel, where $n$ is a covector, $\lambda>0$, and $1-n(v)\ne0$. The available $n$ are determined by the soft dispersion. No spatial metric is needed for the following rank test.

**Soft hypothesis.** After factoring the hard amplitude, the singular terms of the emission tensor are $T_j^{\mu\nu}/q(w_j)$ for the external legs. The symmetric residues are independent of the probe direction. Include incoming signs in $T_j$. Any leg normalization multiplying the denominator is already absorbed in the residue. The full contraction with $q$ decouples, with the remaining contracted terms tending to zero. Assume the full vector identity, with no missing longitudinal condition. A contact term with a pole, long-lived field, escaping radiation or coherent sum over unresolved hard histories requires a new accounting. Gauge decoupling is a consistency premise of the description. The pure-gauge component is not a directly readable detector signal.

Merge equal velocities by summing their signed tensors. For each remaining velocity define

$$
z_j(n)=\frac{n}{1-n(v_j)},\qquad
C^\nu=\sum_j T_j^{0\nu},\qquad
D_j^{a\nu}=v_j^a T_j^{0\nu}-T_j^{a\nu}.
$$

The leading contracted expression is exactly

$$
F^\nu(n)=C^\nu+\sum_j z_{j,a}(n)D_j^{a\nu}.
\tag{1}
$$

Use the same hard event in every direction. Stack the rows $Z(n)=(1,z_1,\ldots,z_k)$ for $k$ distinct velocities. Full column rank and $F=0$ imply $C=D_j=0$. By symmetry each residue is then $T_j=e_j w_j w_j^T$. This inference concerns a signed sum for coincident legs. To use it for one particle requires either a separate event with its velocity isolated or a justified extension by continuity. The same one-leg coefficient must apply across different processes. Neither the rank test nor charge balance determines its absolute normalization.

For the total alone it is enough that weights satisfy

$$
\sum_l a_l=1,\qquad \sum_l a_l z_j(n_l)=0\quad\text{for every }j .
$$

Thus $`\|C\|\le W\epsilon`$ if $`\|F(n_l)\|\le\epsilon`$, where $W=\sum_l |a_l|$. A rank-deficient design can still have such weights. They can be signed. The norms here and below set tolerances in chosen coordinate units.

## 2. Two nearly equal velocities need not destroy the total

Here is an existence result, **with an extra hypothesis**. In some chart the probe has the unit sphere of directions, and the involved velocities have magnitude strictly below one. We use this only to prove that well-conditioned directional menus exist in one class. It would be circular to import this probe geometry as an explanation of all signal speeds.

Group velocities into singles and pairs. As the deflection shrinks, each pair tends to a common velocity and all group limits are distinct. For a pair $v,v+h u$ use the columns

```math
z_v(n),\qquad \frac{z_{v+h u}(n)-z_v(n)}{h}
=\frac{n\,n(u)}{(1-n(v))(1-n(v+h u))}.
```

Here $h$ is their velocity separation and $u$ is unit. Include the constant column. Choose directions on which evaluation is injective for polynomials of degree at most $k$ restricted to the sphere, where each pair counts twice in $k$. Such a finite menu exists by spanning the dual of that finite-dimensional function space with evaluations. In two spatial dimensions any $2k+1$ distinct directions suffice by the zero count for trigonometric polynomials.

**Claim.** This changed matrix has full rank even at zero pair separation. Consequently the weights for the total can stay bounded. Recovering the individual coefficients by undoing the column change can cost a factor $1/h$.

**Proof.** Clear one denominator per single and two per pair in a vanishing linear combination. The result is a polynomial of degree at most $k$. Vanishing on the chosen directions gives vanishing on the real unit sphere, hence also the complex quadric $\sum_i n_i^2=1$. To check the extension divide in the last variable by $\sum_i n_i^2-1$. The remainder is linear in the last coordinate and vanishes at both real roots above the open unit ball in the other coordinates. Its two coefficient polynomials must vanish.

At any nonzero limiting velocity $v$, evaluate on the complex points

```math
n=\frac{v}{|v|^2}+i\sqrt{|v|^{-2}-1}\,m,
\qquad m\perp v,\quad |m|=1 .
```

These points have $n(v)=1$. One can avoid the other pole hyperplanes and $n(u)=0$ for a pair on a dense set of these $m$. Indeed the real part fixes the component along $v$ and a nonzero transverse component has nonzero pairing with generic $m$. This works for both choices in dimension two. Distinct parallel velocities cannot share this pole. The surviving highest coefficient therefore obeys $n(b)=0$ for all these points, by continuity. Varying both signs and all transverse directions forces $b=0$. Remove the higher pole and repeat for the simple coefficient. This eliminates every nonzero group.

A zero-velocity pair leaves a polynomial $c+n(a)+n(u)n(b)$. The odd part forces $a=0$, a direction perpendicular to $u$ forces $c=0$, and then $b=0$. A zero-velocity single is easier. This proves independence. Compactness of the unit $u$ directions and continuity imply a uniform lower singular-value bound near the stated distinct group limits. In the transformed coordinates the annihilation conditions on the weights are unchanged for each positive separation. This proves the claim.

**Scale of the gain.** For two pairs and one rest pole, [eleven rational directions](recoil.txt) give $W$ approaching 616.65. At separation $1/4096$ recovering one separate coefficient instead has weight norm above a million. Even the finite limiting value can be costly. The example checks the linear inversion without requiring the sample velocities to arise together in a physical collision.

**Failure with more coalescing poles.** In two dimensions use four velocities $\pm h e_1,\pm h e_2$ and the full unit circle of probes. The difference between

$$
\sum_{j=1}^2\frac{z_{h e_j,j}-z_{-h e_j,j}}{2h}
=\sum_j\frac{n_j^2}{1-h^2 n_j^2}
$$

and 1 lies in $[0,h^2/(1-h^2)]$. Any total estimator annihilating those columns needs $W\ge(1-h^2)/h^2$. This also affects symmetric tensors. On leg $v=\sigma h e_j$, set $T^{00}=t_j$ with $t_1=-1,t_2=1-h/2$, $T^{0a}=T^{a0}=\sigma(ht_j-1/2)e_j^a$ and $T^{ab}=v^a T^{0b}$. Then $C=(-h,0,0)$, the spatial contractions vanish, and the temporal contraction has magnitude at most $h^3/(1-h^2)$. This is an instability before individual factorization is established. It makes no claim of a consistent interacting spin-two theory with those residues.

## 3. Resolve the encounter and account for the apparatus

Use a separate symbol $r$ for a small momentum deflection between hard particles. The soft frequency $\lambda$ and the deflection $r$ are different scales.

**One resolution model.** For each soft direction let a nonnegative normalized angular and frequency window have support $`\|q-q_0\|\le \sigma`$, away from poles. Assume a common complex hard amplitude $A$ with $|A|\ge m_0>0$, and a tensor amplitude $\mathcal A$ satisfying on this window

```math
\|q\cdot\mathcal A(q)-A F(n_0)\|\le C_0\lambda^\alpha+C_1\sigma/\lambda,\qquad
\|\mathcal A(q)\|\le B_0/\lambda,\qquad \alpha>0 .
```

These are hypotheses about a particular hard process and the soft approximation. The second term in the first inequality can include directional variation on the window by local Lipschitz continuity away from poles. If the central contraction $`\|q_0\cdot\langle\mathcal A\rangle\|`$ is bounded by $\zeta$, subtraction and the triangle inequality give

```math
\|F(n_0)\|\le\epsilon=
\frac{\zeta+C_0\lambda^\alpha+(C_1+B_0)\sigma/\lambda}{m_0}.
\tag{2}
```

This is a bound for a coherent amplitude average. Intensity data alone do not supply it. If exact gauge decoupling is known pointwise one can contract at each actual $q$ and avoid the central approximation. Nonanalytic remainders require appropriate changes to (2). See [Saha, Sahoo and Sen on four-dimensional classical soft radiation](https://arxiv.org/abs/1912.06413).

**Repeated challenge.** Write $Q=(e,J)$ for each one-leg time row $T^{0\nu}$ without its incoming or outgoing sign. In the projectile and target choose fixed initial states $x,y$ and small changes $r d$ and $-r d$ to first order. Let $D_x,D_y$ be the derivatives of their respective source rows with respect to momentum. Assume the same directed challenge in each of $N$ strokes, with actual hard change within $L r^2+\xi$ of $r(D_x-D_y)d$. This includes curvature, tracking errors and variation about the chosen transfer. For elastic scattering the first-order condition is $(v_x-v_y)(d)=0$. If the apparatus takes ordinary momentum of order $r$ in addition to the two tracked changes, the equal-and-opposite premise must be checked again.

Include every other external leg in the angular test. Let the end-of-stroke apparatus state have an additive source reading in a set of diameter $R$. Escaping contributions outside that bounded register may have any sign, with norm of the total at most $N\ell$. The detector may recoil, store previous records and change its state arbitrarily within the range. Resets count as part of the process. The causal assumption needed here is that the same apparatus row at the end of one stroke is the starting row of the next. A finite display does not establish that bound for its entire environment.

From (1) and (2) the norm of the total signed change on each stroke is at most $W\epsilon$. Sum the vector equations before taking norms. The intermediate apparatus terms telescope. Thus

```math
\boxed{\|(D_x-D_y)d\|\le Lr+\frac{\xi+\ell+W\epsilon+R/N}{r}.}
\tag{3}
```

Use worst-case values across the block. This pathwise statement requires branch-resolved additive records or equivalent controlled differences. A coherent superposition with inaccessible recoil sectors is not automatically described by such a path. Failed attempts, preparations, radiation and the clock must all be included if they change the account.

For a finite spanning menu of tangent vectors multiply the bound in (3) by its representation cost. This is the largest over unit tangents of the least sum of absolute coefficients needed to represent that tangent in the menu. Denote the resulting bound on the restriction of $D_x-D_y$ to the full tangent space by $\eta$.

**Joint limit.** For illustration let $\sigma=1/L_{\rm box}$ be the resolution of a chosen window in calibrated units. Keep all constants, $W$ and the representation cost bounded, $\alpha=1$, $m_0$ bounded below, and choose $r=1/j^2$, $L_{\rm box}=j^6$, $\lambda=1/j^3$, $N=j^3$, fixed $R$ and $\zeta,\xi,\ell=O(j^{-3})$. Then $\eta=O(1/j)$. A stationary argument requiring absolute accuracy $o(r^2)$ would not be covered by these budgets. If the allowed hard amplitude shrinks like $r^\gamma$ with $\gamma\ge0$, the numerator in (2) must be $o(r^{1+\gamma})$ for the same vanishing derivative error, all else fixed. The window law is a scale illustration, not a universal assertion that a finite device has compact Fourier support. Nor is a sequence of larger boxes evidence of one finite laboratory's capabilities.

## 4. Three calibrations give a uniform dispersion bound

The earlier two-target theorem used continuity and level sets to extend an exact conclusion through collinear velocities. To get a **pointwise finite error** with no interpolation through missing directions, add a third calibration. Use auxiliary Euclidean norms only for the following estimates. The inferred form need not be Euclidean in those coordinates.

Take a massive reference at rest and at two other momenta, with velocities $a_0=0,a_1,a_2$, and let $`H=\|a_1\wedge a_2\|>0`$. All velocities have norm at most $V$. Test each anchor pair and each scanned state against those anchors whenever the velocities differ. Take a uniform $\eta$ in (3) including the representation cost. Here $D_i$ is the source Jacobian at anchor $i$.

**Calibration lemma.** There is one column $\beta$ in source space such that

```math
\|D_x-D_0-\beta\otimes v_x\|\le\delta,
\quad
A_*=1+3\|a_2\|(\|a_1\|+\|a_2\|)/H,\quad
\delta=\frac{24V^2}{H}(A_*+1)\eta .
\tag{4}
```

The constants prioritize explicit control. The tensor product $\beta\otimes v$ acts on a momentum change $d$ by $`\beta\,v(d)`$.

**Proof.** Orthogonally decompose the domain of $D_i-D_j$ along the relative velocity and its kernel. This gives $D_i-D_j=\beta_{ij}\otimes(a_i-a_j)+E_{ij}$ with $`\|E_{ij}\|\le\eta`$. Take $\beta=\beta_{10}$. Subtract the three pair relations. The resulting linear combination of $a_2,a_1$ has coefficients $\beta_{20}-\beta_{21}$ and $\beta_{21}-\beta$, with norm at most $3\eta$. Testing on duals isolating the two independent velocities bounds those coefficients by $`3\eta\|a_1\|/H`$ and $`3\eta\|a_2\|/H`$. Hence (4) at the anchors holds with $`A_*\eta`$ in place of $\delta$.

At velocity $v_x$ the three pairwise wedge products of $v_x-a_i$, cyclically oriented, sum to $a_1\wedge a_2$. One has norm at least $H/3$. Those two relative velocities have angle $\theta$ with $\sin\theta\ge H/(12V^2)$. The left-hand matrix of (4) restricts on each of the two kernels with norm at most $`(A_*+1)\eta`$. For any scalar output row of unit testing norm, the sum of squared lengths of its two kernel projections is at least $1-|\cos\theta|\ge\sin^2\theta/2$ times its squared length. This follows by diagonalizing the sum of the two unit-direction projectors. Taking the supremum over rows proves (4). Equal incident velocity to one anchor causes no problem. With two anchors alone a collinear state has an unconstrained local derivative along the shared line. [The replay](recoil.txt) includes that control.

**From the calibrated row to the shell.** Assume $J=e v$ exactly, obtained from separately isolated residues or supplied by a symmetric conserved source. This extra premise matters at finite accuracy. A bound on a function alone is not a bound on its derivative. A controlled error in the current and its derivatives would have to be added. Let $v=\nabla K$ for a twice differentiable kinetic frequency away from zero, with $K(0)=0$, and $e$ differentiable. Take

```math
D_0=\binom{b^\top}{M},\quad M=e_0\nabla^2 K_0(0)>0,\quad
\beta=\binom{c}{z},\qquad
D_*=\delta\left(1+\frac{2V^2(2+V)}H\right).
```

Here $e_0$ is the reference charge at rest. For each state, (4) gives $\nabla e=b+c v+\varepsilon$ and $D J=M+z\otimes v+E$, where the errors have norms at most $\delta$. Since $DJ=v\otimes\nabla e+e\nabla^2 K$, subtracting transposes gives $`\|(z+b)\wedge v\|\le(2+V)\delta`$. The two independent moving anchors and the same projection estimate imply $`\|z+b\|\le 2V(2+V)\delta/H`$. We may therefore replace $z$ by $-b$ in (4) at cost $`D_*`$ in place of $\delta$.

On a massive branch assume $e(0)=\rho>0$ and $v(0)=0$. On a gapless signal branch require $e,J$ tend to zero with the momentum, and use $\rho=0$. If (4) holds down the entire radial segment to $p$, integrating it gives

```math
|e-\rho-b^\top p-cK|\le D_*\|p\|,\qquad
\|J-Mp+bK\|\le D_*\|p\|.
```

The derivative of $\tfrac12 p^\top M p-(\rho+b^\top p)K-c K^2/2$ is $Mp-bK-(\rho+b^\top p)v$. Insert the last two inequalities and $J=e v$. A second integration gives

```math
\boxed{|p^\top M p-2(\rho+b^\top p)K-c K^2|
\le (1+V) D_*\|p\|^2.}
\tag{5}
```

**A finite alternative for signals.** If $Q$ and $K$ are degree-one homogeneous on a branch, Euler's identity gives $Q=D_x p$ and $K=v_x(p)$. Applying (4) at that single $p$ gives the same bounds directly, with (5) following by pairing $J=e v$ with $p$. No scan into an unresolvable neighborhood of zero is needed. This is useful for an exact homogeneous principal law. A finite band whose law is only approximately homogeneous requires bounds on the Euler remainders.

For a positive gapless branch covering all directions, if $`(1+V)D_*<\lambda_{\min}(M)`$, choosing $p$ annihilating $b$ gives $c>0$. In the zero-error limit (5) is the earlier quadratic shell. Completing the square in frequency gives spatial form $M/c+bb^\top/c^2$ and drift $-b/c$ in the given chart. The reference Hessian and the excitation coverage, rather than a supplied norm, determine this result.

For an exactly linear Hermitian pencil $A(n)$ with all signed branches covered, take the negative branches as positive holes at $-n$. The spectral theorem now bounds the operator norm of

$$
P(n)=cA(n)^2+2(b^\top n)A(n)-(n^\top M n)I
$$

by $`(1+V)D_*`$ on unit tested directions. To test the entire pencil it suffices here to cover coordinate axes and normalized pair sums. Each mixed coefficient is $P((e_i+e_j)/\sqrt2)-(P(e_i)+P(e_j))/2$ and has norm at most twice that bound. Thus the operator bound in an arbitrary direction is $`(2d-1)(1+V)D_*\|n\|^2`$ by Cauchy–Schwarz. In the exact case this supplies the characteristic square used in R169. This conclusion requires derivative access on the covered branches. Degenerate crossings need separate control or continuity from regular settings.

## 5. A finite apparatus can really hide the defect

Use two spatial labels and signal branches of speeds $s=1,2$ with $K_s(p)=s|p|$, $e_s=K_s/s^2$ and $J_s=p$. The target has $K_t(q)=\sqrt{1+|q|^2}-1$, $e_t=K_t+1$, $J_t=q$. All satisfy $J=e v$. No common quadratic cone describes both signals.

Send the fast signal from $p=(1,0)$ to $p+(x,r)$, giving the opposite impulse to a target at $(0,q)$. Choose the root near zero of

$$
2\sqrt{(1+x)^2+r^2}+\sqrt{1+x^2+(q-r)^2}=2+\sqrt{1+q^2}.
$$

Ordinary energy, momentum and the spatial source all balance. The temporal source difference is $3\Delta K_t/4$. When $q=0$ the implicit derivative gives $x'(0)=0$, and this difference is $3r^2/8+O(r^3)$. At $q=3/4$, $x'(0)=3/10$ and the difference is $-9r/20+O(r^2)$. The first-order discrepancy is visible only in the moving experiment. The [integer and rational check](recoil.py) brackets the roots by comparing squared positive radicals, then encloses the source differences without floating-point root finding.

For the moving experiment set $X=-\Delta K_t>0$ and $D=3X/4$. Give the apparatus $N$ cells, each storing a pair of opposite signal momenta. A fast pair with total energy $X$ has total temporal source $X/4$. A slow pair of the same energy has temporal source $X$. Both have zero net momentum and spatial source. A change of one pair from fast to slow pays exactly $D$.

Use a ladder state $k=0,\ldots,N$ with the first $k$ cells slow. On the joint space of ladder and hard channel swap

```math
|k,\mathrm{in}\rangle\ \longleftrightarrow\
|k+1,\mathrm{out}\rangle\quad (0\le k<N)
```

and fix the unpaired states. This involution preserves ordinary energy, momentum and the entire source row. It can be generated by a time-independent block Hamiltonian proportional to identity minus the involution. Starting at zero, the same gate handles $N$ fresh incident pairs and fails on the next. The apparatus source diameter is exactly $ND$. For a fixed allowed diameter $R$, $\lfloor R/D\rfloor$ successful strokes are possible and optimal when all other errors vanish. At $r=1/4096$ and $R=1$ that number is 9,103.

This construction concerns unitary charge accounting. It supplies no local soft-gravity theory or proof that its signal pairs can be loaded in a compact instrument. The low-energy cells can require large spatial support. All exchanges are explicit, including the spectator pairs. The example shows why a conservation argument by itself cannot discard a finite hidden reserve. The decisive premise for many repeats is a bound on its *total available change per directed trial*, including replacement parts and outgoing flux. No claim about the capabilities of a physical gravitational detector follows from this calculation.
