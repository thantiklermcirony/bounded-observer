# Which material records can test the gravitational response?

**Bounded Observer R590** · [Exact calculation](reach.py) · [Output](reach.txt) · [Clock and curvature](Gravity.md) · [Full curvature calculation](Source.md)

A row of freely moving carriers can have a density that varies across the row and stays fixed during the motion. Change the speed of the row without changing the spacing of the layers in the chosen frame. The momentum and stress change. Can these different stresses interrogate enough independent gravitational responses?

**Yes under a precise scaling hypothesis.** Ten choices of spacelike layer covector suffice. For each choice use six independent stress contrasts from massive streams moving along the layers. The resulting tests select the Einstein form even when the response can depend on all twenty curvature components. We need no prescription for the polarization of the induced gravitational field. It may contain other frequencies or freely propagating waves. We do need bounded curvature response at the chosen scale and the ability to produce independent contrasts in **total** stress.

This replaces arbitrary metric perturbations with a sufficient condition on material controls. It is a conditional mathematical test. No such controllability has yet been proved for the finite record dynamics.

## 1. Finite choices of motion

Use the signature, curvature convention and local common units of [Gravity](Gravity.md). Suppose throughout a connected open set of algebraic curvature values that
$$
 T^\circ=\Phi(R)
$$
is one twice continuously differentiable frame-independent law with no extra fields, memory or derivatives. For the final invariance argument take the domain Lorentz invariant. Write $L=d\Phi_R$. All stress tensors here are covariant. Fix a nonzero spacelike covector $d$. The velocity $u$ of a stream moving along the layers satisfies $d(u)=0$. A small change of cold stream density contributes a multiple of
$$
 (u^\flat\otimes u^\flat)^\circ .
$$

These contrasts span six dimensions. Indeed the unprojected tensors lie in the symmetric square of the three-dimensional perpendicular space, and removing the trace is injective on that space since every member annihilates $g^{-1}d$ while $g$ does not. In the Lorentzian hyperplane $\ker d$ choose a timelike vector $t$ and independent spatial vectors $a,b$ perpendicular to it. Use
$$
 t,\quad t\pm h a,\quad t\pm h b,\quad t+h(a+b).
$$
For small positive $h$ all six are timelike. Sums and differences of their squares recover the six symmetric products of $t,a,b$. Unit normalization only rescales the rows. The calculation uses integer representatives and checks all sixty directions.

The ten covectors in one common frame are the rows of

```math
\begin{pmatrix}
1&0&-3&-3\\
2&-1&0&2\\
3&-3&-1&-1\\
2&3&-3&2\\
2&-2&-1&3\\
3&0&-1&-3\\
1&0&3&2\\
2&3&-1&0\\
1&-2&3&-3\\
2&1&-2&2
\end{pmatrix}.
```

In flat spacetime the nonnegative density profile
$$
 \rho_\epsilon(x)=\epsilon^2[1-\cos(d\cdot x/\epsilon)]
$$
is exactly transported by constant $u$. The dust stress $\rho_\epsilon u^\flat\otimes u^\flat$ is conserved because $d(u)=0$. This gives a kinematic reason to try these controls. It proves neither their gravitational response nor that other matter leaves their contrasts intact. A carrier with significant pressure, scattering or signal conversion needs its own stress calculation.

## 2. How to isolate a spatial frequency without assuming the gravitational solution

At every base curvature under consideration require a background solution and trial families in a common local identification near the event. The following are sufficient conditions. Use a fixed chart normal for the background at the event, rescale $x=\epsilon y$, and compare tensor components in the original chart. For each trial assume on every fixed bounded region of $y$ that
$$
 g_\epsilon-g=o(\epsilon^2),\qquad
 \Gamma_\epsilon-\Gamma=o(\epsilon),\qquad
 B_\epsilon(y)=\epsilon^{-2}(R_\epsilon-R)(\epsilon y)
$$
with the first two estimates uniform there and $B_\epsilon$ locally uniformly bounded. Require a subsequential weak distributional limit $B$ bounded on the whole rescaled space. Here $R$ denotes the background curvature field in the difference. All curvature indices are lowered. These sizes allow a metric ripple of order $\epsilon^4$ at wavelength $\epsilon$. They are assumptions on identified physical frames and solutions.

For instance a trial family may converge to a periodic pattern. Periodicity is unnecessary. On the same subsequence the trace-free stress difference divided by $\epsilon^2$ converges weakly to
$$
 S(y)=L(B(y)).
$$
Indeed the local frame changes by $o(\epsilon^2)$ due to the metric difference, the derivative of the rule approaches its base value on every fixed compact region and the Taylor remainder after division tends uniformly to zero there.

The differential Bianchi identity for the two actual metrics gives in the limit
$$
 \partial_{[i} B_{jk]lm}=0 .
$$
To check this, subtract the identities and take the derivative in $y$. Terms from the background connection times $B_\epsilon$ carry a factor $\epsilon$. The connection difference times bounded curvature is divided by $\epsilon$, hence tends to zero. This argument needs no uniform derivative estimate on the curvature.

For a smooth compactly supported nonnegative weight $w$ of integral one, take the averages

```math
 \langle F\rangle_A= A^{-4}\int w(y/A)\cos(d\cdot y)F(y)\,d^4y .
```

Require the six observed limiting averages of $S$ as $A$ grows to span the six stream contrasts of section 1 for that $d$. It is enough to have such subsequences for each trial. The ideal density example gives $-1/2$ times each stream contrast by elementary oscillatory averaging. The requirement concerns the total stress difference, so an induced compensating stress could invalidate it.

Extract a further subsequence along which the bounded averages of $B$ converge to $B_d$. Testing the differential identity against the corresponding sine weight yields

```math
 d_{[i}(B_d)_{jk]lm}=0 .
```

The differentiated envelope contributes at most a constant times $`\|B\|_\infty/A`$. Thus each measured stress coefficient equals $L(B_d)$, regardless of unrelated modes in the response. The two limits are ordered, first the local scaling and then the large rescaled averaging region.

### A version with no chart estimates on the metric or connection

The same conclusion follows if the bounded rescaled curvature difference is imposed in radial parallel frames on matched normal neighbourhoods. Identify events by the initial tangent vector $x$ of their respective exponential maps in matched launch frames. Require that both charts exist on each fixed rescaled ball for sufficiently small $\epsilon$. Interpret the curvature and trace-free stress differences using frame components. The estimates on metric and Christoffel differences in the original chart version can then be dropped.

Here is the argument. Write $e_i$ for the coframe columns in normal coordinates, $A_i$ for the connection matrices in the parallel frame and $\Omega_{ij}$ for their curvature. The radial conditions are $x^i A_i=0$ and $x^i e_i=x$, treating the right side as a column. Contract the curvature equation $\Omega=dA+A\wedge A$ and the torsion equation $de+A\wedge e=0$ with the radial vector and integrate. This gives

```math
 A_i(x)=\int_0^1 t x^j\Omega_{ji}(tx)\,dt,\qquad
 e_i(x)=E_i+\int_0^1 t A_i(tx)x\,dt ,
```

where $E_i$ is the corresponding initial basis vector. In particular $\Omega$ is the frame curvature evaluated on two coframe columns. On any fixed rescaled ball bounded frame curvature gives bounded coframes by continuity. Indeed until the coframe norm doubles, the equations give $A=O(\epsilon)$ and $e-E=O(\epsilon^2)$, preventing that doubling.

Let $\Delta$ denote a difference between trials and background, and use sup norms on the ball. Taking differences in the integral equations gives

```math
 \|\Delta A\|\le C\epsilon(\epsilon^2+\|\Delta e\|),\qquad
 \|\Delta e\|\le C\epsilon\|\Delta A\|.
```

Thus $\Delta A=O(\epsilon^3)$ and $\Delta e=O(\epsilon^4)$. The normalized curvature two-form difference has the same limit as the frame curvature difference, with indices identified at the event. Subtracting the exterior Bianchi equations $d\Omega+A\wedge\Omega-\Omega\wedge A=0$ gives the required limiting identity without estimating any angular derivative of the coframe.

There is a further simplification if full stress differences divided by $\epsilon^2$ are also locally uniformly bounded, with bounded limits on the whole rescaled space. Suppose total stress is conserved in each trial. Write its flux as a vector-valued three-form $`J^a=T^{ab}\iota_{E_b(x)}\mathrm{vol}_g`$, with $E_b(x)$ the parallel orthonormal frame. Conservation is $dJ+A\wedge J=0$. The same subtraction gives flat conservation for the limiting full stress difference. The sine test therefore forces each averaged full stress to annihilate $d$ after raising its indices. Its trace-free part automatically passes the parallelism test. In this version it is enough to require **six linearly independent measured trace-free outputs**, whatever the stream interactions. No calibrated amplitude or absence of induced stresses is required.

## 3. Why controlling matter gives the required metric directions

For any nonzero $d$ the space $\mathcal K_d$ of algebraic curvatures satisfying this last identity has dimension six. In a basis with $d$ the first coordinate covector, the first antisymmetric pair must contain that coordinate and pair exchange gives the same condition on the second. The remaining symmetric three by three array is arbitrary. Equivalently it is the range of

```math
 B(d,H)_{ijmn}
 =d_i d_m H_{jn}-d_j d_m H_{in}-d_i d_n H_{jm}+d_j d_n H_{im}
```

over symmetric $H$.

The six independent stress outputs force the corresponding six unknown $B_d$ to be independent. They exhaust $\mathcal K_d$. Since every stress contrast in section 1 obeys the same parallelism test, linearity gives
$$
 d\wedge\big(L(B)g^{-1}d\big)=0\qquad(B\in\mathcal K_d).
$$
This is the entire symbol test of [Gravity, section 5](Gravity.md), now on full curvature inputs. No scalar completion on arbitrary trial geometries has been assumed.

[The independent calculation](reach.py) builds these equations directly by alternating indices. For ten spacelike directions the matrix has 600 rows and 180 columns. Its rank is at least 170 by elimination modulo 1009. Ten independent integer kernel vectors are checked by ordinary integer multiplication, giving equality. At each $d$ the input subspace has dimension six and the parallelism obstruction has dimension at most three per input. Nine directions therefore give at most 162 independent equations. **Ten is minimal for this derivative rank test using only separate parallelism restrictions.** This does not lower-bound every conceivable experiment.

Each stress trial requires an entire scaled family, not one finite observation. There is no use of freely specified superluminal material motion. A spacelike covector here describes density variation across a moving stream.

### What remains at finite averaging radius

Work in the limiting fields of section 2, before sending the radius $A$ to infinity. Use ordinary component norms in the chosen frame, taking the six antisymmetric pairs as orthonormal coordinates for a bivector and the matrix Frobenius norm for curvature. These norms control calculation errors and are unrelated to the spacetime signature.

For fixed $d$ put the six averaged curvature columns into $X$ and the six averaged trace-free stress columns into $Y=LX$. Let $P$ be orthogonal projection onto $\mathcal K_d$, $`e=\|(I-P)X\|`$, $s$ the smallest singular value of $Y$, and $M$ an upper bound on $`\|L\|`$. Here column-map norms are operator norms. Put $W_d Z=d\wedge(Zg^{-1}d)$ for a trace-free stress $Z$. If $s>Me$, then

```math
 \left\|W_d L\big|_{\mathcal K_d}\right\|
 \le
 \frac{\|W_dY\|+\|W_d\|M e}{s-Me}.
```

Indeed $LPX$ differs from $Y$ by at most $Me$, so $`\|PX c\|\ge (s-Me)\|c\|/M`$. The six projected columns span the six-dimensional space. Solve for their coefficients and use the triangle inequality to obtain the bound. This also identifies the failure when streams are indistinguishable within the error.

There is a direct estimate for $e$. For one average $Z$ the exterior Bianchi equation gives

```math
 \|d\wedge_1 Z\|
 \le \|\nabla w\|_{L^1}\|B\|_\infty/A ,
```

where the exterior product is taken on the first index pair and three-form components are listed in strictly increasing order. Rotate component coordinates for this norm calculation so $d$ points along the first axis. The last bound controls the rows of $Z$ whose first pair misses that axis, times $|d|$. Symmetry controls the corresponding columns too. Keeping only the block with the axis in both pairs gives an algebraic curvature in $\mathcal K_d$. Thus

```math
 e\le \frac{\sqrt{12}\|\nabla w\|_{L^1}}{A|d|}
 \max_j\|B_j\|_\infty
```

by adding squared bounds for six columns. This handles finite averaging in the limiting description. Errors from finite wavelength, the clock, frame matching and stress estimates require separate bounds before a laboratory interpretation.

## 4. Independent check of the full curvature argument

For simple bivectors $b$ write $X^{ij}=\epsilon^{ijab}b_{ab}/2$. The ten maps in the kernel, expressed with output indices raised, send
$$
 b b^\top\longmapsto (X W X^\top)^\circ
$$
for symmetric $W$. This extends linearly to curvature tensors by double duality. For $b=d\wedge v$ the matrix $X$ kills $d$, so trace removal leaves only a multiple of the metric in that contraction. Polarization covers $\mathcal K_d$. The script implements duality by complementary coordinate pairs, independently of the permutation contraction in the full calculation.

**There is a short proof that mixed derivatives force $W$ to be constant.** By the rank calculation the coefficient $W=W(R)$ is unique and differentiable. Take two simple curvature squares with dual bivectors $X,Y$ and write $D_XW,D_YW$ for derivatives in those curvature directions. Equality of mixed derivatives gives

```math
 X(D_YW)X^\top-Y(D_XW)Y^\top=c\,g^{-1}
```

for some scalar $c$. For a generic pair the two bivector planes are complementary and are not orthogonal. The left side is block diagonal in a vector basis adapted to those planes. The inverse metric cannot be block diagonal since that would also make the metric block diagonal. Thus $c=0$. Since the blocks occupy disjoint planes, each vanishes separately. Continuity extends the equality $X(D_YW)X^\top=0$ to every pair, because complementarity and failure of orthogonality are dense among pairs of planes.

For fixed $Y$ the restriction of $D_YW$ to every two-plane therefore vanishes. It follows that $D_YW=0$. Simple curvature squares span algebraic curvature space by the polarization argument in [Gravity](Gravity.md), proving constancy. An independent 1710 by 200 calculation also gives all 200 pivots modulo 1009.

The regularity assumption can be weakened to continuous first derivatives. On a small ball in the twenty curvature coordinates, smooth the response by convolution with a nonnegative smooth function of integral one supported in a sufficiently small ball. Every smoothed derivative still belongs to the same fixed ten-dimensional linear space since it is an average of such derivatives. Apply the mixed derivative argument to that smooth function on a smaller ball. Its derivative is constant there. Shrinking the convolution radius to zero gives the same conclusion for the original derivative by continuity. Connectedness then gives constancy on the domain. Frame independence is used only after this step, so no invariant averaging measure on the Lorentz group is needed.

Frame independence now makes the constant $W$ proportional to $g$ and the additive trace-free tensor zero. The nonzero invariant derivative is $k$ times trace-free Ricci, which satisfies the restrictions and so supplies that direction. Independent stress outputs exclude zero. With conservation of actual total stress the contracted Bianchi identity then gives
$$
 G+\Lambda g=k^{-1}T
$$
on each connected physical region where the law applies. The coupling and integration constant remain unselected.

## 5. A consistency check with prescribed total stress

One can exhibit families satisfying the assumptions when the Einstein law is supplied. This checks that the scaling and the required contrasts are compatible. It does not derive a material mechanism.

Start with a smooth background metric and set $T=kG$. For a unit stream $u$ with $d(u)=0$, let $H=u^\flat\otimes u^\flat-g/2$ use the launch frame metric and let $s=d\cdot x/\epsilon$. Change the metric locally in the fixed normal chart by

```math
 h=-\frac{2\epsilon^4}{k\,d^2}\left(\frac{s^2}{2}+\cos s-1\right)H,\qquad d^2=d^\top g^{-1}d<0 .
```

Use the same prescription for total stress on the new metric. At fixed rescaled position, the normalized curvature difference tends to

```math
 \frac{1-\cos(d\cdot y)}{k\,d^2}\,B(d,H).
```

Indeed the alternating metric second derivative enters curvature with factor $-1/2$ in the chosen convention. Products of lower derivatives vanish in the normalized difference. Contracting $B(d,H)$ gives $\mathrm{Ric}=d^2H$ since $`\mathrm{tr}_g H=-1`$ and $Hg^{-1}d=-d/2$. The corresponding Einstein tensor is $d^2u^\flat\otimes u^\flat$. Thus the limiting full stress contrast is exactly the transported nonnegative density example in section 1, and the normalized curvature limit is bounded on the whole rescaled space. The script checks the tensor contraction with unnormalized integer representatives of all sixty streams.

At finite scale this constructs a conserved total stress from the chosen metric. It does not assert that this tensor is exactly cold dust or that a material observer can create it. The independent physical question is whether controllable stress variations generate bounded curvature responses without prescribing the law in advance.

## 6. Other modes and a failure

There is a second sufficient menu. Take the six future null covectors $(1,\pm e_i)$ for the spatial coordinate basis and the four $(3,-2,-2,\pm1)$, $(3,-2,-1,\pm2)$. For each ordered pair of distinct covectors $d,v$, test $B(d,v v^\top)$ in the parallelism condition. The resulting 540 rows have the same exact rank 170. This is an algebraic alternative only. A null wave with freely chosen nontransverse metric polarization cannot be inferred from free light propagation.

Pure conformal perturbations $H\propto g$ have no Weyl component. Even access to all such perturbations leaves derivatives acting only on Weyl curvature undetected by those symbol tests. The ten spacelike choices alone give 30 pivots for conformal perturbations. This supplies a concrete failure of replacing the needed controls by clock rescaling.

The key unresolved test for the programme is whether independently transportable records can actually realize six total stress contrasts at each chosen spatial frequency while keeping the normalized curvature response bounded. In particular a fixed finite lattice need not admit this continuum limit. The argument makes no claim of physical verification or formal proof-assistant verification.
