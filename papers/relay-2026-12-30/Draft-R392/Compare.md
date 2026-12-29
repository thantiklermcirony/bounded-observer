# Four schedules that separate an interaction from wandering local fields

**Daniel John Murray · Bounded Observer · R392 · Written result with synthetic checks**

[Code](compare.py) · [Numerical results](compare.txt) · [Several calibrated clocks](Network.md) · [Calibration of updates](../Draft-R391/Rigidity.md)

An economical two-group model predicts an interaction even if only the two local rates were specified. Its single-group two-reading responses can be faked perfectly by a static random choice of independent local fields. Here is a way to distinguish them using the original two questions in each group. No joint measurement of energy, third axis, pulse that reverses the Hamiltonian, or estimate of a time derivative occurs in the four schedules.

## 1. Predictions to separate

Use the conditions of [Network](Network.md). The two groups have signs $X_i,Z_i$ commuting across groups. Each repeatable instrument preserves the same faithful calibration state $\rho$ when unread. The state commutes with the signs. The predicted optimum is stationary. Rivals in the stability estimate need not be stationary. We also require immediate cross-group checks $A,B,A$ to have zero outer disagreement for each order and label pair from different groups. Thus each Kraus operator of $B$ preserves the eigenspaces of $A$, since conditioned on either first sign the state fills the corresponding eigenspace. These checks concern the whole update. Commuting effects alone would allow the reader at site 2 to kick site 1.

The two-rate minimizing prediction on the active factors has $Y_i=iX_iZ_i$ in Pauli axes, $\rho=I/4$ there, and

```math
H_*=-g_1Y_1-g_2Y_2+JY_1Y_2,\qquad
\tanh(\beta J)=\tanh(\beta g_1)\tanh(\beta g_2).
```

A common scalar and a separate stationary spectator drop out of this prediction. Assume $g_1g_2\ne0$ and $0<\beta<\infty$. The rates are the half-slopes of the directional responses. Testing the **numerical relation** to them and to temperature needs their independent calibration. Testing for an influence across the groups takes less.

Each local pair of response curves is

$$
B_i(t)+iA_i(t)=e^{2ig_i t}\cos(2Jt)
$$

in the notation of [Selection](Selection.md). An independent pair with static random local fields $g_i\pm J$ in equal proportions reproduces these curves at every time. The contrast below vanishes for any local alternative in which the choice of making an unread measurement on group 2 cannot affect the recorded outcomes on group 1. This includes shared randomness, correlated sources and fluctuating local waits, provided those choices are independent of the later test settings and the timing and controls of group 1 stay matched. A signal carried through the measuring hardware can also give a nonzero result.

## 2. The protocol

Read $X_1$. Wait $a$. Read $P$ on group 1 and discard its answer. Choose whether to read $X_2$ immediately afterwards, likewise ignoring the answer. Wait $b$ and read $X_1$ again. Use fresh preparations. Match the timing on the skipped route. Denote the mean product of the outer signs by $K_{P,r}$, where $P=X_1,Z_1$ and $r=0,1$ denotes skipping or inserting the group 2 reading.

| Middle schedule | Multiply the product by |
|---|---:|
| $X_1$ | $+1$ |
| $X_1,X_2$ | $-1$ |
| $Z_1$ | $-1$ |
| $Z_1,X_2$ | $+1$ |

Choose the four schedules uniformly. The mean signed score is $W/4$ where

$$
W=K_{X_1,0}-K_{X_1,1}-K_{Z_1,0}+K_{Z_1,1}.
$$

**Exact response.** For the displayed $`H_*`$, in fact for arbitrary real $g_1,g_2,J$ in that form,

$$
\boxed{W=\cos(2g_1(a-b))\sin(2Ja)\sin(2Jb).}
$$

At equal waits $t$, $W=\sin^2(2Jt)$. Both local rates cancel. The independent alternative gives zero. A common error in both waits cannot reintroduce either local frequency. If the delay pair fluctuates independently of the schedule, average the formula over its distribution.

**Proof.** Let $\mathcal D_P$ be the adjoint channel for an unread $P$ measurement. It fixes $P$ and kills any operator anticommuting with $P$, because every branch Kraus operator is supported on the corresponding projection on both sides. Cross-group factors commute through the update by the immediate checks. Use $`\langle L,R\rangle_\rho=\mathrm{Tr}\,\rho L^\dagger R`$ and $X_1(t)=e^{itH}X_1e^{-itH}$. At the optimum, stationarity and the first conditional states give

$$
W=\langle X_1(-a),(\mathcal D_{X_1}-\mathcal D_{Z_1})(I-\mathcal D_{X_2})X_1(b)\rangle_\rho .
\tag{1}
$$

The second-site difference retains only the part odd in $Y_2$. In $X_1(t)$ this part equals

$$
\sin(2Jt)[\sin(2g_1t)X_1+\cos(2g_1t)Z_1]Y_2.
$$

This follows by expanding $X_1\exp(2itY_1(g_1-JY_2))$. The first-site difference preserves the $X_1$ term and negates the $Z_1$ term. Taking the inner product gives the stated formula. The argument allows hidden updates satisfying the calibration conditions.

## 3. Choosing a delay and a count threshold

* **Independent estimates available.** Center each wait at $\pi/(4|J|)$ from the predicted interaction. Suppose each actual phase $2|J|a,2|J|b$ is within $0.2$ radians of $\pi/2$ and $2|g_1||a-b|\le0.1$. The minimum prediction is then $W\ge\cos^2(0.2)\cos(0.1)$. These are joint tolerances on rate estimates, temperature and timing. In particular the allowable mismatch between the waits can be stringent for weak coupling.
* **Only a lower scale available.** Choose a common $t$ uniformly on $[0,T]$. Then the mean $W$ is $1/2-\sin(4JT)/(8JT)$, at least $3/8$ when $|J|T\ge1$. This avoids a zero from sampling whole periods. The count thresholds below apply to the centered design only.
* **Testing the temperature relation.** Write $G=|g_1|+|g_2|$ and $d=||g_1|-|g_2||$. The model gives $`|J|=\tfrac12\int_d^G\tanh(\beta x)\,dx`$, strictly increasing from zero to $\min |g_i|$. For $`0<t\le\pi/(4\min |g_i|)`$ the population prediction is injective in $\beta$. In that model $|J|=\arcsin(\sqrt W)/(2t)$. If temperature is fitted here, testing thermal selection requires separate data. Without some scale restriction a single delay aliases many rates.

For the centered design allow a further total variation error of at most 0.01 in each schedule, outside the stated timing errors. The probability of a positive signed score is at most 0.51 for the independent explanation, and above 0.609 for the minimizing prediction. The latter follows even with $\cos x\ge1-x^2/2$ at the tolerance endpoints. In **1,000 independent identically prepared trials, flag transmission at 560 or more positive scores**. The [binomial tails](compare.txt) bound false flags by 0.086% and misses of that alternative by 0.072%. This presupposes the stated independence, matching, calibration and error budgets. There is no test of those budgets hidden in the probabilities.

The witness measures the magnitude of the interaction. Replacing $H$ by $-\overline H$ in the standard $X,Z$ bases flips $J$ and preserves $g_1,g_2$. With real projectors and the tracial source this conjugates each branch, leaving all such Lüders histories unchanged. Hence the sign and full minimizing explanation cannot be identified from those histories alone.

## 4. A sharp independent cost and a stability bound

The two-rate optimum costs $`C_*=\log\cosh(\beta g_1)+\log\cosh(\beta g_2)-\log\cosh(\beta J)`$ in thermal units. This follows by summing the four Boltzmann weights in section 1. For a factorized Hamiltonian with local probes, even allowing a correlated calibration, the least cost for the same slopes exceeds this by exactly

```math
\boxed{C_{\rm independent}^{\min}-C_*=\log\cosh(\beta J).}
```

Indeed relative entropy to a product of Gibbs states is the sum of the two marginal relative entropies plus the nonnegative mutual information. Each marginal satisfies the local calibration assumptions. Applying the one-site case of [Network](Network.md) costs at least $\log\cosh(\beta g_i)$. Independent qubits attain equality. A classical mixture of such independent blocks with the same local calibration within each block obeys the same lower bound by convexity and the nonnegative cost of changed block weights. The broader no-transmission null in section 1 alone does not imply a factorization of the Hamiltonian.

There is also a bound for a **general** calibrated device. It is conservative but has no dimension or frequency cutoff. Here both waits equal the same known $t$. Keep the calibration and half-slopes exact. Put

$$
Y_i=i[X_i,Z_i]/2,\qquad C_i=(X_iZ_i+Z_iX_i)/2 .
$$

Now $Y_i$ is a contraction, $C_i$ commutes with the two local signs, and $Y_i^2+C_i^2=I$. Let $1+\lambda_1 y_1+\lambda_2 y_2$ be the four normalized Boltzmann weights of the proposed $`H_*`$ on the sign corners $y_i=\pm1$, normalized to average one. The $y_1y_2$ coefficient vanishes by the predicted relation. Define

```math
\begin{aligned}
m&=1-|\lambda_1|-|\lambda_2|>0,\quad M=2-m,\quad r=t/\beta,\quad W_*=\sin^2(2Jt),\\
A&=\sqrt{(800r^2+1024r)/m},\qquad
B=2M(3/\lambda_1^2+1/\lambda_2^2)W_*.
\end{aligned}
```

For a measured lower bound $d_0$ on $`|W-W_*|`$, the actual excess $`\Delta=C-C_*`$ satisfies

$$
\boxed{\displaystyle
\Delta\ge\left(\frac{2d_0}{A+\sqrt{A^2+4B d_0}}\right)^2.}
\tag{2}
$$

For instance with $n$ independent identically distributed signed scores of sample mean $\bar z$ and per-schedule total variation allowance $\delta$, take $`d_0=[|4\bar z-W_*|-4\sqrt{2\log(2/\alpha)/n}-8\delta]_+`$ at error probability $\alpha$. If externally calibrated rates or temperatures range over intervals, take the infimum of the resulting valid bounds over that range. No rate confidence interval follows from the echo alone.

## 5. Proof of stability

Write $T(y)=1+\lambda_1 y_1+\lambda_2 y_2$, $\omega=\rho T(Y)$ and $`\tau=e^{-\beta H}/\mathrm{Tr}\,e^{-\beta H}`$. Let $c$ be the joint eigenvalues of the commuting contractions $Y_i$ sampled in state $\rho$. Given $c$, draw independent signs $y$ with means $c_i$. They are unconditionally uniform by sign flips. The [exact deficit](Network.md) is

$$
\Delta=D_h+D_s,\quad D_h=D(\omega\Vert\tau),\quad
D_s=\mathbb E[f(T(y))-f(T(c))],\qquad f(x)=x\log x .
$$

With $`e_i^2=\mathrm{Tr}\,\rho C_i^2`$, $D_s\ge(\lambda_1^2 e_1^2+\lambda_2^2 e_2^2)/(2M)$.

**Replace the generator.** Set $H_0=-\log\omega/\beta$, and choose the irrelevant scalar in $H$ so $H=-\log\tau/\beta$. With $U,V$ their respective forward waits for $H,H_0$,

```math
\|(U-V)\sqrt\rho\|_{\rm HS}^2\le(2r^2+4r)D_h/m.
```

Indeed $\omega\ge m\rho$. With $\omega$ in place of $\rho$, expand the squared norm in the two eigenbases. For eigenvalues $x$ of $\omega$ and $y$ of $\tau$ the summands are $x|1-e^{ir\log(y/x)}|^2$ times squared overlaps. In the same weights $D_h$ sums $x(e^z-1-z)$ for $z=\log(y/x)$ because both states have trace one. Use $e^z-1-z\ge z^2/(2(1+|z|))$, obtained for negative $z$ by integrating $1-e^{-s}\ge s/(1+s)$, and $|1-e^{irz}|^2\le\min(4,r^2z^2)$. Split at $|z|=2/r$.

Replacing one wait changes the full recorded distribution in total variation by at most that Hilbert–Schmidt norm when all earlier waits use $H_0$. Purify the preceding branch ensemble with its records retained. Its marginal on the device is then $\rho$ because each unread operation and $H_0$ preserve it. The norm of the difference of the two resulting vectors bounds the trace distance and hence the change of any later recorded probabilities. Replace in time order. Two waits, four schedules and conversion to sign means cost at most $16\sqrt{(2r^2+4r)D_h/m}$ in $W$.

**Replace the phase.** Under $H_0$, $X_1(t)=X_1 F(c)$ on a joint input eigenvector, with

```math
 F(c)=\exp\{ir[\log T(c)-\log T(-c_1,c_2)]\}.
```

Replace it by $X_1\mathbb E[F(y)\mid c]$. The error in $\rho$-norm is at most $\zeta=2r\sqrt{2D_s/m}$ for either time sign. Indeed the scalar inequality $x\log(x/y)-x+y\ge\min(x,y)\log^2(x/y)/2$ follows by integrating its logarithmic derivative, or expanding the exponential for the positive log ratio. Apply it to $T(y),T(c)$ whose linear difference averages to zero. The flipped pair has the same law. Use conditional Jensen, the triangle inequality and the Lipschitz bound for a phase. The interpolated observable has operator norm at most one. The odd part in $Y_2$ is the section 2 expression with $Z_1$ replaced by $`Z'_1=-iX_1Y_1=Z_1-X_1 C_1`$. The adjoint unread maps contract the $\rho$-norm by Schwarz and state preservation. Replacing the right vector in (1) costs at most $4\zeta$. The second-site difference on the interpolated vector keeps exactly the odd part, of norm at most one. Replacing the left vector now costs at most $2\zeta$.

**Account for the angles.** Cross-group calibration lets every second-site factor commute through the first-site updates. Thus the even part on the left pairs to zero by conjugation with $X_2$. Factor out $`W_*`$ from the two odd parts. Write $u=\sin(2g_1t)$, $v=\cos(2g_1t)$. The remaining vectors on the left and right are $`(uX_1\mp vZ'_1)Y_2`$ respectively. The $X_1$ map contributes $`u^2\mathrm{Tr}\,\rho Y_2^2`$ exactly. For the $Z_1$ map only the parts commuting with $Z_1$ matter on both sides. They are

$$
-vL+R_-,\quad vL+R_+,\qquad
L=Z_1Y_2,\qquad R_\pm=(u C_1\mp v C_1^2)L.
$$

Here $L$ is fixed by the map and by its adjoint in the weighted inner product since it commutes with every branch operator and the unread state is invariant. The two cross terms sum to $`2v^2\mathrm{Tr}\,\rho C_1^2Y_2^2`$. The remaining error is bounded by $`(\|R_-\|_\rho^2+\|R_+\|_\rho^2)/2\le e_1^2`$. Consequently the angle error is at most $`(3e_1^2+e_2^2)W_*`$. Combining the three steps by Cauchy–Schwarz gives $`|W-W_*|\le A\sqrt{\Delta}+B\Delta`$. Inversion proves (2).

## 6. What can be resolved beyond a pair?

For the many-site prediction in [Network](Network.md), let $G_i(y_{-i})$ denote the conditional local rate. Put $F(y)=e^{2it G_i(y)}$ and $\widehat F(U)=\mathbb E_y[F(y)\prod_{j\in U}y_j]$ with uniform signs. Read $X_i$ at both ends with equal waits $t$. In the middle take the same difference of the two unread local schedules on site $i$. For each site $j$ in a chosen nonempty subset $B$ of the other sites take the difference between skipping and inserting its unread $X_j$. This means summing the products with inclusion-exclusion signs over $2^{1+|B|}$ schedules. No coherent control is needed.

If the rest of the sites are skipped, the contrast is $\sum_{U\supseteq B}|\widehat F(U)|^2$. If every remaining site is read and its answer discarded, it is **exactly** $|\widehat F(B)|^2$. To verify, the transported $X_i$ has coefficients $`\mathrm{Re}\,F`$ on $X_i$ and $`-\mathrm{Im}\,F`$ on $Z_i$. Each unread remote sign deletes the terms containing its $Y_j$ and each skip-minus-read retains just those terms. The local difference reverses the $Z_i$ sign, matching evolution at $-t$. Orthogonality of the products of the $Y_j$ in the tracial active state gives the sums of squares.

A nonzero higher-order contrast at a finite delay can arise through several lower-order couplings. If an independent upper bound $D$ on $\mathbb E G_i^2$ is known, the isolated contrast $w_B$ implies

$$
\left|\frac{\sqrt{w_B}}{2t}-|\widehat G_i(B)|\right|\le t D .
$$

This follows from $|e^{ix}-1-ix|\le x^2/2$ and vanishing of the constant coefficient on nonempty $B$. In this Hamiltonian family $|\widehat G_i(B)|$ is the magnitude of the interaction on exactly $`B\cup\{i\}`$. The second-moment bound, control of every omitted site, ideal timing and the commuting-axis Hamiltonian form matter here. The resource issue is serious when hidden frequencies grow quickly.

[Numerical checks](compare.txt) include 80 unequal-delay cases, 90 fixed-slope perturbations and a three-clock example. The numerical examples are synthetic. The stability and many-site arguments are written mathematics. No physical test or priority claim is made.
