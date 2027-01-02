# One round of pressure changes on a regular background

**R593 · A direct test of the response and an error budget**

[Earlier implicit theorem](../Draft-R592/Pressure.md) · [Interpolation](../Draft-R592/ThirtyEight.md) · [Orbit](../Draft-R592/One.md) · [Calculation](limits.py) · [Transcript](limits.txt)

At a sufficiently informative curvature, one can use changes of frame to supply equations that previously required a second round of physical preparations. In the examples below **eight orientations suffice** when zero or one stress component is free at fixed curvature. **Ten suffice with two free components.** The counts are sharp for the direct linear test here. They require a joint rank condition. Flat and highly symmetric backgrounds can fail this condition. The earlier 38-orientation result addresses a different problem and does not need this rank assumption.

For finite measurements the useful quantity is the smallest retained singular value. Narrowing the accessible tilts twentyfold in one test increased the amplification from the joint matrix by more than a factor of 3,400. Even a formally sufficient family of experiments can be useless at a given precision.

## 1. Combine the pressure and frame equations before eliminating any unknown

Use the geometric, smooth implicit constitutive and conservation assumptions of [Pressure](../Draft-R592/Pressure.md). Use one stage of six pressure changes at each chosen normal and the first tangential controls there at two nonparallel normals for constancy. No second-stage preparations are used. Work in fixed units and a local orthonormal frame. For the error estimates all component norms are positive definite bookkeeping norms in this calibration, without giving spacetime a new metric.

Use the double dual $U$ with four upper indices as twenty curvature coordinates. Its Einstein contraction is the fixed linear map $G(U)^{ab}=U^{acbd}g_{cd}$. Write $Y$ for stress variations and $T$ for the actual total stress. Write $V$ for the vertical tangent space, the changes of stress at fixed curvature. Require each chosen timelike covector $n$ to resolve $V$, so $A\mapsto An$ is injective on $V$. An orientation denotes a choice of initial slice, and no rotation of a single measured state creates a new preparation.

Assume the curvature part of the tangent space projects onto all twenty coordinates. This also follows from the observed variations if their curvature columns span, as checked below. Then $d=\dim V=10-c\le2$ for a relation of codimension $c\ge8$. Let $P$ be orthogonal projection onto $V^\perp$ in the Frobenius stress norm. There is a unique map $J$ into $V^\perp$ with $PY=JX$ for every tangent pair $(X,Y)$.

Let $C_i$ have six orthonormal columns spanning the double-dual curvature symbols of normal $n_i$. Normalize $n_i$ to unit component length. Put $Q_i$ equal to orthogonal projection off $`\{A n_i:A\in V\}`$ in component space. Form one linear operator $\mathcal L$ on a map $K$ into $V^\perp$ and a symmetric matrix $S$. Its two blocks are

```math
 \left\{Q_i[(K C_{ij})n_i]\right\}_{i,j},\qquad
 \left\{K(Z U)-P(Z S)\right\}_{Z}.
```

Here $C_{ij}$ is column $j$, and $Z$ runs over three infinitesimal rotations and three boosts, acting on every upper index. The [script](limits.py) fixes their normalization.

* In the exact pressure experiment the curvature changes at each orientation lie in the six-dimensional symbol space by Gauss and Codazzi. Six independent transverse stress changes require six independent curvature changes by resolution. Thus they span that space, and $Y n_i=0$ makes the first block vanish for $J$.
* Lorentz invariance makes $(ZU,ZT)$ tangent to the same constitutive submanifold. The second block vanishes for $(J,T)$ without requiring a physical boost of the laboratory.
* The pairs $(P G,G(U))$ and $(0,g^{-1})$ always lie in the kernel. The first statement uses transversality of the Einstein symbol and equivariance. They are independent since $G$ maps onto all ten components and $d\le2$.

**Joint rank test.** Require rank $208-20d$. This leaves exactly the two displayed directions. Hence
$$
 J=k P G,\qquad T=k G(U)+\lambda g^{-1}.
$$
At each orientation $Y-kG(X)$ lies in $V$ and annihilates $n_i$, so it vanishes. Nonzero pressure excludes $k=0$. On an open region satisfying the test the coefficients are smooth. The first tangential control at two orientations forces both coefficients constant by [Pressure, sections 3–4](../Draft-R592/Pressure.md) or the quantitative argument below. The rank and controls need only hold on a dense open part of a regular region if $J,P$ extend smoothly there and both coefficient formulas extend by continuity with continuous derivatives.

## 2. Exact witnesses and a lower bound

For the witness use bivector order $01,02,03,12,13,23$. Take the symmetric matrix $U$ with diagonal $(2,3,5,7,11,13)$ and unit entries on the two adjacent off-diagonals inside each three-by-three block. The cross-block entries vanish. It obeys the algebraic Bianchi identity. Use the first $d$ columns in the ordered list $(g^{-1},G(U))$ as the vertical basis. The normal covectors are the initial rows of the integer matrix N in [limits.py](limits.py). All are timelike, all resolve these vertical spaces, their curvature symbols span twenty dimensions jointly, and each Einstein symbol has rank six.

To avoid square roots in the exact test, allow $K$ to have all ten output components, and test each vector modulo the nuisance subspace by wedging with its chosen basis. This adds $20d$ free columns and a matching kernel of maps into $V$. The maximal possible rank is unchanged. Elimination modulo 1009 gives these ranks.

| Vertical dimension | 6 normals | 7 | 8 | 9 | 10 | Required |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 189 | 207 | 208 | 208 | 208 | 208 |
| 1 | 162 | 180 | 188 | 188 | 188 | 188 |
| 2 | 120 | 132 | 144 | 156 | 168 | 168 |

A nonzero minor modulo a prime is nonzero over the reals. The two universal kernel directions and all vertical maps give the matching ceiling at saturation. Nonvanishing is open and generic in the joint algebraic parameters. Accessibility in an actual solution is a separate condition. In particular the numerical vertical spaces in this witness do not restrict the abstract theorem to a law with two prescribed scalar parameters.

A normal contributes at most $6(4-d)$ independent rows and the orbit contributes at most $6(10-d)$. Counting gives the lower bounds eight and ten for $d=1,2$. For $d=0$, seven normals would give 168 pressure rows, but each unordered pair shares the square of the dual of $n_i\wedge n_j$. Call it $X_{ij}$. The two ways of evaluating $n_j^T K(X_{ij}) n_i$ agree by symmetry. These 21 row relations are independent for generic seven normals. For each fixed $i$ the six squares $X_{ij}$ form a basis of the six symbol entries generically. Indeed the six projections of the other covectors modulo $n_i$ can have independent symmetric squares, as seen with three basis vectors and their three pairwise sums. This works simultaneously by intersection of finitely many open dense sets. At the $i$ block alone any combination vanishing as a relation of row labels therefore has all incident coefficients zero. Generic maximal rank bounds all specializations, using polynomial spanning columns before orthonormalization. Thus seven give at most $168-21+60=207$. This is a lower bound only for this operator without extra structural information.

## 3. Finite amplitudes, imperfect preparation and response error

Assume the vertical spaces are known from a candidate law or independently bounded. Keep all calibrated units fixed. Uncertain parameters require worst-case gaps and residuals over their uncertainty sets. The six pressure trials alone do not identify every possible vertical space. Use Euclidean norms of the twenty upper-triangle entries of the curvature matrix omitting entry $(2,3)$ in zero-based indexing, Frobenius norms for stresses and arrays, and induced norms where marked “op”.

For orientation $i$, stack the true first variations as six-column matrices $X_i,Y_i$. Hats denote centered difference estimates. Suppose their block errors are at most $e_{Xi},e_{Yi}$. For a smooth family sampled at $\pm h$ with endpoint error $\eta$ and third derivative bound $M$, the corresponding radius is
$$
 e=\eta/h+Mh^2/6,\qquad h_{\rm opt}=(3\eta/M)^{1/3}
$$
when allowed by the trial range and $M,\eta>0$. This follows by Taylor remainder and includes finite amplitude. The bound is sharp for a scalar cubic with opposite endpoint errors. Without derivative control, adding a multiple of $s(s^2-h^2)$ preserves all three sampled values and changes the slope arbitrarily.

Concatenate the blocks, with global errors $e_X,e_Y$ given by root sums of squares. Let $s=\sigma_{20}(\hat X)-e_X>0$. This certifies the required curvature span. Since $JX=PY$,

```math
 \|J\|_{\rm op}\le j=(\|P\hat Y\|_{\rm op}+e_Y)/s .
```

For each block put

```math
 a_i=\sigma_6(C_i^T\hat X_i)-e_{Xi}>0,\quad
 x_i=\|(I-C_i C_i^T)\hat X_i\|+e_{Xi},\quad
 y_i=\|Q_i(\hat Y_i n_i)\|+e_{Yi}.
```

Contractions of column arrays apply to each tensor separately. The true tangents satisfy $Q_i(Y_i n_i)=Q_i((JX_i)n_i)$. Split $X_i$ into its symbol part and remainder. Inverting the six-by-six coefficient matrix of its symbol part bounds the first block of $\mathcal L(J,T)$ at orientation $i$ by $(y_i+j x_i)/a_i$. The orbit block is exact under the hypotheses.

Take a certified positive lower bound $\gamma$ for singular value $208-20d$ of the joint operator on the projected domain in these norms. A nominal value minus an operator perturbation bound suffices after aligning the domain bases. Project $(J,T)$ orthogonally onto the two universal directions to define $k,\lambda$. This choice varies smoothly on any regular region. Singular value decomposition gives

```math
 \boxed{\ \big(\|J-kPG\|^2+\|T-kG(U)-\lambda g^{-1}\|^2\big)^{1/2}
 \le \epsilon=\gamma^{-1}
 \left[\sum_i\frac{(y_i+j x_i)^2}{a_i^2}\right]^{1/2} .\ }
```

In particular for $`L=\|PG\|_{\rm op}`$ the coefficient satisfies

```math
 |k|\le (j+\epsilon)/L,\qquad
 |k|\ge\frac{(\|P\hat Y\|-e_Y-\epsilon(\|\hat X\|+e_X))_+}{L(\|\hat X\|+e_X)}.
```

If the lower bound reaches zero, this inequality alone does not certify a nonzero coupling. An individual actual response obeys the full stress estimate in the next section even when vertical ambiguity remains.

### Can the vertical space itself be calibrated?

An independent stress formula is unnecessary if extra trials can expose the entire ambiguity. Concatenate all trials, including any auxiliary ones, for the span and $j$ bounds. Use the same ordinary pressure trials for the directional rows. Let $B$ have $d$ orthonormal columns in $\ker\hat X$ and put $A=\hat YB$. If the dimension $d$ is known, or is an upper bound, and
$$
 s_A=\sigma_d(A)>e_Y+j e_X,
$$
then the true vertical dimension is exactly $d$ and the sine of the largest subspace angle between $V$ and $`\mathrm{im}\,A`$ is at most $(e_Y+j e_X)/s_A$. Indeed $`\|P A\|_{\rm op}\le e_Y+j e_X`$ because $PY=JX$ and $\hat X B=0$. Thus projection onto $V$ is injective on the measured image. For this preliminary check use $`\|\hat Y\|_{\rm op}`$ instead of $`\|P\hat Y\|_{\rm op}`$ in $j$. The resulting angular enclosure can then be propagated through the rank and error tests. If needed choose $B$ by taking the dominant right singular vectors of $\hat Y$ restricted to $\ker\hat X$. In the exact Einstein-form pressure data alone, $Y=kG X$ and this procedure necessarily finds zero residual. The additional independent tangent variations are a real resource.

**A computable gap allowance.** Use all ten stress outputs for $K$ and replace each orbit block by $P[K(ZU)-ZS]$. The extra vertical columns vanish identically, so the nonzero singular values are unchanged. Let $a$ be the angular sine bound above and $b_i$ the smallest singular value of $A\mapsto An_i$ on the nominal vertical space with orthonormal domain basis. For $`a<b_i`$ the true space is also resolved, and $`\|Q_i-\hat Q_i\|_{\rm op}\le a/b_i`$. Indeed projection of any nominal vertical unit matrix to the true space changes its contraction by at most $a$. Division by $b_i$ bounds the distance of each nominal image unit vector to the true image, proving full dimension and the projector bound. Interchanging the roles gives the conservative true resolution bound $\nu_i\ge b_i\sqrt{1-a^2}-a$ by projecting a true unit matrix back. For $d=0$ omit the vertical correction.

With fixed normals, a curvature error at most $e_U$ and Lorentz action matrices $Z_R,Z_T$ on curvature and stress coordinates, subtract from the nominal joint singular value at most the following conservative operator uncertainty allowance, also accounting separately for numerical SVD error:

```math
 \left[
 \sum_i (a/b_i)^2+
 \sum_Z\left(
 a\sqrt{\|Z_R\hat U\|^2+\|Z_T\|_{\rm op}^2}
       +\|Z_R\|_{\rm op} e_U
 \right)^2
 \right]^{1/2}.
```

The pressure block for each orientation before $Q_i$ has norm at most one because its six columns are orthonormal inputs and the covector has unit length. The orbit term follows by perturbing the projector and curvature in turn. This estimate is conservative when several residuals use the same coordinates. A nonpositive remaining gap gives no certificate.

## 4. A bound on variation of the coupling

Here is a finite implementation of the derivative step. Use normal coordinates with orthonormal frames parallel along radial geodesics for the background and separately for each first trial. Identify points by those coordinates. At the centre all connection and frame derivative terms vanish in each trial. Use the same smooth coefficient functions $k(q),\lambda(q)$ of the background coordinates throughout the comparison. For one trial let
$$
 Z=G(X),\qquad D=Y-kZ
$$
as fields near this centre. Conservation and Bianchi in the individual normal charts imply exactly at the centre
$$
 \partial_a D^{ab}=-Z^{ab}\partial_a k.
$$
The derivative is in matched coordinates. Neither $Y$ nor $Z$ needs to be conserved with the background connection everywhere. At each neighbouring point they come from tangent pairs on the common relation. Thus $`\|PD\|\le\epsilon\|X\|`$ from section 3 there.

Choose two resolving normals for these estimates. For each, take a component-orthonormal basis consisting of the normalized covector $n$ identified with its coordinate column, and three component vectors $v$ in $\ker n$. This decomposition is for the coordinate divergence. The three latter directions are physical tangents to the initial slice at the centre. Let $\nu>0$ bound below the least singular value on $V$ of $A\mapsto An$, and set $1/\nu=0$ if $d=0$. For any symmetric matrix $B$,

```math
 \|B\|\le\|PB\|+(\|Bn\|+\|PB\|)/\nu.
```

Indeed subtract its orthogonal projection to get a vertical tensor. Consequently at the centre use

```math
 b=\epsilon\|X\|+(\|Yn\|+|k|\|Zn\|+\epsilon\|X\|)/\nu
 \quad\Longrightarrow\quad \|D\|\le b .
```

For each of the four component directions $u$ repeat the response test at the two neighbouring background points $\pm r u$ and bound $`\|PD\|`$ there by $m$ using section 3. Take worst-case bounds over these directions. Assume bounds $M_3$ on the third directional derivatives of $PD$ along these segments and $H$ on $`\|\partial_uP\|_{\rm op}`$ at the centre. Then

```math
 \|P\partial_u D\|\le f=m/r+M_3 r^2/6+Hb .
```

One may substitute independently established regularity moduli or tighter certified derivative estimates. For the three tangential directions put

```math
 l=\max_v\big(\|(\partial_vY)n\|+|k|\|(\partial_vZ)n\|\big),
 \qquad w=\|Zn\|.
```

Here $n$ is held at its central components. Slice-normal derivatives must be converted using the measured change of the normal, including the second fundamental form. In exact preserved-slice data the conversion can leave terms involving the nonzero spatial changes times that form. To avoid a spurious penalty one may choose a slice with zero second fundamental form at the centre when the preparation allows it, or use the correction below. In all finite cases the displayed component bounds are sufficient as written. These mixed derivatives can themselves use centered differences, with propagated readout error and a new derivative bound.

Applying the vertical bound to each tangential derivative gives

```math
 \|\partial_v D\|\le f+(l+w\|dk\|+f)/\nu .
```

In the normal derivative term of the divergence, $Q_i$ kills the vertical part after contraction with $n$. Hence for this trial

```math
 \|Q_i Z\,dk\|\le 4f+3(l+f)/\nu+(3w/\nu)\|dk\|.
```

Stack the matrices $Q_i Z$ over all twelve trials. Let $\sigma$ be a lower bound for their smallest singular value including readout and differencing error. Denote root sums of squares over the twelve rows of trials by $`\|\cdot\|_2`$. Whenever the denominator is positive,

```math
 \boxed{\ \|dk\|\le
 \frac{\|4f+3(l+f)/\nu\|_2}{\sigma-\|3w/\nu\|_2} .\ }
```

The gap is strictly positive for exact full transverse controls. If a covector has a nonzero tangential part, its contractions with all six transverse stresses span three directions and cannot lie in the at most two-dimensional discarded image. The two normals have no common line. This explains why angular separation matters twice.

**Moving normal correction.** Let $n_v$ denote the spatial derivative of the normalized background normal along the slice. For a tighter tangential estimate replace $l$ with

```math
 \max_v\left(
 \|(\partial_vY)n+Y n_v\|+
 |k|\|(\partial_v Z)n+Z n_v\|+b\|n_v\|
 \right).
```

The identity obtained by subtracting $D n_v$ verifies this directly. In matched normal charts, exact first-order preservation of the second fundamental form and alignment of the central tangent planes give the same $n_v$ to first order in each trial. The first two norms then vanish under the first tangential controls of R592. Any mismatch of that alignment or extrinsic curvature must be included if these expressions are estimated from slice data.

For $\lambda$ apply the same centered bound to the background residual $F=T-kG(U)-\lambda g^{-1}$. If $`\|F\|\le m_F`$ at the eight neighbours of one component basis and its third directional derivatives are at most $M_F$, conservation gives

```math
 \|d\lambda\|\le \|G(U)\|_{\rm op}\|dk\|+4(m_F/r+M_F r^2/6).
```

Here $g^{-1}$ is an isometry of the component norms in the central orthonormal frame. To get bounds across a region, integrate along paths using calibrated local frame speeds and genuinely uniform bounds. Estimates at isolated points cannot guarantee such uniformity. The limiting rates require control of regularity and of the gaps as sample spacing decreases.

## 5. Numerical stress tests

Run **python limits.py** with Python 3.11 and NumPy. Exact ranks use integer arithmetic modulo 1009. The singular values below are numerical illustrations, without interval certification. They use the displayed $U$, two free components, sixteen orientations and the first two for the gradient calculation. For each orientation the nominal curvature columns are orthonormalized symbols with $Y=G(X)$. Scaling the spatial entries of every normal before component normalization gives the following.

| Tilt scale | Joint gap | Curvature span gap | Two-normal gradient gap |
|---:|---:|---:|---:|
| 1 | 0.002120 | 0.5153 | 0.5278 |
| 0.2 | 0.00003499 | 0.02554 | 0.1364 |
| 0.05 | 0.0000006156 | 0.001609 | 0.03446 |

At full tilt with exact central calibration and endpoint block errors $10^{-9}$ in each of $X,Y$ before differencing, a unit third derivative bound and optimal amplitude give a joint bound about 0.03243 in these units. Here the ideal readings are used as nominal measurements. The conservative computation uses $`\|\hat X\|_{\rm op}\le4`$ and $`\|P G\|_{\rm op}=2`$. Raising that noise to $10^{-6}$ makes the bound about 3.25. These are worst-case envelopes for synthetic readings. There is no claim to that precision in an experiment.

The calibration control adds two pure vertical changes to the synthetic data. At Frobenius noise $10^{-5}$ the measured subspace sine is about $1.82\times10^{-6}$ against the conservative upper bound $1.43\times10^{-4}$. These two added directions are an assumed calibration resource.

At zero curvature the orbit block contains no $K$ terms, and ten double-dual maps still pass the pressure block modulo projection for the displayed vertical space. The one-round criterion fails there. Loss of this certificate is not evidence that a physical law changes. The older repeated-preparation result handles cases in which the new rank is absent.

The largest missing empirical inputs are the physical accessibility of these pressure changes, the calibrated vertical spaces, bounds on higher derivatives and the handling of the controller's own stress. Conservation, a local algebraic relation, its regularity and a four-dimensional Lorentz geometry are assumptions throughout.
