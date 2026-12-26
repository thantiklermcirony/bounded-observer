# Can one pressure gauge recover a common clock law?

**Daniel John Murray · The Bounded Observer · R223 · Analytical draft for independent review**

[Guide](README.md) · [Numerical checks](clocks.py)

Imagine a dilute gas of several kinds of carrier. A wall records their momentum transfers without identifying a single particle. The experimenter varies temperature and bulk motion. At each velocity the thermometer is allowed one unknown scale factor. The pressure gauge keeps its calibration.

**In the model below, if all the pressure curves coincide after this temperature adjustment, the different carriers must already have proportional moving energy costs.** One further scalar coefficient on the cold end of one curve decides whether their common geometry is a massive square root. A gas with a triangular set of possible velocities passes the entire curve comparison and fails precisely that last test.

This uses a different premise from preserving an interference fringe in R222. There are no controlled momentum reversals, separate paths for different constituents or assumed transformation law between observers. In exchange it requires a specific equilibrium ensemble, calibrated absolute pressure and an ideal family of comparisons. Nothing about the ability to store a bit by itself requires these curves to coincide.

## 1 · The experiment and the statement

Use additive momenta in $d\ge2$ affine spatial dimensions, their dual velocities and a common lab time. The dot denotes the dual pairing. For each of finitely many species let $E_i(p)$ on $\mathbb R^d$ be smooth, bounded below, with positive definite Hessian and bounded gradient. No rotation group or velocity metric is supplied. Write

$$
 \Omega_i=\nabla E_i(\mathbb R^d),\qquad
 V=\bigcap_i\Omega_i,\qquad
 f_i(v)=\min_p(E_i(p)-v\cdot p).
$$

Assume $V$ is nonempty and all $f_i>0$ there. These are activation energies with a specified zero. Momentum offsets and energy offsets can change this experiment. An arbitrary drift-dependent chemical potential is excluded.

**Equilibrium input.** The classical dilute population per lab volume in $dp$ is

```math
 g_i e^{-t(E_i(p)-v\cdot p)}\,dp,\qquad g_i>0 .
```

Here $t>0$ is inverse temperature in fixed units, $v$ is the imposed drift and the activities $g_i$ remain fixed. They may be unknown. This is an open ensemble. Fixing particle numbers in an ideal gas instead would make pressure at a fixed temperature a poor test of its dispersion. The equilibrium law, the momentum measure and the possibility of realising the imposed drifts are assumptions.

**Readout.** Measure the normal momentum flux through a surface moving at $v$. The flux tensor is the integral of $p\otimes(\nabla E_i-v)$ against these populations. Integration by parts in momentum gives a multiple of the identity, with pressure

```math
 P_v(t)=\frac1t\sum_i g_i\int_{\mathbb R^d}
       e^{-t(E_i(p)-v\cdot p)}\,dp .
 \tag{1}
```

In particular no isotropic energy band is needed to make this particular stress scalar. The mean particle velocity equals $v$ by the same integration. A calibrated impulse record per unit area and lab time implements this observable in the ideal gas description. The wall dynamics, preparation, regulator and the temperature control are supplied.

From the low-temperature decay define the observed edge

$$
 F(v)=-\lim_{t\to\infty}t^{-1}\log P_v(t)=\min_i f_i(v).
$$

Fixed pressure units inside the logarithm have no effect on this limit. Define a rescaled curve and its cold expansion by

```math
 \mathcal P_v(\beta)=P_v(\beta/F(v)),\qquad
 \mathcal P_v(\beta)
 = e^{-\beta}(2\pi/\beta)^{d/2}\,\frac{L(v)}{\beta}
    \left[1+\frac{a(v)}{\beta}+o(\beta^{-1})\right].
 \tag{2}
```

The expansion follows below. Equivalently choose the horizontal scale from the decay rate in the local thermometer's units. It absorbs a multiplicative error fixed at that velocity. There is **no vertical fit**. Comparing a single pressure at a freely chosen temperature would have almost no content.

**Theorem.** In this ensemble the following two tests together are equivalent to (3).

1. The curves $\mathcal P_v$ coincide for all $v\in V$. Exact agreement on any open inverse-temperature interval suffices.
2. At one velocity $a=d(d+2)/8$.

The resulting carriers have one drift $\alpha$, one positive definite velocity form $G$ and masses $m_i>0$,

$$
 \boxed{\displaystyle E_i(p)=\alpha\cdot p+\sqrt{m_i^2+p^T Gp}.}
 \tag{3}
$$

The common velocity domain is $(v-\alpha)^TG^{-1}(v-\alpha)<1$. The given lower bound on energy requires $\alpha^TG^{-1}\alpha\le1$. Either of two independent inputs can replace the second test.

* **Local symmetry.** One species has zero third derivative tensor at $p=0$, for instance because its energy after removal of a linear drift is even near zero.
* **One curved point.** At one boundary point of the attainable velocity set $V$ the boundary is a smooth graph with strictly positive curvature in every tangent direction, in the precise sense of section 5. No overall shape is imposed. In this case the first test alone predicts the cold coefficient.

Curve comparison alone without either additional information or the second test is strictly weaker than (3).

## 2 · Recovering multiple carriers without seeing their labels

First establish some convex facts used in the argument. Each gradient image is open by the positive Hessian, with a unique smooth inverse $p_i(v)$. At a point in that image, $E_i(p)-v\cdot p$ grows at least linearly at infinity. Indeed on a small sphere around its unique minimum it has a strictly positive gap, and convexity along each ray extends that gap linearly. Conversely such growth gives an attained minimum, hence membership in the image. This characterisation makes each image convex, and $V$ is open and connected. It also justifies the integrations and the analyticity of (1) for $\Re t>0$. The minimiser satisfies

$$
 \nabla f_i=-p_i,\qquad D^2 f_i=-[D^2 E_i(p_i)]^{-1}.
 \tag{4}
$$

At fixed $v$ the function $\beta\mathcal P_v(\beta)$ is the Laplace transform of the sum of the pushforwards of $`F(v)g_i\,dp`$ under

$$
 p\longmapsto z=(E_i(p)-v\cdot p)/F(v).
$$

Equal curves determine identical positive measures. For completeness, analyticity extends the agreement to every positive $\beta$. Weight the measures by $e^{-z}$ to make them finite and change variables to $e^{-z}\in[0,1]$. All polynomial moments agree, so continuous test functions agree by uniform approximation.

The set of nonsmooth points of the density of this measure is exactly the finite set of thresholds $f_i(v)/F(v)$. Away from the unique minimum of each summand all its positive level surfaces are regular and compact. Locally changing one coordinate to $z$ and using a smooth partition gives a smooth density there. At the minimum use smooth local coordinates in which the excess above threshold is $|u|^2/2$. Such coordinates follow by writing the increment as a positive quadratic matrix with smooth coefficients via the integrated Hessian and taking its positive square root. In polar coordinates the new density just above the edge has leading form

```math
 c\,(z-z_i)^{d/2-1},\qquad c>0,\qquad z_i=f_i(v)/F(v),
```

and is zero below. The smooth angular average has an expansion in integer powers of the excess since odd powers cancel. This gives a one-sided derivative jump or fractional power. Coincident edges add with positive coefficients. Smooth backgrounds cannot cancel their singularity. The first such edge also proves the decay formula for $F$.

Each $f_i(v)/F(v)$ is continuous into a fixed finite set, hence is a constant $r_i$. In particular a species at the lowest edge somewhere is at that edge everywhere. Choose one such species and drop its subscript, so $f=F$. Differentiating $f_i=r_i f$ gives $p_i(v)=r_i p(v)$ on $V$.

**There cannot be a hidden extension of one velocity domain.** If $V$ were a proper subset of one $\Omega_i$, a segment in that open convex set starting in $V$ would reach a boundary point of $V$ still inside $\Omega_i$. Along the approach $p_i$ would stay bounded, so all the $p_j$ would stay bounded by proportionality. A convergent subsequence for the finite list would realise the limiting velocity in every gradient image, a contradiction. Thus all images are $V$. Evaluating the energies at every minimiser now gives the global law

$$
 E_i(p)=r_i E(p/r_i).
 \tag{5}
$$

This part of the theorem uses curve comparison alone. At no step were the relative temperatures of distinct species fitted separately. The singularities locate distinct ratios, but they need not resolve multiplicities or name the species. Recovering features by ideal Laplace inversion can be extremely unstable with finite data.

## 3 · A scalar pressure identity for the moving energy

Work first with **one** band $E$, using its own $f$ for the scale. The same formula applies after (5) since the species with $r_i>1$ are exponentially suppressed in (2). The copies at $r_i=1$ only multiply $L$ by a constant. Put

$$
 p=p(v),\quad A=D^2E(p),\quad M=A^{-1}=-D_v^2 f,\quad
 \ell=\log L.
$$

For a symmetric tensor $U$ of three velocity derivatives let $`\|U\|_A^2`$ mean contraction of the two tensors against three copies of $A$. This positive scalar uses the measured curvature of the band. No spatial metric is required.

The identity is

```math
 \boxed{\displaystyle
 \frac{\|D_v^3(f^2)\|_A^2}{96 f}
 =\frac{d(d+2)}8-a
 +\frac f4\,\mathrm{tr}(A D_v^2\ell)
 +\frac12(\nabla_v f)^T A\nabla_v\ell .}
 \tag{6}
```

In particular if only the leading cold amplitude is constant, the next coefficient cannot exceed $d(d+2)/8$. Its **deficit measures a squared departure from a quadratic clock law**. The identity still applies if the leading amplitude varies, provided its derivatives are included. It is local and does not require a global choice of energy shape.

### Calculation

At the point under study use dual linear coordinates with $A=I$. A fixed change of momentum volume multiplies $L$ by a constant and leaves the derivatives of $\ell$ alone. Write

$$
 C_{ijk}=E_{ijk},\quad T_i=\sum_j C_{ijj},\quad
 Q=\sum_{ij}E_{iijj},\qquad n=d+2 .
$$

In (1) translate the momentum to the minimum and scale the offset by $\sqrt{f/\beta}$. Gaussian integration gives, with $g$ the weight of this band,

```math
 L=\frac{g f^{n/2}}{\sqrt{\det A}},\qquad
 a=f\left(-\frac Q8+\frac{\|C\|^2}{12}+\frac{|T|^2}{8}\right).
 \tag{7}
```

The determinant formula is written in the original coordinates. The contractions for $a$ are in the normalised coordinates. For a standard Gaussian the quartic has three pairings, each giving $Q$. Squaring the cubic gives six all-cross pairings contributing $`\|C\|^2`$ and nine with a trace on each side contributing $|T|^2$. Taylor coefficients are $-1/24$ for the quartic and $1/72$ for the squared cubic. To justify expansion, restrict the scaled variable to a ball of radius $\beta^{1/20}$ where the Taylor remainders give $o(1/\beta)$ after integration. Local positive curvature makes the remaining nearby tail Gaussian-small, and the gap and linear growth handle the exterior. This also proves (2) at each fixed setting before comparison, summing the leading species if tied.

At the normalised point (4) gives $D_v p=I$, $\partial_{v_jv_k}p_i=-C_{ijk}$ and $D_v^3 f=C$. Differentiating the log determinant in (7) twice, first with respect to momentum and then composing with $p(v)$, yields

```math
 2\nabla_v\ell=-np/f-T,\qquad
 2\Delta_v\ell
 =n(-d/f-|p|^2/f^2)-Q+\|C\|^2+|T|^2 .
```

The last term comes from the second derivative of $p(v)$. On the other hand

$$
 \tfrac12\partial_{v_iv_jv_k}(f^2)
 =f C_{ijk}+p_i\delta_{jk}+p_j\delta_{ik}+p_k\delta_{ij}.
$$

Its squared norm is $`f^2\|C\|^2+6f\,p\cdot T+3n|p|^2`$. Substitution proves (6) at the normalised point and hence in any fixed dual chart.

## 4 · From the pressure identity to a common time

Curve agreement makes $L$ and $a$ constant. The one extra value in test 2 now forces $D_v^3(f^2)=0$ throughout $V$. Under the alternative symmetry input, use (5) and take the setting with $p=0$ for the reference species. At this point $C=0$, so the displayed third derivative vanishes. Equation (6) gives the same scalar value for $a$, which transfers to every velocity by curve agreement.

It follows that $f^2$ is quadratic on the connected domain. At $\alpha=\nabla E(0)$, $f$ has zero gradient and negative definite Hessian. Therefore for some $G>0$ and $m=f(\alpha)>0$,

$$
 f(v)=m\sqrt{1-(v-\alpha)^TG^{-1}(v-\alpha)} .
$$

The entire ellipsoid interior is attained. Otherwise a boundary point of $V$ inside that ellipsoid would have bounded $p=-\nabla f$, contradicting the gradient image argument in section 2. Substitution into $E(p)=f(v)+v\cdot p$ yields (3) with $m_i=r_i m$.

**Converse.** For a band (3) use $k=G^{1/2}p$, $S=\sqrt{m_i^2+|k|^2}$, $u=G^{-1/2}(v-\alpha)$ and $\tau=\sqrt{1-|u|^2}$. Split along $u$, keeping the perpendicular part of $k$ unchanged and setting $q_\parallel=(k_\parallel-|u|S)/\tau$. At zero $u$ take the identity. Direct inversion gives

```math
 S'=\sqrt{m_i^2+|q|^2}=(S-u\cdot k)/\tau,\qquad
 dk=\frac{1+u\cdot q/S'}{\tau}\,dq .
```

The odd term integrates to zero. Since $`F(v)=\min_i m_i\,\tau`$, the factor $1/t$ in pressure cancels the remaining Jacobian $1/\tau$ at $t=\beta/F(v)$. Thus (2) is independent of $v$. Equation (6) verifies test 2.

**What a clock would count.** A coherent mode tracked along its own ray has phase frequency $E_i-p_i\cdot v=f_i(v)$ in units $\hbar=1$. A material transition allowing a comparison of two such modes at that velocity gives the difference $(m_i-m_j)\tau$. The corresponding elapsed-time form is

```math
 d\sigma^2=dt_{\rm lab}^2-
 (dx-\alpha\,dt_{\rm lab})^TG^{-1}(dx-\alpha\,dt_{\rm lab}).
```

There is also an exact gas observable before any geometric conclusion. Sum the individual ray frequencies per lab volume, weighting each occupied momentum by $E_i(p)-p\cdot\nabla E_i(p)$. By integration by parts this equals $`-tP'_v(t)-(d+1)P_v(t)`$. The same pressure record thus predicts the total rate in this ensemble. Interpreting these phases as ticks of actual devices requires appropriate references and transitions. The stress measurement alone does not manufacture a clock.

## 5 · One curved point on the limiting velocity front suffices

Here is a different way to get the missing coefficient from the shape of the accessible region. Assume curve agreement. By section 2 all the species have the same velocity domain $V$ and the same recession function

$$
 h(q)=\sup_{v\in V}v\cdot q=\lim_{t\downarrow0}tE_i(q/t).
$$

For the upper bound integrate the gradient on the segment from zero to $q/t$. For the lower bound use the supporting affine function at any momentum and then take the supremum. In (1) set $p=q/t$ and take the hot limit. The linear lower bound at each interior $v$ provides integrable domination. Consequently

```math
 \lim_{\beta\downarrow0}\beta^{d+1}\mathcal P_v(\beta)
 =\left(\sum_i g_i\right)f(v)^{d+1} I(v),
 \qquad I(v)=\int e^{v\cdot q-h(q)}\,dq .
```

Thus $f(v)^{d+1}I(v)$ is a positive constant $K$. This already fixes the entire moving cost up to a scalar from the velocity domain. The integral is $d!$ times the momentum volume of $`\{q:h(q)-v\cdot q\le1\}`$ by homogeneity.

Translate one boundary point to zero and take affine coordinates $x=(x',x_d)$ with $V$ above its tangent plane. Suppose near zero its boundary is

$$
 x_d=\tfrac12 x'^T H x'+o(|x'|^2),\qquad H>0 .
$$

No smoothness elsewhere is needed. There is a global bound $x_d\ge c|x'|^2$ on $V$ for some $c>0$. It holds locally, and any other point of the compact closure in the tangent plane would give a segment contradicting the local bound. Away from zero use compactness.

Define $`D_\epsilon y=(\sqrt\epsilon\,y',\epsilon y_d)`$, $V_\epsilon=D_\epsilon^{-1}V$ and $f_\epsilon(y)=f(D_\epsilon y)/\sqrt\epsilon$. Define $I_\epsilon$ by the same integral using the support function of $V_\epsilon$. Changing dual variables gives $I_\epsilon(y)=\epsilon^{(d+1)/2}I(D_\epsilon y)$, hence $f_\epsilon^{d+1}I_\epsilon=K$. Any fixed earlier linear coordinate change only rescales $K$.

The rescaled domains approach the epigraph $y_d>y'^T H y'/2$ on bounded sets. For $q_d=-s<0$ their support functions converge to $q'^T H^{-1}q'/(2s)$ by maximising over this epigraph. Indeed the global lower quadratic bound keeps any near maximiser in a bounded set depending on $q$. For $q_d>0$ the support tends to infinity by testing increasingly high fixed points. Every compact interior set of the epigraph has a fixed positive ball margin in the rescaled domains for small $\epsilon$. Thus the integrands and their first three $y$ derivatives are dominated by a polynomial times $e^{-c'|q|}$ there. Integrating the limiting Gaussian in $q'$ gives

```math
 I_\epsilon(y)\longrightarrow
 C_H\int_0^\infty s^{(d-1)/2} e^{-s(y_d-y'^TH y'/2)}\,ds
 =C'_H(y_d-y'^TH y'/2)^{-(d+1)/2}
```

with convergence of all derivatives through order three. Therefore $f_\epsilon$ approaches a positive multiple of $\sqrt{y_d-y'^THy'/2}$ with those derivatives. The limit has negative definite Hessian, for instance at $(0,1)$.

The left side of (6), written using $A=(-D^2 f)^{-1}$, is invariant under invertible affine velocity changes and positive rescaling of $f$. For a factor $b$ the squared third derivative contributes $b^4$, the three inverse Hessians contribute $b^{-3}$ and the denominator contributes $b^{-1}$. It is already constant by curve agreement. Evaluate it for $f_\epsilon$ at $(0,1)$ and pass to the limit. The limiting square is quadratic, so that constant is zero. This proves test 2, hence (3). The argument compares two temperature limits in the ideal ensemble. Extending a real dilute gas to arbitrarily high temperature would require independent physical justification.

## 6 · Why the one cold coefficient matters

In dimension two let $E$ solve

$$
 y_1=E+p_1,\quad y_2=E+p_2,\quad y_3=E-p_1-p_2,
 \qquad y_i>0,\qquad y_1y_2y_3=1 .
$$

There is one such root since the product increases strictly from zero to infinity above the three lower bounds on $E$. Arithmetic and geometric means give $E\ge1$. Put $n_1=(-1,0)$, $n_2=(0,-1)$, $n_3=(1,1)$, so $y_i=E-n_i\cdot p$. Differentiating the log product gives $\nabla E$ as the convex average of the three $n_i$ with weights proportional to $1/y_i$. Differentiating once more gives

$$
 (D^2E)\sum_i 1/y_i
 =\sum_i(\nabla E-n_i)(\nabla E-n_i)^T/y_i^2>0 .
$$

Every interior velocity $v=\sum_i w_i n_i$ with $w_i>0$, $\sum_iw_i=1$ occurs. Indeed $E-v\cdot p=\sum_iw_i y_i$ is minimised at $y_i=f/(3w_i)$ with $f=3(w_1w_2w_3)^{1/3}$. The domain is a triangle.

Yet **every** pressure curve coincides after horizontal rescaling. Put $s_i=\log y_i$, $s_3=-s_1-s_2$. Since $E=(y_1+y_2+y_3)/3$ and $p_i=y_i-E$ for $i=1,2$, the volume element is

$$
 dp=\frac13\left(1/y_1+1/y_2+1/y_3\right)ds_1ds_2 .
$$

The substitution $y_i'=3w_i y_i/f$ preserves the product and translates the log coordinates. It changes $(E-v\cdot p)/f$ into $\sum y_i'/3$. In $`f\,dp`$ the three terms $1/y_i'$ now have coefficients $w_i$. Their integrals against the transformed exponential are identical by permutation symmetry of the log plane with its area element. Since the weights sum to one this proves curve agreement.

At zero momentum $E=1+(p_1^2+p_1p_2+p_2^2)/3+p_1p_2(p_1+p_2)/3+O(|p|^4)$. Here $A^{-1}$ has diagonal $2$ and off-diagonal $-1$. The nonzero third entries are the permutations of $C_{112}=C_{122}=2/3$. Contracting against three copies of $A^{-1}$ gives squared norm $8$. Equation (6) at $p=0$ therefore gives $a=1-8/24=2/3$, different from the required value $1$. The pressure comparison really can select a common nonquadratic law unless the final input is included.

The failure occurs in every dimension here. Take $n=d+1$, $y_i=E+p_i$ for $i\le d$, $y_n=E-\sum_{i=1}^d p_i$ and product one. The log-coordinate Jacobian is $(\sum_i 1/y_i)/n$ by the rank-one determinant formula for $p_i=y_i-\sum_j y_j/n$. The same permutation argument gives agreement on a simplex. To check the deficit, write $y_i=E+u_i\cdot p$. At zero the expansion of the log product gives $A=\sum_i u_i u_i^T/n$ and $C=-2\sum_i u_i^{\otimes3}/n$. Since $u_i^TA^{-1}u_j=n\delta_{ij}-1$, contraction gives $`\|C\|_{A^{-1}}^2=4d(d-1)`$. The deficit in (6) is $d(d-1)/6$. In three dimensions $a=7/8$ instead of $15/8$.

## 7 · What can be challenged on a bounded range?

For a single band, or for a mixture already verified to satisfy (5), the local identity only needs the edge, the leading amplitude and the next coefficient near each velocity. If $\ell$ is constant on a convex patch and $0\le d(d+2)/8-a\le\varepsilon$, the discrepancy from the quadratic Taylor polynomial $Q_2$ of $f^2$ at $v$ obeys

```math
 |f^2(v+u)-Q_2(v+u)|
 \le \frac{\sqrt{96\varepsilon}}6
 \sup_{0\le s\le1}
 \sqrt{f(v+su)}\,\big(u^TM(v+su)u\big)^{3/2}
```

for segments in the patch. This follows by contracting (6) with the direction three times and integrating Taylor's remainder. If the amplitude varies, use a bound on the full right side of (6). Uncertainty in its derivatives matters. Finite samples of noisy pressure do not directly supply such a bound. Nor can the cold expansion of only the lightest species test unseen heavier ones.

**Check against the R222 alternative.** Take $E=\sqrt{1+|p|^2}+\sqrt{4+p_1^2}$ in three dimensions. It permits ordinary records and momentum-conserving comparison apparatus. The leading pressure amplitude at $p=e_1$ divided by that at $p=0$ is $1.29663648$ from (7). Thus the new test fails already at leading order, even after choosing the most favourable temperature scale from the edge. The square-root band alone gives ratio one.

### A finite comparison if the cones are nested above the lightest carrier

There is an exact finite-setting version for a narrower family. Suppose each band has the square-root form with a known common drift $\alpha$ but its own $G_i$. Assume one species indexed by $1$ has $m_1\le m_i$ and $G_i-G_1$ positive semidefinite for every $i$. No ordering among the other carriers is required. Set $u=v-\alpha$ and $\tau_i=\sqrt{1-u^TG_i^{-1}u}$. Then $\tau_i\ge\tau_1$, $F=m_1\tau_1$, and section 4 applied to the individual integrals gives

```math
 \mathcal P_{\alpha+u}(\beta)=
 \sum_i P_{i,\alpha}\!\left(\frac{\beta}{m_1}\frac{\tau_i}{\tau_1}\right)
 \le \sum_i P_{i,\alpha}(\beta/m_1)=\mathcal P_\alpha(\beta).
```

Each individual rest pressure is strictly decreasing in its inverse temperature. There can be no cancellation. Equality at **one** positive scaled temperature forces every $\tau_i=\tau_1$ in that direction, so every positive semidefinite difference $G_1^{-1}-G_i^{-1}$ kills $u$. After horizontal calibration, agreement with rest at $d$ linearly independent offsets therefore suffices for all forms to coincide, without counting the species. The spanning requirement is sharp. For a nonspanning list take one heavier carrier with $G_2^{-1}=G_1^{-1}-\eta nn^T$ where $n$ annihilates every offset, $\eta>0$ is small and the common drift is zero. This passes the entire curves at those settings. The finite count concerns pressure comparisons once the scales have been fixed. It excludes any observations needed to determine the edge.

For example in three dimensions take two equally weighted bands of masses one and two with zero drift, $G_1=I$ and $G_2=c^2 I$. At $\beta=2$ and speed $0.8$, the pressure ratio to rest is $1$ for $c=1$ and approximately $0.96806976$ for $c=2$. The two models have identical cold expansions to every algebraic order in (2), since the second carrier has an exponentially suppressed population. The finite-temperature measurement distinguishes them.

Run [clocks.py](clocks.py) with Python and NumPy for direct quadrature, a velocity finite-difference check of (6), and the triangular example. In the latter the two scaled pressures agree to the precision shown while a two-temperature estimate gives $a=0.66667$. These are synthetic diagnostics, without rigorous quadrature error bars.

**Cost of resolving the coefficient.** As an extra readout model, suppose an exposure to independent lab volumes totalling $W$ returns a Poisson count of mean $W tP_v(t)$, as for an ideal classical population. At fixed velocity compare two pre-specified curves with identical $F,L$ and a fixed nonzero coefficient difference $\Delta a$. Their means are of order $W e^{-\beta}\beta^{-d/2}$ and differ by a relative $(\Delta a+o(1))/\beta$. For Poisson means $m,n$, the sum of the geometric means of corresponding probabilities equals $\exp[-(\sqrt m-\sqrt n)^2/2]$ by the exponential series. The total variation lies between one minus this sum and the square root of one minus its square, by comparing minima and by Cauchy–Schwarz. Thus for a fixed nontrivial discrimination target at a single cold setting the volume cost has order

$$
 W\asymp e^\beta\beta^{d/2+2}/|\Delta a|^2 .
$$

This is a comparison of known alternatives with fixed activities and calibration. It does not solve noisy inversion of an unknown mixture. Without a common thermometer scale, equality of the rescaled curves still has meaning, but the drift dependence of $F$ in common units would need separate calibration to reconstruct $G$ numerically from the edge.

**Remaining physical question.** Why should material observers prepare a common, fixed-activity equilibrium and read the same absolute pressure curve at every drift? The model permits the contrary. Varying activities can compensate a pressure discrepancy, and an arbitrary temperature remapping can erase the shape comparison. Establishing that a physical preparation and detector enforce these restrictions is a separate task. This theorem gives a testable conditional route from a material record to common kinematics. It derives no interaction law, gravitational dynamics or empirical conclusion about our universe.
