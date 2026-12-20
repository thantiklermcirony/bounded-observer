# Can every moving observer reverse a recoil?

[Illustrated guide](When-Matter-Sets-the-Ruler.pdf) · [Exact checks](Reversal.py) · [Output](Reversal.txt) · [Lean identities](Balances.lean) · [Finite routes](Realize.md) · [Fixed masses](OnShell.md)

Consider two incoming particles and two outgoing particles. Which sets of four can meet without a leftover impulse or energy bill? Give an observer a way to reverse tiny departures from their own motion. Require that applying the same rule to every participant takes possible balances to possible balances. No lengths, angles, preselected speed of light or transformation law between observers appear in that request.

**[P] Under the continuum hypotheses below, a massive species must have a relativistic energy surface, up to a change of linear coordinates and a constant shift.** If several species share these reversals over an open set of velocities and elastic collisions connect them, their limiting cones agree. Reactions limit the allowed shifts to conserved amounts. A separate test of how local balances survive a change of load constrains the phase response. It supplies a sufficient reason for the cancellation in [FourWays](FourWays.md) independent of a phase measurement.

Reversibility of a computation alone cannot do it. An entirely internal [circuit](InsideRig.md) gives a counterexample to that weaker inference. A bounded observer has no automatic access to the following operations.

## 1. What is given

* Spatial momenta form a real vector space of dimension $n\ge2$. Energies add, as do momenta. The energy of species $s$ is a $C^5$ function $E_s(p)$ on the whole space. Its Hessian is positive definite everywhere. Its differential $v_s(p)$ is the measured velocity, with bounded image. Boundedness is independent of the chosen finite-dimensional basis. This assumes finite speeds for these carriers without specifying the shape of the velocity region.
* Write $P_s(p)=(E_s(p),p)$. For an elastic pair, the labels before and after can be interchanged whenever their sums agree and the species counts agree. In the proof one needs just the infinitesimal deflections spanning the tangent of this balance set at every pair of **different** velocities. These are kinematic possibilities. The probabilities of scattering need not be symmetric.
* For each momentum of a species there is a $C^1$ relabelling of that species' shell taking elastic balances to balances. It fixes that momentum and has derivative minus the identity on its tangent there. The same map acts on each occurrence of a particle independently of its collision partner. We call this a rest reversal. No finite transformation formula, involution or group composition is required at the start.
* For a shared cone require a common open set of rest velocities. For each such velocity use simultaneous reversals fixing the corresponding points on all participating shells. Require preservation of balances also for mixed elastic pairs along a connected graph of species. For the statement about reactions require global maps preserving the specified species-changing balances as well.

A rest reversal reverses relative recoils in a moving frame. Reversing time or reversing all momenta in one preferred laboratory is a different operation.

## 2. A collision determines how its labels can change

Let $\psi_s(p)$ be any scalar coordinate of the changed labels. Differentiate equality of the two sums along an energy-preserving elastic deflection with opposite momentum changes. At different velocities this is a regular level surface. Thus

```math
 D\psi_s(p)-D\psi_t(q)=a_{pq}\,[v_s(p)-v_t(q)] . \tag{1}
```

These are equalities of linear functionals on momentum increments. No inner product identifies velocities and momenta. An invertible velocity derivative gives an open set of velocities. On one species compare three noncollinear velocities. Summing their three equations shows the three multipliers are equal by independence of two differences. Extra velocities away from finitely many lines join any two pairs. Consequently $D\psi_s=a_s DE_s+b_s$. Integrate on the connected domain of momenta. For a mixed pair, take velocities approaching the same interior velocity from two independent directions. The left side has a common limit parallel to both directions, hence zero. This holds on an open set, so the two values of $a_s,b_s$ agree. Connectivity propagates the equality.

Apply this to each coordinate. Any such relabelling, including a first variation preserving all the indicated collision balances, has the form

```math
 P'_s=L P_s+d_s. \tag{2}
```

This step uses the usual reasoning about collision invariants. For a related version see [Spohn on phonon collisions](https://arxiv.org/abs/math-ph/0605069). Pair access in one spatial dimension would give no transverse constraint. In dimensions at least two, a rule covering only forward transmission with no deflection would also give no constraint.

## 3. The information in opposite small kicks

Suppress $s$. Fix $p$, put $v=DE(p)$, and subtract the tangent plane. In coordinates $(u,z)$ the graph is

$$
 z=E(p+u)-E(p)-v(u)=\tfrac12 H(u,u)+\tfrac16 T(u,u,u)+O(u^4)
$$

with $H=D^2E$ and $T=D^3E$. By (2) a rest reversal in these coordinates is $(u,z)\mapsto(-u+2b z,\alpha z)$. Quadratic terms force $\alpha=1$. Cubic terms give

$$
 T(u,u,u)=-3 H(b,u)H(u,u).
$$

Indeed the reflected graph gives $-H(b,u)H(u,u)-T(u,u,u)/6$ at cubic order while the height on the input is $T(u,u,u)/6$. The vector $b$ is allowed to vary with the rest point. This removes the freedom in choosing a transverse direction without assuming perpendicularity.

Polarizing the equality, write $\beta_i=H_{ij}b^j$. Contract with the inverse Hessian to find

$$
 \partial_k H_{ij}=-\beta_iH_{jk}-\beta_jH_{ik}-\beta_kH_{ij},
 \qquad
 \beta=d\log\lambda,\qquad
 \lambda=(\det H)^{-1/(n+2)} . \tag{3}
$$

This is the vanishing cubic condition familiar from the [Pick–Berwald theorem in affine differential geometry](https://www.math.uu.nl/publications/preprints/1233.pdf). We give the remaining graph argument explicitly. No priority claim is intended.

Commute the derivatives in (3). With $S_{il}=\partial_l\beta_i+\beta_i\beta_l$ the remaining terms give

$$
 S_{il}H_{jk}+S_{jl}H_{ik}-S_{ik}H_{jl}-S_{jk}H_{il}=0 .
$$

Contracting $j,k$ gives $n S_{il}=\mathrm{tr}(H^{-1}S)H_{il}$. Since $D^2\lambda=\lambda S$, write $D^2\lambda=c(p)H$. Commuting the derivatives again gives $(\partial_j c)H_{ik}=(\partial_k c)H_{ij}$. Contraction gives $(n-1)dc=0$. Hence $c$ is constant and $\lambda=cE+a(p)$ for an affine function $a$. Equation (3) now says

$$
 D^3\left(\tfrac c2 E^2 + a E\right)=0.
$$

The expression in parentheses equals a polynomial $Q$ of degree at most two. These steps through the polynomial hold locally, even without the bounded speed assumption.

**Which quadratic?** If $c<0$, the positive function $\lambda$ is strictly concave on every complete line, impossible by the tangent bound. If $c=0$, positivity on the whole space makes $a$ constant. Then $E$ is quadratic and its velocity is unbounded. Thus $c>0$. Now $\lambda^2=2cQ+a^2$ is quadratic, with positive definite Hessian $`2c\lambda H+2\,d\lambda\otimes d\lambda`$. Completing the square at its minimum gives

```math
 E_s(p)=e_s+w_s(p-p_s^*)+
 \sqrt{m_s^2+K_s(p-p_s^*,p-p_s^*)},\qquad m_s>0,\quad K_s>0 . \tag{4}
```

The positive minimum supplies $m_s$. If the whole graph is unavailable, a patch of an ellipsoid can also be convex with bounded velocity. If unlimited speeds are allowed, every positive quadratic kinetic energy admits the required reflections. Both global premises matter.

## 4. Why two materials share a cone

Use the order energy then momentum. Let $`C_s=(e_s,p_s^*)`$. Write the centered shell as $G_s(P-C_s,P-C_s)=m_s^2$ where $G_s(E,p)=(E-w_s(p))^2-K_s(p,p)$ in quadratic notation. It has one positive and $n$ negative directions. The defining quadratic is unique up to scale. Indeed in centered, sheared variables subtract a multiple of the equation to eliminate the time square from any quadratic that vanishes there. The remainder on the graph is an affine function times the square root plus a quadratic polynomial. Squaring would give an odd multiplicity of the strictly positive irreducible quadratic on one side and only even multiplicities on the other, unless both terms vanish. This argument works on an open patch.

A reversal in (3) is invertible. Its affine action must preserve the center, the unique critical point of the defining polynomial. Its linear part $L_v$ has a one-dimensional fixed space, containing the nonzero vector $P_s(v)-C_s$ from the center to the rest point. This line equals the span of $G_s^{-1}(1,-v)$ by taking the normal to the graph. A common $L_v$ forces these lines to agree for each material. A linear map preserving each line in an open cone is scalar. The minors expressing parallelism vanish polynomially everywhere, then a basis and its pair sums fix the scalar. The coefficient of the time square is one, so all $G_s$ coincide. This proves equality of $w_s,K_s$, with $m_s$ left free.

For a species-changing reaction let $r_s$ denote the net numbers created. Applying the common affine reversal to a balanced reaction gives $(I-L_v)\sum_s r_s C_s=0$. Two distinct common rest velocities have different fixed lines. Thus $\sum_s r_s C_s=0$. For a finite species list, if the conserved species amounts have basis $q^a$ (the null space of all reaction rows over the reals), then

$$
 C_s=\sum_a q_s^a A_a .
$$

The same null space describes the remaining freedom in (2) for a perturbation preserving the listed reaction balances. Without reactions there can be one independent offset per species. One cannot identify these amounts with electric charge from this calculation. Conversely a common shell and conserved offsets admit the reversals. On centered momenta reflect across the time direction $N=P_s(v)-C_s$ by $Y\mapsto 2N G(N,Y)/G(N,N)-Y$. This leaves the future sheet invariant, reverses its tangent at the given point and respects every specified sum.

## 5. Which condition removes a local phase difference?

Add two independent physical hypotheses. First use propagation phase $`p\,dx-E\,dt`$ in units $\hbar=1$ on a stationary leg. Second, change a frozen background by a small load. Require a **single smooth assignment** of perturbed energy and momentum to each unloaded label, common to all its collision partners, preserving every listed elastic and reactive balance through first order. The outgoing label must be fixed across different experiments. Retuning separately for each collision would invalidate the argument. This requirement can be tested by comparing momenta in several collisions without comparing phases.

By (2) the infinitesimal changes have a common linear part plus conserved shifts. Use the canonical covector $\pi=(-E,p)$, so that the same statement holds in this sign convention. Let $\bar\pi$ be centered. The common quadratic on covectors in that convention has inverse $g$ on displacements, with time sign positive. Stationarity or the group velocity condition makes the displacement on a free leg proportional to $g^{-1}\bar\pi$. The raised centered covector points to the past. Fix the positive forward parameter by

$$
 u=-g^{-1}\bar\pi,\qquad g(u,u)=m_s^2 .
$$

Indeed the gradient of the shell equation annihilates all tangent variations $`(-v\,dp,dp)`$, and the time component of $u$ is the positive square root in (4). The resulting $u$ adds at vertices because both $\pi$ and the offsets do. This derives the particular conserved tangent label used in [FourWays](FourWays.md) within this model. Its normalization uses the affine parameter, not equal elapsed time for unequal masses.

Write $\delta\pi=M\bar\pi+\sum_a q_s^a B_a$. Phase variation per parameter is

$$
 f_s(u)=(\delta\pi)(u)=\tfrac12 h(u,u)+\sum_a q_s^a B_a(u),
 \qquad h=-(Mg+(Mg)^t).
$$

An extra first-order change along the unloaded shell pairs to zero with $u$. The path variation of each straight leg is its endpoint term. These terms cancel at stationary vertices with identical exterior data by unloaded momentum conservation. We assume no further explicit differential switch phases. In any frozen comparison multiply each loaded momentum balance to first order by its unloaded vertex position and sum. All contributions telescope. Equivalently apply [the finite identity](Balances.lean) to each coordinate. Thus the coefficient linear in the size of the apparatus vanishes. Continuity at the origin, fixed labels and finitely many scaled legs then give $\Phi(d)/d\to0$. This last limit assumes the same access persists with size.

This proof requires no exact replacement of one charged leg by a neutral bundle. The [invisible proper-time offset](OnShell.md) relies on separate exact relations without a smooth common momentum assignment. The distinction is experimentally meaningful. A universal mass-shell response to a change of load can be checked by local scattering even where a closed-phase comparison has no sensitivity. A species-dependent variation in a mass ratio, for example, cannot be realized by a common linear transformation and translations of all the complete shells, since such a map preserves the ratio of their centered quadratic levels.

For an adjustable family of such shells, [the mass-ratio criterion](Drift.md) proves the corresponding converse for kinematic balances and gives a separate check with atomic clocks.

## 6. A test and its limits

**[H] Opposite kicks should pass the cubic test.** Use a basis of the measured momentum space. At each chosen base point estimate $H,T$ from even and odd differences of $E$. For two distinct axes $i,j$, eliminate $\beta_i,\beta_j$ from (3). The test is

$$
 Z_{ij}=3H_{ii}H_{jj}T_{iij}-2H_{ij}H_{jj}T_{iii}-H_{ii}^2T_{jjj}=0. \tag{5}
$$

For $n>2$ check all distinct-index entries in (3) too. Odd differences in a direction $w$ can use $[E(p+2tw)-2E(p+tw)+2E(p-tw)-E(p-2tw)]/(2t^3)$. A bound $M_5$ on the directional fifth derivative gives truncation error at most $17M_5 t^2/60$ by Taylor expansion. Independent of correlations, absolute read error at most $\eta$ per energy adds at most $3\eta/t^3$. The centered second difference has bound $M_4 t^2/12+4\eta/t^2$. Polarize to recover the components and propagate simultaneous intervals through (5), including momentum calibration errors separately. An interval excluding zero rejects the joint assumptions. One zero cannot certify them. The error costs make arbitrarily small kicks a poor substitute for calibration.

A global rival is $E(p)=\sqrt{1+p_1^2+p_2^2}+\sqrt{7/16+p_1^2}$. It is smooth, strictly convex with positive Hessian, has bounded velocity, and admits reversal at the origin. At $(3/4,0)$ it fails (5) with $i=2,j=1$. Thus even a perfect reversal in one laboratory leaves room for a different energy surface. [Reversal.py](Reversal.py) checks this loss, exact massive reversals, mixed collisions, load responses and a finite difference reading. [Balances.lean](Balances.lean) verifies algebraic steps including the triangle, cubic, contraction and quadratic completion. The differentiable and global arguments are written proofs.

**Remaining physics.** The conclusion is local massive kinematics. Position-dependent shells describe a metric and conserved offsets *if* they vary smoothly with the stated transport and phase rules. We have not derived the smooth scattering access from the positive trace law, selected a number of spatial dimensions, fixed the masses, identified light with the cone, or derived evolution equations for those fields. This test concerns kinematic balances even when scattering probabilities violate parity. The [material comparison](Measured.md) is narrower and cannot establish these premises.
