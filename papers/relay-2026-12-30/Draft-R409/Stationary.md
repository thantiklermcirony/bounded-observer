# Two visible readings can bound motion between visits

**Daniel John Murray · Bounded Observer R409 · 30 December 2026 · Conditional mathematical draft**

[Uniform delay inequality](Random.md) · [Related results](Context.md) · [R408 interval target](../Draft-R408/Reserve.md) · [Calculation](stationary.py) · [Output](stationary.txt)

How much can a visible reading change during a short wait, even long after launch? Two readings on a calibration trial suffice under either of two physical promises.

* **Stationary calibration.** A fixed background state covers the physical preparations of interest. One disagreement rate per visible question works at every absolute time.
* **Random age.** The ordinary launch occupies at most $r$ different energies. Randomize how long the device runs before asking the first question. This works on a chosen interval, with no minimum energy spacing or upper frequency limit.

Both routes use the same device dynamics in calibration and ordinary trials. Neither requires measuring a hidden system or projecting the full launch back onto itself. Both require genuine timing distributions. A rare hidden sector can make the first route fail if coverage is omitted. The second route charges for the number of energies the launch actually uses.

## 1. What is measured

Take a visible system $S$, everything else that evolves with it $E$, and an optional untouched reference $R$. Write $U_t=e^{-itH}$ on $SE$, $A_t=U_t^\dagger A U_t$ for a visible Hermitian observable $A$ with $A^2=I$. Identity factors are implicit. In the calibration trial, measure $A$ by its two Lüders projections, wait $t$, measure $A$ again, and record disagreement. Keep every outcome. Define
$$
 Z_t=(A_t-A)/2,\qquad p_\rho(t)=\Pr_\rho(\text{disagreement}).
$$
For the joint state $\rho$ immediately before the first reading,

```math
 p_\rho(t)=\sum_{a=\pm1}\mathrm{Tr}\,\rho\,P_a P_{-a}(t) P_a
          =\mathrm{Tr}\,\rho Z_t^2,\qquad P_a=(I+aA)/2.
 \tag{1}
```

Expanding the projections gives $(2I-AA_t-A_tA)/4$. This includes the disturbance from the first measurement. The identity is the usual [two-time dichotomic correlation](https://arxiv.org/abs/1508.02271). An instrument resolving hidden degeneracies or resetting the apparatus could change (1).

In the ordinary comparison the first reading is omitted. Let $\tau$ be the actual state on $SER$ at the start of an uninterrupted gap, $`\rho=\mathrm{Tr}_R\tau`$. For any Hermitian reference contraction $B$, the change in the signed expectation is

```math
 |\Delta\langle A\otimes B\rangle|
 =2|\mathrm{Tr}\,\tau(Z_t\otimes B)|\le 2\sqrt{p_\rho(t)}
 \tag{2}
```

by Cauchy–Schwarz. A signed mean has range two. Its corresponding positive-outcome probability has half that change.

## 2. A stationary background

Assume $U_t\sigma U_t^\dagger=\sigma$ on $SE$. Measure the disagreement probability $m_A$ with launch $\sigma$ and an independent uniform delay in $[0,h]$. Define $p=\min(1,3m_A)$. Then
$$
 p_\sigma(t)\le p\qquad (|t|\le h).
 \tag{3}
$$
Indeed $A\sqrt\sigma$ is a unit vector in Hilbert–Schmidt operator space. Conjugation by $U_t^\dagger$ is a unitary group there and takes this vector to $A_t\sqrt\sigma$. Thus $p_\sigma(t)$ is one quarter of the squared displacement of a unit vector. It is a positive spectral average of $(1-\cos(\omega t))/2$. In a simultaneous eigenbasis of $H,\sigma$ the weights on $\omega=E_i-E_j$ are $|A_{ij}|^2\sigma_j$ and sum to one. The operator-space argument also works for strongly continuous evolution with a stationary density operator. Apply the [factor-three kernel inequality](Random.md) to get (3). A slowly rotating qubit approaching zero angle at the end of the wait makes the factor three sharp.

Suppose every physical preparation under test obeys $\rho\le\kappa\sigma$ on the **whole evolving system**, with no restriction on the dimension or correlations of $R$. Then, for $0\le t\le h$,
$$
 \boxed{|\Delta\langle A\otimes B\rangle|\le 2\sqrt{\kappa p}.}
 \tag{4}
$$
This follows by inserting $\rho\le\kappa\sigma$ into (1) and (2). The order bound propagates to every later time by stationarity. An intervention is allowed before the gap if its output still satisfies coverage. For a selected branch this applies to its normalized conditional state. Selection of a very rare event can destroy the bound. A reset, driven control or coupling to a new system inside the gap requires a new analysis.

For an ordinary signed mean ($B=I$), the stronger bound is
$$
 |\Delta\langle A\rangle|\le 2\sqrt{(\kappa-1)p}.
 \tag{5}
$$
Indeed $`\mathrm{Tr}\,\sigma Z_t=0`$. Measure the spectral projections of $Z_t$ mathematically, obtaining distributions $Q,P$ in $\rho,\sigma$ with $dQ/dP\le\kappa$. The centered density $dQ/dP-1$ has second moment at most $\kappa-1$ under $P$. Apply Cauchy–Schwarz. This subtraction would be invalid for a reference recording both signs even when the marginal equals $\sigma$.

**Calibration errors.** If the actual calibration state is within trace distance $\epsilon$ of the covering stationary $\sigma$, use $m_A+\epsilon$ in (3), since the two-read event is one effect. If the actual delay law dominates a fraction $\gamma>0$ of the uniform law, use $(m_A+\epsilon)/\gamma$. If a physical preparation including its reference is within trace distance $\eta$ of a covered preparation, add $4\eta$ to its signed-change bound by contraction at both ends. These tolerances must come from independent information or an explicit model.

### A tracial improvement

With $\sigma=I/D$ in a finite room, every preparation satisfies coverage with $\kappa=D$. Smaller $\kappa$ is possible when its maximum eigenvalue is bounded. The spectrum of $Z_t$ is paired about zero. Indeed $A_t+A$ anticommutes with $Z_t$ and its square is $4(I-Z_t^2)$, so the pairing is invertible on the interior of the spectrum. The multiplicities at $\pm1$ agree by zero trace. Thus the positive and negative parts each have tracial second moment $p_\sigma(t)/2$. Bounding the sign that contributes positively gives
$$
 |\Delta\langle A\rangle|\le 2\sqrt{\kappa p/2}.
 \tag{6}
$$
Take the better of (5) and (6). In the tracial case the first measurement can equivalently prepare the visible eigenspace uniformly after drawing the sign with its dimension weight, with the hidden system maximally mixed and independent.

The factor in (6) is sharp for $\kappa=2n$. Use a qubit and $n$ equally weighted hidden flags. Rotate the qubit about $X$ on just one flag and read $Z$. At the chosen lag $Z_t$ has eigenvalues $\pm x$ on that flag, zero elsewhere. A preparation in the positive eigenstate gives half-change $x$, while $p_\sigma(t)=x^2/n$. Using both signs equally on the active flag and copying their labels to $R$ saturates (4) at fixed lag with $\kappa=n$ and $B$ reading those labels. A slow rotation also approaches the factor three in passing to a random lag. With an unrestricted active preparation and a full flip, the calibration probability can tend to zero as $n$ grows while the ordinary signed mean changes by two. Coverage is doing real work.

### All visible qubit tests, with a reference

For $S$ a qubit calibrate its three Pauli questions. For each allowed input the trace distance between its two reduced $SR$ outputs satisfies
$$
 \boxed{D_{\rm tr}(\tau_{SR}(t),\tau_{SR}(0))
 \le \sqrt{\kappa\sum_{j=X,Y,Z}\min(1,3m_j)}.}
 \tag{7}
$$
Expand any Hermitian contraction on $SR$ as $I\otimes B_0+\sum_j A_j\otimes B_j$. Taking half the qubit trace of its square gives $B_0^2+\sum_j B_j^2\le I$. The constant term has no change. Cauchy–Schwarz on the list of operators gives

```math
 \left|\sum_j\mathrm{Tr}\,\tau(Z_{j,t}\otimes B_j)\right|^2
 \le\left(\sum_j\mathrm{Tr}\,\rho Z_{j,t}^2\right)
    \left(\sum_j\mathrm{Tr}\,\tau(I\otimes B_j^2)\right).
```

Use trace-norm duality, including the factor $1/2$ in trace distance. If every input to a fixed channel family obeys the same marginal coverage at the start of the gap, (7) bounds the half diamond distance between the channels.

## 3. A free energy budget in place of coverage

Here work in finite dimension. Suppose only that the quantum relative entropy $D(\rho\Vert\sigma)\le b$ in natural units. This budget also propagates under uninterrupted evolution. For a Gibbs calibration $\sigma=e^{-\beta H}/Z$, $\beta>0$, one can use

```math
 D(\rho\Vert\sigma)=\beta\mathrm{Tr}\,\rho H+\log Z-S(\rho)
 \le\beta E_{\max}+\log Z
```

given a bound $E_{\max}$ on the **mean** energy of the tested preparation. The partition function and temperature are additional inputs.

For any $\lambda>0$ the following bounds apply to the absolute **half-change** $u$ in (2).

```math
 \begin{aligned}
 u &\le \frac{b+\log[1+\lambda\sqrt p+(e^\lambda-1-\lambda)p]}{\lambda}
       &&\text{with a reference},\\
 u &\le \frac{b+\log[1+(e^\lambda-1-\lambda)p]}{\lambda}
       &&\text{ordinary mean},\\
 u &\le \frac{b+\log[1+p(\cosh\lambda-1)]}{\lambda}
       &&\text{ordinary mean, tracial calibration}.
 \end{aligned} \tag{8}
```

Take the infimum over $\lambda$ and cap at one. For the first line $`u\le\mathrm{Tr}\,\rho|Z_t|`$ by the operator bounds on $B$. For the others take the favorable sign of $Z_t$. Call the chosen observable $Y$. Its spectral measurement gives classical distributions $Q,P$ with $D(Q\Vert P)\le b$ by [relative-entropy monotonicity](https://arxiv.org/abs/1512.06117). Comparing $Q$ to the probability proportional to $e^{\lambda Y}P$ gives $\lambda\mathbb E_QY\le b+\log\mathbb E_P e^{\lambda Y}$. On $[-1,1]$, the exponential series is bounded by $1+\lambda y+(e^\lambda-1-\lambda)y^2$. Use (3) and the vanishing signed first moment. Under tracial pairing the odd powers cancel and every even moment of order at least two is at most $p$.

The last line is sharp at a fixed lag with the exact $p_\sigma(t)$ inserted. Use the flag example with full flips on a fraction $p_\sigma(t)$ of the flags. Tilt the tracial weights in the eigenbasis of $Z_t$ by $e^{\lambda Z_t}$. All inequalities are then equalities at the resulting entropy budget. Rational active fractions are enough for a dense family.

There is also a sharp small-error warning for random waits. At fixed $b>0$, as $m_A\downarrow0$, the worst allowed half-change has leading order $b/\log(1/m_A)$ even with a reference. For the upper bound put $L_0=\log(1/p)$ and $\lambda=L_0-2\log L_0$ in (8). For the lower bound use one active flag out of $n$ and rotate through a half-turn at $h$. Then $m_A=1/(2n)$. Put probability $q=b/\log(2n)$ on the positive endpoint eigenstate, distribute the rest uniformly over its complement, and take $n$ sufficiently large. The binary divergence from mass $1/(2n)$ is at most $b$ since $q\ge1/(2n)$. The half-change is $q-(1-q)/(2n-1)$. Choosing $n$ by rounding up covers arbitrary small upper limits on the disagreement rate. Thus a finite entropy budget alone cannot buy a square-root guarantee.

## 4. Ordinary launches at random ages

This alternative removes the stationary preparation. It uses a different promise. The ordinary launch, purified if needed, has support on at most $r$ distinct energies of the fixed Hamiltonian. Degeneracies are free. The post-measurement state can occupy arbitrarily many additional energies.

Fix $I=[a,b]$, $`0<L\le a`$, and $h>0$. On a fresh ordinary launch wait an age $W$ drawn as the **sum** of independent uniforms on $[a-L,b]$ and $[0,L]$. Read $A$, wait an independent uniform time in $[0,h]$, and read $A$ again. The apparatus must run unchanged up to age $b+L+h$. Write $m$ for the disagreement probability. Define $C=r(1+(b-a)/L)$. For any two ordinary times in $I$ at separation at most $h$,
$$
 \boxed{|\Delta\langle A\otimes B\rangle|\le 2\sqrt{(9/2) C m}.}
 \tag{9}
$$
Use a separate calibration for each ordinary launch, or establish a common dominating preparation with its order factor included. The promise is on the occupied energies before the first reading. No gap estimate, knowledge of their values, or recurrence period enters (9).

**Cover the starting times.** Write $\xi_s=U_s\xi$ for a purified trajectory and $\Omega=\mathbb E|\xi_W\rangle\langle\xi_W|$. Then
$$
 |\xi_s\rangle\langle\xi_s|\le C\Omega\qquad(s\in I).
$$
For any vector $v$ set $f(s)=\langle v,\xi_s\rangle$. On $[0,L]$ with normalized Lebesgue measure use the integral kernel $K(x,y)=f(s+x-y)$. It is a sum of at most $r$ separable exponentials. Its trace is $f(s)$ by integrating the diagonal of the finite sum. The sum of its singular values is bounded by $\sqrt r$ times the Hilbert–Schmidt norm, so

```math
 |f(s)|^2\le r\int_{-L}^L |f(s+w)|^2\frac{L-|w|}{L^2}\,dw.
```

The age law has density $`(L-\mathrm{dist}(u,I))_+/[L(L+b-a)]`$, which dominates the shifted triangular weight divided by $1+(b-a)/L$. This proves the operator bound. In particular the proof tolerates arbitrarily close frequencies.

**Cover the lags.** Let $F(s)=A_s\xi/2$, $`g(u)^2=\mathbb E\|F(W+u)-F(W)\|^2`$. By (1), $m=h^{-1}\int_0^h g(u)^2du$. For $s\in I$ the previous bound applied to $Z_u^2$ gives $`\|F(s+u)-F(s)\|\le\sqrt C\,g(u)`$.

Fix $s,s+t\in I$ with $`0<t\le h`$ and set $`d=\|F(s+t)-F(s)\|/\sqrt C`$. For $u,v\in[0,h]$ with $u+v=t$ or $|u-v|=t$, the triangle inequality gives $g(u)+g(v)\ge d$. For the sum use the intermediate point between the two times. For the difference extend both forward to their common endpoint. Only the **starting** times need to be in $I$.

For $`0<x<t/2`$ form the two lists $x+jt$ and $t-x+jt$ for nonnegative integers $j$, retaining entries at most $h$. Reverse the first list and append the second. Adjacent lengths differ by $t$ except for the joining pair, whose sum is $t$. There are at least two entries. Divide the joined list into consecutive pairs and, if needed, one triple. In a pair the sum of squared $g$ values is at least $d^2/2$. In a triple with values $l,c,r'$ one has $l+2c+r'\ge2d$, so the sum of squares is at least $2d^2/3$. Each block therefore averages at least $2d^2/9$. Integrating over $x$ counts every length in $[0,h]$ once up to endpoints, with unit Jacobian. This gives $m\ge2d^2/9$. Apply (2) to finish. No optimality claim is made for $9/2$.

## 5. The R408 example

Use [the same 40-dimensional model](../Draft-R408/device.py), $I=[57\pi/60,\pi]$, $T=|I|=\pi/20$. Suppose the actual 18 signed means at each of 4096 equal cell midpoints are within $0.004$ of target. Let $h=T/8192$. To pass to arbitrary times add $91h$ for target motion, plus one of the following bounds for actual motion. The number 91 here applies only to the specified comparison target.

| Sufficient calibration | Bound on each measured rate | Worst total signed error |
| --- | --- | --- |
| Stationary coverage $\kappa=16$, three Pauli questions, (5) | $5\cdot10^{-8}$ | $0.004+91h+2\sqrt{45(5\cdot10^{-8})}<0.008745$ |
| Ordinary random ages, $L=a$, $r\le8$, six inputs and three questions, (9) | $6\cdot10^{-8}$ | $0.004+91h+2\sqrt{(9/2)(160/19)(6\cdot10^{-8})}<0.008761$ |

Either row places all actual channels inside the $0.009$ reserve, conditional on the [R408 channel assumptions](../Draft-R408/Reserve.md). All triples then have classical trees and the specified four times exclude one common tree.

Why can the ideal target meet these premises? Its launch has eight energies $30j\pm1/2$, $0\le j\le3$. The conjugating gate fixes the launch. Each energy component maps the visible input isometrically into an orthogonal two-dimensional space with amplitude $1/\sqrt8$. Evolving the maximally mixed input launch for a uniform age in $[0,4\pi]$ removes all cross-energy terms, producing the normalized projector onto their 16-dimensional sum. This stationary state covers every ordinary launch with $\kappa=16$. For an unknown device, averaging for this long guarantees neither stationarity nor coverage without further evidence.

In the [numerical reconstruction](stationary.py) the maximum stationary rate was $3.52\cdot10^{-8}$ rounded up. The maximum random-age rate by quadrature was about $5.26\cdot10^{-8}$. A separate numerical upper estimate of $5.31\cdot10^{-8}$ uses the age-averaged ordinary state $\omega$ and $G=[H,A]^\dagger[H,A]$. The mean rate is at most

```math
 (h^2/12)\big(\mathrm{Tr}\,\omega G+91^3h\big).
```

Indeed integrate the derivative of $A_t$, apply Cauchy–Schwarz in time and use $`\|G\|\le91^2`$, $`\|[H,G]\|\le91^3`$ by subtracting the midpoint energy. The age average is computed by multiplying each initial energy matrix entry by the two uniform characteristic functions. These numerical values describe one dilation. Its action on previously unused sectors affects calibration after a reading. Floating-point checks are separate from the analytic implications.

**A construction independent of that numerical choice.** Double the cell count to 8192 and halve $h$. The ideal target always has disagreement rate at most $(91h)^2/12<6.35\cdot10^{-8}$ for either preparation, since $`\|A_t-A\|\le91t`$. Even tracial calibration with $\kappa=40$ and a rate ceiling of $7\cdot10^{-8}$ gives $0.004+91h+2\sqrt{60(7\cdot10^{-8})}<0.008972$ by (6).

All rates in the implications are true probabilities. Establishing such small upper bounds from data would require control of preparation, timing, measurement errors and sampling uncertainty. This is a conditional route to visible access. The calculations contain no hardware observations.
