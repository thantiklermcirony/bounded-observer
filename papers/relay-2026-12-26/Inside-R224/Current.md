# Can a closed interaction turn the flow of energy?

**Daniel John Murray · The Bounded Observer · R224 · Analytical draft for independent review**

[Guide](README.md) · [Numerical checks](current.py)

Release a deformed piece of matter. Make a second copy with the same deformation and every initial field velocity reversed. The two energy currents initially cancel. **Can their sum start moving without an outside exchange?**

Within a class of classical fields, a negative answer for every preparation has a strong consequence. The spatial gradient energy must be quadratic up to a possible rotation or displacement of the internal reference as one moves through space. Every genuinely interacting set of fields has one common velocity ellipsoid. Different ellipsoids can coexist only in dynamically separate factors. The internal changes of reference must commute. We derive these restrictions from the initial acceleration of energy transport, including during interactions.

**In two or more spatial dimensions an arbitrarily small fixed total energy allowance above a constant preparation suffices for the exact implication.** This still allows very fine spatial structure and requires sensitivity to arbitrarily small changes. A bound on local energy density or resolution would change the argument.

The distinction between acceleration and drift matters. In section 7 a finite-energy rotating body has zero canonical momentum but a nonzero energy current. It passes the acceleration test. Its energy, intrinsic charge, phase and moving cost are all calculated from the same nonlinear field theory.

This is a **conditional** route. It dispenses with observer swaps, a set of preferred angular tests, a prescribed signal cone and any premise that the energy current equals momentum. It assumes a local action with a particular kinetic term and a strong requirement about how energy can move. Energy conservation alone does not imply that requirement.

## 1 · How this distinguishes the two R223 worlds

For separated stable carriers let the velocity of an energy packet be $\nabla E(p)$ and the transported energy be the same $E(p)$ as in the additive collision record. Then its integrated current is $E(p)\nabla E(p)$. All participants including emitted radiation and apparatus changes must be included when adding currents.

In the R223 product alternative take the rows $u_i$ of

```math
 U=\begin{pmatrix}1&1&1\\1&-1&-1\\-1&1&-1\\-1&-1&1\end{pmatrix}.
```

The readings are $Y_i=E+u_i\cdot p>0$, $\prod Y_i=1$. Thus $E=\sum Y_i/4$, $p=U^TY/4$ and $`v=-\sum_i u_i/Y_i\,\big/\sum_i1/Y_i`$. Put

$$
 s=\sqrt{14},\quad a=(s+\sqrt6)/2,\quad b=(s-\sqrt6)/2,
 \quad c=(s+\sqrt{10})/2 .
$$

Compare the pairs

```math
 \begin{aligned}
 &(a,a,a,a^{-3}),\quad(b,b,b,b^{-3}),\\
 &(c,c,1/c,1/c),\quad(1/c,1/c,c,c).
 \end{aligned}
```

Both totals equal $(s,s,s,s)$ since $ab=2$, $a^3+b^3=8s$ and $c+1/c=s$. They have equal energy and zero total momentum. Their currents from the displayed formula are respectively

```math
 -\frac{150\sqrt{14}}{301}\,u_4,\qquad 0 .
```

Hence a single **elastic** change between these particular pairs would fail the current test. This is a kinematically allowed comparison. The R223 product shell alone does not promise a nonzero rate for that change. The next sections put interactions into the test directly.

## 2 · A field experiment with no momentum calibration

Use a periodic spatial cell in $d\ge1$ affine dimensions, fixed volume coordinates, a common time and a smooth field $\phi$ with values in a connected, complete, simply connected finite-dimensional Riemannian manifold $(M,g)$. The positive metric $g$ acts on **field labels**, with no spatial metric supplied. Put $u=\partial_t\phi$, $k_i=\partial_i\phi$. Let

$$
 \mathcal L=\tfrac12 g(u,u)-V(\phi,k),\qquad
 e=\tfrac12 g(u,u)+V(\phi,k).
 \tag{1}
$$

Assume $V$ smooth for all spatial derivatives and bounded below by a fixed constant. At zero gradient assume positive rank-one stiffness,

```math
 D_k^2V(\phi,0)[(\xi_i w)_i,(\xi_i w)_i]>0
 \qquad(\xi\ne0,\ w\ne0).
```

This leaves arbitrary spatial anisotropy, field dependence, gradient nonlinearities and terms odd in spatial derivatives. The kinetic form is restrictive. It chooses a lab time with no velocity-gradient mixing. We assume smooth local evolution on the tested data. We first use all smooth periodic initial profiles and velocities, or a dense set adequate for the identities below. Section 4 gives the stronger bounded-energy version. No large-time regularity is used.

Define field vectors $X_i$ by $g(X_i,w)=D_{k_i}V[w]$. Write $\nabla$ for the Levi-Civita connection of $g$ and $\nabla_\phi V$ for the field derivative holding the gradients parallel. Variation and the product rule give

```math
 \nabla_tu=\sum_i\nabla_iX_i-\nabla_\phi V,\qquad
 \partial_t e+\sum_i\partial_i j_i=0,\qquad
 j_i=-g(u,X_i),\qquad J_i=\int j_i\,dx .
 \tag{2}
```

These are the canonical currents for the specified density. An integrated flux can be measured by summing transfers across parallel sections of the cell. This counts crossings at the seam. On a nonperiodic region without boundary terms $J_i$ is the derivative of $`\int x_i e\,dx`$. Energy density improvements or extra unobserved currents can change the test.

**Input.** Independently evolve the preparations $(\phi,u)$ and $(\phi,-u)$ and require

```math
 \left.\frac d{dt}\right|_{0}
 \big[J_i(t;\phi,u)+J_i(t;\phi,-u)\big]=0
 \qquad\text{for every preparation and every }i .
 \tag{3}
```

Time reversal makes $J_i$ odd and its time derivative even under reversal of initial velocities. Thus on all data (3) is equivalent to conservation of the total energy current through arbitrary smooth evolution. Equivalently one can test the absence of an initial quadratic term in the sum of integrated transfers. The premise is exact for each preparation. For a distribution of data with full support in a topology controlling the current slope, a zero **mean squared** slope is equivalent by continuity and positivity.

**Result.** In this class (3) holds exactly for the following local form, with compatible globally defined factors and symmetries as derived below. The field metric splits into orthogonal local product factors. Label the distinct propagation forms by $s$. In product coordinates the density is a sum of

```math
 \mathcal L_s=
 \tfrac12|u_s|_{g_s}^2
 -\tfrac12\sum_{ij}G_s^{ij}
 \langle k_{s,i}+C_{s,i},k_{s,j}+C_{s,j}\rangle_{g_s}
 -U_s(\phi_s).
 \tag{4}
```

Each $G_s$ is a constant positive definite spatial form on covectors. The $C_{s,i}$ are commuting infinitesimal isometries of the field metric of that factor, preserving $U_s$. In a spatial chart one can remove them by using the internal frame transported by these same isometries. The resulting action is the ordinary nonlinear sigma model with potential and one constant Lorentzian kinetic form per factor. On a torus the transported frame may change by a fixed internal isometry after a lap.

Thus if the material cannot be split into two noninteracting orthogonal factors in this sense, there is one $G$. A sufficient mixing condition is that no nontrivial parallel orthogonal projector commute everywhere with the raised field Hessian of $W(\phi)=V(\phi,0)$. The proof explains this condition, and also covers reducible matter. The theorem does not fix the number of fields, their potential or their target geometry.

## 3 · Why all higher spatial gradient powers drop out

Let $`\mathcal V[\phi]=\int V(\phi,k)\,dx`$. Its first variation is denoted by $\delta\mathcal V[Y]$. At the initial instant (2) gives

```math
 \dot J_i=\delta\mathcal V[X_i]-\int g(u,\mathcal D_i u)\,dx,\qquad
 \mathcal D_i u=\nabla^{\rm hor}_u X_i+
            \sum_j M_{ij}\nabla_j u,\qquad M_{ij}=D_{k_j}X_i .
 \tag{5}
```

The horizontal field derivative in this expression holds $k$ parallel. The other terms use $\nabla_t k_j=\nabla_j u$. Testing first zero and then arbitrary velocities separates the conditions

```math
 \delta\mathcal V[X_i]=0,\qquad \mathcal D_i^*=-\mathcal D_i
 \tag{6}
```

where the second is formal skew-adjointness on spatially integrated tangent vectors, by polarisation. It is a stringent restriction on a current generated by the actual gradient energy.

Fix $i$. Put $`L_i u=\nabla^{\rm hor}_u X_i`$. Comparing coefficients in the formal adjoint gives

```math
 M_{ij}=M_{ij}^*,\qquad L_i+L_i^*=\sum_j\nabla_j M_{ij}.
 \tag{7}
```

These pointwise statements follow by local test sections. At any point the first derivatives of the field and the symmetric covariant second derivatives can be specified independently by a smooth profile in a small chart. The left side of the second equation involves only first derivatives. Its right side contains the symmetric second derivatives with coefficients forcing

$$
 D_{k_h} M_{ij}[c]+D_{k_j} M_{ih}[c]=0
$$

for every tangent vector $c$. For fixed $j,h$, the tensor $g(a,(D_{k_h}M_{ij}[c])b)$ is symmetric in $a,b$ by the first part of (7). It is antisymmetric in $b,c$ by the last identity and equality of the mixed derivatives of $X_i$. These two symmetries force zero by cycling the transpositions. Hence $M_{ij}$ does not depend on $k$. Integrating once gives

```math
 X_i=B_i+\sum_j A_{ij}k_j,\qquad A_{ij}^*=A_{ij}=A_{ji},
```

where the spatial symmetry follows from the mixed derivatives of $V$.

The constant term of (7) makes $B_i$ a Killing field, so $R_i w=\nabla_w B_i$ is skew-adjoint. The terms linear in $k_j$ make each $A=A_{ij}$ parallel. Indeed for $T(a,b,c)=g((\nabla_a A)b,c)$ they read

$$
 T(a,b,c)+T(c,b,a)=T(b,a,c).
$$

Symmetry in the last two arguments and the equation with $a,b$ exchanged imply $T(c,a,b)=0$. Consequently

$$
 V=W+\sum_i g(B_i,k_i)+\tfrac12\sum_{ij}g(k_i,A_{ij}k_j).
 \tag{8}
$$

No assertion about the high-frequency cone or a particular background was used. The argument concerns the chosen local energy. A divergence in $V$ can leave the field equation unchanged while altering the canonical flux.

## 4 · Why distinct propagation forms must separate

It remains to impose the first half of (6). From (8) its exact expression is

$$
 0=\int\left\langle
 \nabla W-2\sum_j R_j k_j-\sum_{jl}A_{jl}\nabla_j k_l,\
 B_i+\sum_h A_{ih}k_h
 \right\rangle dx .
 \tag{9}
$$

For example varying $\int g(B_j,k_j)$ gives the two equal terms $-R_j k_j$ by skew-adjointness and integration by parts. The four spatial derivative orders in (9) vanish separately. On a periodic cell replace $\phi(x)$ by $\phi(mx)$ for all positive integers $m$. Each order has its own power of $m$ and the averaged integral is unchanged apart from that power.

**Three derivatives.** At a constant field value take a small oscillation with leading tangent profile $a\cos(\xi\cdot x)+b\sin(\xi\cdot x)$. Write

$$
 A(\xi)=\sum_{jl}A_{jl}\xi_j\xi_l,\qquad
 A_i(\xi)=\sum_h A_{ih}\xi_h .
$$

At second order in amplitude the three-derivative part is proportional to
$\langle A(\xi)a,A_i(\xi)b\rangle-\langle A(\xi)b,A_i(\xi)a\rangle$.
Thus $[A(\xi),A_i(\xi)]=0$. Initially $\xi$ lies in the reciprocal grid. A polynomial vanishing there vanishes everywhere, by applying the univariate assertion one variable at a time. In particular $A(\xi)$ commutes with every directional derivative of itself. Along $\xi+t\eta$ write the quadratic matrix as $D+tF+t^2H$. The linear coefficient of its commutator with its derivative is $2[D,H]$. Hence $[A(\xi),A(\eta)]=0$ for every pair. Polarisation gives pairwise commutation of **all** $A_{ij}$.

These self-adjoint parallel maps therefore have simultaneous orthogonal eigenspaces, forming parallel bundles on the connected target. Their eigenvalue lists $G_s^{ij}$ are constant by parallel transport. Group identical lists together. Each $G_s$ is positive definite by rank-one stiffness. Denote the associated parallel projectors by $\Pi_s$.

**Two derivatives.** Integrating the term with $B_i$ and a second derivative by parts, the second-order-in-amplitude test with a single cosine now gives

$$
 [A(\xi),R_i]-2[A_i(\xi),R(\xi)]=0,\qquad R(\xi)=\sum_j\xi_j R_j .
$$

Indeed the quadratic form tested on $a$ is $\langle A(\xi)a,R_i a\rangle-2\langle A_i(\xi)a,R(\xi)a\rangle$. Multiply the equation by $\xi_i$ and sum. Then $[A(\xi),R(\xi)]=0$. For a dense open set of $\xi$, distinct quadratic forms $G_s$ give distinct numbers. On that set $R(\xi)$ preserves every block. By linearity each $R_i$ does so everywhere.

**One derivative.** After dropping the derivative of a scalar the one-derivative term integrates the one-forms

$$
 \eta_{ij}=dW\circ A_{ij}+[B_i,B_j]^\flat,\qquad
 [B_i,B_j]=R_j B_i-R_i B_j .
$$

Here $\flat$ lowers the field index with $g$. In fact $2R_jB_i=[B_i,B_j]-\nabla\langle B_i,B_j\rangle$. Use profiles depending on just $x_j$. Their closed-loop integrals force each $\eta_{ij}$ to be closed. The symmetric and antisymmetric parts in $i,j$ are therefore separately closed. The first gives $`[\mathrm{Hess}_g W,A_{ij}]=0`$ using parallelism, with one Hessian index raised. The second implies $T=[B_i,B_j]$ is parallel. Its covariant derivative is symmetric by closedness and skew because a bracket of Killing fields is Killing.

**No derivatives.** A constant profile gives $B_i W=0$. Thus also $T W=0$.

### Why a uniform lower bound matters

The parallel brackets in fact vanish. Along a complete integral line of $T$ the potential $W$ is constant. Minimise (8) in the gradients. In each block $A_{ij}$ acts as $G_s^{ij}I$, so the lower bound on $V$ gives

```math
 \sum_s\sum_{ij}(G_s^{-1})_{ij}\,
    g(\Pi_s B_i,\Pi_s B_j)\le 2(W-\inf V).
```

Each $B_i$ is bounded on that line. It is a geodesic since $T$ is parallel. The restriction of a Killing field to a geodesic obeys the Jacobi equation, by varying the geodesic through its isometric flow. Here the curvature term $\mathcal R(B_i,T)T$ vanishes because the last vector is parallel. Hence each $B_i$ is affine under parallel transport along the full line and bounded there, so $R_i T=0$. Skew-adjointness gives

$$
 |T|^2=\langle T,R_jB_i-R_i B_j\rangle=0 .
$$

Completeness of the target and a density bound for arbitrary gradients enter this step. A calculation on a small field chart alone has only established parallel brackets.

### Recovering the dynamics

The parallel orthogonal splitting gives local product coordinates. For clarity, any sum of these bundles is integrable because the connection has zero torsion and preserves each bundle. Take local coordinates constant on the leaves of the complement of each factor and combine them. Their differentials have full rank. Mixed coordinate vector fields commute, so each mixed covariant derivative belongs to both corresponding factors and vanishes. Metric compatibility makes each metric block depend only on its own coordinates.

The de Rham decomposition theorem makes this parallel orthogonal splitting a global product under the stated completeness and simple connectivity hypotheses. The local splitting already suffices for the propagation test. The Hessian result now says $W$ is locally a sum of single-factor potentials. Globally the one-forms $dW\circ\Pi_s$ are closed and hence exact by simple connectivity. Write their primitives as $W_s$. Each $B_{s,i}=\Pi_s B_i$ is a Killing field of its factor since the $R_i$ preserve all blocks. It depends only on that factor. The brackets vanish separately. Also $B_{s,i} W_s=0$. In fact their sum over $s$ vanishes and the summands depend on separate coordinates, so each is constant. A nonzero constant would make $W$ unbounded below along a complete $B_{s,i}$ orbit. These orbits are complete since the speed of a Killing flow along its own trajectory is constant on a complete target.

Put

```math
 C_{s,j}=\sum_i(G_s^{-1})_{ji}B_{s,i},\qquad
 U_s=W_s-\tfrac12\sum_{ij}G_s^{ij}g(C_{s,i},C_{s,j}).
```

The $C_{s,j}$ commute and preserve $U_s$. Completing the square gives (4). Use the field frame $\Phi_s(x,t)=\exp(\sum_j x_j C_{s,j})\phi_s(x,t)$ where exp denotes the commuting isometric flows. Its spatial derivatives are the transported $k_{s,j}+C_{s,j}$, and its time derivative is the transported $u_s$. In this frame the action is

$$
 \tfrac12|\partial_t\Phi_s|^2-
 \tfrac12\sum_{ij}G_s^{ij}\langle\partial_i\Phi_s,\partial_j\Phi_s\rangle-U_s(\Phi_s).
$$

Conversely this action has a conserved translation momentum for each factor. Its local momentum fluxes are periodic even with the twisted boundary, since the boundary maps are constant isometries preserving $U_s$. In the original frame this gives

```math
 J_i=\sum_s \sum_j G_s^{ij}(P_{s,j}-Q_{s,j}),\quad
 P_{s,j}=-\int g(u_s,k_{s,j})\,dx,\quad
 Q_{s,j}=\int g(u_s,C_{s,j})\,dx .
 \tag{10}
```

The difference in parentheses is the ordinary translation momentum of the transported field. Each $Q_{s,j}$ is conserved as well by the internal isometry. This proves (3). In the transported frame each factor has the spacetime form $dt^2-dx^TG_s^{-1}dx$, including the propagation of small disturbances on arbitrary smooth backgrounds. A spacetime symmetry of the local equation need not preserve the global boundary conditions of a finite cell.

### The stronger result with one fixed energy allowance

Let $d\ge2$. Choose any constant field $y_0$ and any $\epsilon>0$. It suffices to require smooth short-time experiments and (3) only on smooth periodic initial data with

```math
 \int \big(\tfrac12|u|^2+V(\phi,k)\big)\,dx
 <\mathrm{Vol}\,W(y_0)+\epsilon .
```

The conclusion still holds globally on the connected target for all finite gradients. Here is why the allowance can be fixed **before** choosing the material and its gradients.

**First obtain the kinetic restriction wherever the field can be placed.** Call a value $y$ accessible if a smooth zero-velocity profile strictly below the cap is identically $y$ on a small ball. This set contains $y_0$ and is open, since a small field change inside a fixed plateau costs arbitrarily little by continuity. At any strictly sub-budget configuration the velocity in (5) can be any test section multiplied by a sufficiently small scalar. The quadratic identity is homogeneous in this scalar. Thus the second part of (6) and (7) are available there.

Inside a plateau at $y$, arbitrary prescribed finite first and symmetric second derivatives at its centre can be installed at arbitrarily small additional energy. Use a quadratic Taylor polynomial in normal coordinates cut off at radius $\rho$ about the centre. Its value change is $O(\rho)$ and its first derivatives stay bounded for these fixed jets, including through the cutoff. Smoothness of $V$ gives cost $O(\rho^d)$. The first-derivative bound here can depend on the prescribed jets. No growth bound on $V$ at untested large gradients was used. The proof of section 3 now gives (8) on the accessible set for **all** gradients.

**Extend accessibility before doing the remaining tests.** Follow a smooth finite path $\gamma$ from $y_0$ towards any desired field value. Suppose there is a first inaccessible parameter. Along the path up to that point the just-proved quadratic formula bounds $|V|$ by $C(1+|k|^2)$ in any fixed spatial chart and field metric. The coefficients on the path are bounded since they are the first two gradient derivatives of $V$ at zero and $W$, smooth also at the endpoint. The formula extends to that endpoint by continuity at each fixed gradient.

Rescale this segment of $\gamma$ to $[0,1]$. Insert it radially into a small ball of outer radius $R$ in the constant preparation, using a profile $\phi(x)=\gamma(\chi(r))$, $r=|x|$, equal to the endpoint on a smaller ball. The energy change is bounded above by a constant times

```math
 R^d+\int_0^R|\chi'(r)|^2r^{d-1}\,dr .
```

For $d>2$ use a fixed smooth cutoff scaled to radius $R$, giving $O(R^{d-2})$ for the integral. In $d=2$ take $\chi(r)=h(\log(R/r)/L)$ with $h$ smooth, zero up to zero and one from one onwards. The integral is $\int_0^1|h'|^2/L$ and the inner radius is $R e^{-L}$. Choose $R$ small and then $L$ large. In either case the proposed first inaccessible point has a plateau strictly below the budget, a contradiction. The spatial norm used for constructing these test functions is an arbitrary coordinate norm.

**Finally isolate the four orders in (9) locally.** Arbitrarily repeated profiles on the full cell could violate the cap. Instead fix a plateau at any $y$, a smooth compactly supported tangent profile $w$ on $\mathbb R^d$, and insert $\exp_y(\lambda w((x-x_0)/\rho))$ inside it. Here $\exp_y$ is the field metric's exponential map. Formula (8) bounds the extra cost by

$$
 C_w(\rho^d+|\lambda|\rho^{d-1}+\lambda^2\rho^{d-2}).
$$

For small fixed $|\lambda|$ and all sufficiently small $\rho$ these zero-velocity profiles remain below the cap. Subtract (9) for the unaltered plateau. Changing variables gives exactly four powers $\rho^{d-r}$ for derivative orders $r=0,1,2,3$, with coefficients independent of $\rho$. Their separate vanishing therefore holds on each compact insertion.

For order zero, differentiate in $\lambda$ at zero to obtain $d(B_iW)=0$ at $y$ by arbitrary test profiles. Its constant value on the target must be zero by completeness of the Killing trajectories and the lower bound on $W$. For orders one through three take the coefficient of $\lambda^2$. It is a constant-coefficient quadratic integral in $w$ and its derivatives. The plane-wave tests above apply by cutting the oscillations off on cubes growing to infinity in the rescaled variable. A fixed-width smooth transition with bounded derivatives contributes at most surface order, and the interior average tends to the periodic average. Each cube can use its own small $\lambda$ and $\rho$. For order one, the coefficient is the integral of $(\partial_a\eta_{ij,b})(y)w^a\partial_j w^b$ in field coordinates, summed over indices. A sine and cosine along $x_j$ isolate the antisymmetric derivative of $\eta_{ij}$ on any two field vectors. This proves the closedness used above. Orders two and three give exactly the two commutator tests. All subsequent steps are unchanged.

The small budget does not give an inexpensive experimental certification. In two dimensions the useful central region can be exponentially narrow. The proof assumes derivative access, arbitrarily small plateaux and no unobserved regulator. It concerns an energy cap on the fields at launch, with no budget for apparatus construction or sampling noise.

**The dimension threshold is sharp in the smooth class.** On a circle of length $L$ take one real field with

$$
 V(\phi,k)=\tfrac12\phi^2+\tfrac12[1+\chi(\phi)]k^2,
$$

where $\chi$ is a smooth nonnegative function vanishing on $(-\infty,K]$ and strictly increasing above $K$. At total energy below $\epsilon$,

```math
 \|\phi\|_\infty\le (L^{-1/2}+\sqrt L)\sqrt{2\epsilon}
```

by starting at a point no higher in magnitude than the root mean square and integrating the derivative once. Choose $K$ above this bound. Every accessible release sees the same ordinary linear massive field and passes (3). Beyond that range the coefficient $1+\chi$ is not parallel in the flat field metric. More explicitly the velocity-dependent contribution in (5) equals $`-\tfrac12\int\chi'(\phi)\phi_x u^2\,dx`$. It can be detected by choosing $u$ supported on the rising side of a profile crossing the threshold. Thus in one dimension the same energy restriction can conceal a different law entirely.

## 5 · Returning to particles and collision records

There is a shorter deduction if only separated particles are modelled. It identifies what is needed to infer a law from scattering **without** assuming observer comparisons. Suppose total current before and after a closed collision agrees, all energy travels in the measured packets, and there are no uncounted long-lived currents. Assume each band $E>0$ on $\mathbb R^d$ is $C^3$ with positive Hessian, $d\ge2$, and that the available elastic channels of each species are dense on the local equal-total fibres as in R223 Exchange. Each component $h$ of $E\nabla E$ is then a smooth collision invariant.

For completeness, at two nearby distinct momenta $p,q$ vary them by $w,-w$ with $(\nabla E(p)-\nabla E(q))\cdot w=0$. The equal-total surface is regular there. Hence $\nabla h(p)-\nabla h(q)$ is parallel to $\nabla E(p)-\nabla E(q)$. In the open velocity chart the derivative of $\nabla h$ sends every vector into its own span, so it is scalar. Commuting mixed derivatives makes that scalar constant in dimension at least two. Integrate and agree on overlaps. The vector of currents therefore satisfies

$$
 \tfrac12\nabla(E^2)=E\nabla E=Gp+bE+c .
$$

Its derivative is symmetric, so $G-G^T+bv^T-vb^T=0$ over an open set of $v$. Subtract at two velocities to get $b=0$ and $G=G^T$. Since $G=E D^2E+vv^T>0$, completing the square gives

```math
 E(p)=\sqrt{m^2+(p-p_*)^TG(p-p_*)},\qquad m>0.
```

In this argument energy and velocity are read in the specific lab where the current test holds. A tilted law in a different time convention need not pass the same unmodified current test.

For distinct species a mixed elastic transfer of momentum $h$ forces $(G_i-G_j)h=0$. Spanning transfers along a connected set of links therefore give common $G$. All other reactions then require the shifts $`p_{*,i}`$ to add equally on the two sides. They can label genuinely conserved charges. If the number-change vectors span the species space every shift is zero. Thus even an unequal-count comparison is unnecessary for the square root, though count information can fix its origin. This argument does not make a kinematically possible reaction occur.

The ground-state condition in [Matter](Matter.md) provides a separate way to calibrate these shifts. Here the attained velocities fill $v^TG^{-1}v<1$. For a shifted band the minimum of $E(q)-v\cdot q$ is

```math
 m\sqrt{1-v^TG^{-1}v}-v\cdot p_* .
```

If this must be nonnegative for every attained velocity, take $v$ towards a boundary point pairing positively with $`p_*`$. This rules out every nonzero shift. The condition uses the specified translation generator. Replacing it by a translation combined with an internal rotation changes the question for charged matter.

Equation (10) supplies the current condition through genuine interactions in the field class, whenever its separated scattering states admit this packet interpretation. It avoids needing a dense collision table for the field conclusion itself. R137 showed how testing mean drift in every input of a complete finite collision block can enforce equality channel by channel. Here the new dynamical step is the restriction on the local interaction during the encounter.

## 6 · Ways to make it fail

### A finite release test for interacting species

Take real fields $f_s$ with spatial energies $\tfrac12(\nabla f_s)^TG_s\nabla f_s$, arbitrary separate potentials and mixed terms $\lambda_{sr} f_s^2 f_r^2/2$. Choose one edge with $\lambda_{sr}\ne0$, set other fields to zero, and release at zero field velocity from

$$
 f_s=1+a\cos(\xi\cdot x),\qquad
 f_r=1+b\sin(\xi\cdot x)
$$

on a $2\pi$ periodic cell, $\xi$ a nonzero integer covector. Formula (5) gives the vector of slopes per volume

$$
 \frac{\dot J}{\mathrm{Vol}}=-\lambda_{sr}ab(G_s-G_r)\xi .
 \tag{11}
$$

Indeed the separate gradient and potential terms integrate to zero by translation. The two mixed terms have opposite integrated derivatives and the average of $(1+a\cos\theta)(1+b\sin\theta)^2(-a\sin\theta)$ is $-ab$. For known nonzero coupling and amplitudes the slope reads a whole column combination of the difference. A basis of $d$ profiles on each edge of a spanning tree suffices. For two fields, nonspanning offsets admit a rank-one difference annihilating all tested covectors. This count concerns these release experiments within the specified quartic class. No high-speed observer or collision coverage is required.

### Motion matters

On a circle set $V(k)=k^2/2+\eta k^4/4$ with $\eta>0$. Every zero-velocity release has zero slope because $`\int X\,\partial_x X=0`$. With $\phi=\sin x$, $u=\cos x+\sin x$, the second part of (5) contributes $`3\eta\langle u^2 k\,\partial_x k\rangle=-3\eta/4`$ per unit length. Reversing $u$ leaves this unchanged. Static tests alone can miss a forbidden nonlinearity.

### Even equal fronts need not suffice

For a three-component real field in two spatial dimensions set

$$
 V=\tfrac12|\phi_x+e_1\times\phi|^2+
   \tfrac12|\phi_y+e_2\times\phi|^2+
   \tfrac12|\phi|^2+\tfrac18|\phi|^4 .
$$

The principal wave speeds all equal one. The two internal rotations do not commute. Release $\phi=(\cos y,\sin y,0)$ at rest. The third component of its acceleration is $2\sin y$ and $X_x=(0,0,\sin y)$, giving $\dot J_x/\mathrm{Vol}=-1$. This is a transverse response even though there is no initial $x$ dependence. The current test constrains more than the principal symbol.

## 7 · A finite-energy clock in the surviving class

For an explicit material example take a unit sphere as the field target, two spatial dimensions and $G=I$ in units chosen after the form is known. Write $T(\phi)=e_3\times\phi$, take $C_j=b_jT$ for a constant covector $b$, and $U=\omega^2|T|^2/2$ with $\omega>0$. In the transported frame $n=R_{b\cdot x}\phi$, where $R$ is a rotation about axis three, this is the classical spinning sigma-model lump. The underlying construction and rest energy bound are known. See [Leese, *Q lumps and their interactions*](https://inspirehep.net/literature/314946) and [Abraham, *Non-linear sigma models and their Q-lump solutions*](https://files.dragonfly.co.nz/publications/pdf/Abraham_1992_q-lump.pdf). We spell out the moving bound to track which momentum and which rate the original field measures.

Use the plane with a fixed pole at infinity and sufficient decay for the boundary integrations below. Let

$$
 Q=\int n_t\cdot T(n),\qquad
 K_j=-\int n_t\cdot\partial_j n=P_j-b_j Q=J_j,\qquad
 N=\frac1{4\pi}\int n\cdot(n_x\times n_y).
$$

All plane integrals use $`dx\,dy`$. Take $N>0$, $Q>0$. Rotate spatial axes so the test velocity is $(v,0)$, $|v|<1$, and set $\tau=\sqrt{1-v^2}$. The exact identity for total energy $E$ is

$$
 E-vK_x-\omega\tau Q=
 \tfrac12\int\left(
 |n_t+v n_x-\omega\tau T|^2+
 |\tau n_x+\omega vT|^2+|n_y|^2\right).
$$

The last two squares bound the oriented area integral $\int n\cdot[(\tau n_x+\omega v T)\times n_y]$ from below. The extra term integrates to zero as $\omega v\int\partial_y n_3$. Thus $E\ge vK_x+\tau(4\pi N+\omega Q)$. Optimise over direction and speed to get the full lower bound, including the shift in the original spatial reading,

$$
 \boxed{E^2\ge |P-bQ|^2+(4\pi N+\omega Q)^2.}
 \tag{12}
$$

It is attained for $N=2$. In polar coordinates let $F(r)=2\arctan((r/R)^2)$ with radius parameter $R>0$ and set

```math
 n_0=(\sin F\cos 2\theta,\ \sin F\sin 2\theta,\ \cos F),\qquad
 n(x,y,t)=R_{\omega(t-vx)/\tau}\,
          n_0((x-vt)/\tau,y).
```

The identity $F'=2\sin F/r$ gives the positively oriented conformal map and degree two by direct integration. It minimises the rest gradient energy $8\pi$ by the same area inequality, hence is harmonic. The rotation at rest solves the field equation because its covariant acceleration is $-\omega^2\nabla |T|^2/2$. The displayed change of variables preserves the kinetic form in the transported frame. Alternatively it makes the first square zero and the last two vectors the rotated conformal derivatives. The field falls towards a pole with transverse components of order $r^{-2}$, sufficient for finite energy and first moment.

The charge is $Q=\omega\pi^2R^2$. Indeed $\int |T(n_0)|^2=\pi^2R^2$ by the radial integral, and the mixed integral of $T(n_0)\cdot\partial_x n_0$ vanishes by angular integration. The moving Jacobian cancels the inverse $\tau$ in the time derivative. With $M=8\pi+\omega Q$, the saturating solutions have $E=M/\tau$, $K_x=vE$, $K_y=0$. Every such state minimises energy at its specified $N,Q,P$ by (12). This is a variational statement, without a claim of long-time stability under perturbations.

A marker following a nonpolar flank at fixed $(x-vt)/\tau,y$ sees the original internal angle advance at

$$
 \omega\sqrt{1-v^2}-b_x v.
$$

There is an independent way to predict this reading from the constrained energy. The positive radius $R$ covers all $Q>0$ and the velocity covers all $P-bQ$ at fixed charge. Hence in this family (12) gives the exact minimum throughout that range. Differentiation at fixed degree gives

```math
 \nabla_P E_{\min}=v,\qquad
 \left.\frac{\partial E_{\min}}{\partial Q}\right|_P
 =\omega\sqrt{1-|v|^2}-b\cdot v .
```

In this vector notation the two derivatives predict the velocity of the body and the phase rate at its moving marker. A spatial phase calibration removes the last term in the rate. It also cancels on averaging measurements at opposite velocities. The same $b$ shifts the translation momentum in (12). In [the calculation](current.py), $R=1.3$, $\omega=0.7$, $b_x=-0.75M/Q$ and $b_y=0$. At $v=0.6$ the canonical momentum is zero while the energy current is approximately $24.97932$ and the calibrated rate is $0.56$. At rest the current is zero and canonical momentum is nonzero. Thus the acceleration premise permits an effect excluded by setting the zero-momentum drift to zero from the outset.

## 8 · What remains to be explained

R173–174 tested zero **drift** of a balance density on zero-momentum data. The present test fixes the physical energy density and asks for zero **acceleration** of its motion. R212 used matching directional bounds on every background. R213 used the amplification of pulses on a specified wave model. R215–217 tested the persistence and access costs of moving records. None of those comparisons can be silently substituted for (3).

The new obstacle is explicit. A closed, translation-invariant material with positive energy and interacting components can deflect its own energy flow. Equation (11) even gives the initial amount. A successful observer could in principle measure that deflection. Why every admissible preparation should give zero remains an independent physical question. The demonstration does not derive the kinetic ansatz, exclude hidden sectors or impose one law across completely independent matter. It does not extend automatically to constrained gauge fields, general velocity nonlinearities or quantum dynamics.

Run [current.py](current.py) with Python and NumPy. It verifies the elastic alternate pair, evaluates three release experiments directly from the equations, and checks the gradient cost of a smooth two-dimensional plateau. It integrates the spinning field's energy, charge, momentum, current and degree at three speeds and checks the frequency by differentiating the minimum energy numerically. These checks use generated profiles and numerical quadrature. They are separate from the analytical classification and supply no empirical observations.
