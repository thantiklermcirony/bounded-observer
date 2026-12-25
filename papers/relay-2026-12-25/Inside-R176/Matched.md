# Three regions, one clock and a tensor wave

**Daniel John Murray · Bounded Observer · R176 · Working mathematical paper**

[Guide](README.md) · [Clock classification](Control.md) · [A second route](Expansion.md) · [Lean](ClockSlice.lean) · [Checks](Checks.md)

Can two initial measurements of expansion predict a local wave speed without deciding in advance how fast the clock runs? Within a class of canonical models the answer is yes, with a qualification. The comparison has to give a nonzero response and use the same material state. A third region then provides a test with no fitted parameter left. One can place the regions in the **same connected solution of the initial constraints**.

This argument depends on the smooth nonzero-response classification in [Control](Control.md), a written proof. The scalar identity and its passage from local to finite observations have a [formal proof](ClockSlice.lean). The construction of the slice and identification of the wave operator are separate calculations.

## 1. What to measure

Use the three-dimensional smooth canonical setting and free local initial derivatives of [Control §§1–2](Control.md). Use the same scalar clock $T=\phi^0$ at every mark. Its response is nonzero, and unit normal advance of this reading preserves the constraint to first order on the given open family. Use zero shift or rates along the normal. Work in one regular chart without additional constraints or external spatial structure. Retain the curvature rank condition of that paper. Here

$$
 x=\pi/\sqrt{\det h},\quad y=\mathrm{Ric}(h)-Rh/2,\quad
 q_A=p_A/\sqrt{\det h},\quad k^A=d\phi^A .
$$

Use the metric $h$ to raise indices, and a local orthonormal frame for matrix notation. A mark is isotropic in point values, $x=XI$, $y=YI$, $k=0$. Fix **all** the $\phi,q$, including the momentum per volume of the clock. Take marks on one connected smooth level curve of these data. The regularity assumptions allow sufficiently close marks on a common arc. A spatial connection through different matter values by itself does not imply this level-curve condition.

For an infinitesimal comoving volume $V$ and its normal rate define

$$
 E=\frac{1}{3}\frac{\partial_t\log V}{\partial_t T},\qquad Y=-R/6 .
$$

The factor of three converts volume expansion to fractional linear expansion. $R$ is intrinsic scalar curvature of the spatial slice. A positive-curvature three-sphere has negative $Y$. Equation (14) in [Expansion](Expansion.md) uses $L=3E$. The readings are instantaneous and need an actual way to compare volumes, curvature and the same scalar clock. A common regraduation of the clock rescales every $E$ by the same factor at matched marks.

For three marks write $e_i=E_i^2$. The prediction is

$$
 (e_2-e_1)(Y_3-Y_1)=(e_3-e_1)(Y_2-Y_1).                         \tag{1}
$$

Two distinct $Y$ values determine a straight line. If its slope $S$ is positive, the selected gravitational branch has the Einstein relative sign. In this case the local tensor wave speed squared in this clock's units is $S$ at each mark. Negative $S$ gives the opposite sign and fails the real propagating tensor test. Zero $S$ does not justify the nonzero-response classification. Two points alone always fit a line.

## 2. How the comparison selects a branch

Solve the constraint per volume as $q_0+H(x,y,\phi,q_j,k)=0$ for the other labels $j\ne0$. Denote its two matrix gradients by $A=H_x,D=H_y$. By spatial covariance at the isotropic marks $A=aI,D=dI$. For any original regular representative $F$ the two ratios on its zero surface are $A=F_x/F_{q_0}$ and $D=F_y/F_{q_0}$. Hence $E=a/2$. An arbitrary lapse and a nonzero multiplier of $F$ drop out of the measurement. This cancellation does not supply the preservation hypothesis.

Write $P=D\times dA-A\times dD$ with the polarized cofactor of Control. Distinguish the differential symbol from the scalar coefficient $d$. Put $`\tau=\mathrm{Tr}_{\mathrm{Sym}_3}P_x/6`$. By the highest derivative test (3) of Control, $P_x[U]=BU+UB^T$. At isotropy $B$ commutes with all rotations, hence $`P_x=\tau\,\mathrm{Id}`$. Evaluating on $I$ gives $\tau=d a_X-a d_X$, since $I\times I=I$. Also $H_X=3a,\ H_Y=3d$, so $a_Y=d_X$.

Along any regular matched curve parametrized by $t$ we have $aX'+dY'=0$. This parameter labels preparations and has no role as clock time. Direct multiplication gives

$$
 (E^2)'=\frac{a}{2}(a_X X'+d_X Y')=-\frac{\tau}{2}Y'.             \tag{2}
$$

This works at zero expansion and through turns in the parameter. We have yet to establish constancy of $\tau$.

At a point with $\tau\ne0$ the matrices $A,D$ cannot both vanish. One is therefore definite at this isotropic point. Here is a direct verification of the simple-root requirement in Control. Hold $y$ and the free matter arguments fixed, vary $x$ by a traceless matrix $U$ with three distinct eigenvalues, and let $q_0$ adjust. Since $I\times U=-U/2$ and the map $I\times$ is invertible, $`d\,\delta A-a\,\delta D=-2\tau U`$. For $d\ne0$ the derivative of $D^{-1}A$ is $-2\tau U/d^2$. The unperturbed matrix is scalar, so its perturbed eigenvalues split to first order. Exchange $A,D$ if needed. The variations used for this proof need not themselves be matched marks. Thus every such point has a neighborhood on which [Control](Control.md) applies.

## 3. From a local response to a finite comparison

On an active neighborhood, divide (2) of Control by its constant $c$. Write $C=\mathrm{sign}(\tau)/c^2$, $z=x+r y+bI$, with $r$ constant, $b=b(\phi)$ and $`Q(z)=\mathrm{tr}(z^2)-(\mathrm{tr}\,z)^2/2`$. The new defining function is

```math
 F=\mathrm{tr}\,y-CQ(z)+M(\phi,q,k).
```

Here $M$ includes the division by $c$. At the marks put $Z=X+rY+b$ and $v=M_{q_0}\ne0$. Directly,

$$
 Y+CZ^2/2+M/3=0,\qquad a=CZ/v,\qquad d=(1+rCZ)/v .
$$

In computing $d a_X-a d_X$ the derivatives of $v$ cancel, including those due to varying $q_0$. Thus $\tau=C/v^2$. In a matched comparison $v$ is fixed locally. The coefficient $\tau$ is continuous on the entire curve. If it takes a nonzero value, the set on which it takes that particular value is open by local constancy and closed by continuity. Connectedness makes the value global. Otherwise $\tau=0$ throughout. Integrate (2) to obtain

$$
 2(e_2-e_1)=-\tau(Y_2-Y_1),\qquad S=-\tau/2 .                   \tag{3}
$$

The second formula uses distinct curvatures. It proves (1) without assuming a nonzero response everywhere, without analyticity, and without knowing the clock conversion. A difference in $e$ certifies both a curvature difference and nonzero response. The Einstein sign of Control corresponds to $\gamma=-2C>0$. A shared change of clock units preserves the sign.

[ClockSlice.comparison](ClockSlice.lean) proves the finite identity on a real parametrization from the differential inputs and local constancy where nonzero. A smooth open arc can be reparametrized by the real line. The identity passes to endpoints by continuity and along successive arcs by addition.

**How far does nonzero response extend?** On a connected open slice of point variables at fixed $\phi$ containing an active isotropic point, remain in the same regular clock chart and maintain the hypotheses of Control. Suppose the gradient pair never vanishes simultaneously. The active component is then the entire slice. Indeed, the connected active component in the ambient chart containing the point has the simple-root witness. On it put $l=\sqrt{|\tau|}$, $`s=\mathrm{sign}\,\tau`$ and use Control's normalization before dividing by $c$,

```math
 A/l=(s/c)(\mathrm{tr}\,z\,I-2z),\qquad D/l=r A/l+cI .
```

On the connected portion at fixed $\phi$, $r,c,b$ are constant. They agree on overlaps since $r$ is the ratio of the two transport coefficients, $cI=(D-rA)/l$, and the invertible map $`z\mapsto\mathrm{tr}\,z\,I-2z`$ recovers $b$. A finite boundary point within the slice with $\tau\to0$ would force $A,D\to0$. This contradicts the assumption. Local connectedness now gives the claim. This continuation is limited to the indicated fiber. [Surface §10](Surface.md) shows how a running clock can survive at a joint zero of both gradients.

## 4. A second use of the slope

Use the canonical momentum translations in [Control §7](Control.md), including the compensating translation of $q$. They leave $h$ and the scalar reading unchanged. In these variables the constraint per volume reads $-R/2-CQ(z)+M'$ with the same $`v=M'_{q'_0}`$ at the mark. The clock lapse is $1/v$ in this representative. Work about the homogeneous core of §5 and freeze the principal coefficients. Take a transverse, traceless metric perturbation $g$ and its translated momentum perturbation $p$ in orthonormal coordinates. These modes obey the linearized principal constraints. The first-order changes of the scalar terms, metric trace and lapse vanish in the tensor sector by isotropy. No scalar perturbation is needed.

The highest spatial derivative of the Ricci perturbation on these modes is $-\Delta g/2$ with vanishing scalar trace. The lower-metric variation of the integrated $-R/2$ term has Einstein tensor coefficient $+1/2$. Thus, keeping the momentum term of the first equation and the two spatial derivatives of the second, Hamilton's equations give

```math
 v\,\partial_T g=-2C p+\text{terms in }g,\qquad
 4v\,\partial_T p=\Delta g+\text{lower orders}.
```

Only the principal second-order equation is asserted. Changes of the background or of $v$ in time enter lower orders. Eliminating $p$ gives

```math
 \partial_T^2 g=S\,\Delta g+\text{lower orders},\qquad
 \boxed{\ S=-C/(2v^2)=\frac{E_2^2-E_1^2}{Y_2-Y_1}\ }.             \tag{4}
```

For positive $S$ this compares the squared local short-wavelength tensor speed to the curvature slope in identical length and clock units. In units of fractional **volume** expansion $L$, use the slope of its square divided by nine, namely $\Delta(L^2)/(9\Delta Y)$. The prediction concerns tensor characteristics. A scalar sound speed can differ. Linearization about initial data does not prove existence of a full evolution, suitability of a finite wave packet, or a stable matter sector.

The positive branch recovers a familiar relation. In proper units for ordinary Einstein gravity the homogeneous expansion equation gives a unit coefficient for $-R/6$ at fixed energy density and tensor waves have unit speed. The question here is how much can be recovered before fixing that gravitational law and choosing proper time. A successful comparison alone would not distinguish this framework from Einstein gravity. For context see [Friedman's notes, chapters 6–8](https://arxiv.org/abs/2308.09826), [Baumann's lectures](https://arxiv.org/abs/0907.5424) and the broader Hamiltonian possibilities in [Mukohyama and Noui](https://arxiv.org/abs/1905.02000) and [Lin](https://arxiv.org/abs/1811.02467).

## 5. Can the three marks coexist?

Matching three unrelated model histories would leave a serious question about the observer's access. Here are two constructions of one connected initial slice. They solve constraints and leave the engineering of detectors and communications open.

**Smooth regions with homogeneous interiors.** Begin with a small connected space-form patch of sectional curvature $-Y_1$, momentum $X_1 I$ and fixed matter. Insert disjoint smaller balls with interiors of curvature $-Y_j$. Take the centers in background normal coordinates. In each ball identify the two constant-curvature metrics in normal coordinates centered there, then interpolate by a smooth cutoff equal to one on the core and zero in a neighborhood of the boundary. For ball radius $\epsilon$ sufficiently small the metric differences through derivative order $m=0,1,2$ are $O(|Y_j-Y_1|\epsilon^{2-m})$. This follows by differentiating the radial space-form metric whose transverse length function solves $f''=Yf,\ f(0)=0,\ f'(0)=1$. Each cutoff differentiation costs at most a factor of order $1/\epsilon$. Consequently $y-Y_1 I=O(|Y_j-Y_1|)$ even in the transition, with $I$ always the identity in the actual metric.

For distinct curvatures set in each ball

$$
 x=X_1 I+B_j(y-Y_1 I),\qquad B_j=\frac{X_j-X_1}{Y_j-Y_1}.
$$

Keep $x=X_1I$ elsewhere. Both definitions agree on background annuli, so no derivative of a step in $B_j$ appears. The contracted Bianchi identity makes $`\mathrm{div}\,x=0`$ everywhere. The momentum change is $O(|X_j-X_1|)$, including when $B_j$ is large. Take all $\phi$ spatially constant and all $q_j$ except $q_0$ constant. The momentum constraint is exact. Define $q_0=-H$ throughout, which gives the prescribed same value at each core and allows the clock momentum to vary in the collars. For sufficiently nearby data the point values stay in the clock chart. The construction requires the indicated profiles to be admissible, including any restrictions on higher derivatives. At fixed radii any fixed finite number of derivatives can be kept close by decreasing the contrasts.

**Analytic marks and a direct calculation.** There is a second method even when a cutoff would break analyticity. On a small annulus choose the spatial metric and radial and tangential momentum eigenvalues

$$
 h=dr^2+f(r)^2d\Omega^2,\qquad
 x=(A,B,B),\qquad B=A+\frac{fA'}{2f'} ,
$$

with $f,f'>0$. Here $A,B$ denote radial functions only. The radial and tangential sectional curvatures are $-f''/f$ and $(1-f'^2)/f^2$. Thus

```math
 y=\left(\frac{f'^2-1}{f^2},\frac{f''}{f},\frac{f''}{f}\right),
 \qquad (\mathrm{div}\,x)_r=A'+2(f'/f)(A-B)=0 .
```

Take a base function $f_0$ for curvature $-Y_1$. At finitely many distinct radii prescribe

```math
 f_i=f_0(r_i),\quad f'_i=\sqrt{1+Y_i f_i^2},\quad f''_i=Y_i f_i,
 \quad A_i=X_i,\quad A'_i=0 .
```

A polynomial Hermite correction to $f_0$ and a Hermite interpolant for $A$ realize these data. For fixed radii in a compact annulus the corrections to the base solution go to zero in each fixed finite derivative norm with the contrasts. Solve for the remaining momentum as above. This yields isotropic point values at the marks. Distinct homogeneous **open** interiors would generally be incompatible with analytic continuation. For the wave calculation one can use the smooth cores, or use the local frozen principal symbol at the marks after canonical translation.

## 6. An exact example and a way to fool the test

[The replay](matched.py) builds the entire annulus with rational polynomial coefficients. Use the representative

```math
 F=\mathrm{tr}\,y+2Q(x)+1+(q^2+|k|^2)/2 .
```

Here $C=-2$, $k=0$ on this slice, and the positive clock solution has $`q^2=-2(\mathrm{tr}\,y+A^2-4AB+1)`$. Match $q=2$ at radii 1, 2 and 3. The tested marks satisfy $Y=X^2-1$. The construction starts at $X_1=1$ and chooses two more rational values by intersecting $p^2=1+r^2(X^2-1)$ with lines through $(1,1)$, where $p=f'$. It solves the interpolation system and bounds the resulting functions over the **whole** radial interval by sums of absolute polynomial coefficients in $r-2$.

[The output](matched.txt) gives $f>0.965$, $f'>0.857$ and $q^2>0.827$ throughout. The momentum and contracted Bianchi equations pass as polynomial identities. The first two marks give $S=1/4$. The residual at the third is zero in rational arithmetic. The independent calculation of the principal coefficient gives speed $1/2$ per unit of the chosen field. These are compatible calculations from one constructed model. No universal dimensionless speed is predicted by the number $1/2$.

For a negative control allow a second identical free scalar. At the third mark replace $(q_0,q_1)=(2,0)$ by $(6/5,8/5)$ with the same total energy. Keep the first field as clock. The predicted third reading now misses by about 0.444 in squared expansion units. The geometry and energy agree exactly. The scalar used to time the experiment has slowed. A field rotation performed **also** on the clock definition would be a different test.

## 7. Can the observer correct a clock mismatch?

The preceding failure suggests a stronger comparison on a known active positive branch. If a local tensor speed can be measured **independently at each mark**, full material matching can be relaxed for a different test. Keep the canonical normalization of §3 and a common spatial length convention. Let $w_i=c_{\mathrm{tensor},i}^2$. Apply the shell equation, clock reading and principal coefficient separately at each point,

$$
 Y_i+C Z_i^2/2+M_i/3=0,\qquad 2v_i E_i=C Z_i,\qquad 2v_i^2 w_i=-C.
$$

Eliminating $Z_i,v_i$ gives a quantity accessible to the observer,

$$
 \boxed{3\left(E_i^2/w_i-Y_i\right)=M_i.}                         \tag{5}
$$

This is the source term in the stated, curvature-normalized constraint, including any potential or vacuum contribution. Its identification with a laboratory energy density requires an independent calibration. The shift $b$ is already absorbed in $Z$ and its accompanying momentum convention matters. Each clock may be rescaled **separately** by any nonzero factor at its mark. Expansion and wave speed must use the same local time standard, so their squared ratio is invariant. For any two such marks,

$$
 E_2^2/w_2-E_1^2/w_1=Y_2-Y_1\quad\Longleftrightarrow\quad M_2=M_1 .
$$

[Lean](ClockSlice.lean) checks these implications in energy, clocks and equalSource. In the failed control above the tensor speed per first-field tick changes from $1/2$ to $5/6$. The corrected source is **3 in both cases**. Using the first speed for both would give a false change. This exact recovery uses a second reading of the same geometry. It cannot reconstruct which material fields carry the energy. In standard gravitational units the relation is a form of the homogeneous Friedmann constraint with the wave speed used to set the time scale.

There are two different experiments. For (4) predict the wave coefficient **before** reading the wave, using matched matter. For (5) use measured wave speeds to compare the sources, then test those against an independent matter measurement or controlled equal-source preparation. Using (5) to define the source and immediately substituting it back would test nothing.

## 8. A falsifiable comparison within the model class

Fix a material reading, its calibration, volume transport and the three matched preparations before testing the third. Use the first pair for (3). Test (1) and, on the positive branch, (4). With errors, propagate joint allowable ranges for the curvature, expansion, clock conversion, material mismatch and finite-wavelength effects. If the first curvature difference can include zero, do not report a fitted slope. Reject the conjunction of assumptions if the independent residuals cannot contain zero within justified errors. A discrepancy alone cannot identify which premise failed.

The chart, control of momenta per volume, matching of all fields, three-dimensional canonical model and free local variations are substantive inputs. A real observer still needs a way to identify matched regions and estimate the tensor characteristics with the measuring devices present. The calculation solves a local initial-data compatibility problem. It gives no observational evidence for the wider programme and no global theorem of cosmological evolution.
