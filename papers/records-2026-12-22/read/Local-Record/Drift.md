[All studies](../../ORDER.md) · [Original source](../../collection/Local-Record/Drift.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A sign that survives an unknown reading time

[Guide](README.md) · [Preceding shear model](../Return-Law/Meter.md) · [Checks](../../collection/Local-Record/drift.py) · [Results](../../collection/Local-Record/drift.txt)

**A distinction inside one model.** A displacement stored in the uniform position of a free field becomes inaccessible to every measurement in a sufficiently small late spacetime region. Estimating its drift from the same region cannot fix this. Yet the very same matter class can store a readable sign at *every* late area time. The trick is to let the first and second harmonics carry the sign together. Their phases change at rates one and two. A fixed cubic statistic cancels the phase and keeps the sign.

The calculation uses a compact launch in one field. The two signs have identical stress and metric statistics until a signed probe is applied. For a specified receiver the bound on wrong-sign probability is $3.3\times10^{-10}$ **at any one chosen late time**, including unit read variance on each of four numbers. This costs a large launch, $768{,}000{,}000$ in the reduced units. The field and a reference field enter gravity. The eventual gathering and comparison of the numbers are terminal operations. There is no autonomous mechanism here that makes that last decision.

## 1. How long must one watch a uniform record?

Use the marked Neumann interval $[0,\pi]$ of [Room](../Area-Detector/Room.md). After the coupling returns at area time $T$, let the meter $q$ propagate freely. Its basis is $u_0=1/\sqrt\pi$ and $u_n=\sqrt{2/\pi}\cos(nx)$ for $n\ge1$. Its zero-mode momentum $P_0$ is conserved and $q_0(t)=q_0(T)+(t-T)P_0$. This section compares two otherwise identical states differing by the uniform translation $q\mapsto q+d$ in **point value**, with no velocity change. The conclusion also applies to removing the uniform part of a larger displacement by a triangle inequality. It does not erase nonconstant waves.

Allow all measurements on the algebra of this free meter in

```math
 (a,b)\times(t-r,t+r),\qquad 0\le a<b\le\pi,\qquad t-r>T .
```

At $r=0$ use the equal-time field and momentum algebra. The laboratory may also have an initially independent ancilla. There is a critical half-duration

```math
 r_*=\max\{a,\pi-b\}.
```

For $`r<r_*`$ the distinguishing advantage of a fixed uniform displacement vanishes as $t\to\infty$. For $`r\ge r_*`$ the full free meter algebra is available in the ideal von Neumann closure, so the best discrimination is as good as at $T$. The second assertion permits arbitrarily accurate coherent spacetime tests, and does not bound apparatus costs.

**Short observations.** At the centre time the causal hull of the observation is contained in $[a-r,b+r]\cap[0,\pi]$, since reflection cannot shorten the distance between two points. Choose a smooth $w$ supported in the open complement with $`\int w\,dx=\pi`$. Write $h=t-T$. Replace the desired translation at $t$ by the global Cauchy shift

```math
 \delta q(t,x)=d,\qquad \delta q_t(t,x)=d\,w(x)/h .
```

The added velocity is invisible throughout the observation by finite propagation both forward and backward. At $T$ the uniform position shift of this substitute is zero, its uniform momentum shift is $d\sqrt\pi/h$, and for $n>0$ its coordinates and velocities are

```math
 \frac{d w_n}{h}\big(-\sin(nh)/n,\ \cos(nh)\big),\qquad w_n=\int w u_n\,dx .
```

Treat the zero pair as a unit-frequency oscillator just to measure displacement size. The squared norm of the Weyl displacement parameter is

```math
 \|\alpha\|^2=\frac{d^2}{2h^2}\left(\pi+\sum_{n\ge1}\frac{w_n^2}{n}\right)
 \le\frac{d^2\|w\|_2^2}{2h^2}.
```

For a centered state with finite expected oscillator count $\bar N$ at $T$, its trace distance from this shift is at most $`(\sqrt{\bar N+1}+\sqrt{\bar N})\|\alpha\|`$. Indeed purify the state and integrate the unitary Weyl group along the segment. The norm of its generator on the purification has this bound by the creation and annihilation estimates. The trace distance is at most the vector distance, and restriction cannot increase it. Known coherent offsets can be removed before the estimate. For any normal state in this representation convergence still follows by approximation, without this rate. For equal priors, success is at most one half plus half the trace distance. This covers nonlinear, collective and adaptive protocols whose effects lie in the stated local algebra. An earlier record of the drift, access to the input, or a change of geometry from a new measuring apparatus falls outside the algebra.

The rate $1/h$ is real for a fixed Gaussian with nonzero finite zero-momentum variance. A fixed smooth spatial average of integral one then has standard deviation growing linearly in $h$, up to a bounded correction. Its two means stay separated by $|d|$, so a midpoint decision has advantage of order $1/h$. The upper bound presumes a fixed open gap or at least $`\|w\|_2=o(h)`$. It is not uniform as the gap closes.

**Long observations.** In a time offset $s$ from $t$, write the Neumann solution as
$$
 q(t+s,x)=A(s+x)+A(s-x),\qquad A(v)=c+\eta v+B(v),
$$
where $B$ is periodic of period $2\pi$ with mean zero. Here $2\sqrt\pi c=q_0(t)$ and $2\sqrt\pi\eta=P_0$. The null derivatives $(\partial_s\pm\partial_x)q/2$ give $A'(s\pm x)$. Their observed phase intervals are $(a-r,b+r)$ and $(-b-r,-a+r)$ modulo $2\pi$. For $`r>r_*`$ these cover the circle. Every smooth test of $A'$ can be made by a partition of unity on the two phase images. Locally use null coordinates and a smooth bump of integral one in the unused coordinate. This gives $\eta$ and every mode of $B$ by Fourier inversion. One test of $q$ with nonzero integral now gives $c$. The extraction is an equality of real linear smearings and their Weyl algebra, without a joint measurement of noncommuting variables.

At equality at most two phases are missing. For a derivative test $g$ the squared one-particle norm is bounded by a constant times the periodic $H^{1/2}$ norm squared, from the mode weights $1,n$. A finite set of phases can be omitted in that norm. Around one missing phase, translated to zero, put
$$
 H_N(v)=\frac{\sum_{n=1}^N\cos(nv)/n}{\sum_{n=1}^N 1/n}.
$$
Then $H_N(0)=1$ and $`\|H_N\|_{H^{1/2}}\to0`$ by summing the Fourier coefficients. A smooth Lipschitz function of $H_N$ that vanishes near zero and equals one near one also tends to zero in that norm. Indeed the norm is equivalent to the $L^2$ norm plus the square root of the integral of $|f(u)-f(v)|^2/|e^{iu}-e^{iv}|^2$ over the two angles, by testing each Fourier frequency and summing its geometric series. Both terms obey the Lipschitz estimate. Multiply the cutoff by a fixed smooth bump equal to one near the missing point, then subtract that part of $g$. Multiplication by a smooth function is bounded by the same difference estimate. Use disjoint bumps for the two points. The resulting tests converge and their Weyl operators converge strongly. This proves the closure claim at equality. For $`r=r_*=0`$ the same reasoning uses the full open Cauchy interval.

The former two-window test in [Meter §3](../Return-Law/Meter.md) has access to enough phases. Its success is consistent with this bound. Exact access to the phase circle does not supply the waiting time $h$ for forming the intercept $q_0(t)-hP_0$ or the calibration accuracy for its large coefficient.

## 2. A compact launch that writes two harmonics

Keep the action, kinetic law, quantum ordering and area clock of [Meter §§1–5](../Return-Law/Meter.md). Add one uncoupled real scalar $Z$ with ordinary positive base kinetic term as a quantum reference. It is independent, initially centered in the same Gaussian prescription, and contributes its usual energy and flux to the same metric constraints. Use
$$
 u=t-1,\qquad l(t)=\delta\sin^4u\quad (0\le u\le\pi),\qquad l=0\ \text{otherwise}.
$$
Set $\delta=3/50$ in the worked example. This is a function of the local area, with no external time sequence. The bound $|t l'|\le 4(1+\pi)\delta<1$ suffices for the classical dominant energy condition of the stated material. For small $\delta$ all arguments below still apply. The join is $C^3$, so the potential in the parallel frame in Meter has bounded first derivative on the switch interval. The same variation-of-constants estimate gives $`\|\beta_n\|=O(n^{-2})`$ with changed constants. The integrated quantum stress and spatially tested total flux have finite second moments with its subtraction. The free scalar adds another free stress. No statement of positivity of the local Wick-ordered stress is needed.

Only the momentum $p$ of $X$ is displaced at launch, by $\sigma g$, $\sigma=\pm1$, with
$$
 g(x)=4G(1+\cos(4\pi x))\quad(0\le x\le1/4),\qquad g=0\ \text{elsewhere}.
$$
Then $\int g=G$, $`\|g\|_2^2=6G^2`$, and the excess energy is $3G^2$. Neither $q$ nor $Z$ is displaced initially. Both signs launch the same metric data. The simultaneous reversal of $X,q$ preserves all metric statistics prior to a terminal measurement. The front transport returns to identity by the shear argument. The receiver has a uniform position record as well, but the following test discards it.

Write $P=q_t+lX_t$. For a positive spatial frequency $n$ suppress the subscript $n$ and use the variables
$$
 A=nX,\quad U=X_t,\quad B=n(q+lX),\quad V=P.
$$
Direct differentiation of the field equations gives
$$
 A'=nU,\quad U'=-nA-l'V,\qquad
 B'=nV+l'A,\quad V'=-nB .
$$
The two free rotations are orthogonal. The interaction exchanges the two planes and has norm $|l'|$, of integral $2\delta$. In the interaction picture the $k$-th ordered integral has norm at most $(2\delta)^k/k!$. Only odd orders carry an initial signal from the first plane to the second. All orders together have norm at most $e^{2\delta}$, uniformly in frequency and time. These bounds apply directly to the classical means and to the symmetrized covariance of the quantized modes.

For a unit initial velocity of $X$ the first-order contribution to $B+iV$ after the switch is

```math
 e^{-inu}\int_0^\pi e^{inv}l'(1+v)\sin(nv)\,dv
 =-n e^{-inu}\int_0^\pi e^{2inv}l(1+v)\,dv
 =a_n e^{-inu}.
```

The cosine series of $\sin^4 v$ gives $a_1=\pi\delta/4$, $a_2=-\pi\delta/8$, $a_n=0$ otherwise. **No higher frequency has been truncated.** For $u\ge\pi$, $B=nq$ again and
$$
 \langle nq_n+iP_n\rangle
 =\sigma g_n\big(a_n e^{-inu}+r_n(u)\big),\qquad
 |r_n|\le R_\delta=\sinh(2\delta)-2\delta ,
$$
where $g_n=\int g u_n$. This construction exploits the integer spectrum and a known area period. The write law encodes these design choices.

## 3. Four fixed readings with no phase input

In any open interval disjoint from the source choose two real $H^2$ profiles $f_j$ supported there, $j=1,2$, with
$$
 \langle f_j,u_0\rangle=0,\qquad
 \langle f_j,u_k\rangle=\delta_{jk}\quad(k=1,2).
$$
Existence follows by inverting the Gram matrix of $1,\cos x,\cos2x$ against a smooth nonnegative bump positive on a subinterval. Those three functions are independent there. Let $`F_j=\|f_j\|_2`$ and $`D_j=\|f_j'\|_2`$, or use upper bounds. With $P_Z=Z_t$ form the two complex combinations
$$
 W_j=j(q+Z)(f_j)+i(P-P_Z)(f_j) .
$$
All four real quantities commute, even when their spatial supports overlap, since $[q+Z,P-P_Z]=0$ as a distribution. Here $Z$ is a separate physical field carrying vacuum fluctuations, not a noise-free classical reference. The position smear can equally be taken on the gradient with weight $`H_j(x)=\int_x^\pi f_j(y)\,dy`$, which has the same local support for interval apertures. This makes rejection of a uniform position drift structural. At the read time $P=q_t$.

Add independent centered Gaussian noise of variance one to each real quantity. Use $w_1,w_2$ for their noisy complex values. Compute just the sign
$$
 \widehat\sigma=\mathrm{sign}\big(-\mathrm{Re}(w_1^2\overline{w_2})\big).
$$
There is no input of the age or phase at reading. Put $m_j=|a_j|g_j$, which is positive since the launch lies inside $[0,1/4]$. The target complex numbers are $\sigma m_1e^{-iu}$ and $-\sigma m_2e^{-2iu}$. Their statistic is $\sigma m_1^2 m_2$. One pure sinusoid alone could not distinguish a sign reversal from a half-period delay of its coherent mean. In this pair the same delay reverses the first harmonic and preserves the second.

The deterministic error of each complex mean relative to its target is at most

```math
 b_j=\sqrt6\,G F_j R_\delta .
```

Indeed for the desired mode $j/n=1$, the other selected mode has zero weight, and all higher modes have $j/n\le1$. Apply Cauchy–Schwarz to the remainder and use Parseval. The variances of the four real readings including the added noise obey

```math
 s_j^2\le 1+\tfrac12(1+e^{4\delta})\max\{j F_j^2,\ F_j D_j\}.
```

At launch each positive-frequency plane has covariance $(n/2)I$. The evolution bound squares for variances. The independent free reference adds the unamplified contribution. For the position reading use $j^2/n\le j$ on all contributing modes, and for the momentum reading use $\sum n f_{jn}^2\le F_jD_j$ by Cauchy–Schwarz. Frequencies are independent in the initial preparation and never mixed by the material. The readings need not be independent of each other.

For any $z>0$, apart from probability at most $8e^{-z^2/2}/(z\sqrt{2\pi})$, both observed complex numbers lie inside disks about their targets of radii $b_j+\sqrt2 z s_j$. This follows from the Gaussian integral bound and union bound on four two-sided events. If the two fractional radii $\eta_j$ satisfy
$$
 \eta_1<1,\qquad 0\le\eta_2<1-2\eta_1^2,
$$
then $2\arcsin\eta_1+\arcsin\eta_2<\pi/2$. The maximum angular error for a disk of relative radius $\eta<1$ is $\arcsin\eta$ by tangency. Thus the sign is correct everywhere in the two disks.

**Any nonempty aperture.** For fixed profiles, $b_j/m_j=O(\delta^2)$ uniformly in $G$. First take $\delta>0$ sufficiently small, then choose any finite target $z$, then take $G$ sufficiently large so $z s_j/m_j$ is small. This proves arbitrarily reliable single-time sign recovery for every fixed open receiving interval in this class. The same spatial profiles work at all late times in the chosen design. This statement is not uniform in the aperture, gravitational action scale, spectral perturbations or cost. The initial amplitude can have to grow rapidly as the opening narrows.

## 4. A certificate with no ultraviolet cutoff

Use the central half of the interval, $\pi/4\le x\le 3\pi/4$, and put $y=x-\pi/2$, $v=\cos(2y)$, $`J_k=\int_{-\pi/4}^{\pi/4}v^k\,dy`$. Thus $J_0=\pi/2$, $J_1=1$, $J_k=(k-1)J_{k-2}/k$. Set

```math
 b=J_3/J_2,\quad A_1=(J_2-J_3)/2,\quad A_2=J_4-bJ_3,\quad
 f_1=\sqrt{\pi/2}\,v^2\cos x/A_1,\quad
 f_2=\sqrt{\pi/2}\,v^2(b-v)/A_2 .
```

Extend by zero. The profiles and first derivatives match at the joins. Parity about the centre and $\cos2x=-v$ give the three orthogonality conditions in §3. The exact norm formulas, with the common factor $\pi/(2A_j^2)$ omitted in each row, are

```math
 \begin{array}{c|cc}
 j&\|f_j\|^2&\|f_j'\|^2\\\hline
 1&(J_4-J_5)/2&(25J_5-15J_4-24J_3+16J_2)/2\\
 2& b^2J_4-2bJ_5+J_6 & 4[4b^2(J_2-J_4)-12b(J_3-J_5)+9(J_4-J_6)] .
 \end{array}
```

Choose $G=16000$, $\delta=0.06$, $z=6.5$. Use $g_j\ge G\sqrt{2/\pi}(1-j^2/32)$ from the support. The following conservative inequalities are checked with rationals in [drift.py](../../collection/Local-Record/drift.py).

| Harmonic | $F_j$ below | $D_j$ below | $m_j$ above | $b_j$ below | $s_j$ below | $\eta_j$ below |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 3.6 | 16 | 582 | 41 | 8.2 | 0.21 |
| 2 | 5.4 | 33 | 263 | 62 | 14.3 | 0.75 |

The two fractions meet the angular test. The resulting error is below $3.3\times10^{-10}$. The [separate numerical check](../../collection/Local-Record/drift.txt) integrates the original momentum equations on forty modes and examines 1,025 phases. The proof does not use its truncation or sampled times.

**Spatial tolerance.** Use the gradient version of the position test. If independently for each real reading the unscaled profile $H_j$ or $f_j$ is perturbed by a smooth local function with both its $L^2$ norm and derivative norm at most $0.0003$, the same fractional radii and error bound still hold. For the coherent response the gradient and velocity each have norm at most $\sqrt6G(\pi\delta/4+R_\delta)$ by the full estimate, with no uniform component in either. Thus the complex mean can change by at most
$$
 0.0003\sqrt{j^2+1}\sqrt6G(\pi\delta/4+R_\delta)<1.3 .
$$
For a perturbation $h$ of a gradient weight the variance uses $`\sum n h_{n,\sin}^2\le\|h\|\|h'\|`$ in the sine basis, where the smooth local support keeps endpoint terms zero. For velocity use the corresponding cosine bound plus $`h_0^2\le\|h\|^2`$ for the uniform momentum. The initial meter and reference zero momenta are conserved with variance $1/2$ each. Hence the standard deviation increases by less than $0.001$ for either real quantity, using the triangle inequality. Replacing $b_j,s_j$ in the displayed table by their rounded bounds plus these allowances still gives the stated fractional radii. A small uncontrolled admixture of the absolute position itself could reintroduce secular drift. The tolerance assumes simultaneous sampling at the same area time.

## 5. Energy and the scope of the readout

A terminal instrument for the four numbers $X_i$ can use the joint operations
$$
 K_y=(2\pi)^{-1}\exp\left[-\sum_{i=1}^4(X_i-y_i)^2/4\right].
$$
Their squared integral is the identity by commutativity. The marginal law adds the stated independent Gaussian noises. Discarding the outputs gives a mixture of Weyl kicks generated by the $X_i$ with four independent zero-mean coefficients of variance $1/4$, as follows by the Fourier transform of the Gaussian. Each real position generator kicks both momenta and each velocity generator kicks both positions with opposite signs. For the unperturbed profiles the exact mean additional free-field energy is

```math
 \tfrac14\sum_{j=1}^2(j^2\|f_j\|^2+\|f_j'\|^2)<369.
```

This is a finite field cost for the final measurement. The earlier coherent cost is much larger and the rest of a real instrument is not budgeted by this expression. There is no control of a uniformly small gravitational perturbation over an infinite time. Classical stress enters the reduced equations at every time and the quantum metric reconstruction concerns finite smeared logarithmic changes as in [Meter](../Return-Law/Meter.md).

The four observables are supported on one region and belong to mutually commuting local field combinations. A spatially distributed observer still has to gather and compare the data causally. The terminal operation is not a physical model of that collection. The calculation answers whether a record is *available* at every late time with finite aperture and fixed calibration. It does not guarantee repeated nondestructive use, eternal reliability on one history of measurements, robustness to a change of the frequency ratio, or an autonomous decision and its complete metric response.

## 6. A repeated-reading variant at the recurrence period

There is a stronger conclusion if the observation times are separated by integer multiples of $2\pi$ in area time and the terminal instrument is changed. Retain the **unperturbed** profiles. All four operators annihilate the uniform mode. After the switch every remaining frequency is an integer. Consequently the four free interaction-picture operators at the scheduled visits are exactly the same commuting four operators, for any starting phase. In the ideal reduced model this statement includes the evolution between interventions. Each operation below is a function of those operators, so the operation itself preserves their spectral distribution when its outcome is ignored.

Replace the Gaussian response by a bounded one. Use
$$
 k(v)=\frac{\sqrt{315}}{16}(1-v^2)^2\quad (|v|\le1),\qquad k(v)=0\quad(|v|>1),
 \qquad K_y=\prod_{i=1}^4 k(X_i-y_i).
$$
Then $\int k^2=1$ and $\int |k'|^2=3$. At any finite number of scheduled visits the joint outcome distribution is exactly that obtained by drawing the four commuting spectral values once and adding fresh noises of density $k^2$ to them at each visit. This follows by multiplying the commuting operations in the interaction picture and using the joint spectral measure. It does not assume that separate records of the same launch have independent errors.

The chance that any one of the four **underlying** values falls outside its own $6.5$-standard-deviation range is below $3.3\times10^{-10}$ by the previous Gaussian union bound on the launch state alone. On the complementary event each extra real error is at most one, simultaneously at every visit. The fractions in §4 still hold because
$$
 41+\sqrt2(6.5\cdot8.2+1)<0.21(582),\qquad
 62+\sqrt2(6.5\cdot14.3+1)<0.75(263).
$$
Thus for **every finite number of scheduled returns**, the probability of even one incorrect sign remains below $3.3\times10^{-10}$ in this variant. Repetition does not remove the original common uncertainty.

The unconditional added energy per reading is now bounded by $12\cdot369=4428$. The random Weyl kicks have variance $\int |k'|^2=3$ by the Fourier norm identity, replacing $1/4$ in §5. The bound on cumulative added energy grows linearly in the number of visits. This variant needs an accurate period, and describes a sequence of externally supplied measurement operations on the reduced fields, with no explicit source of the kicks or metric matching through the interventions. It is not an autonomous apparatus with a bounded lifetime energy supply.
