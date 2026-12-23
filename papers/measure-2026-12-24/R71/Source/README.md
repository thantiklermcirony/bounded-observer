# Can a clock measure the curvature of a source?

**R71 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Earlier intervention](../../R70/Twin/README.md) · [Quantum reduction](../Signal/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Source.lean) · [Compiler](Lean-log.txt)

Give a source a fixed amount of energy. Let it spend that energy making a signal. A comparison of two clocks can miss the entire conversion, even when the signal takes almost all the energy. Turn the direction of the initial drive gradually along space and a different result follows.

**A local clock can determine a sectional curvature of the matter fields.** This requires a prescribed preparation, a known relation between gravity and stress, and enough precision. We derive the leading coefficient for general smooth positive target metrics. A separate finite test distinguishes four controlled cases. A hidden gravitational gradient can defeat the first test. One additional clock reading removes that particular ambiguity.

## 1. Put the source in the equations

Retain the [material clock](../../R70/Wave/README.md), balanced orientation and Einstein metric of [R70](../../R70/Twin/README.md) in units $8\pi G=c=1$,

$$
ds_{\rm spacetime}^2=e^{2\sigma}(-dt^2+dx^2)+t(e^{2B}dy^2+e^{-2B}dz^2),\qquad x\sim x+2\pi.
$$

Write $s=\log t$ for material time. The proper clock at $x=0$ has $d\tau/ds=e^{\sigma+s}$. The station forms a corrected log ratio

```math
D(s)=\log\frac{(d\tau/ds)_s}{(d\tau/ds)_0}-\frac54s
=\sigma(e^s,0)-\sigma(1,0)-s/4 .
```

Replace the signal kinetic term by $-\tfrac12 G_{ab}(U)\nabla_\mu U^a\nabla^\mu U^b$ with a positive Riemannian metric $G$ on the space of field values. One field coordinate is the signal. Two other coordinates are the source. No interaction is switched on externally after launch.

Set $V=U_s$, $W=U_x$, $H=|V|^2+e^{2s}|W|^2$ and $P=\langle V,W\rangle$, using $G$. The reduced action density up to transverse area is $(|V|^2-e^{2s}|W|^2)/2$. Covariant derivatives along $U$ give

$$
\nabla_s V=e^{2s}\nabla_x W,\qquad \nabla_s W=\nabla_x V,
$$

$$
\sigma_s=\tfrac14+\tfrac12 H+B_s^2+e^{2s}B_x^2,\qquad
\sigma_x=P+2B_s B_x,\qquad B_{ss}=e^{2s} B_{xx}.
$$

The source terms follow by summing the scalar stress with the target metric. Metric compatibility gives $P_s=H_x/2$ and $H_s=2e^{2s}(|W|^2+P_x)$. These identities ensure compatibility of the longitudinal constraints. The total integrated momentum must vanish. All clock predictions below include the whole source.

**First failure.** On a homogeneous patch $\nabla_s V=0$. The trajectory is a geodesic of constant speed $v$. With quiet polarization the clock gives $D=v^2s/2$ for every target geometry. Comparing the gravitational cost of a reference while omitting the loss of energy from its source would give the wrong conclusion.

## 2. A local inverse result

Let the initial field be one constant point on a neighborhood. Use any orthonormal pair $e_1,e_2$ at that point and prepare

$$
V(0,x)=v(e_1\cos Kx+e_2\sin Kx),\qquad v>0,\quad K\ne0.
$$

The initial momentum is zero and $H(0,x)=v^2$ throughout this region. Let $q$ be the sectional curvature of this one plane in field space. Assume smooth data and quiet polarization throughout the receiver's initial domain. Then

$$
\boxed{D(s)=\frac{v^2s}{2}+K^2v^2
\left[\frac{s^4}{12}+\frac{s^5}{10}+\frac{6-K^2-qv^2}{90}s^6\right]+O(s^7).}
$$

This result needs no assumption that the rest of the target has constant curvature. It recovers $v^2$ from the linear term, $K^2$ from the fourth, and $q$ from the sixth. The fifth coefficient must be $6/5$ times the fourth. Reversing the sign of $K$ leaves this information unchanged. If either $v$ or $K$ is zero the inversion fails. The measured curvature concerns the fields' kinetic law. It is distinct from spatial curvature.

**Proof.** Use the convention $\langle R(V,Z)V,Z\rangle=-q|V|^2|Z|^2$ for $V,Z$ orthogonal in the plane. Differentiating the field equation gives

$$
\nabla_s^2 W=e^{2s}\nabla_x^2 W+R(V,W)V.
$$

At launch $W=0$, $\nabla_sW=Z=\partial_x V$, and $\nabla_s^2W=0$. The initial map is spatially constant, so the spatial covariant derivative of initial tangent data reduces to ordinary differentiation in this one tangent space. Commutators with spatial derivatives of $W$ vanish here. Thus $\nabla_s^3W=\partial_x^2 Z+R(V,Z)V$ at launch. In a parallel frame along the temporal curve this gives

$$
|W|^2=K^2v^2\left[s^2-(K^2+qv^2)s^4/3\right]+O(s^5).
$$

The displayed coefficients are spatially constant throughout the patch because the rotating pair spans the same plane at the same target point. Starting with constant $H$ and zero $P$, the two balance identities imply recursively that the Taylor coefficients of $H$ through degree five are constant in space and those of $P$ through degree six vanish. Integrate $D''=e^{2s}(|W|^2+P_x)$ twice to get the box. Extracting a sixth derivative from noisy observations can be ill-conditioned.

An independent check uses flat source coordinates with warps $w(X)=\exp(X+dX^2)$ for $d=0,-1/2$ and $v=K=1$. Both have $q=-1$ in the source plane at launch. The mixed sectional curvature at launch is $-(1+2d)$. Their sixth coefficients agree, while their eighth coefficients differ by $1/280$. A measurement in one plane cannot determine every other plane. If the preparation can span every plane at a point, the sectional values determine the whole algebraic curvature tensor there by polarization.

## 3. An explicit energy transfer and the bounded ratio

First take squared signal normalization $\kappa$, $`X=\sqrt\kappa\,\theta`$ and $a=1/\sqrt\kappa$. On the chart of interest choose

$$
G=dX^2+e^{2aX}(db_1^2+db_2^2).
$$

This has constant curvature $q=-a^2$. The signal begins with $X=X_s=0$. The source begins with $b=0$, $b_s=v(\cos Kx,\sin Kx)$. In the homogeneous case $K=0$ the solution is

$$
\theta=\log\cosh(av s),\qquad b_1=\tanh(av s)/a,\qquad b_2=0.
$$

Indeed $`e^{2aX}(b_1)_s=v`$ and $`X_{ss}=a e^{2aX}(b_1)_s^2`$. The source and signal kinetic fractions are $\mathrm{sech}^2(av s)$ and $\tanh^2(av s)$, summing to one. The signal acquires velocity smoothly from a stationary start. The original balanced receiver records $\Delta\varphi=\Delta\theta/4$ for unit gain. Changing the sign of the exponential slope reverses the generated signal with the same clock record.

Here the bounded speed fraction $p=X_s/v$ obeys $p'=av(1-p^2)$ and $p(0)=0$. During the exponential part of the chart it has the UHL addition law $p(s+u)=(p(s)+p(u))/(1+p(s)p(u))$. This follows from a physical exchange law once the kinetic metric has been supplied. Associativity alone has not selected that metric. The homogeneous clock remains blind even when the transfer is large.

For the compact signal keep the displayed metric locally and smoothly continue its positive warp periodically outside a neighborhood of the tested interval. The homogeneous formulas hold while the trajectory remains in the original chart. Preparing the initial source remains a boundary condition. Subsequent conversion, propagation and gravitational response follow from the action.

## 4. Competing geometries with the same initial conversion

Write $S_q(f)$ for $\sin(\sqrt q f)/\sqrt q$ if $q>0$, $f$ if $q=0$ and $\sinh(\sqrt{-q}f)/\sqrt{-q}$ if $q<0$. Write $C_q=S_q'$. On the tested chart let

$$
G=dX^2+w(X)^2[dY^2+S_j(Y)^2d\phi^2],
\qquad w=C_q(X)+aS_q(X),\quad j=q+a^2.
$$

$Y,\phi$ are polar coordinates on the source surface. At $Y=0$ use regular tangent data. All these targets have $w(0)=1$ and $w'(0)=a$. Both sectional curvature formulas $-w''/w$ and $(j-w'^2)/w^2$ give $q$. The initial acceleration of $X$ is $av^2$, identical across different $q$ at fixed $a$. For $q=-a^2$ we recover the exponential model.

The helical solution has $\phi=Kx$, with $X,Y$ functions of a single radial distance $f$,

$$
w^2=1+a^2 S_q(f)^2,\quad
X_f=aS_q(f)/w,\quad Y_f=1/w^2,\quad
w S_j(Y)=S_q(f).
$$

Take $X=Y=f=0$ initially. The radial curve is a unit speed geodesic with $w'(X)=a C_q(f)$ and $w C_j(Y)=C_q(f)$. These formulas follow by differentiating with $`S'_q=C_q`$, $`C'_q=-qS_q`$ and $C_q^2+q S_q^2=1$. Substitution into both field equations reduces them to

$$
f''=-K^2 e^{2s}S_q(f)C_q(f),\qquad f(0)=0,\quad f'(0)=v,
$$

$$
H=f'^2+K^2 e^{2s}S_q(f)^2,\qquad P=0,\qquad H'=2K^2 e^{2s}S_q(f)^2 .
$$

For the negative target $X=\log(\cosh af)/a$ and $Y=\tanh(af)/a$. The reduced energy increases with the areal expansion term. The energy of the rotating spatial profile is included. The induced target metric is $df^2+S_q(f)^2d\phi^2$. The [quantum reduction](../Signal/README.md) takes this two-dimensional description directly. Quantizing that reduced system leaves fluctuations normal to the plane outside the calculation.

**Localize it.** Use the [quiet region and remote pulse](../../R70/Twin/README.md) of R70. Keep the remote displacement and zero initial velocity there. Place the source near $x=0$, multiplying its initial velocity by a cutoff equal to one on $|x|\le7/20$ and zero for $|x|\ge9/20$. The [R70 taper](../../R70/Twin/README.md) is $C^2$, and one can use a smooth taper with the same plateaus. Positions are unchanged. Initial momentum remains zero pointwise. In a comparison of the two negative targets the remote wave can use the R70 polarization twin to match the remote constraints too. On the entire slice the added power is the same for all targets and either sign of $K$.

Signals travel with coordinate speed one in $t,x$. The receiver through $S=1/4$ samples initial positions within $e^S-1<0.285$ of itself. The rotating solution thus applies regardless of the taper. The total initial source energy is finite, proportional to the integral of the squared cutoff. The global wave-map evolution is regular on this finite interval for smooth data and a smooth complete continuation of the target. In $t,x$ the covariant null derivatives satisfy $(\nabla_t\mp\nabla_x)(U_t\pm U_x)=-U_t/t$. Integrating along characteristics bounds both first derivatives on finite intervals by Grönwall. The image stays in a bounded target ball and differentiation of the characteristic system propagates higher regularity. The longitudinal constraints then integrate periodically.

## 5. A finite test without extracting derivatives

Use $r_0=1/4096$, $v_0=6r_0$, $K=1$, $S=1/4$. Let $a=1/r_0$ for the first three candidates, $a=\sqrt2/r_0$ for the last. The two negative cases use exactly the launch normalizations of the two passive R70 twins. Assume $B$ quiet here. Form

$$
R=D(S)-4D(S/4)
=K^2\int_0^S \min(3u,S-u)e^{2u}S_q(f(u))^2du.
$$

The very same station supplies both readings. This cancels the whole homogeneous term $v^2s/2$, including the energy initially in the source. In the table the last two columns are outward bounds in units of $10^{-9}$ allowing independent 1% deviations of $v$ and $|K|$. The source is localized, so the local orientation slope can vary continuously on the patch.

| $q r_0^2$ | Nominal final signal $\theta$ | Nominal $10^9 R$ | Allowed $10^9 R$ | Corrected $`10^9 R_*`$ |
|---:|---:|---:|---:|---:|
| +1 | 0.72667 | 0.67761 | 0.651–0.705 | 0.366–0.451 |
| 0 | 0.78608 | 0.92579 | 0.883–0.976 | 0.572–0.700 |
| −1 | 0.82652 | 1.26317 | 1.193–1.356 | 0.854–1.056 |
| −2 | 1.37435 | 1.71095 | 1.596–1.884 | 1.227–1.558 |

The nominal columns are numerical diagnostics. The first allowed bands stay disjoint under an additional absolute error of $1.5\times10^{-11}$ per corrected log increment $D$, including calibration and timing errors other than the stated $v,K$ variations. Each contrast then moves by at most five times that error.

**How the bounds are verified.** Set $h=f/v$, $c=q r_0^2$, $J=1.01^2e^{2S}$, $`z=6\sqrt{|c|}\,1.01`$. In the tested range $0\le h(u)\le u$ and

```math
h(u)\ge L(u)=u-J
\begin{cases}
u^3/6 & c\ge0,\\
(\sinh(2zu)-2zu)/(8 z^3)& c<0 .
\end{cases}
```

Indeed, while $0\le h\le u$ the oscillator force is nonpositive and its magnitude is at most $Ju$ for $c\ge0$ and $J\sinh(2zu)/(2z)$ for $c<0$. The positive-curvature branch has $zS<\pi/2$. Integrating the force bound twice gives $L$. Its derivative stays positive, so a first exit through zero is impossible, and concavity keeps $h\le u$. For $c<0$ we have $\theta\le\log\cosh(zS)<2$. For the other two targets $aX\le avS<2$ since $X_f\le1$. The warp is positive throughout the used chart and can be smoothly completed around the circle.

Monotonicity of $S_q$ over this interval now brackets each integrand using $0.99 v_0 L$ and $1.01 v_0 u$ for $f$. The [calculation](check.py) encloses each monotone factor at the two ends of 1024 subintervals with 192-bit Arb balls and integrates the linear weights exactly on each cell. It also evolves the original two field coordinates and the radial ODE independently. This finite guarantee assumes the stated family. A general smooth target would need control of higher derivatives for quantitative extrapolation.

## 6. A counterfeit and an extra reading

A hidden static polarization gradient $B=\beta x$ in the local cone gives the additional clock term $\beta^2(e^{2s}-1)/2$. This is compatible with periodicity by cutting the initial profile off smoothly beyond the patch and setting its initial velocity to zero. At the station take a flat target with reduced drive speed $v'=v_0\sqrt{1-\epsilon}$ and $\beta^2=\epsilon v_0^2/2$. The local initial power matches exactly. The flat radial equation is linear, so the measured contrast is

$$
(1-\epsilon)R_{\rm flat}
+\epsilon\frac{v_0^2}{2}
\left[\frac{e^{2S}-1}{2}-2(e^{S/2}-1)\right].
$$

The nominal negative-curvature response at $q=-1/r_0^2$ lies strictly between the endpoints. Diverting **between 0.51% and 0.61%** of the initial local power in this way suffices to match it exactly. The equality concerns the single contrast. The full rate history can reveal the extra term.

One additional rate comparison removes this entire static-gradient family. With $`z_*=e^{S/2}`$, set $`A=z_*^2+2z_*+3`$ and use

```math
R_*=D(S)-A D(S/2)+(2A-4)D(S/4).
```

Both $s$ and $e^{2s}-1$ cancel identically. Enclosing the three remaining integrals separately gives the final column of the table. Its intervals stay disjoint under error $3.5\times10^{-12}$ per increment because the sum of the absolute coefficients is below 17. The surviving drive $v'$ must lie in the allowed band. The counterfeit above does. An arbitrary time-dependent gravitational perturbation is outside this cancellation proof.

## What this settles

A finite, positive kinetic source can generate the reference locally from zero initial signal velocity and affect gravity as it does so. Under the specified launch and equations a gradient makes the curvature of its field space measurable. The sign of the spatial twist and the rest of the geometry need further probes. Unknown drive profiles, timing drift, uncounted fields and arbitrary polarization waves can invalidate the inference. A physical apparatus must still prepare the initial pattern and compare clock rates to the required precision. No observational data establish any of the four candidates here.

The [18 Lean statements](Source.lean) cover local energy, fractional composition, geometry, coefficient identification, the counterfeit, cancellation and error algebra. The wave-map construction, causal restriction, Taylor expansion and integral comparison are written proofs. The numerical diagnostics and interval enclosures are separately labeled in the [transcript](results.txt).
