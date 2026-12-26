# How much space does a substitute for a single particle cost?

**Daniel John Murray · The Bounded Observer · R209 · Main physics · Research draft**

[Two models with identical vacuum stress data](Stress.md) · [Lean portion](Reference.lean) · [Numerical checks](stress.py) · [Guide](README.md)

Use the free real massive and massless fields, the simultaneous sign rule and the probability $f_{\rm even}(R,\delta)$ of [Stress §5](Stress.md). The preparation is one local contraction of operator norm at most one. The weight includes the cost in success probability. The same bound holds for all accepted outcomes together in a normalized local instrument, as proved in §2. There is no assumption of a clock that resolves arbitrary masses in finite time.

**Result.** Fix the heavy mass $M>0$ and energy cutoff $L>M$. In the restricted theory, for any fixed preparation radius $R>0$ the best weight is of order $\delta^2$ as the squared-mass window $\delta$ tends to zero. For any fixed target weight strictly between zero and one, the least sufficient radius grows as $1/\delta$, up to constants. In the full theory one fixed room suffices for that target at all widths. In particular the order of taking the two limits matters maximally.

**Example.** For $M=1$, $L=2$, $R=10$ and $\delta=0.001$, the restricted weight is at most $0.000238$. The full theory admits a single preparation with weight at least $0.3194$. They have identical vacuum stress data and identical momentum supports in both designated sign classes. The figures are bounds for an ideal field model. [Reproduce them](stress.txt).

## 1 · From the mass window to the energy of the extra field

Write $p$ for total heavy momentum and $q$ for total light momentum, $E=q^0$. The odd sign class requires at least one of each kind in the restricted theory. Since $p^2\ge M^2$, $q^2\ge0$ and $p^0\le L$,

$$
 s-M^2\ge 2(p^0-|\mathbf p|)E
 \ge \frac{M^2}{L}E .
$$

Thus any success needs positive light energy at most $a=L\delta/M^2$. Conversely with exactly one heavy particle and $p^0+E\le L$,

$$
 0\le s-M^2=2(p^0 E-\mathbf p\cdot\mathbf q)+q^2
 \le 4p^0 E+E^2\le4LE .
$$

This last inequality is [formalized](Reference.lean). Below, $x=aR$ is dimensionless. We first bound the probability of any nonvacuum light signal with energy at most $a$, even when the light system is entangled with a massive spectator.

## 2 · A uniform bound for any local contraction

In the light field alone use scale covariance to take the preparation cone to unit radius and energy cutoff to $x$. This scaling acts trivially on the spectator. The calculation uses only that the operation commutes with light Cauchy data outside the unit ball. For any contraction $A$ satisfying that condition we will show

```math
 \left\|1_{\{0<H_0\le x\}} A\Omega\right\|^2
 \le \min\left(1,\frac{x^2 F(x)^2}{8\pi^2}\right),
```

where $H_0$ denotes light energy alone and

$$
 F(x)=\sqrt{2x}(D+2xJ)+\sqrt{2D(G+xD)}+2x\sqrt{JD},
 \qquad
 D^2=\frac{52\pi}{15},\quad G^2=\frac{28\pi}{3},\quad J^2=\frac{32\pi}{7}.
$$

Use the unitary spatial Fourier transform and creation vectors of [Capacity §2](Capacity.md). Choose a real smooth cutoff $\chi$ equal to one on a neighborhood of the closed unit ball. Initially take $`D=\|\chi\|_2`$, $`G=\|\nabla\chi\|_2`$, $`J=\||y|\chi\|_2`$. For $k$ of length $r$ in $(0,x]$, set

$$
 w(y)=\chi(y)e^{-ik\cdot y},\qquad
 B(k)=\frac{r\psi(w)+i\pi_0(w)}{(2\pi)^{3/2}\sqrt{2r}},
$$

where $\pi_0$ is the conjugate momentum at time zero. With the cutoff replaced by one this is the annihilator $a(k)$, in distributional notation. For a finite light particle vector $u$ of light energy at most $x$ we have weakly

```math
 \langle u,a(k)A\Omega\rangle
 =\langle B(k)^*u,A\Omega\rangle-\langle u,A B(k)\Omega\rangle .
```

Indeed smear in $k$ away from zero. The discarded Cauchy data are rapidly decreasing and vanish around the ball. Approximate by compact exterior data. Their Weyl operators commute with $A$ by locality. Differentiate weakly on $u$ and $\Omega$ and use $a(k)\Omega=0$. This argument needs no field domain assumption on $A\Omega$.

Here are the constants. Put $\omega=|p|$ on light one-particle momentum space. The creation waves of the field and momentum have norms $`c_-= \|\omega^{-1/2}\widehat w\|/\sqrt2`$ and $`c_+=\|\omega^{1/2}\widehat w\|/\sqrt2`$. Complex conjugation of the test leaves these norms unchanged. By the three-dimensional Hardy inequality and Plancherel,

```math
 \|\omega^{-1}\widehat w\|\le 2J,\qquad
 \|\omega\widehat w\|\le G+rD,\qquad
 2c_-^2\le 2JD,\quad 2c_+^2\le D(G+rD).
```

The Hardy estimate follows directly by integrating $\mathrm{div}(p/|p|^2)=1/|p|^2$ against the squared modulus and applying Cauchy–Schwarz. The annihilator with wave $h$ has norm at most $`\sqrt{x}\|\omega^{-1/2}h\|`$ on this energy subspace by weighted Cauchy–Schwarz in each sector. The creator costs at most the same plus $`\|h\|`$ by the canonical commutator. The vacuum term contributes just the creation norm. Thus for $`\|u\|\le1`$ the weak right side above has absolute value at most

$$
 \frac{\sqrt{2x}(D+2rJ)+2c_+ +2r c_-}{(2\pi)^{3/2}\sqrt{2r}}
 \le \frac{F(x)}{(2\pi)^{3/2}\sqrt{2r}} .
$$

To pass from a weak identity to a probability, write $\xi=A\Omega$ and in the sector with $n$ remaining light quanta use $`\sqrt{n+1}\,\xi_{n+1}(k,\cdot)`$. Each such function is square integrable separately, with spectator variables included. Apply the weak bound to a countable dense set in any finite sum of residual sectors of energy at most $x$, then project further to residual energy at most $x-r$. Increase the sector cutoff by monotone convergence. Squaring and integrating over $`0<r\le x`$ counts each nonvacuum configuration below the light energy ceiling with multiplicity equal to its light particle number. Dropping this multiplicity gives the asserted upper bound, since the integral of $1/[2r(2\pi)^3]$ over this ball is $x^2/(8\pi^2)$.

Finally take smooth cutoffs converging in the indicated norms to one on $|y|\le1$, decreasing linearly to zero on $1<|y|<2$, and zero beyond. A slight outward dilation before smoothing leaves the required margin. Radial integration gives the displayed $D,G,J$. The proof works for arbitrary spectators, with no factor for the number of their states. For the restricted algebra use the contraction lift in [Stress §4](Stress.md) and take the odd part under $P_m$, which preserves the required action and the norm bound.

### Multiple outcomes and a laboratory memory

Let $A_j$ be the Kraus operators of all accepted histories in a finite or countable local protocol. Require that every $A_j$ belong to the same restricted preparation algebra, and that $`\sum_j A_j^*A_j\le I`$. An initial independent apparatus, intermediate controls and a final record can be included when their net action has this form. Count the total weight in the odd heavy class and the chosen window, including the probabilities of the histories. On the even vacuum only the odd part of each $A_j$ contributes to that class.

For any finite sublist form the single column $W\xi=\sum_j A_j\xi\otimes |j\rangle$. Its operator norm is at most one. Lift the entire column using the same central support as in [Stress §4](Stress.md). The lift is a star homomorphism into the supported summand so it preserves the column bound. Project onto the odd component by averaging the column with the negative of its $P_m$ transform. This also preserves the contraction bound. Each component commutes with the exterior light data.

Apply the preceding proof with $W$ in place of $A$. In the weak identity the first term uses $`B(k)^*\otimes I`$ on the output and the second uses $B(k)$ on the input. Both norm estimates are unchanged. The squared norm after the spectral projection is the **sum** of the success weights over the accepted records. Increase the finite sublist to exhaust the histories. This proves the very same upper bound, regardless of record count. The lower constructions are single accepted outcomes, completed to instruments by the complementary square root. Thus both scaling results and both limiting values hold also for the supremum over these instruments.

An initially shared field excitation, an operation in a larger region, a second attempt using a fresh vacuum outside the specified run, or reporting only the conditional state after postselection changes the resource question.

## 3 · The exponent can be attained

Fix $L'=(M+L)/2$. Choose a local heavy sine as in [Stress §5](Stress.md), with fraction $b>0$ of its normalized one-particle wave below $L'$. Such a test exists in every room by taking nonzero compact spatial data with nonzero integral at time zero. For the light field choose smooth real spatial data $g$ of compact support strictly inside the unit ball with nonzero integral. Normalize its creation wave $u(k)=\widehat g(k)/\sqrt{2|k|}$ to norm one. Scale to $u_R(k)=R^{3/2}u(Rk)$, a local wave for the radius $R$ cone. Multiply the heavy sine by the sine of this light quadrature. The product is invariant under $\Pi$, odd under $P_m$ and contractive.

Keep just one quantum of each kind with heavy energy below $L'$ and light energy at most $z=\min(L-L',\delta/(4L))$. By §1 these configurations succeed. Their weight is

```math
 \frac{b}{e^2}\int_{|k|\le Rz}|u(k)|^2\,d^3k
 =\frac{b}{e^2}\left(\pi|\widehat g(0)|^2(Rz)^2+o((Rz)^2)\right).
```

This gives a positive quadratic lower bound at fixed radius. Together with §2 it determines the power, with no claim to the optimal coefficient.

For the full-theory numerical example use only the heavy sine with the spatial first Dirichlet mode of a ball of radius $5$ as in [Capacity §2](Capacity.md). Before the factor $1/(2\omega)$ the mean squared momentum is $\pi^2/25$. Reweighting by a decreasing function of squared momentum reduces its mean by the covariance inequality. Markov's inequality bounds the fraction above energy $2$ by $\pi^2/75$. Hence the full weight is at least $(1-\pi^2/75)/e$. In the restricted theory $x=0.02$ in §2. This is a comparison with a bound on **all** local contractions of the specified kind.

## 4 · A reference that can be used more than once

To get close to probability one we need more than the one-quantum component of a sine. We construct a light operator $V_R$ with the following properties. It is local to the radius $R$ cone, self-adjoint, unitary and odd under $P_0$. For finite constants depending on one fixed test,

```math
 \langle V_R\Omega_0,H_0 V_R\Omega_0\rangle=C_1/R,\qquad
 \|H_0 V_R\Omega_0\|=C_2/R .
```

Here $\Omega_0$ denotes the light vacuum. The simple sign of a field used for the algebraic proof in [Stress](Stress.md) need not have finite energy.

**Construction.** Take a smooth real spatial test supported strictly inside the unit ball with spatial $L^2$ norm one. Smear the equal-time field and momentum by it to get $Q,P$ with $[Q,P]=iI$. Their Weyl operators belong to the local algebra by approximation from the interior. In dimensionless unit-radius coordinates put $b=(Q+iP)/\sqrt2$. This oscillator acts with multiplicity. In its number basis exchange $|2n\rangle$ with $|2n+1\rangle$ for every $n$, acting as identity on the multiplicity. This defines $V_1$. It belongs to the von Neumann algebra generated by the canonical pair by the finite-dimensional Weyl representation theorem. Light parity sends $b$ to $-b$, so its action conjugates the swap to its negative.

**Energy domain.** The creation waves for $Q,P$ span a finite-dimensional complex subspace $S$ of the one-particle space. They are in the domain of $\omega$ because the spatial test is smooth, and the infrared factor $1/\sqrt{|k|}$ is square integrable locally in three dimensions. Complete the canonical pair to a real symplectic basis on $S$. This finite-mode change is implemented by a Bogoliubov unitary. Both old and new total number operators on these modes are quadratic expressions in the other ladder operators. Each quadratic monomial is bounded in norm on a vector by a constant times the norm of $(N+1)$ on that vector, by its action on number sectors. Applying these estimates on the finite-mode Schwartz core in both directions gives equivalent graph norms. The swap changes the new total number of each basis vector by at most one. Consequently $V_1\Omega_0$ has finite second number moment in the original modes. The orthogonal modes are still in vacuum.

In the $n$-particle sector $(\sum_i\omega_i)^2\le n\sum_i\omega_i^2$. On $S$ the form $`\|\omega h\|^2`$ is bounded by a finite constant times $`\|h\|^2`$. Summing gives $`\|H_0V_1\Omega_0\|<\infty`$. Massless dilation to radius $R$ scales both energies as stated.

**What the reference supplies.** For a heavy operation $A=A_++A_-$ split into parity parts, set

$$
 \iota_R(A)=A_+\otimes I+A_-\otimes V_R,\qquad
 J_R\xi=\xi_+\otimes\Omega_0+\xi_-\otimes V_R\Omega_0 .
$$

The vectors $\xi_\pm$ have heavy parity $\pm1$. The map $J_R$ is isometric into the simultaneous-even space. Since $V_R^2=I$, the operator map is a faithful unital star homomorphism with $\iota_R(A)J_R=J_RA$. Products of encoded operations therefore act exactly on this code at one time. The support includes the entire reference region. One cannot assign a common reference to separated laboratories and then count it as local to each of them.

Time evolution has a cost. On the domain of heavy energy the difference $(H_m+H_0)J_R-J_R H_m$ has norm as a map at most $C_2/R$. Integration of the evolution equation gives a vector error at most $C_2|t|/R$ on unit inputs. A sequence of encoded contractions alternating with free evolutions of total absolute duration $T$ has error at most $C_2 T/R$ by telescoping. This compares ideal bounded operations and free waiting periods. The physical implementation time and construction energy of those operations are outside the estimate.

## 5 · A lower cost from propagation alone for these references

For **any** odd, self-adjoint light unitary $V$ localized in this cone,

$$
 R\langle V\Omega_0,H_0 V\Omega_0\rangle\ \ge\ \pi/2 .
$$

The argument uses the sharp wave propagation of a free massless scalar in three spatial dimensions. Its commutator is supported on the light cone, as follows from the wave kernel $(\delta(t-|y|)-\delta(t+|y|))/(4\pi|y|)$ up to the commutator factor. Two copies of the double cone separated by a pure time translation $t>2R$ have only strictly timelike cross separations. Thus the generating Weyl operators commute across these copies, and so do their bounded algebras.

Let $\mu$ be the probability law of light energy in $V\Omega_0$. It has no vacuum component by oddness. It has no positive point masses since in each nonempty light Fock sector the energy is a sum of radial momenta with product Lebesgue measure. For any $T>2R$ the imaginary part of $\langle\Omega_0,V V(nT)\Omega_0\rangle$ vanishes for all positive integers $n$ by commutation and self-adjointness. Thus all sine moments of the angle $TE\bmod 2\pi$ vanish. Uniqueness of Fourier coefficients for finite measures on the circle gives reflection symmetry. There is no atom at angle zero, so the mean angle taken in $[0,2\pi)$ equals $\pi$. Since $TE$ is at least that angle, $`T\int E\,d\mu\ge\pi`$. Decrease $T$ to $2R$.

This proves the inverse-radius order for the **light reference state**. It does not establish attainability of the coefficient $\pi/2$ or a lower energy cost for a general ancillary measurement protocol.

## 6 · The two limits and the least sufficient radius

For any $\eta>0$ choose a heavy wave packet of a single particle with energy below $L'$. Some heavy local odd contraction $A$ in a sufficiently large fixed cone of radius $R_\eta$ has squared weight $b_\eta>1-\eta$ on that sector below $L'$. Indeed the increasing union of the heavy field algebras acts irreducibly by the Fock Weyl representation. Its unit ball is strongly dense in the unit ball of all operators by Kaplansky density. Approximate the rank-one map from vacuum to the packet and take the odd part, preserving contractivity and the approximation on vacuum. This idealization imposes no engineering bound on the operation.

Thus the full theory can reach that weight at arbitrarily fine resolution with one fixed preparation region. For the restricted theory use $A\otimes V_R$ for $R\ge R_\eta$. Independence, the mean energy bound in §4, Markov's inequality and §1 give

$$
 f_{\rm even}(R,\delta)\ \ge\
 b_\eta\left(1-\frac{C_1}{R\min(L-L',\delta/(4L))}\right).
$$

At each positive width the large-room limit is one because $\eta$ is arbitrary. At fixed room the zero-width limit is zero by §2. Monotonicity in both arguments gives the two extremal values stated in [Stress §5](Stress.md). To apply [the Lean envelope](Reference.lean) on all positive arguments take the shifted radius $R+R_\eta$ and the clipped window $\min(\delta,4L(L-L'))$. Then the lower bound is at least $c-K/(\delta R)$ with $c=b_\eta(1-C_1/(R_\eta(L-L')))$ and $K=4Lb_\eta C_1$, increasing $R_\eta$ if necessary. This follows from bounding the larger reciprocal by the sum of the reciprocals. The limits follow also directly without reparametrizing.

For any target $`0<w<1`$, §2 forces $L\delta R/M^2$ to be bounded away from zero if weight $w$ is to be reached. Conversely choose $b_\eta>w$ and take $R$ at least $R_\eta$ and $4LC_1/((1-w/b_\eta)\delta)$ for small enough $\delta$. This attains the target by the displayed bound. These two inequalities prove the claimed $1/\delta$ law.

**Interpretation.** In this example a laboratory with unlimited preparation space can imitate a sharp mass line at every finite width even though its vacuum sector has no such line. A fixed room removes that ambiguity. The cost involves both the region where the reference is prepared and the duration for which it must track the operation. This establishes a distinction within a free model. It leaves open long-range gauge fields, interacting matter, implementation of the allowed contractions, and the dynamical origin of the room conditions.
