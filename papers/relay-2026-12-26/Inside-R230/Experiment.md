# One wave pair, four places, thirty-two independent responses

**Daniel John Murray · The Bounded Observer · R230 · Analytical draft for review**

[Guide](README.md) · [Action variation](Action.md) · [Construction](patch.py) · [Exact results](patch.txt) · [Shape test](shape.txt) · [Finite records](Record.md)

## 1 · What the experiment asks

Four places can have exactly the same Riemann curvature tensor and the same wave stress at the centre, yet disagree in the way curvature varies around them. A single smooth gravitational law must use the same derivatives with respect to its curvature arguments at all four places. That requirement supplies enough independent equations to identify the law locally in a much broader family than the earlier two-invariant test.

**Inverse theorem.** There exists a connected analytic Einstein, scalar and recording-fluid solution in four dimensions with the following property. Under the hypotheses below, any smooth local metric action $F(R,P,G,Q)$ producing the same ideal labelled histories satisfies, in common units on an open set of curvature values,

$$
 F=aR+bP+cG+d,\qquad a>0.
$$

The arguments are scalar curvature, Pontryagin scalar, Euler scalar and squared Ricci tensor. These include the familiar Riemann square as $G+4Q-R^2$. The class allows arbitrary nonlinear mixing. It excludes independent higher contractions, explicit curvature derivatives, other gravitational fields and nonlocal laws. We take the metric and Levi-Civita structure as given. [Motion](Motion.md) asks a different question using no Einstein-generated record.

The example uses a continuum of ideal measurements within **one connected solution**. The four centres alone only determine a derivative vector at one argument. Their surrounding histories supply the open set. Construction of a record with this property establishes mathematical identifiability under hypotheses. It provides no observations of our universe.

## 2 · Read the geometry before testing a gravitational equation

Use the orientation and curvature conventions of [Action](Action.md).

All admissible models have a smooth metric, its Levi-Civita connection, a congruence of identifiable material lines and the following local properties.

* Fourteen real components satisfy $(\Box_g+\mathcal V)\Phi_i=0$ with a common scalar potential. The inverse need not know the potential. No channel mixing or additional vector drift is allowed.
* A counter advances by $U(t)=\lambda\Phi_0^2$ for the unit material velocity $U$. Equatorial pointers store phase with proper rates $\lambda\Phi_i^2$. The same positive constant $\lambda$ applies to the channels. Exact local phase histories, or the limit of arbitrarily fine gated ensemble records with the phase branch known, supply the ratios squared. Labels of material lines give coordinates, with no prescribed distance or angle. Work in a small patch before any component vanishes.
* Apart from $\sum_i d\Phi_i\otimes d\Phi_i$ with a common positive constant normalization, all stress lies in the span of $g$ and $U^\flat\otimes U^\flat$. This permits unknown isotropic pressures, potentials and densities. It excludes additional energy flux or anisotropic stress in this frame. Gravity couples with a constant positive coefficient.
* The metric action is local, depends only on $R,P,G,Q$ and has no explicit derivatives of curvature. The measured neighbourhood is regular enough to take the derivatives below. The alternative need not have the spatial symmetries, equation of state, density calibration or extra gravitational initial values of the generator.

The apparatus is an effective classical continuum with quantum expectation values in its source. These assumptions are substantial. A bounded memory by itself does not supply them.

**Geometry inverse.**

Write $r_i=\Phi_i/\Phi_0$ using consistent local signs. The data give $r_i^2=\partial_t\theta_i$ and $r_0=1$. In comoving coordinates $(t,y^1,y^2,y^3)$, $\sqrt{g_{tt}}=1/(\lambda\Phi_0^2)$. Subtract the reference equation times $\Phi_i$ from the $`i`$th equation times $\Phi_0$. The potential drops out and

$$
 \partial_a(M^{ab}\partial_b r_i)=0,\qquad
 M^{ab}=\frac{\sqrt{|\det g|}}{\sqrt{g_{tt}}}g^{ab}.
$$

Take rows of the ten symmetric second derivatives and four first derivatives of the thirteen ratios, doubling mixed second derivatives. Assume rank thirteen. The matrix $M$ and its four column divergences are determined jointly up to a multiplier. Two candidates have $\widetilde M=fM$. The multiplier is locally smooth by taking a ratio of nonzero entries. Their divergences must be related by the same factor, so $M^{ab}\partial_a f=0$. Invertibility forces $f$ constant on the connected patch.

Writing $D=M^{-1}$ gives $g=D_{tt}D/|\det D|$ by direct substitution in four dimensions. The signature selects the sign and one positive global unit remains. This is the wave inverse used in R227. Section 4 verifies its rank in this construction.

Choose a representative metric and form $\psi_i=r_i g_{tt}^{-1/4}$ and $K=\sum_i d\psi_i\otimes d\psi_i$. The tensor $K$ is independent of the constant sign choices. In detail if the true metric is $s^2g$, then $\Phi_i=\psi_i/\sqrt{\lambda s}$ up to sign. Its metric action expressed in our variables is proportional to $s^4 F(s^{-2}R,\pm s^{-4}P,s^{-4}G,s^{-4}Q)$. The sign permits a reversed orientation. The coefficient of $K$ after pulling back the metric equation is a positive constant. Absorb this coefficient in the definition of the fitted action. This operation preserves affinity. It does not determine an absolute mass or length.

In this example full rank holds on a dense open subset. Indeed the true histories are analytic and a minor is nonzero at a marked point. A rank loss between marks cannot create an independent calibration. The smooth function $\mathrm{tr}(M^{-1}\widetilde M)/4$ gives the proportionality factor on the regular subset. Proportionality and its vanishing gradient extend by continuity. Connectedness gives one common constant. The initial labels give no prescribed distances to the reader.

## 3 · Generate a gravitating record

Take $g=dT^2-h_{ij}(T,\mathbf x)dx^idx^j$ in Gaussian normal coordinates near the origin. Use the curvature conventions of [Action](Action.md) and units $\kappa=m=\mu^2=\lambda=1$, $\Lambda=0$. Write $W=\sum\Phi_j^2$, $B=5n^{4/3}/4$. The prepared number-conserving perfect fluid and canonical scalar fields obey

```math
 \begin{aligned}
 \rho&=n+B+nW/2,\qquad p=B/3,\qquad
 T^f=(\rho+p)U^\flat\otimes U^\flat-pg,\\
 \Box\Phi_j+(1+n)\Phi_j&=0,\quad
 \nabla_a(nU^a)=0,\quad
 \nabla^a T^f_{ab}=n\sum_j\Phi_j\partial_b\Phi_j,\\
 T^w&=\sum_j d\Phi_j\otimes d\Phi_j
 -\tfrac12g\left(\sum_j |d\Phi_j|_g^2-W\right),\qquad \mathrm{Ric}-Rg/2=T^w+T^f .
 \end{aligned}
```

The fluid gains the energy and momentum lost by the waves. Its internal Hamiltonian per particle has the term $\Phi_0^2(p_t^2+1/4)+\sum_{i>0}\Phi_i^2 q_i$ with canonical counter momentum $p_t=1/2$ and conserved excited populations $q_i=1/2$. Thus its contribution to the energy is $W/2$ and the Hamilton equations give $U(t)=\Phi_0^2$ and $U(\theta_i)=\Phi_i^2$. Initially equatorial two-level states retain a phase in a material basis. A partition of nonnegative counter windows over tags, with constant sum one including spare windows, leaves the mean force on the counter zero. Ideal histories mean a continuum limit of such phase data. No single inspection of a qubit yields a real number exactly.

In the remaining sections $K$ denotes the expansion. Section 2 used that letter for the kinetic tensor. Initially $h=I$, $n=1$, $U=\partial_T$. For a function $f(x)$ specified below take the initial expansion $K=h^{-1}\dot h/2$ to be

```math
 K=\begin{pmatrix}
 1+2y-z&3z&2y\\
 3z&2-f(x)+z&f(x)\\
 2y&f(x)&3+f(x)-2y
 \end{pmatrix}.
```

Its trace is six and each column divergence vanishes. The first two scalar values are $1,1/2$ with velocities $v,0$. Add six radial pairs $(\cos\phi,\sin\phi)/2$, with initial velocities zero for the first three and equal to the fields for the last three. The unperturbed phases are $\pi/4+k\cdot(x,y,z)$ for $k=e_1,e_2,e_3,e_1+e_2,e_1+e_3,e_2+e_3$ in order. Only the first phase changes. Put

```math
 H_s=\tfrac14\sum_{\rm pairs}|\nabla\phi|^2,\qquad
 v^2=23-\mathrm{tr}\,K^2+\tfrac94-H_s .
```

Use the positive root. Pair velocities are orthogonal to the phase tangents. The two other fields have zero spatial gradient initially. This proves the momentum constraint. With $W=11/4$, spatial gradient sum $H_s$ and velocity square sum $v^2+3/4$, the total energy density is $`13/2+(H_s-9/4)/2+v^2/2=(36-\mathrm{tr}\,K^2)/2`$, as required.

**Existence.** All data are analytic locally. In Gaussian gauge use the spatial trace-reversed Ricci equations for the six second time derivatives of $h$ and the scalar equations for the second time derivatives of the fields. Adjoin first spatial and time derivatives as variables with their differentiated defining equations. The remaining fluid system uses number conservation and the three spatial projections of the force equation. At the initial rest frame their time coefficients for density and spatial velocity are one and the nonzero enthalpy $\rho+p$, up to the choice of raised or lowered components. The energy projection follows by the equation of state and current conservation. This is an analytic first-order system solved for its time derivatives near preparation. The Cauchy–Kowalevski theorem gives a local solution. The defining derivative constraints propagate by differentiation. Conservation and the contracted Bianchi identity give the homogeneous constraint evolution. Explicitly, with $E=\mathrm{Ric}-Rg/2-T$ the spatial trace-reversed equations imply $E_{ij}=h_{ij} E_{00}$, so $\nabla^a E_{ab}=0$ is a first-order system in the four remaining components with zero initial data. Analytic uniqueness keeps them zero. This local argument asserts neither global evolution nor stability.

## 4 · Join five marks in one analytic experiment

Use a positive spacing $\delta$, put $u=x/\delta$, and mark $(x,y,z)=(j\delta,0,0)$ for $j=0,\ldots,4$. Define

$$
 L_j(u)=\prod_{0\le i\le4,\ i\ne j}\frac{u-i}{j-i},\quad
 \sigma(t)=35t^4-84t^5+70t^6-20t^7,\quad b_j=\sigma(L_j(u)).
$$

Take $f=\delta\sum_j(u-j)b_j$. Add to the first pair's phase just

$$
 s f\big[(b_1-b_4)f+b_2 y+b_3 z\big],\qquad 0\le s\le1 .
$$

Here $s$ controls the bend, with the units of section 2 now fixed. At mark $j$, $b_j$ equals one and the other weights vanish, with all first three derivatives of every weight zero. Thus in local $X=x-j\delta$, $f=X+O(X^4)$ and the added phase through degree four is respectively

$$
 0,\quad s X^2,\quad s Xy,\quad s Xz,\quad -s X^2 .
$$

On a fixed compact box in scaled coordinates containing the marks, $f=O(\delta)$ and the perturbation of the phase gradient is $O(\delta)$. Hence $v^2=9+O(\delta)$ and all original field values stay away from zero for sufficiently small $\delta$. The [polynomial test](patch.py) checks the jets at two illustrative spacings without asserting that either covers the full box. Analytic local existence and uniqueness patch together across the compact segment, giving a connected thin spacetime tube. The reference phase has positive rate, so material coordinates are regular after shrinking in time. The histories include both sides of the marked slice.

**Wave rank.** Rotate each pair into radial and tangent directions at the point. Use columns value, time, three spatial derivatives, three mixed derivatives and six spatial second derivatives. Each radial row has spatial Hessian $-k_i k_j/2$. The tangent has spatial gradient $k_i/2$, mixed derivative $\dot A k_i$ and spatial Hessian $\partial_{ij}\phi/2$. The reference contributes mixed entries $\partial_i v$. [The minors](patch.txt) at $s=1$ are nonzero. The full second derivative array including time-time thus has rank fourteen. Multiplying the functions by $1/\Phi_0$ and changing coordinates are invertible operations on the full jets. Removing the constant reference row and the value column gives rank thirteen.

**Geometry through order four.** The spatial trace-reversed equation is

```math
 \mathrm{Ric}_{ij}=\sum_\alpha\partial_i\Phi_\alpha\partial_j\Phi_\alpha+
 (\rho+p)U_iU_j+\tfrac12(\rho-p+W)h_{ij}.
```

The initial gradients of $p$ and $W$ vanish, so $U_i=O(T^2)$ and number conservation gives $n=1/\sqrt{\det h}+O(T^3)$. For a pair with initial radius $a$, radial speed $d$ and phase $\phi$, the wave equation gives components along its initial radial and tangent basis through second order in time,

```math
 A=a+dT-\tfrac12[6d+(2+|\nabla\phi|^2)a]T^2,\qquad
 B_\perp=\tfrac12 a\Delta\phi\, T^2 .
```

The spatial derivatives in those directions are $A_i-B_\perp\phi_i$ and $`(B_\perp)_i+A\phi_i`$. For the first two fields use zero phase and their own radius and speed. Keep all stress terms through total degree two, including $`T^2\partial_i v\,\partial_j v`$.

Starting at $h=I+2TK$, let $D_l$ be the coefficient of $T^l$ in the spatial right side minus the current Ricci tensor. For $l=0,1,2$ in sequence add $2T^{l+2}D_l/[(l+1)(l+2)]$ to $h$, retaining total degree at most four. The leading normal term of the spatial Ricci tensor is $\ddot h_{ij}/2$. [The recursion](patch.py) checks vanishing residuals and the constraints exactly.

At $s=1$ all five marks have the same Riemann tensor in their displayed frames, and

$$
 (R,P,G,Q)=(-3/8,48,-2351/6,30529/192).
$$

| Mark | Wave minor | Determinant of $\partial(R,P,G,Q)/\partial(T,x,y,z)$ |
| ---: | ---: | ---: |
| 0 | $3/4096$ | $536158720/3$ |
| 1 | $3/4096$ | $5591858240/9$ |
| 2 | $1/1536$ | $20188803719/144$ |
| 3 | $1/1536$ | $6374878217/36$ |
| 4 | $3/4096$ | $-2374905920/9$ |

## 5 · Force the law on an open set

At each event use an orthonormal frame at rest with the recorders. On symmetric tensors retain the six off-diagonal entries and the two spatial differences $11-33,22-33$. This projection has kernel exactly the span of $g$ and $U^\flat\otimes U^\flat$. Apply it to the [action equation](Action.md) and the kinetic tensor of section 2. It removes all unknown fluid terms under the stress hypothesis. The remaining vector of 32 coefficients contains

* $F_R,F_Q$ because the linear $P,G$ variations vanish,
* all ten second derivatives and all twenty third derivatives in the four arguments, with symmetric repetitions counted once.

At equal curvature arguments the coefficients are shared. Each mark contributes eight rows, so four marks are the minimum for determining **all 32 entries by this pointwise linear test**. This counting argument alone cannot give sufficiency or a minimum for other ways of testing functions.

For marks 0 through 3 the projected kinetic data at each mark are $(0,0,0,1/4,1/4,1/4,0,0)$. The determinant of the stacked response is [nonzero by rational elimination](patch.txt). [Lean](Record.lean) verifies a cleared integer left inverse and trivial real kernel. A [second variation calculation](action.txt) checks every action column directly at all four marks and a separate synthetic metric. Solving returns $F_R=1$, $F_Q=0$ and all other entries zero in the normalized units.

By the inverse function theorem each mark has a neighbourhood mapping diffeomorphically to a neighbourhood of the common four-tuple. Their intersection contains an open ball. Choose the four inverse branches there, with smooth local rest frames. The stacked determinant stays nonzero on a smaller ball. Every admissible action fitting the ideal histories must have the same derivative vector as the generating Einstein law throughout that ball. In particular its Hessian vanishes and the two measured first derivatives are fixed. Integration gives the result in section 1. This reasoning neither requires analytic trial actions nor rules out smooth changes outside the ball. If a trial action is real analytic on a connected domain containing the ball, the identity extends there by analyticity.

## 6 · A failed setting and a repair

All entries of each response block are polynomials through degree two in $s$. The curvature values at the marks are unchanged. The first and second spatial derivatives of the initial gradient stress and of $v$ have degree at most one and two respectively. The phase Laplacian is linear. Thus the matter and metric recursions give curvature gradients of degree at most one and second derivatives of degree at most two. The weighted action operators preserve the bound. [shape.py](shape.py) uses values at $0,\pm1$ to recover the entries exactly. The wave determinants have degree at most two because only the reference and first tangent row can change. The invariant Jacobian determinants have degree at most four.

At zero bend, repeating one block gives rank eight. Subtract the first block from each of the other three. Each of those 24 rows contains a factor $s$ and is linear after division, so the full determinant is $s^{24}p(s)$ with degree of $p$ at most 24. Interpolation at 25 integers yields degree 23 with nonzero constant. On $`0<s\le1`$ there is exactly one exceptional setting,

```math
 s_*\simeq0.06004953153965147 .
```

The [exact check](shape.txt) verifies strict signs using rational Bernstein coefficients with subdivision. A polynomial on an interval lies between the smallest and largest coefficients in that basis because its basis functions are nonnegative and sum to one. The signs outside $[0.060,0.061]$ are opposite, the derivative is strictly negative inside, and the wave and curvature tests at marks 0 to 3 stay regular. A simple determinant root forces rank exactly 31, since rank at most 30 would kill every cofactor and the determinant derivative. The loss concerns the central system. It does not itself prove a second action fits the whole neighbourhood.

Switch mark 1 to mark 4 on that bracket. This reverses only the first quadratic bend. The replacement determinant after division by $s^{24}$ stays nonzero on the bracket, as do the required wave and curvature determinants. Hence a suitable four of five marks work for **every** $`0<s\le1`$. No regularity of mark 4 outside that bracket is needed for this claim. The tuple and inverse branches are selected separately for each setting.

**Conditioning.** After dividing each column by its largest absolute entry at $s=1$, the inverse has maximum absolute row sum about 1,086,456. At $s=0.060$ that number exceeds 96 billion for the original four. The different units and frame choice matter. This is a warning about worst-case response errors. [Record](Record.md) derives separate conditions for finite phase data, including how to certify exact matches despite uncertain locations.
