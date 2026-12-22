[All studies](../../ORDER.md) · [Original source](../../collection/The-Ninth-Tick/Source.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What a moving source forces the reader to distinguish

**Bounded Observer · Linear response, a six-input test and a limitation of scalar clocks · 20 December 2026**

A spherical clock profile can be made to agree with a solar test. There is a harder consistency question. If the source and the measuring apparatus exchange places, or move sideways together, does the very same response law still work?

With explicit linearity and relativity premises, the response of a mass at rest fixes the entire bilinear response to conserved stresses at a given spacelike transfer. It needs six independent real components there. A single scalar in a fixed frame fails even for a pair of light streams. This conclusion gives a target for the microscopic rule. Its universality and dynamical implementation are open.

[Continuum clock](Clock.md) · [External tests](Rays.md) · [Solar response](Stretch.md) · [Finite checks](../../collection/The-Ninth-Tick/source.py) · [Numbers](../../collection/The-Ninth-Tick/source.json) · [Algebra](../../collection/The-Ninth-Tick/Source.lean)

## 1. What the rest experiment measures

Use units with $c=1$ and signature $(-,+,+,+)$. Give a weak positive potential $\Phi$ the sign convention of a slow-particle energy decrease. Put
$A=1-\Phi+O(\Phi^2)$ and $B=1+\gamma\Phi+O(\Phi^2)$. The waiting density is $T=B/A$. The positive dispersion in [Clock](Clock.md) at fixed coordinate momentum is

```math
E_\Phi=A\sqrt{m^2+|\mathbf p|^2/B^2},
\qquad -\left.\frac{dE_\Phi}{d\Phi}\right|_0
=E+\gamma|\mathbf p|^2/E .
```

For a stream with stress $X^{\mu\nu}=p^\mu p^\nu/E$ per unit number density, the response is $X^{00}+\gamma\sum_i X^{ii}$. The calibrated value $\gamma=1$ makes it $2E-m^2/E$. Thus the spatial response matters for a moving probe even if it has almost no effect on the rest calibration. The identification of these mechanical derivatives with charges sourcing the same field requires reciprocity or a common action. It does not follow from propagation on a prescribed background.

## 2. A uniqueness test under changes of frame

Fix a nonzero spacelike Fourier transfer and choose labels in which $q=(0,0,0,k)$. Strip off the common scalar propagator and coupling at that transfer. Consider real symmetric amplitudes with $q_\mu X^{\mu\nu}=0$ and similarly for $Y$. Their last row and column vanish. Complex Fourier amplitudes follow by extension. Write $X:Y=X^{\mu\nu}Y_{\mu\nu}$ and $`\mathrm{tr}\,X=\eta_{\mu\nu}X^{\mu\nu}`$.

Assume the following.

1. The first response $K(X,Y)$ is bilinear on this stress space and depends on no hidden source labels. Scalar momentum dependence may remain in the stripped normalization.
2. The rest-source rule $K(X,e_0 e_0)=X^{00}+\gamma(X^{11}+X^{22})$ applies to all probes in a spanning class.
3. The same calibrated rule holds in the rest frame of each inertial dust source transverse to $q$. The frame comparison uses ordinary Lorentz transformations and a common normalization of stress. It suffices to test the six velocities below. These boosts preserve this transfer. This is a substantial relativity assumption beyond the one-particle limit.

For a unit timelike $u$ orthogonal to $q$, the time-time component in its rest frame is $X:u u$ and the spatial trace is $`\mathrm{tr}\, X+X:u u`$. Therefore

```math
K(X,u u)=(1+\gamma) X:u u+\gamma\mathrm{tr}\,X.
```

Since $\mathrm{tr}(u u)=-1$, linear extension gives the unique answer

```math
\boxed{K_\gamma(X,Y)=(1+\gamma)X:Y-\gamma\mathrm{tr}\,X\,\mathrm{tr}\,Y.}
```

To see uniqueness explicitly choose dust velocities $(0,0),(\pm1/2,0),(0,\pm1/2),(1/2,1/2)$. Rescale each dyad to $Y^{00}=1$. Its six coordinates in order $00,11,22,01,02,12$ are $(1,x^2,y^2,x,y,xy)$. These six rows have determinant $-1/64$ in the order $0,+x,-x,+y,-y,xy$. They span even though each preparation is timelike. They can be regarded as velocity streams modulated in the transverse $z$ coordinate. Signed perturbations around positive backgrounds are sufficient for linear tests.

At $\gamma=1$, the result is twice the trace-reversed contraction. The factor two sets $K(e_0e_0,e_0e_0)=1$. This matches the **tensor numerator** of linearized general relativity for conserved sources. In harmonic gauge the trace-reversed metric perturbation obeys the wave equation sourced by $-16\pi G T_{\mu\nu}$, as in [McGreevy, p. 111](https://physics.ucsd.edu/~mcgreevy/f13/225A-lectures.pdf#page=111). Contracting the reconstructed perturbation with another stress removes longitudinal gauge terms by conservation. We have assumed neither a particular propagator denominator nor the field equation in the uniqueness test. Accordingly it cannot select the inverse-square force, value of $G$, retarded propagation, nonlinear self-interaction or radiation. The sources here are virtual or stationary Fourier components, not the two freely propagating wave polarizations.

## 3. How many independent responses are required?

In the displayed coordinates the symmetric matrix for $\gamma=1$ is

```math
\begin{pmatrix}
1&1&1&0&0&0\\
1&1&-1&0&0&0\\
1&-1&1&0&0&0\\
0&0&0&-4&0&0\\
0&0&0&0&-4&0\\
0&0&0&0&0&4
\end{pmatrix}.
```

The first block is $2I-r r^\top$, $r=(-1,1,1)^\top$. The six eigenvalues are $2,2,-1,-4,-4,4$. More generally the determinant is $8(1+\gamma)^5(1-2\gamma)$, nonzero throughout the solar calibration range. The response matrix on the six dust inputs has determinant $-1/16$ at $\gamma=1$. A perturbation of the displayed coordinate matrix of operator norm below one cannot reduce its rank, by its least singular value.

Any linear first response of the form $L(X)^\top D R(Y)$ through $r$ real numbers at this fixed real transfer has rank at most $r$. Six suffice by using the coordinates themselves. Even if source and detector use different maps, fewer cannot do it. Subtracting the product of the two normalized rest responses leaves rank five by elimination on the first pivot. Hence **five independent directions are still missing after the scalar rest fit**. If stationary currents are disallowed but arbitrary spatial stresses remain, the restricted rank is four. This count concerns the total linear map, including any direct contact response. It counts neither fundamental fields nor physical particles. A field with internal components, constraints or nonlocal structure can provide several response directions.

**Smallest obstruction.** Consider two directed light streams in the plane, $\ell_\pm=(1,\pm1,0,0)$, $X_\pm=\ell_\pm\ell_\pm$. On those sources alone

```math
\left(K_1(X_i,X_j)\right)=\begin{pmatrix}0&8\\8&0\end{pmatrix}.
```

Each individually has the same scalar rest response 2. Multiplying those responses predicts 4 everywhere. No rank-one matrix improves the worst absolute discrepancy below 4, because both diagonal magnitudes would be less than 4 while both off-diagonals exceeded 4, contradicting vanishing determinant. [Source.lean](../../collection/The-Ninth-Tick/Source.lean) checks this inequality and separation of the six tests. At fixed transfer these are statements about a linear interaction kernel. They are not a forecast of the trajectories of two isolated infinite laser beams.

## 4. An independent check involving rotation

For a stationary axisymmetric body with an otherwise fixed mass distribution, reversing its spin reverses the mass currents. In a model where the only gravitational variables are two time-independent scalars $A,B$, even under reversal and producing the diagonal metric in [Clock](Clock.md), this operation leaves the metric unchanged. Relative to a fixed inertial frame at infinity it has no spin-odd dragging response. A geodetic drift for a moving gyroscope remains possible. Spin transport is assumed to use this same metric, with no separate interaction with the Earth's rotation.

[Everitt et al., Gravity Probe B, Fig. 1 and final results](https://arxiv.org/pdf/1105.3456#page=1) report a west–east frame-dragging drift of $-37.2\pm7.2$ milliarcseconds per year, against $-39.2$ predicted by general relativity. See also the [published result](https://doi.org/10.1103/PhysRevLett.106.221101). Interpreting the published separation between the geodetic and frame-dragging components as in that analysis, zero is 5.17 quoted uncertainty units from the fitted component. The Einstein prediction is 0.28 units away. The team used a near-polar orbit and modeled gyroscope torques, reference-star motion and other systematics. Earth was not physically reversed. We have compared an inferred coefficient under those modeling assumptions, without a raw telemetry refit or new significance claim.

This comparison challenges an extension of the static model to rotating sources that leaves the whole spin-odd sector absent. A purely spherical exterior calculation makes no prediction about that sector until extended. A coordinate rotation could generate off-diagonal components even in flat spacetime. The comparison fixes the reference at infinity, and calls for a physical relative drift. Agreement with one fitted dragging component would still fall well short of testing all six independent linear responses.

## 5. What a third site type buys

For a prescribed Schwarzschild metric in isotropic radius, put $u=\mu/r$ on the exterior branch. Its $T=(1+u/2)^3/(1-u/2)$ and $B_S=(1+u/2)^2$ give a nonlinear arc. On the part $1\le T\le2$, a medium drawn from the following three fixed types has exactly those means in the continuum.

| Type $(N,B_{\rm site})$ | Local fraction |
|---|---:|
| $(1,1)$ | $2-T$ |
| $(2,1)$ | $1+T-2B_S$ |
| $(2,3/2)$ | $2(B_S-1)$ |

They sum to one and give means $T,B_S$. They are nonnegative since $1\le B_S\le\sqrt T\le(1+T)/2$, where $B_S^2/T=1-u^2/4$. Two given types supply only a straight segment, so three are necessary and sufficient for this *whole arc* under the arithmetic mixing assumptions of Clock. At the nominal solar surface the extra middle type has fraction $5u^2/4+O(u^3)$, about $5.63\times10^{-12}$, or one in $1.78\times10^{11}$ sites. This is a resolution cost for the stated encoding. It is not a prediction of a physical lattice size.

For $K$ types use the cumulative target fractions minus the assigned counts as deficits in each row. At each step add that site's probabilities and assign one site to a largest updated deficit. Their sum before subtracting the unit is 1, so the chosen value is at least $1/K$. Inductively no deficit ever falls below $-1+1/K$. Their sum after assignment is zero, so each is at most $(K-1)(1-1/K)$. The bounded prefix argument of [Clock §4](Clock.md) now gives the same first-order error bound for smooth fractions. [source.py](../../collection/The-Ninth-Tick/source.py) verifies 3,001 exact mixtures, a varying 2,000-site assignment and the response and boost calculations.

Encoding a known spherical solution does not derive its dynamics. Adding more static site types can improve the fit and still miss the entire current response. A credible next mechanism must show how moving matter writes the needed directional changes, how those changes act back on matter, and how the common calibration survives when source and reader move together.
