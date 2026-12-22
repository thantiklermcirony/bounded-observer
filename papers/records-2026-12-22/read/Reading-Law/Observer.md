[All studies](../../ORDER.md) · [Original source](../../collection/Reading-Law/Observer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Staying at one place and telling two ages apart

[Guide](README.md) · [Homogeneous evolution](Dynamics.md) · [Expansion optimum](Budget.md) · [Numerical checks](../../collection/Reading-Law/observer.py)

A local correction makes the position labels follow timelike geodesics even at strong coupling. Reading the free clock presents a separate difficulty. Suppose a fresh detector starts at either age $t$ or $2t$ with equal probabilities. It sees only the clock value and may listen for as long as it wants. **At bounded sensitivity its best success probability tends to one half.** We give sharp bounds for two ways to price the measurement. The first charges the largest response of the whole detector. The second charges its mean reference energy and allows large responses on rarely occupied levels.

## 1. A timelike carrier for the position readings

Use [Dynamics §§1–3](Dynamics.md) with $P=p+q>0$, position scalars $\phi=(z,x,y)=(Z+d(t),X,Y)$, metric $G$ in reading space, and free clock $T$. Define the future unit normal $n=-\nabla T/c$, $c=\sqrt{-\nabla T\cdot\nabla T}$. Measure $\mathcal J$ by comparing the pullback of reading volume with proper spatial volume on the plane perpendicular to $n$. This definition uses the metric and first derivatives at the event. In particular it still works when the *original* constant-position curves are spacelike.

With initial $c=w$, $\mathcal J=J$, define the corrected readings by
$$
 D=\frac1P\log\frac{w\mathcal J}{Jc},\qquad
 \bar\phi=(z-D,x,y).
$$
The exact conservation law $\mathcal J=(Jc/w)e^{Pd}$ gives $D=d$ and $\bar\phi=(Z,X,Y)$ at every finite proper time. Thus the new position lines follow $n=\partial_t$ on the entire expanding solution. Any time-independent invertible relabelling of the three original scalars would leave their level lines unchanged. Here the correction uses extra information.

There is also a conserved current interpretation. With four-volume $dV_4$ and the orientation of [Dynamics](Dynamics.md),

```math
 \bar\phi^*d{\rm vol}_G
   =\iota_{-(J/w)\nabla T}dV_4,\qquad
 d\widehat F=g\,\bar\phi^*d{\rm vol}_G
      +d\big[(1-e^{-PD})\phi^*L_B\big].
```

Indeed $`\bar\phi^*L_B=e^{-PD}\phi^*L_B`$. The first term in $d\widehat F$ is a signed multiple of the timelike clock current. The second is a polarization current whose integral on a finite slice region is a boundary term. This split leaves the full magnetic stress and the original scalar forces intact. It supplies no independent particle dynamics. The exact carrier identification uses homogeneity and the launch calibration.

### Precision and delay

If the two positive inputs $\mathcal J,c$ each have relative error at most $\epsilon<1$, the error in $D$ is at most $P^{-1}\log[(1+\epsilon)/(1-\epsilon)]$. Both inputs become small. Fixed absolute precision does not ensure this bound. Nor does small position error control its time derivative. On a normal line an identical delay in all inputs returns its unchanged corrected position. A remote estimate of derivatives from separated samples would need propagation, synchronization and a model of variation across the samples.

For example, combine the current $z$ with the exact correction delayed by $\ell$. The coordinate error is $d(t)-d(t-\ell)$ and the signed speed of these new levels is $A(t)[v(t-\ell)-v(t)]$, with $v=\dot d$. At the strong-source optimum of [Dynamics §6](Dynamics.md), consider the event $\zeta=P|b_0|t=1$. For delay $\ell=\lambda/(P|b_0|)$ with $0<\lambda<1$, the speed divided by $P$ tends to
$$
 \sqrt{3/2}\big[\tanh 1-\tanh(1-\lambda)\big].
$$
Even this shrinking delay eventually spoils timelike tracking. For $\ell=\lambda/(P^2|b_0|)$ the speed itself tends to $`\sqrt{3/2}\lambda\,{\rm sech}^2 1`$. Both limits follow from the rescaled equation there, which gives uniform convergence of the first two derivatives of $Pd$ in $\zeta$ on compact intervals. This tests a specific mismatch of input times. Prediction or deliberately matching their delays changes the test.

## 2. How much clock signal remains?

Take $p=q=P/2$ from now on. Put $k=P^2+2$, $r=J/U^3$, $d_\infty=-P\log(r)/k$ and $m=\sqrt{k}/2$. [Dynamics §§4–5](Dynamics.md) gives $A/t\to m$, $d\to d_\infty$, and $B_r=C_r=A_r e^{-d/P}$, where $A_r=UA$ and similarly for the transverse ratios. It follows that
$$
 c(t)=\frac{w e^{2d/P}}{(UA)^3}\sim\frac{\gamma}{t^3},\qquad
 T_\infty-T(t)\sim\frac{\gamma}{2t^2},\qquad
 \gamma=\frac{w e^{2d_\infty/P}}{(Um)^3}.
$$

At unknown starting age $t$ or $\alpha t$, $\alpha>1$, a detector on a normal line receives $T_0(s)=T(t+s)$ or $T_1(s)=T(\alpha t+s)$ in its elapsed proper time $s$. Both candidate histories are known. The detector begins in the same state with no earlier records. Allow a common control schedule and timing of elapsed duration. Exclude other age inputs such as geometry, derivative readings, old signals and stored launch time. Model the clock as a prescribed classical input with negligible detector backreaction. These restrictions separate this test from the position correction.

For listening time $R$ the integrated difference is exactly

```math
 I_R=\int_0^R(T_1-T_0)\,ds
     =\int_t^{\alpha t}[T(u+R)-T(u)]\,du .
```

The second equality rearranges the intervals. For fixed $\alpha$,

```math
 I_\infty\sim\frac{\gamma(1-\alpha^{-1})}{2t},
 \qquad I_R\sim\frac{\gamma R(1-\alpha^{-2})}{2t^2}
 \quad(0<R<\infty\ \text{fixed}). \tag{1}
```

Here $\infty$ denotes a supremum over finite durations. A common dead time before listening replaces the two start ages by their values after the delay. A common reporting delay after capture changes no acquired information.

A finite-age check uses $L_g=\sqrt3 H/(U\sqrt{W+1/2})$ and the nonnegative energy $E_d$ of [Dynamics §5](Dynamics.md). There $x=r e^{kd/P}$ satisfies $x/2-1\le x-1-\log x\le kE_d(0)/P^2$. Combining the lower bound on $A_r$ with the upper bound on volume expansion gives
$$
 \frac{w}{(1+Ht)^3}\le c(t)\le\frac{c_+}{(1+Ht)^3},\qquad
 c_+=wL_g^3\left[\frac{2(1+kE_d(0)/P^2)}r\right]^{2/k}.
$$
Thus $I_\infty$ lies between $w$ and $c_+$ times the same factor
$[(1+Ht)^{-1}-(1+\alpha Ht)^{-1}]/(2H^2)$.

## 3. A sharp limit with bounded response

For equal priors write $`D_{\rm tr}=\|\rho_1-\rho_0\|_1/2`$. The best success probability is $(1+D_{\rm tr})/2$ by the [Holevo–Helstrom theorem, Watrous §3.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=5). Indeed a binary decision maximizes the trace against the positive part of the state difference. For pure states of overlap $`z_*`$ diagonalizing on their span gives $`D_{\rm tr}=\sqrt{1-|z_*|^2}`$.

Allow any finite-dimensional detector, initial purification, auxiliary registers, and common controls. Interleaved measurements and feedback can store each outcome coherently by the isometry $\psi\mapsto\sum_j |j\rangle M_j\psi$ for $\sum M_j^\dagger M_j=I$, with later operations controlled by the stored records. Discarding registers can only restrict the available decisions. All signal-dependent interactions must be included in the **total** generator $H_s(T)$ on the extended system. Parallel copies share the bound. Common instantaneous gates are free. Assume piecewise continuous evolution between such gates. Success counts every trial, including rejected outcomes.

Suppose $`\|H_s(a)-H_s(b)\|\le L|a-b|`$ in operator norm. The exact optimum over this class is

```math
 \boxed{D_{\rm tr}^{\rm sup}=\sin\!\left(\min\{\pi/2, L I_R/\hbar\}\right).} \tag{2}
```

We use the overlap argument of [Aharonov, Massar and Popescu §II A, equations (7)–(15)](https://arxiv.org/pdf/quant-ph/0110004#page=4), here for time-varying inputs. For purified states $`z_*=\langle\psi_0|\psi_1\rangle`$ satisfies

```math
 i\hbar\dot z_*=\langle\psi_0|H_s(T_1)-H_s(T_0)|\psi_1\rangle.
```

The component of $\psi_1$ parallel to $\psi_0$ contributes only phase to $`z_*`$. The remaining component has norm $`\sqrt{1-|z_*|^2}`$, so the angle $`\arccos|z_*|`$ increases at most at rate $L(T_1-T_0)/\hbar$. Integrate up to the first orthogonality, using continuity at the endpoints. An equatorial qubit with $H_s(T)=L(T-T_\infty)\sigma_z$ has overlap $\cos(LI_R/\hbar)$. Switch off at the first zero if needed.

## 4. What if only the mean energy is limited?

Price a fixed positive reference energy $K$ of the detector. Require $\langle K\rangle\le E$ for $E>0$ in each candidate history at every time, and impose the separate response calibration with $\mu>0$
$$
 |\langle f|H_s(a)-H_s(b)|h\rangle|
 \le\mu |a-b|\sqrt{\langle f|K|f\rangle\langle h|K|h\rangle}.
$$
An energy ceiling alone gives no coupling bound. The calibration allows large response on costly levels. The overlap identity now yields $`|z_*-1|\le B=\mu E I_R/\hbar`$. Thus
$$
 \boxed{D_{\rm tr}^{\rm sup}=\sqrt{1-[\max(0,1-B)]^2}.} \tag{3}
$$
The upper bound also holds for unbounded forms if the two propagated states stay in the common form domain and their absolutely continuous overlap obeys the displayed weak evolution identity.

**Why the supremum is sharp.** Allow a choice of finite spectrum and ideal common controls for each experiment. To reach angle $`0<\theta_*\le\pi/2`$, partition $`[0,\theta_*]`$ at $`0=\theta_0<\cdots<\theta_n=\theta_*`$. Use a separate pair of levels in each step, forming one fixed block-diagonal $K$. In block $j$ take energies
$$
 k_0=\frac{E}{1+\cos\theta_j},\qquad
 k_1=\frac{E}{1-\cos\theta_j}.
$$
In the interaction picture of $K$ use the active block Hamiltonian

```math
 \mu\,[T-(T_0(s)+T_1(s))/2]\sqrt{k_0k_1}\,\sigma_y .
```

The midpoint is precomputed from the two candidate functions. This generator obeys the calibration since $`\sqrt{k_0k_1}\,\sigma_y=K_j^{1/2}\sigma_y K_j^{1/2}`$. Starting in the first level, the two states have real components $(\cos(\theta/2),\pm\sin(\theta/2))$. Their mean energy is
$E(1-\cos\theta\cos\theta_j)/\sin^2\theta_j\le E$ throughout the step. Transfer both components by the same basis swap to the next block. A continuous common rotation between the two blocks interpolates their means by a convex combination. One can also transfer to a degenerate pair at energy $E$ for the final decision.

The angle obeys $\hbar\dot\theta=\mu E(T_1-T_0)/\sin\theta_j$. Hence the required $B$ is the right-endpoint sum

```math
 \sum_j(\theta_j-\theta_{j-1})\sin\theta_j
 \longrightarrow 1-\cos\theta_* .
```

Every angle strictly below the bound is therefore attainable. Approaching it may require unbounded peak level energies, more blocks, fast switches and precise common controls. Only mean reference energy is charged. This is a detector model with a classical drive, without a resource accounting for an autonomous apparatus in gravity.

For target success $`1/2<p_*\le1`$ set $`D_*=2p_*-1`$. Equations (2)–(3) give $`L_{\inf}=\hbar\arcsin(D_*)/I_R`$ and $`E_{\inf}=\hbar(1-\sqrt{1-D_*^2})/(\mu I_R)`$ as infimum requirements. By (1) each grows linearly with age even with unlimited listening, and quadratically with a fixed deadline. A singular recalibration of $T$ must be priced through the response to the original input.

## 5. Numerical checks

Run [observer.py](../../collection/Reading-Law/observer.py) beside [flow.py](../../collection/Reading-Law/flow.py) with NumPy and SciPy. For the generous-budget optimum $J=w=g=1$, $\alpha=2$ and $\hbar=L=\mu=1$ the following are estimates with unlimited listening.

| Age | $I_\infty$ | Best success under (2) | Mean energy infimum for 75% under (3) |
|---:|---:|---:|---:|
| 2 | 0.093983 | 0.546922 | 1.426 |
| 20 | 0.019086 | 0.509542 | 7.019 |
| 200 | 0.0020933 | 0.501047 | 64.00 |
| 2000 | 0.00021134 | 0.500106 | 633.94 |

The script integrates the positive kernel $\min(u-t,t)c(u)$ from $t$ onward. Truncating at $u_f>2t$ omits at most $t c_+/[2H(1+H u_f)^2]$. Changing the horizon and tolerance shifted the estimates by less than $0.000006$ in relative terms. This check does not enclose ODE or quadrature error. A separate two-level calculation at 512 blocks reached $D_{\rm tr}=1/2$ with $B=0.134230$, against the limit $0.133975$. The largest level was about $1.91$ million times the allowed mean. At strong source $P=100$, delaying just the correction by half the time to $\zeta=1$ gave speed $35.79$, while matching the times gave zero.
