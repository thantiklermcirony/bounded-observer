# Can the waves that measure the geometry also source it?

**Daniel John Murray · The Bounded Observer · R227 · Analytical draft for independent review**

[Guide](README.md) · [Prior wave equations](Scale.md) · [Prior counted stream](Carrier.md) · [Independent initial-slice calculation](probes.py)

Measuring a wave equation requires several independent readings. Preparing a different wave can change the very spacetime whose equation we wanted. Can all the readings belong to one physical solution?

**Yes in a specific classical model.** Use two species with five real scalar components each. They all carry stress. The direction of the five readings in either species supplies four local event labels despite an unknown gain. The same five readings determine its scalar equation. An explicitly prepared variation of the wave energy then excludes every nonconstant change of ruler compatible with the two equations and the gravitational source model. Even the competing description's single perfect fluid can change its density, pressure and velocity. This test needs no shared particle count.

**With nine more components the records also determine the cone.** Section 5 gives one solution with 19 real fields in two species whose readings locally supply event labels, the principal form of the equations and a unique metric up to one constant unit. The common metric equation and its matter model are inputs. Its numerical coefficients and the reference metric need not be supplied in the data.

For just **two real scalar fields** we give a different result. Five separate preparations have exact constraint-satisfying initial data and share one limiting background. Their measured first responses recover both equations there. The normalized finite-amplitude bias is quadratic in amplitude under the stated registration conditions. The separate preparations cannot in general be treated as one geometry at a fixed nonzero amplitude.

This is a conditional existence and identifiability result. The assumed matter content, Einstein equation and local access to the fields are substantial inputs. No probe is assumed to be weightless. No detector or source-building mechanism is derived here.

## 1 · Matter model and observations

Use signature $(+---)$ and the curvature convention of [Scale](Scale.md). The real components of $\Phi_i$ have a common mass square $m_i^2$ and constant curvature coefficient $\xi_i$ in each species. A dot between field vectors denotes the ordinary inner product over components. Put

```math
 \begin{aligned}
 (\Box_g+m_i^2+\xi_i R)\Phi_i&=0,\qquad b_i=\xi_i+\tfrac16,\\
 \mathcal F&=1+\kappa\sum_i\xi_i|\Phi_i|^2,\\
 T^0_{ab}&=\sum_i\left[
  \partial_a\Phi_i\cdot\partial_b\Phi_i
  -\tfrac12 g_{ab}\big(|d\Phi_i|_g^2-m_i^2|\Phi_i|^2\big)\right],\\
 \mathcal F G_{ab}+\Lambda g_{ab}
 &=\kappa(T^0_{ab}+T^{\rm fluid}_{ab})
   +(\nabla_a\nabla_b-g_{ab}\Box_g)\mathcal F .
 \tag{1}
 \end{aligned}
```

Here $`|d\Phi_i|_g^2=g^{ab}\partial_a\Phi_i\cdot\partial_b\Phi_i`$. Our actual solution has dust $T^{\rm fluid}=\rho U^\flat\otimes U^\flat$, $g(U,U)=1$, $\nabla_U U=0$, $\nabla_a(\rho U^a)=0$. An alternative may instead use any one perfect fluid with $T^{\rm fluid}=(\rho+p)U^\flat\otimes U^\flat-pg$.

The two curvature terms in the source matter. With these signs the scalar equations imply $\kappa\nabla^a T^0_{ab}=-R\partial_b\mathcal F/2$. The divergence of the last term in (1) is $`\mathrm{Ric}_{ba}\nabla^a\mathcal F`$. Their sum is precisely $G_{ab}\nabla^a\mathcal F$. This proves constraint compatibility with separate fluid conservation. We impose no pointwise energy condition on arbitrary nonminimal fields. See [Fewster and Osterbrink on this limitation](https://arxiv.org/abs/gr-qc/0606009). We also give an example with ordinary minimally coupled positive-energy scalars.

Initially assume signal directions give the conformal class on an open region. Section 5 removes this measurement assumption. The instruments report $u_i=a_i(x)\Phi_i$ component by component. Each species has its own unknown smooth nowhere-zero gain, common to its components. The internal axes can be changed by a **constant orthogonal matrix**. Spatially varying unknown rotations, unrelated gains for every component, hidden extra sources and unknown nonlinear readout are outside this identification. We need field values and derivatives on the region. With the conformal class supplied, identifying the complete wave coefficients uses second derivatives and forming their gain-independent combinations uses one further derivative.

### What five components buy

Fix a representative $h$ and let $g=s h$. Write the normalized equation of a measured component $u$ as

$$
 \Box_h u+2 B^a\partial_a u+C u=0 .
$$

At each event form a matrix with one row $(u,\partial_tu,\partial_xu,\partial_yu,\partial_zu)$ per component. Full rank determines $(C,2B^a)$ by solving against $-\Box_h u$. Five is the minimum for this **pointwise unconstrained linear solve**. By [the gain calculation](Scale.md),

$$
 B^\flat=d\log|\sqrt{s}/a_i|,\qquad
 V_i=C-\nabla_a B^a-h_{ab}B^a B^b+R_h/6
      =m_i^2 s+b_i sR_{sh}.
 \tag{2}
$$

In particular full rank is unaffected by the gain. The matrix with columns consisting of the vector $u$ and its four derivatives has determinant multiplied by $a_i^5$ relative to that of $\Phi_i$. The same condition says the four derivatives of $u/|u|$ have rank four. They are the projections of the derivative columns off the first column, divided by $|u|$. Thus this direction on the unit four-sphere gives local coordinates, up to the fixed axes and gain sign. Arbitrary chart relabellings change the derivative basis without changing rank. These labels compare coincident records. Receiving all the records and resolving the cone still require physical access.

Use the actual $g$ as representative in a proof comparing fits. If $V_i=m_i^2+b_i R$ span the functions $1,R$ over constants, a second fit $\tilde g=s g$ necessarily has

$$
 s=A+B R,\qquad
 \widetilde\Phi_i=c_i s^{-1/2} O_i\Phi_i ,
 \tag{3}
$$

where $A,B,c_i$ are constants, $c_i\ne0$, and $O_i$ are constant orthogonal matrices. The scalar $B$ in (3) is distinct from the drift in (2). Indeed the second pair of coefficient rows must be independent, so $s$ belongs to the measured span. Equality of the two drift one-forms fixes the ratio of gains up to a constant on the connected region. We will not need the rest of the scalar compatibility conditions to exclude $B\ne0$.

## 2 · Solving the initial constraints with actual wave energy

Set $\Lambda=\kappa=1$ for the actual solution. Use a spatial three-torus with each coordinate of period $2\pi$. In Gaussian normal coordinates $g=dt^2-h_{ij}dx^idx^j$ start at $t=0$ with $h_{ij}=\delta_{ij}$ and $\dot h_{ij}=2H\delta_{ij}$, $H=1/\sqrt3$. Here $h_{ij}$ is the positive spatial metric. This is a choice of **initial data**. We impose no spatial flatness or homogeneity on the subsequent evolution.

The initial geometric constraints are $G_{tt}=3H^2$, $G_{ti}=0$. For prescribed analytic scalar Cauchy data set

```math
 \begin{aligned}
 E&=3H^2\mathcal F+1-\Delta\mathcal F+3H\dot{\mathcal F}
  -\tfrac12\sum_i\big(|\dot\Phi_i|^2+|D\Phi_i|^2+m_i^2|\Phi_i|^2\big),\\
 j_k&=H\partial_k\mathcal F-\partial_k\dot{\mathcal F}
                 -\sum_i\dot\Phi_i\cdot\partial_k\Phi_i .
 \end{aligned}
 \tag{4}
```

Spatial derivatives and contractions here use the initial flat metric. The Hessian correction in (1) has $tt$ component $\Delta\mathcal F-3H\dot{\mathcal F}$ and $tk$ component $\partial_k\dot{\mathcal F}-H\partial_k\mathcal F$. Thus (4) gives the exact dust energy and momentum components required by the constraints. At zero amplitude $E=2,j=0$. For sufficiently small data $E>|j|$. Choose

$$
 \rho=E-|j|^2/E,\qquad U^t=\sqrt{E/\rho},\qquad U_k=U^t j_k/E .
$$

Then $U$ is unit timelike and $\rho U_t^2=E,\ \rho U_t U_k=j_k$. We exchange energy and momentum in the starting data between dust and waves. No scalar packet is simply added to a previously fixed solution. The construction does not describe a physical process converting a given dust solution into these new preparations.

**Local existence.** Take all initial scalar data proportional to $\epsilon$. The analytic Cauchy problem here can be justified directly using the [Cauchy–Kovalevskaya theorem](https://doi.org/10.1515/crll.1875.80.1). In the spatial Einstein equations the leading time derivatives of the metric at zero fields are the invertible map

```math
 A_{ij}\longmapsto A_{ij}-h_{ij}\mathrm{tr}_h A,\qquad A_{ij}=\ddot h_{ij}/2 .
```

The scalar accelerations then have identity coefficient and the metric accelerations enter the wave equations multiplied by the fields. The coupled acceleration matrix is therefore invertible in a neighbourhood of zero fields. The dust equations give time derivatives of $U_k$ from its geodesic law since $U^t>0$, followed by the time derivative of $\rho$ from the conservation law. The normalization gives $U^t$ analytically. Include first derivatives of the metric and fields as unknowns, differentiating the defining time equations in space for the spatial derivatives. This gives analytic first-order evolution with at most first spatial derivatives of those unknowns. Their derivative constraints propagate by construction.

The divergence calculation after (1) makes the remaining $tt,ti$ residuals obey a homogeneous first-order system in normal form once the spatial equations hold. Indeed the highest derivative terms are $\partial_t E_{tb}-h^{jk}\partial_j E_{kb}$ for the Einstein residual $E_{ab}$. They vanish by analytic uniqueness from the initial constraints. Treat $\epsilon$ as an extra parameter coordinate with no derivatives on the right. Compactness of the torus and uniqueness on overlaps give a common short slab and analytic dependence for small amplitudes. This proves local existence before any breakdown of the normal coordinates or dust flow. It gives neither a long-time stability estimate nor a theorem for arbitrary smooth data.

## 3 · All the readings in one solution

Use five real components per species. Put

```math
 \begin{aligned}
 a&=(\cos x,\sin x,\cos y,\sin y,0)/\sqrt2 ,\\
 b&=(\cos x,\sin x,-\cos y,-\sin y,0)/\sqrt2 ,\\
 q&=\cos z\, b+\sin z\,e_5,\\
 f&=(4a+3q)/5,\qquad n=(-3a+4q)/5,\\
 P&=1+\tfrac12\sin x\sin y .
 \end{aligned}
```

For both species set $\Phi_i=\epsilon f$, $\dot\Phi_i=\epsilon P n$ initially. Use mass squares $1,2$. We give two choices of the actual curvature coefficients.

| Case | $\xi_1,\xi_2$ | $V_1,V_2$ in the actual representative |
| --- | --- | --- |
| Rows of [Carrier](Carrier.md) | $-1/6,5/6$ | $1,2+R$ |
| Minimal fields | $0,0$ | $1+R/6,2+R/6$ |

The competing description may refit both curvature coefficients independently even when the actual fields are minimal. If the common minimal coupling were given in advance, the difference of the two rows would already select the relative scale.

**Rank throughout the initial slice.** The five columns $f,Pn,f_x,f_y,f_z$ are mutually orthogonal with lengths

$$
 1,\quad P,\quad \frac{4+3\cos z}{5\sqrt2},\quad
 \frac{4-3\cos z}{5\sqrt2},\quad \frac35 .
$$

The least is at least $1/(5\sqrt2)$. The first sphere direction at $t=0$ even distinguishes points on the entire torus. The two nonzero planar pairs give the angles $x,y$, the difference of their lengths gives $\cos z$ up to its known multiplier and the fifth coordinate gives $\sin z$. On a sufficiently short slab full differential rank persists. In fact after dividing the fields by $\epsilon$ the lower bound persists up to a fixed factor uniformly as $\epsilon\to0$, by analytic dependence and compactness. The original signals still shrink to zero.

**Energy and curvature.** Write $X=|Df|^2=1+9\cos^2z/25$ and $\Xi=\xi_1+\xi_2$. On the initial slice

$$
 \mathcal F=1+\Xi\epsilon^2,\quad \dot{\mathcal F}=0,\quad
 j=0,\quad \rho=2-\epsilon^2(P^2+X+3/2-\Xi).
 \tag{5}
$$

In both cases the probe contribution to the initial total energy density, with the nonminimal Einstein term moved to the source, is $2-\rho>0$. Its integral is exactly

$$
 (2\pi)^3\epsilon^2\left(\frac{17}{16}+\frac{59}{50}+\frac32-\Xi\right).
$$

This is a finite energy on the chosen slice. No global conserved energy of an expanding closed universe is asserted.

The trace of (1) and the two scalar equations give

```math
 \left(\mathcal F+6\sum_i\xi_i^2|\Phi_i|^2\right)R
 =4-\rho+\sum_i\left[(1+6\xi_i)|d\Phi_i|_g^2
 -(2+6\xi_i)m_i^2|\Phi_i|^2\right] .
 \tag{6}
```

Indeed $`\Box|\Phi_i|^2=2|d\Phi_i|_g^2-2(m_i^2+\xi_iR)|\Phi_i|^2`$. Here $`|d\Phi_i|_g^2=\epsilon^2(P^2-X)`$ initially. At $t=x=y=z=0$ the mixed derivative $\partial_{xy}(P^2)=1$. Since $X$ depends only on $z$, (5) and (6) give

```math
 \boxed{\quad R_{,xy}=
 \frac{(3+6\Xi)\epsilon^2}{1+\epsilon^2\sum_i\xi_i(1+6\xi_i)}
 =
 \begin{cases}
 7\epsilon^2/(1+5\epsilon^2)&\text{Carrier rows},\\
 3\epsilon^2&\text{minimal fields}.
 \end{cases}\quad}
 \tag{7}
```

This denotes a derivative of the scalar curvature, not a Ricci component. It makes $R$ nonconstant for every sufficiently small nonzero amplitude. In either case the two rows of (2) span $1,R$.

## 4 · The probes exclude a second relative ruler

**Claim.** For either family in section 3, any smooth competing fit to the same conformal cones and registered wave records in the model (1) on the connected slab has $\tilde g=s g$ with $s$ constant. Allow refitted constant $\tilde\kappa\ne0,\tilde\Lambda$, masses, curvature coefficients, field normalizations, instrument gains and one arbitrary perfect fluid. The fluid can be absent. No shared density law or current is used.

**Proof.** Work at the event of (7). The simultaneous reflection $(x,y)\mapsto(-x,-y)$ acts on the data by flipping the second and fourth scalar components in each species. This is an internal orthogonal symmetry. The initial metric and dust data are invariant. Uniqueness in the normal chart implies $R(t,x,y,z)=R(t,-x,-y,z)$. Thus for $j=x,y$,

$$
 R_{,j}=R_{,tj}=0,\qquad G_{tj}=0 .
$$

Also $G_{xy}=0$ there by (1). In fact the spatial wave derivatives are orthogonal to each other, $\mathcal F$ is initially constant and $\dot{\mathcal F}=0$, the metric is diagonal, and the dust has no initial spatial momentum. In these coordinates $\Gamma^a_{xy}=0$ initially, and $\Gamma^k_{tj}=H\delta^k_j$.

Equation (3) already holds. In four dimensions the Einstein tensor for $\tilde g=s g$ satisfies, up to terms proportional to $g$,

$$
 \tilde G_{ab}=G_{ab}-s^{-1}\nabla_a\nabla_b s+
                    \tfrac32 s^{-2}s_{,a}s_{,b}
                    \pmod{g_{ab}} .
$$

This follows by substituting the connection difference $(\delta^c_a s_{,b}+\delta^c_b s_{,a}-g_{ab}s^{,c})/(2s)$. At the selected event it gives

$$
 \tilde G_{tj}=0,\qquad
 \tilde G_{xy}=-D,\qquad D=\frac{B}{s}R_{,xy}.
$$

The alternative kinetic products vanish in these same entries. For example $\partial_x\tilde\Phi_i$ is proportional, up to rotation, to $\partial_x\Phi_i$. It is orthogonal to $\Phi_i,\partial_t\Phi_i,\partial_y\Phi_i$. Now

$$
 \tilde{\mathcal F}=1+
 \frac{\tilde\kappa}{s}\sum_i\tilde\xi_i c_i^2|\Phi_i|^2 .
$$

Each squared norm in the numerator is constant on the initial slice and has zero first time derivative on the entire slice. Since $s_{,j}=s_{,tj}=0$, the connection difference above gives

$$
 \tilde\nabla_t\tilde\nabla_j\tilde{\mathcal F}=0,\qquad
 \tilde\nabla_x\tilde\nabla_y\tilde{\mathcal F}
       =-(\tilde{\mathcal F}-1)D .
$$

Consequently the alternative $tx$ equation requires $`\tilde T^{\rm fluid}_{tx}=0`$. For **one** perfect fluid this forces $`\tilde T^{\rm fluid}_{xy}=0`$ because $\tilde U_t\ne0$. The alternative $xy$ equation reduces to

$$
 -\tilde{\mathcal F}D=-(\tilde{\mathcal F}-1)D .
$$

All unknown curvature couplings and normalizations cancel. Thus $D=0$ and (7) forces $B=0$. The same constant $B$ applies on the connected region. This proves the claim.

The remaining unit ambiguity is real. For $\tilde g=c g$ with constant $c>0$ keep the fields, gains, $\kappa$ and $\xi_i$ unchanged. Divide $m_i^2,\Lambda,\rho$ by $c$ and divide $U$ by $\sqrt c$. Every term in the scalar equation scales by $1/c$ and every covariant tensor in (1) is unchanged. The data contain no fixed mass or number-density standard.

The inference uses a local mixed derivative to exclude a global ambiguity. Nothing requires ruling on the gravitating status of a measurement after the event. The equations include the energy of the very same fields whose directions and amplitudes are being compared. We have not shown that the waves without Einstein's equation would still admit multiple fits at nonzero amplitude.

### Residual and limit of resolution

Move every term in the alternative Einstein equation to the left and write the residual as $\mathcal E$. With exact wave compatibility and the geometric data above, a single perfect fluid satisfies

```math
 |\tilde T^{\rm fluid}_{xy}|\le|\tilde T^{\rm fluid}_{tx}|
```

since $|\tilde U_y|<|\tilde U_t|$ in this frame. Hence

$$
 \max(|\mathcal E_{tx}|,|\mathcal E_{xy}|)
 \ \ge\ \frac{|B|}{2s}|R_{,xy}| .
 \tag{8}
$$

At amplitude $0.1$ in the Carrier-row example the right side is $1/30$ for $|B|/s=1$ at the selected event. Exact uniqueness at every small nonzero amplitude does not mean uniform separation. The bound for a fixed slope falls quadratically with the signal. Equation (8) bounds only the final residual with the other inputs fixed. Reconstructing high derivatives of $R$ or checking the exact calibration structure could be much more demanding.

The single-fluid restriction is consequential. Equal streams with opposite spatial velocities can have cancelling $tx$ entries and adding $xy$ entries. Then this cancellation test loses its conclusion. Nor is there a universal detector lower bound on $\epsilon$ or a claim that the example has a technologically available realization.

## 5 · A single solution whose records also supply the cone

Can signal directions be extracted from the very fields used here? A larger experiment can dispense with an independently supplied conformal class. It still assumes smooth local event access and two species obeying a **common** second-order metric principal form. It identifies the form inside that model. The construction places no numerical metric coefficients in the inverse data.

**What is needed at one event.** In a chart write the measured equations as

$$
 Q^{ab}\partial_{ab}u_i+L_i^a\partial_a u_i+C_i u_i=0 .
$$

The symmetric principal tensor $Q$ has ten entries. Each species has five further unknowns. A common overall factor cannot be read. Thus nineteen independent component equations are necessary and sufficient for this unconstrained pointwise linear solve. Fewer equations leave a kernel of dimension at least two, including nearby nonproportional coefficient vectors with Lorentzian principal part. This count does not constrain methods using prior coefficient relations or data across many events.

**Realizing all nineteen in the presence of gravity.** Keep the second species at five components. Add the following nine components to the first, with every displayed datum multiplied by the same $\epsilon$. Write $x_j=x,y,z$.

| Number | Initial field | Initial velocity |
| --- | --- | --- |
| 3 | $1-\cos x_j$ | $0$ |
| 3 | $\sin x_j\sin x_k$ for $`j<k`$ | $0$ |
| 3 | $0$ | $\sin x_j$ |

Apply (4) to the entire collection. Positivity of the dust for sufficiently small amplitude and the local existence proof persist. The additional initial integrated probe energy is finite and positive. In (4) the Laplacian integrates to zero, the extra $\dot{\mathcal F}$ vanishes, and the added first-species coupling has $\xi_1\le0$, so the additional canonical energy cannot be cancelled by the shift of $3H^2\mathcal F$.

At the origin the nine new components vanish together with all first derivatives. Their six spatial and three mixed time-space second derivatives give the nine coordinate vectors in these columns, times $\epsilon$. In a coefficient minor omitting $Q^{tt}$ the first ten original rows already give an invertible block in the two sets of five lower-order columns. The nine new rows complete the minor. Thus the full matrix has rank nineteen.

The rank argument works in the actual chart with bare fields, yet the observer may use the measured ones in any local chart. Multiplication of all components of one species by a nowhere-zero function is invertible on value and derivative lists through order two. After division of each row by its gain, it shifts first and second derivative columns by combinations of lower columns within that species. This preserves the joint rank with a common principal block. Chart changes give an invertible transformation of the principal columns plus lower-order corrections. Constant invertible changes of components preserve row rank as well. Orthogonality of the allowed frame change is used later for the source comparison.

At every full-rank event the one-dimensional kernel therefore gives the conformal metric, with the sign fixed by convention. Rank persists on a neighbourhood. On a connected analytic slab it holds on a dense open set since the minor for the bare fields is analytic in the original coordinates and nonzero somewhere. Continuity then forces every smooth competing metric to be conformal throughout. The five original derivative columns of either species still have rank five on a short slab. The direction of the second species still supplies local labels. Equation (3) follows as before.

**Why the off-diagonal test survives.** The first species now has more components, so (5) is not its general energy formula. But its extra squared norms are $O(|\mathbf x|^4)$ near the origin on the initial slice, and their time derivatives vanish there and throughout that slice. All extra contributions to the initial squared gradients, squared velocities and norms are even in $x$ and $y$ separately. This remains true after the Laplacian in (4). The new $j$ is $O(|\mathbf x|^3)$, so its squared term in $\rho$ contributes no mixed derivative at zero. The denominator on the left of (6) has unchanged value and vanishing first and mixed $xy$ derivatives there. Thus precisely the old term from $P^2$ supplies (7).

The simultaneous reflection symmetry remains, with the appropriate sign on each added component. The extra components and first derivatives vanish at the event, and their squared norms have zero second derivatives there. Consequently the proof in section 4, including the cancellation of the curvature couplings, is unchanged. A varying scale is excluded.

This is an exact local identifiability statement from field records. The original normal coordinates and flat initial slice are a device for exhibiting a solution with the required ranks. They are not arguments to the linear inverse. When the cone is extracted from the fields, differentiating that cone for the subsequent wave test can require additional derivatives of the records. Rank on a dense set promises no uniform conditioning there.

## 6 · Two single-component fields in separate preparations

Suppose instead that only one real scalar of each species is present. In preparation $r=1,\ldots,5$ give each species just the $`r`$th component of the initial data in section 3. Compute (4) afresh in every preparation. In general $\rho,U$ now change between preparations. They are positive-density, timelike data for all sufficiently small amplitudes. The first-order coefficients of the dust changes vanish. The compactness and analytic argument in section 2 applies to each of these five systems.

In the fixed normal chart, reflection of **both** fields changes $\epsilon$ to $-\epsilon$ and leaves all other data invariant. By uniqueness, on a smaller common compact slab,

```math
 g_{\epsilon,r}=g_0+O(\epsilon^2),\qquad
 \Phi_{i,\epsilon,r}=\epsilon\,v_{ir}+O(\epsilon^3)
```

in every fixed finite derivative norm. At zero amplitude the metric and dust are the same in all preparations. The background solution is locally the expanding flat dust model with $\Lambda=1$, initial $\rho=2$ and $H=1/\sqrt3$, as in [Carrier §7](Carrier.md) up to a spatial coordinate normalization. Its curvature varies since $R=4-\rho$ and $\dot\rho=-3H\rho$ initially. Differentiating the exact scalar equations gives

$$
 (\Box_{g_0}+m_i^2+\xi_i R_0)v_{ir}=0 .
$$

Variations of the operator act on the zero background field and therefore drop out. The five independent settings give the full-rank matrix of section 3 on the initial slice and hence on a uniform short slab. Thus the two normalized wave equations of the common background really do arise from first variations of families of gravitating waves. With a counted dust current matched in the limiting background, [the prior material result](Carrier.md) can be applied there. The branches at nonzero amplitude do not share that same current.

This handles the initial constraints for these preparations. Compare [Kurylev, Lassas and Uhlmann on linearization stability](https://arxiv.org/abs/1405.3384) and [the Einstein–scalar inverse problem with controlled sources](https://arxiv.org/abs/1406.4776). Our initial-value construction assumes local field access over the region, without reconstructing a distant region from observations in one laboratory.

### Gauge, gain and finite amplitude

Changing the identification of nearby solutions by a smooth family of diffeomorphisms equal to the identity at zero adds $\mathcal L_X\Phi_{i,0}=0$ to the first variation. A smooth gain change multiplies that variation by the background gain since the gain derivative also multiplies zero. This protects the **first response** provided all settings share the same background event labels and the same background gain for that species. The multiplet's direction labels become undefined at zero amplitude. They cannot by themselves register the separate experiments in that limit.

Smooth amplitude-dependent registration and gains can destroy oddness of the reported data. With enough differentiability use the signed difference

$$
 D_e u=\frac{u(e)-u(-e)}{2e}.
$$

This restores $O(e^2)$ signal error in the normalized response. In the fixed normal chart with amplitude-independent gain one may simply divide the positive-amplitude field by $e$. Taylor expansion also gives $(4 D_{e/2}u-D_e u)/3$ with bias $O(e^4)$ given bounded fifth amplitude derivatives. If each field value and each required spacetime derivative has error bounded by $\delta$, the noise costs are at most $\delta/e$ and $3\delta/e$ respectively.

On a fixed well-conditioned chart these bounds propagate to the recovered equations. For example let $M w=r$ be the exact five-row solve and let both matrix and right-hand side change by at most $\eta$ in compatible norms. If $`\eta\|M^{-1}\|<1`$, then

```math
 \|\Delta w\|\le
 \frac{\|M^{-1}\|\eta(1+\|w\|)}{1-\|M^{-1}\|\eta}.
```

The same estimate applies to differentiating the solve via $M\partial w=\partial r-(\partial M)w$ with propagated right-hand errors. The orders for $V_i$ thus require control through three spacetime derivatives of the readings and a sufficiently accurate common reference cone metric and its derivatives. With these inputs fixed and noise bounded as above, balancing bias and noise gives errors of order $\delta^{2/3}$ at $e$ proportional to $\delta^{1/3}$, or $\delta^{4/5}$ at $e$ proportional to $\delta^{1/5}$ with the two-amplitude correction. The constants depend on the model, chart and gains. Position-noise bounds alone would not supply the derivative accuracy.

If arbitrary spatial gains change independently between settings at order one, the common drift in (2) is lost. If the background scalar is already active, both the gauge argument and the decoupling of the linearized scalar equation need new terms. First-order recoverability here is not a general theorem about probing a cosmology by replaying it.

## 7 · Independent calculations

Run [probes.py](probes.py) with NumPy and assertions enabled. It uses a periodic grid for initial spatial derivatives. At each tested point it solves the coupled spatial Einstein and scalar equations as a linear system for the accelerations **without substituting (6)**. For $A_{ij}=\ddot h_{ij}/2$ the initial connection gives

```math
 R_{tt}=-\mathrm{tr}\,A+3H^2,\quad
 R_{ij}=A_{ij}+H^2\delta_{ij},\quad
 R=-2\mathrm{tr}\,A .
```

In particular the spatial scalar-source correction in (1) is $\partial_{ij}\mathcal F+\delta_{ij}(\ddot{\mathcal F}+2H\dot{\mathcal F}-\Delta\mathcal F)$. The script uses the accelerations to reconstruct the drift and potential with a nonconstant local gain. It differentiates the computed curvature on the initial slice and checks (7) for both choices of coupling. It also checks the algebra of (8) under trial rescalings with tilted fluids. For the extended design it uses the unchanged curvature at the origin to form the scalar time derivatives, verifies rank nineteen and recovers the normalized principal form there.

At $e=0.1$ the Carrier-row design gives mean probe energy density $0.0307583$ and $R_{,xy}=0.0666667$. The minimal design gives $0.037425$ and $0.03$. For the separate preparations the maximum absolute coefficient errors at one test event are

| Amplitude | Single-amplitude error | Combining this and the preceding amplitude |
| ---: | ---: | ---: |
| 0.1 | 0.0379432 | |
| 0.05 | 0.00958348 | 0.000130253 |
| 0.025 | 0.00240205 | 0.000008246 |
| 0.0125 | 0.000600901 | 0.000000517 |

The leading error falls by about four on halving amplitude and the combined error by about sixteen. These are synthetic initial-slice calculations. The analytic argument supplies the short-time conclusion.
