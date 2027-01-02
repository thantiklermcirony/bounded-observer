# How many clocks expose a split wave?

**R576 working proof** · [Checks](polecheck.py) · [Transcript](polecheck.txt)

The short echo of two persistent speeds can look arbitrarily close to that of one speed. Reading a phase-sensitive return after a random number of ticks changes the answer. For the equal split proposed in the echo notes, **two choices of the timing distribution achieve the best possible separation obtainable from every timing scale of this family**. Their error margin stays fixed even when the short echo error falls below $10^{-13}$.

The result depends on the information available.

| Information supplied | Number of positive scales | Conclusion from exact agreement |
|---|---:|---|
| Unit mass and an upper bound $m>0$ on the mean squared speed, testing the value $m$ | 1 | All the weight travels at that magnitude |
| Unit mass, unknown speed | 2 | Exactly one magnitude is present |
| Unknown positive mass at most one, unknown speed | 3 | Exactly one visible magnitude is present |

These counts are minimal for unrestricted positive mixtures under the stated information. The readings do not distinguish either sign of a speed, count multiplicity at a common magnitude or reveal a mode of zero weight. Finite-twist frequencies and limiting speeds are separate objects. Section 5 states when they can be compared.

## 1. What a clock reads

Let $U_\varepsilon$ be a finite unitary, $v$ a unit vector and $\varepsilon>0$ the twist magnitude in a fixed direction. At scale $s>0$, choose $`0<r<1`$ by $(1-r)^2/(r\varepsilon^2)=s$. Draw an integer $N$ with law $(1-r)r^{|n|}/(1+r)$. Read the real part of $\langle v,U_\varepsilon^{|N|}v\rangle$ through a phase reference. The real part is even in the tick number. Put

$$
 A_\varepsilon=(I-U_\varepsilon)/\varepsilon,\quad
 X_\varepsilon=A_\varepsilon^\dagger A_\varepsilon,\quad
 f_s(x)=\frac{s}{s+x}.
$$

Summing both geometric series on a phase $\theta$ gives $(1-r)^2/(1-2r\cos\theta+r^2)=f_s(2(1-\cos\theta)/\varepsilon^2)$. Consequently the averaged reading is

$$
 C_s=\langle v,f_s(X_\varepsilon)v\rangle
     =\sum_i p_i f_s(x_i).
$$

Here $p_i$ are squared projection weights. At fixed twist $x_i$ are squared chord lengths divided by $\varepsilon^2$. In the limit the same formula applies to squared phase velocities. Weight lost to $x_i\to\infty$ disappears at every fixed scale. Thus allow $0<\sum_i p_i\le1$ where specified. A single pole means $C_s=M s/(s+z)$ with $z\ge0$ and $`0<M\le1`$.

Return probabilities without a reference generally do not provide this observable. The various scales change the interrogation times only. Holding the preparation, the twist and the unitary fixed across readings is essential.

## 2. One calibrated scale and a sharp speed bound

Suppose the weights sum to one and $\mathbb E X\le m$ for a specified $m>0$. At $s=m$ set $\delta=C_m-1/2$. Direct division gives

$$
 4m\delta=m-\mathbb E X+\mathbb E\frac{(X-m)^2}{m+X}.
$$

Both terms are nonnegative. Since $(\sqrt X+\sqrt m)^2\ge m+X$,

$$
 \boxed{\mathbb E(\sqrt X-\sqrt m)^2\le4m\delta,\qquad
 \Pr(|\sqrt X-\sqrt m|\ge h)\le4m\delta/h^2 \quad(h>0).}
$$

The first constant is optimal. Put mass $p$ at zero and $1-p$ at $m/(1-p)$. The mean is $m$. As $p$ tends to zero the left side is $mp+O(mp^2)$ and $4m\delta=mp+O(mp^2)$. If $m=0$ the mean bound already forces $X=0$.

Thus the real response obeys $|\mathbb E\cos(t\sqrt X)-\cos(t\sqrt m)|\le2|t|\sqrt{m\delta}$ by the Lipschitz bound and Cauchy–Schwarz. For a signed slow generator $L$ with $X=L^2$ on a pilot $g$, equality $\delta=0$ gives $L^2g=mg$. A separate zero-mean condition $\langle g,Lg\rangle=0$ then balances the two signs for $m>0$ and removes the imaginary part.

A quantitative version for the whole pilot vector follows from $X\le K^2$,

```math
 \|(L^2-mI)g\|\le 2\sqrt{m(m+K^2)\delta}.
```

If $L_u$ is real-linear and $m(u)$ quadratic, let $D(u)=(L_u^2-m(u)I)g$. Then
$`D(u)=\sum_i u_i^2 D(e_i)+\sum_{i<j}u_i u_j[D(e_i+e_j)-D(e_i)-D(e_j)]`$.
The triangle inequality propagates the finitely many bounds. No simultaneous choice of eigenvectors is required.

## 3. Unknown speed or unknown mass

### Two scales for unit mass

Let $`0<a<b`$ and $U=C_a$, $V=C_b$. For normalized weights, multiplication and pairing give

```math
 D=bU-aV-(b-a)UV
 =ab(b-a)\sum_{i<j}
 \frac{p_i p_j(x_i-x_j)^2}{(a+x_i)(b+x_i)(a+x_j)(b+x_j)}.
```

For example, divide by $ab(b-a)$ to obtain the covariance of $1/(a+X)$ and $1/(b+X)$. The pair identity follows by taking two independent copies. The right side vanishes exactly at a single magnitude. One reading alone always fits $z=a(1/U-1)$.

If at least weight $p$ has $x\le x_-$ and at least $q$ has $x\ge x_+>x_-$, keep just those cross pairs. Each reciprocal difference increases with the separation of the endpoints. Thus

$$
 D\ge \frac{ab(b-a)pq(x_+-x_-)^2}
 {(a+x_-)(b+x_-)(a+x_+)(b+x_+)}.
$$

Equality is attained by the two endpoints if $p+q=1$. The exact smallest uniform error over all unit-mass single poles is

$$
 \boxed{d_2=\frac{2D}{A+\sqrt{A^2-4(b-a)D}},\quad A=a+b+(b-a)(U-V).}
$$

Indeed $D$ increases with $U$ and decreases with $V$ on the unit square. The first point of the zero set reached by expanding a square of radius $d$ around the observation is $(U-d,V+d)$. The crossing happens by $d=\min(U,1-V)$ and gives $D-Ad+(b-a)d^2=0$. Every zero there corresponds to a single pole, using the first coordinate to solve for $z$. The derivative bound $|\partial_U D|,|\partial_V D|\le b$ also yields $d_2\ge D/(2b)$.

### Three scales for an uncalibrated port

Now allow missing weight. Two scales always admit an exact one-pole fit

$$
 z=\frac{ab(V-U)}{bU-aV},\qquad
 M=\frac{(b-a)UV}{bU-aV}.
$$

The denominator is positive by the mixture formula and $V\ge U$. The bound $M\le1$ follows by adjoining the missing mass at $x=\infty$ in the two-scale identity.

For $`0<a<b<c`$, put $W=C_c$, $R_s=C_s/s$ and

$$
 F(U,V,W)=(c-a)b/V-(c-b)a/U-(b-a)c/W.
$$

Expansion gives

```math
 R_a R_b R_c F
 =(b-a)(c-a)(c-b)\sum_{i<j}
 \frac{p_i p_j(x_i-x_j)^2}
 {\prod_{s\in\{a,b,c\}}(s+x_i)(s+x_j)}.
```

To verify, write the left side as $(c-a)R_aR_c-(c-b)R_bR_c-(b-a)R_aR_b$. The diagonal terms cancel. For a pair $i,j$, multiplying by the common denominator leaves a symmetric quadratic which vanishes on the diagonal. The coefficient of $x_i^2$ is $(b-a)(c-a)(c-b)$. Thus $F>0$ detects two distinct finite values even when the total visible mass is unknown.

The **exact** distance to one pole of free mass is the unique $`0\le d_3<U`$ satisfying

$$
 F(U-d_3,V+d_3,W-d_3)=0.
$$

Indeed this expression decreases strictly to a negative value or $-\infty$ as $d$ tends to $U$. No smaller box can meet the zero set by monotonicity in each coordinate. At the root the three numbers $a/(U-d_3), b/(V+d_3), c/(W-d_3)$ lie on an affine line in the scale. Its slope is at least one. This holds at $d=0$ for the last two points by the two-scale fit, and their slope increases with $d$. Its intercept is nonnegative by the first two points since $V+d_3\ge U-d_3$. The line is therefore $(s+z)/M$ for admissible $z,M$. A completely dark port is excluded.

The pair identities prevent cancellation by extra positive modes. A large finite $x$ still contributes at finite twist. Calling every such contribution a split of the slow waves would be erroneous. Section 5 controls that issue.

## 4. Two clocks which attain the continuum optimum

For an equal mixture at $`0<x<y`$ write $`g_*=\sqrt{xy}`$ and $C_s=(f_s(x)+f_s(y))/2$. The following minimax error holds over **every positive timing scale**,

```math
 \inf_{z\ge0}\sup_{s>0}|C_s-f_s(z)|
 = \inf_{z\ge0}\max_{s\in\{a,b\}}|C_s-f_s(z)|
 = \frac{\kappa u(1-u^2)}{2(1-\kappa u^2)},
```

where

```math
 \kappa=\left(\frac{\sqrt y-\sqrt x}{\sqrt y+\sqrt x}\right)^2,\qquad
 u^2=\frac{2}{3-\kappa+\sqrt{(1-\kappa)(9-\kappa)}},\qquad
 a=g_*\frac{1-u}{1+u},\quad b=\frac{g_*^2}{a},\quad u>0 .
```

**Proof.** The equal mixture and $`f_s(g_*)`$ both sum to one at reciprocal scales $`s,g_*^2/s`$. For $`0<s<g_*`$ substitute $`w=(g_*-s)/(g_*+s)`$. The difference $`C_s-f_s(g_*)`$ is $\kappa w(1-w^2)/(2(1-\kappa w^2))$. Its positive maximum is where $1+(\kappa-3)w^2+\kappa w^4=0$, giving the stated $u$. At $b$ the error has opposite sign and the same magnitude. Choosing any $`z>g_*`$ increases the error at $a$, and any $`z<g_*`$ increases the absolute error at $b$. This proves both optima. For a small relative speed contrast, the gap is $\kappa/(3\sqrt3)+O(\kappa^2)$.

For $x=1/4,y=3/4$, the squared speed of the best unit-mass fit is $\sqrt3/4$.

| Scale | Equal mixture | Closest pure curve | Signed difference |
|---:|---:|---:|---:|
| 0.112732146638 | 0.220727485564 | 0.206565663317 | +0.014161822247 |
| 1.663234539493 | 0.779272514436 | 0.793434336683 | −0.014161822247 |

In the persistent-branch example the two symbols are $1-\beta(1-\cos\varepsilon)$ with $\beta=x,y$. A branch having this real phase cosine gives the finite squared chord $h\beta$, $h=(2\sin(\varepsilon/2)/\varepsilon)^2$. At any $h>0$, multiplying **both** timing scales by $h$ reproduces the table exactly. The short echo excess is $(1-\cos\varepsilon)^2/16$, only $1.56\times10^{-14}$ at $\varepsilon=0.001$. The optimized two-clock gap there is still $0.01416$. If testing the specific calibrated value $\beta=1/2$, the single scale $h/4$ already separates $3/8$ from $1/3$ by $1/24$.

If half the mass instead disappears from the limiting readings, the scales $1/16,1/2,4$ give $d_3=0.0035322406$ against every free-mass fit. The [calculation](polecheck.py) checks the formulas, including 400 exact rational cases of the pair expansions.

## 5. A finite bound for passing to the slow response

This part compares a local port with its slow sector. Assume along the chosen ray that

```math
 U_\varepsilon=U_0+\varepsilon V+E_\varepsilon,\quad
 \|E_\varepsilon\|\le\varepsilon\rho(\varepsilon),\quad
 \|(U_\varepsilon-U_0)/\varepsilon\|\le K,\qquad
 \rho(\varepsilon)\to0 .
```

For a second derivative bounded by $2B$ take $\rho(\varepsilon)=B\varepsilon$. Let $P$ be the projection onto $\ker(I-U_0)$, $Q=I-P$, $L=-iPVP$ on $P$, $b_0=Pv$. This $L$ is Hermitian by differentiating unitarity. Let $\gamma>0$ be the least singular value of $I-U_0$ restricted to $Q$ (take $\gamma=\infty$ for an empty complement). Define

$$
 c_0=\frac{s\varepsilon+\sqrt{s^2\varepsilon^2+4s}}2,\quad
 \eta=\min(1,\varepsilon(c_0+K)/\gamma),\quad
 B_s(\varepsilon)=
 \frac{2(\rho(\varepsilon)+K\eta)}{c_0}+\eta^2+
 \frac{c_0-\sqrt{s}}{c_0+\sqrt{s}}.
$$

Then the fixed-port reading satisfies

$$
 \boxed{\left|C_s(\varepsilon)-\langle b_0,f_s(L^2)b_0\rangle\right|
 \le B_s(\varepsilon).}
$$

**Proof.** Write $A=A_\varepsilon$ and $Y=c_0(c_0 I+A)^{-1}v$. Normality and $A+A^\dagger=\varepsilon A^\dagger A$ give

$$
 (c_0 I+A)^\dagger(c_0 I+A)=c_0^2 I+(1+c_0\varepsilon)X_\varepsilon .
$$

Since $c_0^2=s(1+c_0\varepsilon)$, $`C_s(\varepsilon)=\|Y\|^2`$. Both $`\|Y\|`$ and $`\|v-Y\|`$ are at most one by the scalar resolvent bound on the right half-plane. Now

$$
 (I-U_0)Y=\varepsilon c_0(v-Y)+(U_\varepsilon-U_0)Y .
$$

On $Q$ this gives $`\|QY\|\le\eta`$. On $P$ the equation becomes $(c_0 I-iL)PY=c_0 b_0+e$ with $`\|e\|\le\rho(\varepsilon)+K\eta`$, by separating the input to $(U_\varepsilon-U_0)/\varepsilon$ into $PY$ and $QY$. The distance from $PY$ to $c_0(c_0 I-iL)^{-1}b_0$ is therefore at most $`\|e\|/c_0`$. Both vectors are contractions of unit inputs, so twice this distance bounds the error in their squared norms. Finally $\sup_{x\ge0}|f_{c_0^2}(x)-f_s(x)|=(c_0-\sqrt s)/(c_0+\sqrt s)$ by maximizing at $x=c_0\sqrt s$. Adding $`\|QY\|^2`$ proves the estimate.

There is no perturbation of a degenerate eigenbasis here. The rate depends explicitly on the gap. An unmeasured tiny gap can turn a finite-twist claim about the limit into a false inference. For example a fixed phase arbitrarily close to zero can mimic a slow speed at a single chosen twist.

### Port calibration

For $v=Je_o$, let $g=J\sqrt\pi$ be fixed by $U_0$ and $J$ an isometry. The overlap gives $b_0=\sqrt{\pi_o}g+w$, $w\perp g$. At zero twist use the same timing distribution as for $\varepsilon$, defining its reading by $C_s^{(0)}$. The spectral formula yields

```math
 0\le C_s^{(0)}-\pi_o-\|w\|^2\le
 (1-\|b_0\|^2)\frac{s\varepsilon^2}{s\varepsilon^2+\gamma^2}.
```

Thus $`\|w\|\le\sqrt{C_s^{(0)}-\pi_o}`$ using an upper confidence bound if required. For any positive contraction $F$,

```math
 |\langle b_0,F b_0\rangle-\pi_o\langle g,Fg\rangle|
 \le \sqrt{\pi_o}\|w\|+\|w\|^2.
```

Here $`|\langle g,Fw\rangle|=|\langle g,(F-I/2)w\rangle|\le\|w\|/2`$. Divide by $\pi_o$ after adding the finite error $B_s$ and the reading error to this bound. This shows explicitly the penalty for a rare port. With no pilot calibration the three-scale test applies directly to $b_0$, without division.

## 6. Why the mean bound holds without eigenbranch assumptions

Suppose a finite irreducible reversible marked walk has edge probabilities $P_e$, equilibrium $\pi_i$, opposite winding on each reversed edge and pairwise detailed balance. Work in one direction and write $z_e$ for the projected winding. Fix the row convention

```math
 (J^\dagger U_\varepsilon J)_{ij}
 =\sqrt{\pi_i/\pi_j}\sum_{e:i\to j}P_e e^{i\varepsilon z_e}.
```

For the opposite Fourier convention reverse all $z_e$. Solve $`(I-P_{\rm walk})y=(\sum_{e:i\to *}P_e z_e)_i`$, possible by zero stationary mean. Then $a_e=z_e+y_j-y_i$ has zero conditional mean. The expected visits before first return to $o$ are $\pi_i/\pi_o$, by shifting the sum of visits one tick and using irreducibility. The martingale increments $a_e$ sum on that excursion to the projected winding $Z$ since the endpoint correction telescopes. Squaring and using orthogonality gives

```math
 m=\sum_i\pi_i\sum_{e:i\to *}P_e a_e^2
   =\mathbb E_o Z^2/\mathbb E_o T = 2\xi^\top H\xi .
```

Here $T$ has an exponential tail on the finite chain and increments are bounded, so stopping follows by truncation. The matrix notation uses $H$ for the half covariance per tick of the full harmonic displacements.

The corrected pilot $`g_\varepsilon=J(\sqrt{\pi_i} e^{i\varepsilon y_i})_i`$ obeys the **finite** bound

```math
 \|A_\varepsilon g_\varepsilon\|^2
 =\sum_i\pi_i\sum_{e:i\to *}P_e
 \frac{2(1-\cos(\varepsilon a_e))}{\varepsilon^2}
 \le m .
```

The one-scale estimate of section 2 therefore holds exactly for this preparation with $X=X_\varepsilon$. This is a bound on chord magnitudes. The finite reading can exceed $1/2$ even for one limiting speed because the chord differs from the angle. This pilot requires coherent preparation and the harmonic corrections.

For the slow sector, project $A_\varepsilon g_\varepsilon$ with $P$ and use $P(I-U_0)=0$, $g_\varepsilon\to g=J\sqrt\pi$ to obtain $`\|Lg\|^2\le m`$. Also $\langle g,Lg\rangle=0$ by differentiating the real diagonal expectation of the Hermitian compression and using unitarity. This closes the mean-bound step without a smooth eigenvector assumption. An ordinary port with calibrated $b_0=\sqrt{\pi_o}g$ inherits the limiting conclusion. For finite data use section 5.

## 7. Reading a finite experiment

For a common error budget $e$ per scale, including finite-to-limit error where relevant, the distance from the measurement vector to the tested family changes by at most $e$ in the sup norm. Thus a measured distance exceeding $e$ excludes the family on the stated error event. A designed separation $d>2e$ guarantees exclusion on that event. For noisy readings one can check that no pure pole lies in the uncertainty box directly. For a free mass this amounts to linear feasibility in $M,z$,

```math
 (C_s^{\rm obs}-e_s)(1+z/s)\le M\le(C_s^{\rm obs}+e_s)(1+z/s),
 \quad z\ge0,\quad 0<M\le1 .
```

One implementation uses bounded outcomes in $[-1,1]$ with the desired expectation. Set the outcome to zero for draws $|N|>n$. The bias is at most $2r^{n+1}/(1+r)$. For independent repetitions the simultaneous sampling error at $k$ scales is at most $\tau$ with probability at least $1-\alpha$ using $2\log(2k/\alpha)/\tau^2$ repetitions per scale rounded up. Indeed the log moment generating function of a centered bounded outcome has second derivative equal to a tilted variance bounded by one. Integrating twice, applying the exponential Markov inequality to both tails and taking a union bound gives the claim.

For the exact finite split at $\varepsilon=0.01$, the scaled clocks require cutoffs 2,057 and 536 ticks for a truncation bound $0.001$. At $\tau=0.006$ and $\alpha=0.05$ the sufficient sample size is 243,446 per scale. The total per-scale budget $0.007$ has twice its value below $0.01416182$. This illustrative guarantee assumes ideal phase readout, independent trials and exactly specified branches. Coherent observation for sufficiently many ticks is a real cost. It is neither a reported experiment nor a universal estimate of experimental feasibility.

The return inequality and vanishing-spill reasoning of the echo notes are consistent with these tests. In fact with $B=(U+U^\dagger)/2$, $D=J^\dagger BJ$, $T=I-qB$, $w=(I-qD)^{-1}e_o$ and $\ell=(I-JJ^\dagger)BJw$, the unscaled compressed-resolvent excess is exactly $q^2\langle\ell,T^{-1}\ell\rangle$. This follows by completing the square in the positive quadratic form of $T$ since $Je_o-TJw=q\ell$. It lies between $`q^2\|\ell\|^2/(1+q)`$ and $`q^2\|\ell\|^2/(1-q)`$. The one-port conclusion concerns only the tested input $w$ unless more probes supply the remaining cyclic directions.

These proofs concern finite unitaries, calibrated reciprocal walks and their operational responses. They do not select a spacetime dimension, imply microscopic causal propagation or establish that these measurements describe nature.
