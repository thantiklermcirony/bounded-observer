# Can a hidden interaction wait arbitrarily long in the response series?

**Daniel John Murray · The Bounded Observer · R219 · Analytical draft for review**

[Guide](README.md)

Suppose we have learned the entire small-signal law through one field. Could another field do nothing at first and then change the result when the drive is stronger? The answer depends on what has already been seen.

- If the reference is **exactly linear** and the underlying potential is a globally nonnegative polynomial of degree at most $D$, then any departure through this channel can be detected for some drive by response order $D-1$. This bound is sharp for even $D\ge4$, regardless of the finite number of hidden fields.
- With a known bound on the nonlinear coefficients, a single scalar work integral from one specially arranged finite experiment also tests linear closure. This experiment uses several separated source patches and presupposes the linear law. It requires a prescribed drive and direct access to the measured wave. Implementing that control and measurement via the passive recorder remains open.
- Once the reference **already has nonlinear feedback**, two systems with positive quartic potentials can agree through arbitrarily many orders and differ at the next tested scale. We compute the first unequal coefficient for a family of chains.

Thus there are separate questions about first detecting nonlinearity and deciding that every nonlinear interaction has been found.

## 1 · Assumptions and available observations

Start after the linear result of R218. There are finitely many real fields $\Phi$, initially at rest at zero, with one driven and measured coordinate $u=e^T\Phi$. Write

$$
 \mathscr L\Phi+F(\Phi)=\epsilon eJ,\qquad
 \mathscr L=\mathrm{diag}\big((\partial_t+\alpha_i\cdot\nabla)^2-G_i:D_x^2\big)+M,
$$

$$
 V(X)=\tfrac12 X^T M X+\sum_{j=3}^{D} V_j(X)\ge0,\qquad
 F(X)=\sum_{d=2}^{D-1}F_d(X),\qquad F_d=\nabla V_{d+1}.
$$

Here $V_j$ is homogeneous of degree $j$, $D\ge4$ is even, $`0<M\le LI`$ is real symmetric and $G_i$ are positive definite. In the chosen moving chart all $G_i-\alpha_i\alpha_i^T$ are positive definite. There is a known upper bound $C$ on coordinate wave speeds. Global nonnegativity of the potential is relative to the value zero at the unforced equilibrium. No derivative interactions, dissipative forces or externally excited hidden states are included.

Assume the linear response has the invariant plane $S$ from R218, with oriented basis $e,w$. On this plane the mass matrix and spatial wave operators are

```math
 M_S=\begin{pmatrix}\mu_1&-g\\-g&\mu_2\end{pmatrix},\quad g>0,\qquad
 \mathrm{diag}(P_1,P_2)
```

where $P_i$ denotes the kinetic operator without mass. Both the plane and its orthogonal complement are invariant under the linear equations. Only the coefficients of the two-field law must be known. In particular the observer need not know the ambient vector $w$. Establishing the plane by applying the linear test to the **derivative at zero drive** is different from applying the linear test at a single nonzero drive.

The response coefficients $U_k[J]$ are the coefficients of $\epsilon^k$ in $u$ at fixed $J$, including the factorial convention of a power series. They can refer to any fixed finite interval. For compact smooth drives the local solution on that interval is analytic near $\epsilon=0$. One direct justification is the retarded integral equation in spatial $H^2$ on three-dimensional space. The free sine propagator for each diagonal wave operator has norm at most the time lag, since translation is isometric and $|\sin x|\le |x|$. Treat the entire mass term as part of the right side. A time weight $e^{-at}$ makes the linear integral operator norm at most $L/a^2$. The polynomial terms are locally Lipschitz on $H^2$, with Lipschitz constant tending to zero with the radius. Picard iteration on a sufficiently small complex ball therefore converges uniformly on a small disk of drive amplitudes, giving analyticity. For bounded multilinear coefficient norms the radius can be chosen independently of field count. Indeed the product bounds follow by Fourier convolution of the vector norms, using the integrability of $(1+|k|^2)^{-2}$ in three dimensions to bound Fourier $L^1$ by $H^2$. Finite propagation follows by iteration with the free waves. Higher smoothness follows by the same argument for smoother data.

## 2 · Closing a linear trajectory and measuring the work

Choose any real smooth function $y(t,x)$ compactly supported inside a trial of duration $T$. Put

$$
 x_1=(P_2+\mu_2)y/g,\qquad
 \phi=e x_1+w y,\qquad
 J=(P_1+\mu_1)x_1-g y .
$$

Then $\mathscr L\phi=eJ$. This drive brings every linear field back to zero, including its velocity, at $T$. The subscript on $x_1$ labels a field value. The spatial argument is $x$. All choices of $y$ in this paper are prescriptions for the **one** source $J$.

For the nonlinear solution the final energy is the measured work

```math
 \begin{aligned}
 W(\epsilon)&=-\epsilon\int_0^T\!\int J_t\,u\,d^3x\,dt\\
 &=\int\left[\tfrac12|\Phi_t|^2+
 \tfrac12\sum_i\nabla\Phi_i^T(G_i-\alpha_i\alpha_i^T)\nabla\Phi_i+V(\Phi)\right]_{t=T}d^3x\ \ge0 .
 \end{aligned}
```

Multiply the equations by $\Phi_t$ and integrate. The mixed time and space derivatives give spatial divergences, and the drive vanishes at the endpoints. The detector weights the measured field by a known function and never differentiates the data. Smooth compact source profiles give finite forcing and finite detector norm.

Suppose the first $F_d$ that is nonzero somewhere on $S$ has degree $d$. The expansion then starts

$$
 \Phi=\epsilon\phi+\epsilon^d\chi+O(\epsilon^{d+1}),\qquad
 \mathscr L\chi=-F_d(\phi).
$$

Only orders beyond the first are being compared. Since the linear motion is closed, $[\epsilon^{2d}]W$ is the positive quadratic energy of $\chi$ at $T$. Section 3 proves there is a closed drive with nonzero final $\chi_t$. Consequently **the measured response has a nonzero coefficient at order $2d-1$** for some drive, even if the direct force at order $d$ points entirely out of the observable plane.

## 3 · A finite family that excites every polynomial force on the plane

On the inner part of a large spatial plateau make $y$ a function of time only. More precisely multiply a time profile by a fixed spatial cutoff equal to one on a ball of radius larger than $CT$. A smaller ball of positive volume then evolves exactly as the spatially homogeneous oscillator through time $T$. The values in this ball are used to prove a lower bound on total work. The instrument only measures $u$ where the drive acts.

Choose a smooth bump $b$ on $(0,1)$ for which the numbers

```math
 c_{da}=\int_0^1 (b'')^a b^{d-a}\,ds,\qquad 2\le d\le D-1,\quad 0\le a\le d
```

are all nonzero. To see existence, for $a=0$ take a nonnegative bump. For $a=1$ integrate by parts. For $a\ge2$ the functional is not identically zero since its first variation after integration by parts contains $b''''$ with coefficient $a(a-1)(b'')^{a-2}b^{d-a}$. One may prescribe all four derivatives and the value at an interior point by multiplying a polynomial by a local cutoff. The variation can therefore be made nonzero. Take a finite-dimensional span of one witness for each integral. A product of nonzero real polynomials on this span is nonzero, giving a simultaneous choice.

For $i=1,\ldots,D$ take a time profile $b_i(t)=b((t-T+T/i)/(T/i))$ on the last $T/i$ of the interval and zero elsewhere. In the plateau the linear field pair is $\phi_i=((b_i''+\mu_2 b_i)/g,b_i)$ in plane coordinates. Expand each vector-valued polynomial on the plane as

$$
 F_d\big(e(r+\mu_2 s)/g+w s\big)=\sum_{a=0}^d f_{da}r^a s^{d-a}.
$$

For a mass eigenvector of eigenvalue $\omega^2$ the final velocity from this force is minus the integral against $\cos(\omega(T-t))$. In the indicated basis of monomials its matrix entries are

```math
 B_{ia}^{(d)}(\omega)
 =\frac{T}{i}\left(\frac{i}{T}\right)^{2a}
 \int_0^1\cos\!\left(\omega\frac{T}{i}(1-s)\right)(b'')^a b^{d-a}\,ds .
```

After dividing by row factors $T/i$ and column factors $T^{-2a}c_{da}$ the first $d+1$ rows approach the invertible matrix $(i^{2a})$ uniformly for $0\le\omega\le\sqrt L$ as $T$ decreases. Fix one sufficiently small positive $T$. The original matrices have a uniform positive least singular value by continuity. Squaring and summing over an orthonormal mass eigenbasis needs no bound on the number of fields. Thus whenever $`F_d|_S`$ is nonzero at least one profile gives a nonzero final velocity at that order.

**An explicit quartic check.** Take $b=s^8(1-s)^8$ on the unit interval and zero outside. The seven continuous derivatives suffice, and smooth approximation preserves strict rank. For $d=2,3$ the two lists of $c_{da}$ are

```math
 \begin{aligned}
 &(1/19835652870,\ -8/4508102925,\ 112/630164925),\\
 &(1/1580132580471900,\ -16/556271163533475,\ 16/8679408225345,\ -1792/24986175194175).
 \end{aligned}
```

Integrating polynomial squares gives $`\|(b'')^a b^{d-a}\|_2/|c_{da}|<4`$ in all seven cases. These numbers can be checked by replacing every monomial $s^j$ by $1/(j+1)$ in the expanded integrands. The two Vandermonde matrices have condition numbers in the maximum row-sum norm $1001/5$ and $406317/35$, obtained by the Lagrange polynomials on $i^2$. The normalized entries change by at most $2LT^2$ times their unperturbed magnitude. For $L=4,T=10^{-3}$ even the larger condition number times this bound is below $0.1$, ensuring invertibility. The narrow pulses can be costly and poorly conditioned in their original physical units.

## 4 · A sharp stopping rule for a linear reference

**Theorem.** Under §1, the following conditions are equivalent.

1. All response coefficients of orders $2,\ldots,D-1$ vanish for every drive.
2. $F$ vanishes on $S$.
3. The measured response agrees with the linear law for all drives from the zero state.

If condition 2 holds, the linear solution remains an exact solution by uniqueness, so 3 and then 1 follow. To prove the converse suppose $`F_d|_S`$ is the first nonzero term. If $d\le D/2$, the work calculation already contradicts condition 1. Now suppose $d>D/2$.

At orders $j=d,\ldots,D-1$, pair the equation for the corresponding state coefficient with the compact linear trajectory $\phi$ in space and time. The operator $\mathscr L$ is formally self-adjoint, including the drift terms. In this pairing every nonlinear term except $F_j(\phi)$ drops out. Indeed a single insertion of a correction of order at least $d$ into $F_k$ with $k\ge d$ has degree at least $2d-1>D-1$. For $`k<d`$, $DF_k(\phi)$ annihilates $S$ and is symmetric, so a single insertion pairs to zero with $\phi$. Two or more insertions have degree at least $2d$. Thus

$$
 0=\int J U_j[J]=-\int\phi\cdot F_j(\phi)
 =-(j+1)\int V_{j+1}(\phi)
$$

where the integrals are over the full trial. Lower potential terms beyond the quadratic already vanish on the plane through degree $d$ by homogeneity.

If the restriction of the potential to $S$ had a nonzero highest term of degree greater than two, that term would be nonnegative there by scaling to large positive amplitude. A plateau trajectory can enter an open set on which the term is strictly positive by prescribing $y$ and $y''$ at one time. Its integral would be positive, a contradiction. Hence $`V|_S`$ is exactly quadratic.

Finally for any fixed $s\in S$ and $r\ge1$, $V(rs)=O(r^2)$ and the Hessian on a unit ball about $rs$ is $O(r^{D-2})$. Take a step of length $r^{2-D/2}\le1$ opposite the gradient. Taylor's inequality and global nonnegativity imply

$$
 r^{2-D/2}|\nabla V(rs)|\le O(r^2)+O(r^{D-2})r^{4-D}=O(r^2).
$$

Therefore $\nabla V(rs)=O(r^{D/2})$. No polynomial term of higher degree can survive on this ray. This contradicts the choice $d>D/2$ and finishes the proof.

The implication uses only a finite selection of response coefficients. For each $d\le D/2$ the profiles of §3 suffice for the work test. For the potential pairing when $d>D/2$ one may take a single nonzero bump on the plateau with $y''/y$ varying over an interval where $y\ne0$. A nonzero homogeneous polynomial in two variables cannot vanish on an interval of directions. For quartic potentials the only potentially needed nonlinear order is **three**, since the work test for $d=2$ uses $U_3$ and the pairing for $d=3$ also uses $U_3$.

**Sharpness.** For $m=D/2$ add a single coordinate $z$ to the coupled pair, with an ordinary positive wave energy and potential contribution

$$
 \tfrac12 z^2+\tfrac12(z-u^m)^2 .
$$

The new coordinate starts at order $m$. Its force on $u$ starts at order $2m-1=D-1$, so no earlier measured coefficient changes. The work argument for $d=m$ detects a change at that order. The same construction with unrestricted $m$ gives no fixed order test across an unbounded polynomial degree, even with only one additional field.

## 5 · A finite drive can replace the derivatives with an extra bound

A Taylor coefficient requires ideal small-signal information. There is a separate finite experiment in the case of a known common upper bound on the norms of the multilinear coefficients of $F$ in §1. Fix the degree cap, known plane law, speed ceiling and mass ceiling. No known positive lower bound on the force to be detected is required.

Use the profiles of §3 with $D-2$ distinct positive amplitude multipliers $\rho_j$, the same multipliers for every time profile. For each pair $(i,j)$ place the corresponding linear trajectory on a separate spatial plateau and give it amplitude $\epsilon\rho_j$. Use translated identical cutoffs with supports farther apart than $2CT$, so that signals from different patches cannot meet before the trial ends. The combined source $\epsilon J$ is compact and its size finite. The work $W$ of §2 is a single scalar integral over this drive. The physical cost includes all $D(D-2)$ patches, with large separation and small amplitude allowed. This is a sufficient construction.

**Finite-work test.** There exist $c>0$ and $\epsilon_0>0$, independent of the underlying number of fields, such that for $0<\epsilon\le\epsilon_0$,

```math
 W(\epsilon)\ \ge\ c\,R_\epsilon^2,\qquad
 R_\epsilon^2=\sum_{d=2}^{D-1}\sum_{a=0}^d\epsilon^{2d}\|f_{da}\|^2 .
```

Thus zero work is equivalent to full linear response, conditional on the linear plane and model assumptions. This test has no universal positive noise margin. If the measured work including its error allowance is bounded above by $\eta$, then $`\|f_{da}\|\le\sqrt{\eta/c}\,\epsilon^{-d}`$.

**Proof.** In each inner ball let $X_0=\epsilon\rho_j\phi_i$ and let $H$ be the true oscillator solution minus $X_0$. The initial data of $H$ vanish, and

$$
 H''+MH=-F(X_0+H).
$$

Freezing the right side at $-F(X_0)$ gives final velocities $v_{ij}^0$. In each mass eigendirection these are precisely the sums of the monomial matrices from §3 with factors $-\rho_j^d\epsilon^d$. The square matrix $`(\rho_j^d)_{j,d=2,\ldots,D-1}`$, with rows indexed by the chosen multipliers and columns by the degrees, is invertible by factoring $\rho_j^2$ from each row. Undo this mixing first and then use the profile matrices. Summing over the mass eigendirections gives

```math
 \left(\sum_{ij}\|v_{ij}^0\|^2\right)^{1/2}\ge c_1 R_\epsilon
```

with fixed $c_1>0$. All profile bounds are finite after fixing $T$. In particular $\sup|F(X_0)|\le C_1 R_\epsilon$ and $R_\epsilon=O(\epsilon^2)$ by the coefficient bound. The true solution remains $O(\epsilon)$ by the small-data estimate of §1 or the oscillator integral equation. The derivative of $F$ on this range has norm at most $C_2\epsilon$. The sine propagator bound now gives

$$
 \sup|H|\le(T^2/2)(C_1 R_\epsilon+C_2\epsilon\sup|H|).
$$

For small enough fixed $\epsilon_0$ this bounds $\sup|H|$ by $C_3R_\epsilon$. The velocity propagator $\cos(t\sqrt M)$ has norm at most one. Hence $|H'(T)-v_{ij}^0|\le C_4\epsilon R_\epsilon$. Summing over the fixed number of patches and reducing $\epsilon_0$ once more leaves a lower bound $c_1 R_\epsilon/2$ in the combined velocity norm. The linear endpoint velocities vanish. The kinetic energy on the inner balls is a fixed positive volume times half the squared norm. Every remaining contribution to the final energy is nonnegative. This proves the inequality. If $R_\epsilon=0$, then $`F|_S=0`$ and all fields finish at rest at zero, giving the reverse implication.

The proof permits close-to-zero amplitudes chosen using the common coefficient bound. It does not give a practical apparatus, an optimized admissible amplitude, or a finite-amplitude determination of the linearization itself.

## 6 · A low-degree chain that hides its last link

The linear reference is special. Fix unit wave speeds, zero drift and $z_0=u$. For depth $n\ge0$ use the positive quartic potential

$$
 V^{(n)}=u^2+v^2-uv+
 \tfrac12\sum_{j=1}^{n}\big[z_j^2+(z_j-z_{j-1}^2)^2\big].
$$

All these systems have the same coupled two-mode linear response in $u$, with $g=1$, $\mu_1=\mu_2=2$. The hidden masses are two. The full linear spectrum lies in $[1,3]$ and $V^{(n)}\ge|\Phi|^2/2$. The multilinear norms of the nonlinear forces are bounded independently of depth, since shifts have norm at most one on the component space and componentwise multiplication satisfies $`\|ab\|_2\le\|a\|_2\|b\|_2`$. For $n\ge2$ the reference of depth $n-1$ is already nonlinear.

**Claim.** Between depths $n-1$ and $n$ the first possible unequal scalar response coefficient occurs at order

```math
 \boxed{\,2^{n+1}-1\,}.
```

Every earlier coefficient agrees for all drives. At the displayed order a compact drive with a spatial plateau distinguishes the systems.

Let $K=\partial_t^2-\Delta+2$. The equations for hidden components are

```math
 Kz_j=z_{j-1}^2+\mathbf 1_{j<n}(2z_jz_{j+1}-2z_j^3),
 \qquad 1\le j\le n .
```

The two original equations are $Ku-v=\epsilon J+\mathbf 1_{n>0}(2uz_1-2u^3)$ and $Kv-u=0$. A term multiplied by a zero indicator is omitted. Coefficient recursion from zero data gives $z_j=O(\epsilon^{2^j})$. Its leading coefficient $Z_j$ solves $KZ_j=Z_{j-1}^2$ with $Z_0$ the original linear response.

Subtract the shorter chain from the longer. For each shared coordinate $z_j$ put $q_j=2^{n+1}-2^j$. The new force at $j=n-1$ starts at order $3\cdot2^{n-1}=q_{n-1}$. At every lower index the product of the common leading $z_j$ and the difference one step farther out starts at $2^j+q_{j+1}=q_j$. A difference arriving through $z_{j-1}^2$ starts at $2^{j-1}+q_{j-1}>q_j$. All terms multiplying the difference at the same site cost at least one extra degree. These inequalities prove vanishing below $q_j$ by induction on the power of $\epsilon$, since every nonlinear product at a given power involves only earlier coefficients. The linear pair $u,v$ is solved together at each order.

At order $q_{n-1}$ the new forcing coefficient is $2Z_{n-1}Z_n-2Z_{n-1}^3$. At order $q_j$ farther back it is $2Z_j$ times the first difference coefficient at $j+1$. To see nonvanishing take a unit step on a large spatial plateau. At small positive time in its interior $Z_0$ starts with $t^2/2$ and $Z_j$ starts with a positive multiple of $t^{p_j}$, $p_j=2p_{j-1}+2$. The cubic term in the new force therefore precedes the product by two time powers and has negative sign. Each return step multiplies by a positive leading monomial and integrates twice to leading order. This gives a strictly negative first difference in $u$ at power $\epsilon^{q_0}t^{8(2^n-1)}$. The step can be truncated after the observation, and a smooth approximation preserves a nonzero coefficient at a fixed short time by continuity of the finite coefficient recursion.

| New depth | First unequal drive order | First time power at that order | Coefficient for the unit step |
|---|---|---|---|
| 1 | 3 | 8 | $-1/224$ |
| 2 | 7 | 24 | $-1/181232640000$ |
| 3 | 15 | 56 | $-1/8345805577848686326579200000000$ |

These exact rational entries follow by replacing a leading forcing term $a t^p$ by $a t^{p+2}/((p+1)(p+2))$ at each propagation step. They were also checked by polynomial coefficient recursion through drive order 15 and time power 58.

**What survives at finite amplitude.** On any fixed interval and for any fixed finite collection of smooth compact drives there are $r,B>0$ independent of $n$ such that for $|\epsilon|\le r/2$,

```math
 \sup_{t\le T}\|u^{(n)}(t)-u^{(n-1)}(t)\|_{H^2}
 \le B (|\epsilon|/r)^{2^{n+1}-1}.
```

Use the dimension-independent analyticity in §1 on a closed disk of radius $r$ inside its domain, then sum the Cauchy coefficient bounds starting at the first unequal order. Thus any prescribed positive error tolerance can hide a sufficiently deep last link in this regime. This gives no exact equality at fixed nonzero input, and no impossibility theorem for arbitrary experiments of unlimited precision.

## 7 · What this closes

For initially empty systems with a known two-field linear response, a conservative polynomial potential and a known degree cap, a finite nonlinear check can settle whether the measured field ever departs from that linear law. It cannot count unused coordinates. Positive energy is doing concrete work here. A closed drive cannot leave kinetic energy in an unseen coordinate without a corresponding energy transfer measured at the source.

The deeper chain establishes a different limit. Once there is already a nonlinear reply, a universal cutoff in the response series cannot certify its last interaction from a quartic degree bound alone. The equations, calibration, source control, initial preparation and attainable precision remain physical inputs. These results are mathematical tests within that model family.

## 8 · What fails for an unrestricted smooth interaction

There is a stronger obstruction if the allowed potentials need only be smooth. Fix any deterministic protocol using finitely many bounded smooth drives in finite windows, including one that chooses each drive from all preceding results. Run it in the linear world. The observed field is bounded on all these trials by smoothness, finite propagation and compactness. Choose $B>0$ above that bound. Add to the potential the nonnegative function

```math
 H(u)=\begin{cases}0&u\le B,\\ \exp[-1/(u-B)^2]&u>B.\end{cases}
```

It is smooth with bounded second derivative. Every chosen trajectory remains an exact solution. Uniqueness implies the same outcomes, so the protocol follows the same branch. The linearization and the entire small-drive series around rest agree too. Yet a new compact plateau drive can take the linear $u$ above $B$. The two visible histories then cannot agree, since identical visible histories give identical other coordinates in this construction and $H'(u)>0$ on the excursion. This argument uses a modification chosen after specifying the finite protocol, so it proves the impossibility of a universal finite certificate over this unrestricted class. It does not exclude learning unknown finite-parameter nonlinearities. The flat threshold is not analytic and does not satisfy the polynomial restrictions of §§4–5.

[Exact coefficient checks](identities.py) · [Output](identities.txt).
