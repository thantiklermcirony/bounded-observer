[All studies](../../ORDER.md) · [Original source](../../collection/Correction/Levels.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A discrete expansion ratio from a continuous gravitating field

**Daniel John Murray’s Bounded Observer programme · 22 December 2026 · Research draft**

[Guide](README.md) · [Physical test](Experiment.md) · [Field equations](Geometry.md) · [Checks](Checks.md)

**Abstract.** Consider plane-symmetric Einstein gravity with the project's compact matrix field in an exact determinant-one sector. A disturbance has finite extent in the remaining spatial direction. Suppose the two undisturbed ends have the same matrix value. We show that the late longitudinal expansion relative to transverse area growth belongs to a discrete set, even for noncommuting disturbances of arbitrary amplitude. The argument uses dissipation in rescaled coordinates, the transport of derivatives along light rays and a momentum identity ruling out loss of energy to the null boundary. In a reflected sector a second motion supplies a clock. Three equal-stress preparations give limiting ratios 0, 2 and 4. A record in the same field reduces a later discrepancy, and the discrepancy gravitates. The spacetime symmetry, endpoint condition, action and readout are physical inputs.

## 1. What is measured

Take $t\ge1$, $x\in\mathbb R$ and
$$
 g=e^{2\sigma}(-dt^2+dx^2)+t(dy^2+dz^2).
$$
The two translation orbits are specified. Their area per coordinate cell is $t$. Their unit future area normal is $n=e^{-\sigma}\partial_t$. An infinitesimal longitudinal separation of neighboring normal lines has length $\ell=e^\sigma dx$. Thus
$$
 H_\parallel/\zeta=\frac{n(\log\ell)}{n(\log t)}=t\sigma_t,\qquad
 \zeta=e^{-\sigma}/t .
$$
Constant rescaling of the area cell cancels. A different congruence need not measure the same ratio. Each transverse length grows at half the area rate.

Use the [same action and coupling](Geometry.md), with $\kappa/(2K)=2$, no bath and $\Lambda=0$. Let $\tau=\mathrm{Tr}/4$. The solutions considered here belong to two sectors.

* For unrestricted internal rotations take $U=V\in SU(4)$ and put $c=0$.
* To include a physical clock take $U=\exp(icH_3\log t)V$ where $H_3$ is a traceless Hermitian involution and $V$ belongs to $SU(2)\times SU(2)$ in its two eigenspaces. The clock commutes with this subgroup and is trace-orthogonal to its currents.

Write $J_\mu=-iV^\dagger\partial_\mu V$, $|J|^2=\tau(J^2)$, $\langle J,H\rangle=\tau(JH)$. Both cases have determinant one. The potential and its first variation vanish. The full current equation and gravitational constraints reduce to
$$
 \partial_t(tJ_t)=\partial_x(tJ_x),\quad
 \sigma_t=\frac{c^2-1/4}{t}+t(|J_t|^2+|J_x|^2),\quad
 \sigma_x=2t\langle J_t,J_x\rangle . \tag{1}
$$

Use smooth data with $J_t,J_x$ compactly supported at $t=1$ and $V(1,\pm\infty)=V_\pm$. Obtain $\sigma$ on the initial line from its spatial constraint up to one constant. The current identities give compatibility as in [the scalar calculation](Geometry.md), since a commutator pairs to zero with either current. The transverse Ricci sources vanish. We do not require finite total energy on the infinite transverse planes.

## 2. The result

**Theorem.** There exists a traceless Hermitian generator $C$ in the chosen sector such that
$$
 \exp(i\pi C)=V_-^\dagger V_+,\qquad
 \boxed{\lim_{t\to\infty}t\sigma_t(t,0)=c^2-\tfrac14+N,\quad N=\tau(C^2).} \tag{2}
$$
The norm is unique. The proof need not select a single internal orientation. When $V_+=V_-$ the eigenvalues of $C$ are $2n_j$ with integers $n_j$ of sum zero. Then
$$
 N=\sum_{j=1}^4 n_j^2\in 2\mathbb Z_{\ge0}.
$$
Evenness follows from $n_j^2\equiv n_j$ modulo two. In the two-block case $N=2(m^2+n^2)$. With $c=1/2$ the offset vanishes. If also $V(t,-x)=V(t,x)^\dagger$, $V(t,0)=I$ and the common endpoint is $K_0$, then $\exp(i\pi C/2)=K_0$. Each block of $K_0$ is $\pm I_2$, fixing the parities of $m,n$ separately. Reflection follows from reflected initial position and velocity because inversion is an isometry. A continuous path of Hermitian involutions starting at the identity stays there.

This restricts possible limits. The ends alone need not choose a unique integer. If the ends differ, their relative eigenphases shift the allowed set continuously as the ends vary. The common endpoint is an assumption about the whole initial line. An observer with access to a finite interval cannot establish it from that interval alone.

## 3. Expansion as a dissipative evolution

Smooth solutions exist on every finite future interval of this reduction. In the target metric the covariant equation is $\nabla_t V_t-\nabla_x V_x=-V_t/t$. Along each characteristic the opposing null derivative satisfies a parallel transport equation with source $-V_t/t$. Its norm is bounded on finite intervals by integrating the supremum of both null derivatives times $1/t$. Equivalently the matrix current system has constant propagation speeds and a smooth quadratic source. Characteristic integration gives local existence and continuation while the currents are bounded. Differentiating the system in $x$ gives linear estimates for each successive derivative. The matrix itself stays unitary. The constraints then give $\sigma$. Finite propagation keeps both ends fixed.

Let the initial support lie in $[-R,R]$. Choose $L>0$ with $1+L>R$ and set
$$
 t+L=e^s\cosh r,\quad x=e^s\sinh r,\quad s\ge s_0=\log(1+L).
$$
At fixed $s$ the currents vanish outside $|r|\le s-\log(1+L-R)$ by finite propagation. Without the shift a disturbance initially far away could escape the chosen cone.

Set $w=\cosh r$, $h=\tanh r$, $A=-iV^\dagger V_s$, $B=-iV^\dagger V_r$. In these coordinates the two-dimensional metric is conformally flat and the conservation law is $\partial_s(t A)=\partial_r(t B)$. The identity for a group-valued derivative gives
$$
 A_s=B_r+hB-A+Z,\qquad B_s=A_r+i[B,A],\qquad Z=\frac L t(hB-A).
 \tag{3}
$$

Here $B$ is the rescaled current, distinct from the spatial gradient in the [experiment](Experiment.md). Write

```math
 e=\tfrac12 w(|A|^2+|B|^2),\quad P=w\langle A,B\rangle,\quad E(s)=\int_\mathbb R e\,dr.
```

Taking trace products eliminates the commutator without assuming it vanishes. The two identities are
$$
 e_s=P_r-w|A|^2+w\langle A,Z\rangle,\qquad
 P_s=e_r+h(e-w|A|^2)-P+w\langle B,Z\rangle . \tag{4}
$$

Put $\delta=Le^{-s}$ and $`\widetilde E=\frac12\int(w-\delta)(|A|^2+|B|^2)\,dr`$. Since $t=e^s(w-\delta)$, integration by parts in the exact divergence law gives

```math
 \widetilde E'=-\int w |A|^2\,dr+\frac\delta2\int(|B|^2+|A|^2)\,dr,\qquad
 \left(\frac{\widetilde E}{1-\delta}\right)'
 \le-\frac{\int w|A|^2\,dr}{1-\delta}.
```

Indeed the positive term in the first formula is at most $\delta\widetilde E/(1-\delta)$. Thus $E$ is bounded, $`\int_{s_0}^\infty\int w|A|^2\,dr\,ds<\infty`$, and $E(s)$ has a limit $E_\infty$ because $(1-\delta)E\le\widetilde E\le E$ and $\delta\to0$. At every slice
$$
 E_\infty\le\widetilde E(s)/(1-\delta). \tag{5}
$$
This energy belongs to the rescaled evolution. The underlying Einstein system conserves stress.

## 4. The possible late profiles

Translate any sequence $s_j\to\infty$ to the origin of log time. On each bounded translated window the $`L^2(w\,dr\,ds)`$ norm of $A_j$ tends to zero. The energy bound gives spatial Hölder continuity of $V_j$ with exponent $1/2$ by Cauchy–Schwarz. The local $L^2$ difference of two time slices is bounded by a constant times their time separation. Averaging over a spatial interval of that same length and using spatial Hölder continuity gives uniform time continuity as well. Compactness of the group and diagonal extraction give locally uniform convergence to $`V_*(r)`$ independent of $s$. Currents converge weakly in local $L^2$ to $`0,B_*`$.

In the limit of (3), $`\partial_r(w B_*)=0`$. Hence

```math
 B_*=C/w,\qquad V_*(r)=V_-\exp\left(i C\int_{-\infty}^r\mathrm{sech}\, u\,du\right).
 \tag{6}
```

The end values survive the limit. The distance from $V_j(s,r)$ to $V_+$ is at most $`\sqrt{2\sup E}\,(\int_r^\infty w^{-1})^{1/2}`$ on the right. Apply the corresponding estimate on the left. Since $`\int_\mathbb R\mathrm{sech}\,r\,dr=\pi`$, (6) gives the endpoint equation of (2).

## 5. From a profile to a local reading

Weak convergence of currents on a spatial interval would not justify reading them at a point. Here the characteristic equations supply the missing estimate.

Write $Y_\pm=A\pm B$. On the incoming ray ending at $(S,r_0)$, parameterized by $r=r_0+S-s$, (3) gives
$$
 \frac{dY_+}{ds}=-\frac{1+L/t}{2}\big[(1-h)Y_++(1+h)Y_-\big]+\tfrac i2[Y_+,Y_-]. \tag{7}
$$
Integrate the first identity in (4) on $(-\infty,r_0+S-s]$. The boundary term is $P-e=-w|Y_-|^2/2$. The volume error is bounded in absolute value by $\mathrm{const}\ e^{-s} E(s)$ with constant depending on the fixed shift and first slice. Consequently

```math
 \int_{s_0}^S w(r)|Y_-(s,r)|^2\,ds\le C_1
```

on every such ray, with $C_1$ independent of the endpoint. For $r_0$ in a fixed compact set and $S$ large, the ray starts outside the initial current support on $s=s_0$. The commutator is skew for the norm and the coefficient of $Y_+$ in (7) is nonpositive. Integrating the norm inequality and using the flux bound yields on this ray

```math
 |Y_+(s,r)|\le C_2\left(\int_r^\infty\mathrm{sech}\, v\,dv\right)^{1/2}.
 \tag{8}
```

The opposite incoming ray from the left gives the corresponding bound for $Y_-$ by reflection of coordinates. No symmetry of the data is needed.

Use the sequence in §4 and take $S=s_j$ for the moment. On any terminal segment of fixed length, $V_j$ restricted to the ray converges uniformly to $`V_*(r)`$ and its derivative along the ray is $iV_jY_-$. The flux bound gives weak $L^2$ convergence of $Y_-$ there to $-C/w$. By (7) and (8), $Y_+$ has an $L^2$ derivative bound on the segment, hence converges uniformly after extraction. The products in (7) pass to the limit as uniform times weak. Taking longer segments diagonally gives a limiting solution on the entire incoming half-ray. In that equation $L/t$ vanishes and $Y_-=-C/w$.

The static solution $Y_+=C/w$ satisfies the same limiting equation. Subtract it. The norm of the difference cannot increase inwards, because its self term is nonpositive and the remaining commutator is skew. At arbitrarily large positive $r$ both terms tend to zero by (8). Thus the difference is zero everywhere. The left ray similarly gives $Y_-=-C/w$ at the target point. This proof also works with $S=s_j+u_j$ and $r_0=r_j$ for bounded offsets converging to any fixed $u,r$. A violating sequence on a compact set would have such a subsequence. Therefore along the chosen translates
$$
 A_j\longrightarrow0,\qquad B_j\longrightarrow C/w
 \quad\text{uniformly on compact sets}. \tag{9}
$$

## 6. Why different subsequences give the same number

A possible obstruction is energy traveling to $|r|=\infty$ that is absent from (9). To exclude it put

```math
 F(r)=w(r)\int_r^\infty w(v)^{-1}\,dv\quad(r\ge0).
```

This bounded multiplier satisfies $F'=hF-1$ and $F(0)=\pi/2$. Use as multiplier $G$ the odd extension of $F$ outside a neighborhood of zero, smoothly filled through zero. Thus $D=-G'+hG$ equals 1 outside a compact interval. Multiply the second identity of (4) by $G$ and integrate in $r$,

```math
 \partial_s\int GP\,dr
 =\int De\,dr-\int G h w |A|^2\,dr-\int GP\,dr+\int G w\langle B,Z\rangle\,dr.
```

Test in translated log time against a smooth compactly supported function of integral one. The terms with $P$ vanish in the limit by Cauchy–Schwarz, bounded energy and vanishing integrated $w|A|^2$ on late windows. The term with $Z$ vanishes by its decaying coefficient. Thus the tested integral of $De$ tends to zero. Since $1-D$ is compactly supported, (9) gives

```math
 E_\infty=\frac{|C|^2}{2}\int_\mathbb R\frac{1-D}{w}\,dr
 =\frac{\pi}{2}|C|^2 .
```

The last equality uses $D/w=-(G/w)'$ and $G/w\to0$ at both ends. In particular all translated limits have exactly the same squared norm. Applying the argument separately to the two clock-compatible blocks also fixes their respective squared norms.

At $r=0$, $A=(t+L)J_t$, $B=(t+L)J_x$. Equations (1) and (9) now prove (2) by the subsequence criterion. This is an instantaneous limit. It also implies for every fixed $b>1$
$$
 \frac{\zeta(bt,0)}{\zeta(t,0)}\longrightarrow b^{-(3/4+c^2+N)},\qquad
 \frac{\sigma(t,0)}{\log t}\longrightarrow c^2-\tfrac14+N .
$$
An asymptotic constant prefactor is not required. For central proper time $\lambda=\int_1^t e^{\sigma(v,0)}dv$, comparison with powers of $t$ gives $\log\lambda/\log t\to3/4+c^2+N>0$. Thus the logarithmic growth exponents of longitudinal and individual transverse lengths in proper time are respectively
$$
 \frac{c^2-1/4+N}{3/4+c^2+N},\qquad
 \frac{1/2}{3/4+c^2+N}.
$$
These refer to the chosen normal congruence. Under reflection the central line is geodesic.

## 7. Robustness, and where the integer comes from

In the reflected two-block problem the smallest possible $N$ is 0, 2 or 4 according as zero, one or two endpoint blocks equal $-I_2$. Suppose a solution realizes that minimum. The next allowed value is separated by a positive gap. Choose a late finite $s$ so that the right side of (5) is below $\pi/2$ times the next level. This remains true under sufficiently small smooth initial perturbations preserving reflection, endpoints, the clock subgroup and a common support bound. Indeed on that hyperbola the relevant part is compact and finite-time solutions depend continuously on the data by the characteristic estimates of §3. The perturbed limit is still the minimum. This proves stability of the **number** in this class, including small noncommuting perturbations. It gives no explicit perturbation radius or uniform onset time.

It is possible to change internal directions without changing this number. It is also possible for different geodesic paths between the same endpoints to have different lengths. The integers in (2) label branches of a matrix logarithm. They are not homotopy charges of $SU(2)$. Compact phase closure supplies the discreteness. Noncommuting changes can leave a prepared diagonal circle. No quantization of all observables or of physical spacetime has been assumed or inferred.

## 8. Context and scope

The shape of (6) is known. Since $`\int_0^r\mathrm{sech}\,u\,du=\arcsin(\tanh r)`$, it is the geodesic arcsine profile appearing in [Chae and Chruściel, equation (2.6)](https://homepage.univie.ac.at/piotr.chrusciel/papers/gowdy/grqc.pdf#page=9) for a related Gowdy equation. Their exact expression has singular cone edges. We use it as an interior limit of smooth data. [Krieger and Xiang](https://arxiv.org/abs/2205.00915) study stabilization of damped wave maps on a circle, where nonconstant harmonic maps matter. [Bizoń and Wasserman](https://arxiv.org/abs/gr-qc/0201046) give a countable family in a different, spherically symmetric gravitational problem. The argument above is included for review and makes no priority claim.

The physical inputs include the Einstein action, the compact internal field, plane symmetry, an area coordinate, the disturbance class and a normalization of the clock. Comparing endpoints is global information. Without their specified relation, or if one changes the clock contribution freely, the uncorrected ratio is not confined to the stated levels. The actual universe has not been shown to lie in this sector. In particular the numbers here are not predictions for the homogeneous cosmic expansion measured by galaxy surveys.
