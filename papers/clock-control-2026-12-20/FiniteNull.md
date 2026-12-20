# How quiet is a finite band?

[Tensor controls](TensorChoice.md) · [What a meter keeps](ParityRead.md) · [Finer pulses](Sweep.md) · [Calculation](FiniteNull.py) · [Output](FiniteNull.txt)

Imagine sending one of two opposite signals through a device. If an escaping wave keeps a clear record of which signal went in, interference in the device must suffer. Seeing interference alone has an easy explanation. Perhaps the switch barely moved. On randomly chosen trials, check the switch while it is working.

**Conditional result.** Four compact spatial patterns, one finite pulse width and two bounded readings suffice to put an upper confidence limit on the integrated strength of all four unwanted tensor components in a chosen band. The two desired components are transverse and traceless (TT). The test tolerates sign changes, memory and unknown internal dynamics. Even four separately driven switches work, at a calculable loss in precision. The proof uses the exact outgoing radiation of a calibrated linear coupling. No measurement of the radiation is required.

This is a proposed test with synthetic numbers. It assumes a free incoming field in vacuum or with a bounded prior energy, a known coupling to it and trusted preparations and switch checks. It goes beyond the two-point assumptions of [TensorChoice](TensorChoice.md). It leaves the shape of the spectrum within the TT plane open, including the higher derivatives tested by [Sweep](Sweep.md).

## 1. Four patterns

Use units $\hbar=c=1$ and the symmetric tensor inner product of TensorChoice. For $r=|k|>0$ put $n=k/r$. Write $\Pi(k)$ for the orthogonal projection onto $`\{Q:Qn=0,\ \mathrm{tr}\,Q=0\}`$. Fix the band $`\mathcal B=\{r_0\le r\le r_1\}`$ with $r_0>0$. The target is the **absolute** spectral weight

```math
 L=\int_{\mathcal B}\mathrm{tr}[(1-\Pi(k))\,dS(k)] .
```

Here $dS$ is the positive six by six matrix measure of the vacuum tensor field. For example $dS=M(k)d^3k/[2r(2\pi)^3]$ in TensorChoice. No rotation symmetry is needed below.

Choose smooth nonnegative radial $W$ supported in a ball of radius $d$, with integral one. Choose four unit vectors $u_j$ with coordinates $(\pm1,\pm1,\pm1)/\sqrt3$ and positive product. Set $\ell=\sqrt6/r_0$. Use the four real spatial controls

```math
 F_j=IW+\ell\,\mathrm{sym}(u_j,\nabla W),\qquad
 \mathrm{sym}(u,v)=(uv^t+vu^t)/2 .
```

Their Fourier transforms are $\widehat W L_j$, where $`L_j=I+i\ell r\,\mathrm{sym}(u_j,n)`$. The field form factors $g_j$ are the images of these columns through the **same linear field map** at each $k$. In particular $`\|g_{j,\mathcal B}\|^2=\int_{\mathcal B}\widehat F_j^\dagger dS\,\widehat F_j`$, and likewise for all linear combinations. Let $\zeta>0$ be the calibrated overall coupling. Define

```math
 X_j=\zeta^2\|g_{j,\mathcal B}\|^2,\qquad
 \bar X=\tfrac14\sum_j X_j,\qquad
 w=1-(r_1d)^2/6>0 .
```

**Conversion to the bare band weight.** The tetrahedron has zero mean and second moment $I/3$. Thus $\frac14\sum_j|L_j\rangle\langle L_j|$ equals
$$
 |I\rangle\langle I|+\alpha\sum_{i=1}^3 |S_i\rangle\langle S_i|,\qquad
 S_i=\mathrm{sym}(e_i,n),\quad \alpha=(\ell r)^2/3 .
$$
It vanishes on TT. The two normalized longitudinal shears have eigenvalue $\alpha/2$. On the orthonormal pair $(I-nn^t)/\sqrt2,nn^t$ it has matrix

```math
 \begin{pmatrix}2&\sqrt2\\\sqrt2&1+\alpha\end{pmatrix}.
```

For $\alpha\ge2$ all four eigenvalues are at least one. Also $\widehat W\ge w$ by radial symmetry and $\cos y\ge1-y^2/2$. Consequently
$$
 \boxed{L\le\frac{\bar X}{\zeta^2 w^2}.} \tag{1}
$$
Four columns are minimal for this pointwise spanning argument with a four-dimensional complement. An externally imposed symmetry could reduce the number of settings.

## 2. Two readings and a dynamical assumption

Prepare an independent qubit in $+X$ or one of the signs $z=\pm1$ along $Z$. There is no extra copy of the preparation choice in the device. For each pattern take a fixed device score $o\in[-1,1]$ after the pulse, jointly measurable with any quadrature of the outgoing band. Use
$$
 D_j=\langle o\rangle_{+X}-(\langle o\rangle_++\langle o\rangle_-)/2 .
$$
The last two means refer to definite $Z$ inputs. Fix a smooth nonnegative pulse $h$ of integral one supported on $|t|\le\tau$. Start with one switch per pattern. Its Hermitian control $A_j(t)$ obeys $`\|A_j(t)\|\le1`$. On separate trials, check the sign of the drive at a random time sampled from $h$. The monitor returns $y\in[-1,1]$ of conditional mean $\langle A_j(t)\rangle_{z,t}$ on the actual evolving state. The target is

```math
 a_j=\tfrac12\sum_{z=\pm1} z\int h(t)\langle A_j(t)\rangle_{z,t}\,dt .
```

This allows strong disturbance after the check. Only one bounded result is recorded. No fine time stamp is needed. The choice of whether and when to intervene must be hidden up to the intervention. An independently calibrated monitor is essential.

Assume a free bosonic field with frequency $r$, initially in independent vacuum in the tested modes. The device, clocks, stored history and any other environment can evolve arbitrarily subject to the specified coupling. In one realization the Hamiltonian is
$$
 H(t)=H_{\rm dev}(t)+d\Gamma(r)+\zeta h(t)A_j(t)\Phi(g_j),\qquad
 \Phi(g)=b(g)+b^\dagger(g).
$$
There is no other coupling to the tested field modes. Assume regular unitary dynamics with the integrated free-rotating output equation

```math
 b_{\rm out}(k)=b_{\rm in}(k)-i\zeta g_j(k)\int h(t)e^{irt} A_j^H(t)\,dt . \tag{2}
```

This follows by integrating the Heisenberg equation for the annihilator, understood after mode smearing on the input states. The superscript $H$ includes the full interaction. It requires no commutation of switches at different times. One can take (2) on the band as the dynamical hypothesis. For the Hamiltonian illustration assume regular form factors including $g_j,g_j/\sqrt r,\sqrt r g_j$ square integrable and sufficient time regularity. The free-field Fock representation and ordinary spatial metric are inputs. Distributed implementation, causal collection and source calibration remain apparatus requirements.

## 3. How large a field can hide?

Let $D_j\ge D>0$ and $a_j\ge a>0$ for every pattern, with $D,a\le1$. Put
$$
 \gamma=1-(r_1\tau)^2/2,\quad
 \beta=a-(r_1\tau)^2/2>0,\quad
 \nu=1-a^2,\quad
 \lambda^2=\frac{1-D^2}{4D^2},\quad C=\lambda^2/\beta^2 .
$$
Take $\lambda\ge0$. Then for each single-switch pattern
$$
 \boxed{ X_j\le\frac{C}{1-2\sqrt{C\nu}} }\qquad (2\sqrt{C\nu}<1). \tag{3}
$$

**The outgoing mode.** Omit a trivial case $X_j=0$. Test the normalized mode $`f=-i g_{j,\mathcal B}/\|g_{j,\mathcal B}\|`$ in the proof. The experimenter need never know $f$. For $b=b_{\rm out}(f)$ and a purified input $\Psi_z$, (2) gives

```math
 b\Psi_z=\sqrt{X_j}\int h(t)\varphi(t) A_j^H(t)\Psi_z\,dt ,
```

where $\varphi(t)$ is the average of $e^{irt}$ with weights proportional to the squared mode amplitude on the band. Thus $|\varphi|\le1$ and $`\gamma\le\mathrm{Re}\,\varphi\le1`$. Let $Y=b+b^\dagger$ and $\Delta=\langle Y\rangle_+-\langle Y\rangle_-$. Since the signed switch mean at any time is at most one,
$$
 \Delta/4\ge\beta\sqrt{X_j}.
$$

**The noise generated by the switch itself.** Define $`n_z=\|(b-\langle b\rangle_z)\Psi_z\|^2`$ and $n=(n_++n_-)/2$. Subtract the mean inside the integral and apply the squared-norm Jensen inequality. Then

```math
 n_z\le X_j\int h(t)(1-\langle A_j(t)\rangle_{z,t}^2)\,dt,\qquad n\le\nu X_j.
```

By the canonical commutator and the triangle inequality,

```math
 V=\tfrac12(\mathrm{Var}_+Y+\mathrm{Var}_-Y)
 \le (\sqrt n+\sqrt{1+n})^2 .
```

Here the squared expression is concave in $n$. This bound permits non-Gaussian output and arbitrary correlations with the device.

**The interference cost.** By the disk inequality of [ParityRead](ParityRead.md), $D_j^2\Delta^2\le4(1-D_j^2)V$. To see this directly, pull the joint measurement of the score and $Y$ back to the input qubit. The normalized effects have $X,Z$ components $s,b_Z$ with $s^2+b_Z^2\le1$. Under the central law $m$ of the maximally mixed input, $D_j=\mathbb E_m[os]$ and $\Delta/2=\mathbb E_m[(Y-\mathbb E_m Y)b_Z]$. Cauchy–Schwarz and $`\mathrm{Var}_m Y=V+\Delta^2/4`$ give the inequality. Continuous outcomes can be treated by densities relative to the central law.

Together these imply $X_j\le C(\sqrt{\nu X_j}+\sqrt{1+\nu X_j})^2$. Take square roots, move the term $\sqrt{C\nu X_j}$ to the left and square again to get (3). The gain here is that the measured tracking accuracy limits how much excess noise the unknown device could use to mask its escaped record.

**Optional independent energy ceiling.** Suppose the mean free outgoing field energy in the band, averaged over the two definite signs, is at most $E$ for this pattern. Write $N=E/r_0$. The mean occupation in the chosen mode is at least $n+\Delta^2/16$. Thus
$$
 n+\beta^2X_j\le N .
$$
Always use $X_j\le N/\beta^2$. If $N>C\beta^2$ one may also use
$$
 X_j\le \frac{C[1+2N+2\sqrt{N(1+N)-C\beta^2}]}{1+4C\beta^2}. \tag{4}
$$
Indeed for $X_j>C>0$, inverting the noise bound gives $(X_j-C)^2\le4CX_j(N-\beta^2 X_j)$. The larger root also covers $X_j\le C$, and $C=0$ is immediate. These energy tests apply even where (3) gives no bound. A finite internal battery alone cannot set $E$ if other drives supply work. One sufficient guarantee is a closed energy budget including all supplies, interaction off at both endpoints, with a known lower bound on the remaining final energy.

## 4. If the four parts have separate switches

Replace $A_j\Phi(g_j)$ by $\sum_{p=0}^3 A_{jp}\Phi(g_{jp})$. Take the four spatial columns

```math
 IW,\qquad \ell u_{ji}\,\mathrm{sym}(e_i,\nabla W),\quad i=1,2,3 .
```

They sum to $F_j$. Different switches can have different dynamics. On a monitor trial choose **one** of the four uniformly and privately. Let $a_j$ now mean the average tracking over switches. Retain the same lower bounds $D,a$. Set $\kappa=\sqrt{8(1-a)}$. If $\gamma>\kappa(1+2\lambda)$, the result is
$$
 \boxed{\bar X\le\frac{\lambda^2}{(\gamma-\kappa)(\gamma-\kappa-2\lambda\kappa)}} . \tag{5}
$$
It costs precision to replace one common drive by separately checked controls. No measurement of two switches together is needed.

**Proof.** Since the columns have tetrahedral signs with zero cross averages and fixed magnitudes,

```math
 \sum_p\zeta^2\|g_{jp,\mathcal B}\|^2=\bar X
```

for every $j$. Compare the actual outgoing annihilator on $\Psi_z$ with the value if all switches equalled $z$. In the mode of section 3 this gives

```math
 b\Psi_z=z\sqrt{X_j}\int h(t)\varphi(t)\,dt\,\Psi_z+e_{jz}.
```

By (2) summed over switches, the coefficient of each $(A_{jp}^H-z)\Psi_z$ inside the time average has modulus at most $`\zeta\|g_{jp,\mathcal B}\|`$. Apply Cauchy–Schwarz over $p$, then Jensen over time and average over signs. This gives

```math
 \tfrac12\sum_z\|e_{jz}\|^2
 \le\bar X\,\tfrac12\sum_{z,p}\int h(t)\,2(1-z\langle A_{jp}(t)\rangle_{z,t})dt
 \le\kappa^2\bar X .
```

Hence $n\le\kappa^2\bar X$ by subtracting the actual branch mean, and $\Delta/4\ge\gamma\sqrt{X_j}-\kappa\sqrt{\bar X}$. The disk inequality implies
$$
 \gamma\sqrt{X_j}\le\kappa\sqrt{\bar X}
   +\lambda(\kappa\sqrt{\bar X}+\sqrt{1+\kappa^2\bar X}).
$$
A zero $X_j$ satisfies this trivially. Take the root mean square over patterns, move the terms proportional to $\sqrt{\bar X}$ to the left and square. This proves (5). An alternative when $E$ is available for each pattern follows from $|\Delta|/4\le\sqrt{E/r_0}$, giving $\bar X\le E/[r_0(\gamma-\kappa)^2]$ for $\gamma>\kappa$.

## 5. A finite test allowing retained history

Predeclare $m$ attempts per pattern, signed score conventions and failure probability $\epsilon$. For each attempt after the prior history is fixed draw a private uniform choice of three groups. Use a fresh fair sign for definite inputs.

| Preparation and check | Interference statistic | Tracking statistic |
|---|---:|---:|
| $+X$, no check | $3o$ | $0$ |
| $z$ along $Z$, no check | $-3o$ | $0$ |
| $z$ along $Z$, check at time drawn from $h$ | $0$ | $3zy$ |

Every attempt counts. Prespecify bounded outcomes even for failures, ensuring the monitor still has its calibrated mean or budgeting its bias explicitly. Stop trials need no final device score. Keep the history, including any consequences of earlier interventions. The current choice must be independent of the device and invisible except through the specified input and any actual intervention.

For each pattern the conditional expectations of the two statistics given the past are precisely that trial's $D_j$ and $a_j$. On any realized history, use the uniform mixture of these conditional channels over its $m$ attempts. This is a valid channel with the trial index as an additional internal record. It keeps the same field map, pulse and preparation interface. The bounds above apply to the mixture, including all between-trial variance. No assumption of independent device errors is needed. So far each incoming tested field has been taken in vacuum. Old waves need an extra allowance.

**Returning radiation.** Even an incoming field correlated with the device and its history is allowed if the new qubit is independent. Take a known upper bound $u$ on the mean incoming band occupation in each pattern's conditional mixture along every realized history, for example an incoming energy bound divided by $r_0$. Now $b_{\rm in}(f)\Psi_z$ survives in (2). Its mean is identical for both fresh signs, so every $\Delta$ bound survives. In the centred norm its root mean square is at most $\sqrt u$. Thus in the single-switch proof replace $\sqrt{\nu X_j}$ as a noise allowance by $\sqrt u+\sqrt{\nu X_j}$. For four switches use $\sqrt u+\kappa\sqrt{\bar X}$. In both cases set

```math
 (t,b_0,s_0)=
 \begin{cases}
 (\sqrt{X_j},\beta,\sqrt\nu) & \text{one switch},\\
 (\sqrt{\bar X},\gamma-\kappa,\kappa) & \text{four switches}.
 \end{cases}
```

Then $b_0t\le\lambda(M+\sqrt{1+M^2})$ with $M=\sqrt u+s_0t$. If $b_0>2\lambda s_0$, solving the quadratic $b_0^2t^2-2\lambda b_0t M\le\lambda^2$ gives

```math
 t\le\lambda\,\frac{\sqrt u+\sqrt{u+1-2\lambda s_0/b_0}}{b_0-2\lambda s_0}. \tag{6}
```

This reduces to (3) or (5) in vacuum. The outgoing energy bounds still apply to the **total** output including returning waves. Compatibility with the device score is required at the end of the current pulse, before any later recovery. No erasure of old records is assumed.

From each of the eight sample means subtract
$$
 \delta=\sqrt{18\log(8/\epsilon)/m}.
$$
With probability at least $1-\epsilon$ the results simultaneously lower-bound the corresponding conditional averages. Each statistic lies in $[-3,3]$. Its conditionally centred log moment generating function is at most $9t^2/2$ because the second derivative is a tilted variance at most nine. Iterate conditional expectations and optimize the exponential tail to obtain $\exp(-m\delta^2/18)$ per estimate. Sum the eight failure probabilities. Use the minima across patterns as $D,a$, allowing further downward rounding. If a lower estimate exceeds one, flag a statistical or calibration inconsistency. If the positivity conditions fail, that particular bound is unavailable.

**Time resolution.** A calibrated random trigger can replace the ideal draw from $h$. For instance sample from a piecewise constant density $p$ with bin masses given by $h$, using uniform timing within each bin. If the bins have width at most $s$, then $\int|p-h|\le s\int|h'|$ by integrating the variation inside each bin. Subtract this error and any uniform monitor mean bias from the tracking lower bound. More generally this works with the actual trigger law's total variation norm relative to $h(t)dt$, in the convention $`\sup_{|f|\le1}|\int f\,d(P-H)|`$. No regularity of the unknown switch is used. A purely discrete grid of known check times offers no such guarantee against unrestricted switching between checks. Calibration must cover what the finite-duration check actually reads.

**Illustration.** Choose $[r_0,r_1]=[1,2]$, $d=\tau=1/8$, $\zeta=1$ in fixed units, $m=10^6$ per pattern and $\epsilon=0.05$. If all eight means reach at least $0.99$, the margin is below $0.01$ and one can use $D=a=0.98$. Then $w=95/96$ and $\beta=0.94875$.

| Apparatus and additional input | Simultaneous 95% upper limit on $L$, rounded up |
|---|---:|
| One switch per pattern | $0.0123$ |
| One switch, also $E\le0.0105$ per pattern | $0.0119$ |
| Four separate switches per pattern | $0.0380$ |

These are alternative designs with fixed assumptions. The limits have the units of integrated spectral weight. They are **not percentages**. [FiniteNull.py](FiniteNull.py) checks the arithmetic with rational ceilings. No experiment was run.

## 6. What the result depends on

**Calibration.** For one switch, suppose the actual spatial column is $\widehat F_j+\delta_j(k)$ with the same switch acting on the whole column. Let $`\frac14\sum_j\|\delta_j(k)\|^2\le\eta^2`$ on the band. If an independent upper bound $T$ on $`\int_{\mathcal B}\mathrm{tr}\,dS`$ is available, (1) becomes
$$
 \sqrt L\le (\sqrt{\bar X}/\zeta+\eta\sqrt T)/w
$$
by the triangle inequality in the direct sum of the four band spaces. Here $\bar X$ refers to the actual profiles. One way to get $T$ is to drive six orthonormal symmetric tensor profiles times $W$, each with the same single-switch tracking bound and a guaranteed energy ceiling $E_c$. With coupling $\zeta_c$ and corresponding $\beta_c>0$, the energy argument gives $T=6E_c/(r_0\beta_c^2\zeta_c^2 w^2)$ as a valid ceiling for exact profiles. If the matrix of their column errors has operator norm at most $`\eta_c<w`$, replace $w$ here by $w-\eta_c$. Any statistical calibration steps need their own share of the failure budget.

**A common source.** A disconnected switch and perfect interference are compatible with arbitrarily large spectral weight. Tracking alone could also be faked by monitoring a different switch. These measurements require trust in which operator couples to which calibrated field column. Even perfect energy accounting cannot prove that the microscopic mediator is unique. Replace one free field by two independent copies, coupling to each with $g/\sqrt2$ on every accessible port. Rotate to the sum and difference modes. The sum has exactly the original dynamics and the difference stays vacuum. Every accessible device record, total emitted energy and recovery operation restricted to the original accessible modes has the same predictions. Additional access to separate field sectors would change that statement.

**Scope.** Within the calibrated model a small upper limit excludes a large integrated non-TT sector in the specified band. All strictly TT laws give zero for every pattern here, including every higher-derivative TT alternative in TensorChoice. A zero field is compatible with perfect readings too. A positive TT calibration, an argument for the frequency dependence and an actual material realization remain separate requirements.
