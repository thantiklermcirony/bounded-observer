# Identical service histories, opposite answers in a later experiment

**Bounded Observer R584 · Sharpness and critical resource scaling**  
[Service model and optimum](Pressure.md) · [Forecast bound for persistence](Persistence.md) · [Different limitation near perfect transfer](Limits.md) · [Calculation](drift.py) · [Results](drift.txt)

Suppose two devices cost exactly the same and give the same success rate. Their reserve records agree in law through every paid round, through the eventual shutdown and through any number of independent restarts. They even agree on every consecutive-success probability at the service delay on a retained specimen. Yet a later experiment on the port alone gives **opposite deterministic readings**. This can happen arbitrarily close to the unique positive-price optimum in [Pressure](Pressure.md).

The time needed for the distinction is of order the inverse square root of the return shortfall. At the critical reimbursement the corresponding scale for instruments lasting of order $M^2$ rounds is $\sqrt M$ in units of the service interval. We also resolve the boundary case. If the **leading coefficient** of expected lifetime is optimal, every test through a fixed multiple of $\sqrt M$ is forced in the paid-attempt average. For every diverging multiplier there are asymptotically optimal policies for which that longer guarantee fails.

These results assume the specific prices, fresh supplies, independent trials and work restrictions of Pressure. A service log here contains payments, successes, reimbursements, reserves and stopping times. Internal parameters, a direct frequency calibration or an extra measurement outside the contract would supply other information.

## 1. Two interactions at the same bill and return

Measure time in units of $T$ and angular generators in units of $1/T$. Use the geometric ladder family of Pressure with $D\ge2$, $`0<r<1`$, $m\ge2$. Put $K=(1-r^{D-1})/(1-r^D)$, $d=1+r$, $A=m-1$ and $f(y)=\sin^2(y/2)$. At width $y$ and tilt $a$,

$$
 p(y,a)=4K a(1-a)f(y),\qquad C(y,a)=y(A+dKa).
$$

The hidden level probabilities are $\lambda_j=r^j/\sum_{k=0}^{D-1}r^k$. The dimensionless Hamiltonian has endpoints $0,(mD-1)y$. In the basis $|1,j-1\rangle,|0,j\rangle$ the pair at charge $j$ has matrix

```math
 y[(mj-1)I+\Pi(a)],\qquad
 \Pi(a)=\begin{pmatrix} a & \sqrt{a(1-a)}\\ \sqrt{a(1-a)}&1-a\end{pmatrix}.
```

Every design here has a faithful stationary product, cutoff $D$ and exact global $m$-copy passivity by the interval ordering in Pressure.

Fix any price $\lambda>\lambda_0$, the onset in Pressure. Let $`y_*,a_*`$ be its unique positive optimum, with $`p_*,C_*`$ and $`\Gamma(\lambda)=\lambda p_*-C_*`$. Constrain the bill by setting

```math
 a_c(y)=\frac{C_*/y-A}{dK},\qquad
 R(y)=\lambda p(y,a_c(y))-C_*.
```

The constrained objective has a strict quadratic maximum at $`y_*`$. Indeed near $`y_*`$, completing the square in $a$ gives

$$
 R(y)=\max_a[\lambda p(y,a)-C(y,a)]-
 4\lambda K f(y)[a_c(y)-a_{\rm best}(y)]^2,
 \qquad a_{\rm best}(y)=\tfrac12-\frac{dy}{8\lambda f(y)}.
$$

The first term has strictly negative second derivative there by [Pressure, section 4](Pressure.md). The subtracted smooth square vanishes there. Thus $`\chi=-R''(y_*)>0`$.

For each sufficiently small $\epsilon>0$ there are solutions $`y_-<y_*<y_+`$ near the maximum with $R(y_\pm)=\Gamma(\lambda)-\epsilon$. Write $a_\pm=a_c(y_\pm)$ and $g=y_+-y_-$. Taylor expansion gives

```math
 y_\pm=y_*\pm\sqrt{2\epsilon/\chi}+O(\epsilon),\qquad
 g=2\sqrt{2\epsilon/\chi}+O(\epsilon).
```

Both are eligible since the optimum is interior. The two bills are exactly $`C_*`$ and both success probabilities equal $`p_\epsilon=p_*-\epsilon/\lambda`$. In service using one fixed device per policy, the entire reserve trajectory is the same function of a common sequence of independent Bernoulli outcomes. One can couple the two trajectories to agree pathwise. On a separate retained-device test at the same delay, every uninterrupted run probability also agrees,

$$
 s_j=(p_\epsilon/K)^j\sum_{k=0}^{D-1-j}\lambda_k .
$$

Unlike the pair in [Limits](Limits.md), these two devices need not agree on one-shot data at **other** delays.

## 2. Matching the short-time power of the bound

Any two controllers receiving the common data above and predicting the same later test must face an ambiguity. The minimum possible worst error for a single predicted probability is at least half the difference between the two true probabilities.

Here is a short phase test with difference of order $t\sqrt\epsilon$ before saturation. At delay $\tau_0=2\pi/y_-$ the lower-width device rephases to identity. Wait any positive integer multiple $\tau=l\tau_0$ on a port initialized to plus. The other unitary is the same as that of its width-one Hamiltonian for time $\alpha=g\tau$, because all eigenvalues at unit width are integers. Its normalized port coherence is a convex combination of phases at frequencies $m-1,m,m+1$. Indeed for each hidden level the amplitude product multiplying $\rho_{10}$ is

$$
 e^{-i(m-1)\alpha}
 (1-a_j+a_j e^{-i\alpha})(1-a_{j+1}+a_{j+1}e^{-i\alpha}),
$$

where $a_0=a_D=0$ and the intermediate tilts are $a_+$. This follows by multiplying the two same-level return amplitudes and conjugating the empty one. Averaging with $\lambda_j$ gives mean frequency $A+dK a_+$.

For $0\le(m+1)\alpha\le\pi/2$, reading the transverse $Y$ basis gives an absolute probability difference of at least $(A+dK a_+)\alpha/\pi$, by $\sin x\ge2x/\pi$ and the factor one half for the plus input. For a duration budget $t\ge\tau_0$ use $l=\lfloor t/\tau_0\rfloor$, so $\tau\ge t/2$. This proves the claimed order through a fixed positive multiple of $1/g$.

Conversely, the two full generators differ in norm by at most $L_1 g$ for some finite $L_1$ depending only on the fixed parameters. This follows from smoothness along the constrained curve. A wait of duration $s$ changes the two unitaries relative to one another by at most $sL_1 g$ in operator norm by integrating their relative evolution. The corresponding output trace distance, including any reference, is bounded by the same quantity by expansion on the two sides of the density matrix. Common controls contract trace distance. Adding over a common schedule, including feedback branches as in [Forecast](Forecast.md), gives an upper bound $\min(1,tL_1g)$ on the record distance for this pair. These bounds match the exponent of the [general upper bound](Persistence.md).

## 3. An exact experiment with no postselection

There is a six-wait protocol giving probability zero on one device and one on the other. Choose $n$ nearest to $y_-/(4g)$ and set $\tau=n\tau_0$. Then $\alpha=g\tau=\pi/2+O(g)$. In the first device every wait is identity. In the second, apart from a charge-dependent common phase, each pair sees

$$
 S=I+(e^{-i\alpha}-1)\Pi(a_+),\qquad
 q=|S_{01}|^2=4a_+(1-a_+)\sin^2(\alpha/2).
$$

For small enough $\epsilon$, $`1/4<q<1`$. To check the lower bound, put $u=A/K\ge1$ and $`x_*=\lambda f(y_*)/y_*`$. Pressure gives $`x_*>x_0=(\sqrt u+\sqrt{u+d})^2/4`$ and $`a_*=(1-d/(4x_*))/2`$. Then

```math
 d/(4x_*)<\frac{\sqrt{u+d}-\sqrt u}{\sqrt{u+d}+\sqrt u}
 \le\frac{\sqrt3-1}{\sqrt3+1}.
```

Thus the limit $`2a_*(1-a_*)`$ of $q$ exceeds $1/4$.

Write $P(v)=\mathrm{diag}(v,1)$ in pair order, a phase on the occupied port. Choose

$$
 v=\frac{S_{11}}{S_{00}}\exp\left[i\arccos\left(\frac1{2q}-1\right)\right],\qquad
 U=S P(v) S,\qquad
 z=-\frac{S_{01}U_{10}}{S_{00}U_{00}} .
$$

Here indices start at zero. Unitarity gives $|S_{00}|=|S_{11}|=\sqrt{1-q}$, so $|v|=1$. Also

```math
 |U_{10}|^2=q\,|vS_{00}+S_{11}|^2=1-q .
```

Consequently $|z|=1$ and the upper left entry of $S P(z) U$ vanishes exactly. The operation swaps each charge pair up to phases. The two endpoint singletons never change occupation. For the other device the same three waits and phases preserve every occupation.

1. Prepare the port empty. Apply the three waits with the phases. Discard the port. In the swapping device every hidden level has moved down one unless it started at the bottom. In particular the top level is now empty.
2. Set the same port to one. Apply the same three waits and phases again. Read whether the port is empty. It must be empty in the swapping device and occupied in the other.

No prior knowledge of the actual hidden level is needed. The two candidate designs are known to the experimenter. The time required is

$$
 t_{\rm test}=6\tau=\frac{3\pi}{g}+O(1),\qquad
 t_{\rm test}\sqrt\epsilon\longrightarrow\frac{3\pi\sqrt\chi}{2\sqrt2}.
$$

These are calibrated, ideal interventions on a separate specimen. A global phase on a charge pair does not affect the exchange. Resets and a phase reference are supplied resources. This is separate from the economic service cycle.

## 4. How much lifetime does the ambiguity cost?

Take the critical reimbursement $b=e$ from Pressure, with $h=\Gamma(e)>0$ and $\lambda=e$. Any positive-price optimum above onset can be put at this point by choosing its corresponding overhead. For either matched device the total payment is $`c=h+C_*=b p_*`$ and the mean net expenditure is exactly $\epsilon$. Use the same device type on a fresh specimen each round until the payment is unaffordable. Write $M$ for initial and maximum storage, $N$ for paid rounds, and

```math
 V=b^2p_*(1-p_*),\qquad z=M\epsilon.
```

Uniformly for $z$ in any fixed bounded nonnegative interval, the expected lifetime satisfies

```math
 \boxed{\frac{\mathbb E N}{M^2}=F_z(1)+O(M^{-1}),\qquad
 F_z(x)=
 \begin{cases}
 x/z-\dfrac{V}{2z^2}(1-e^{-2zx/V}),&z>0,\\
 x^2/V,&z=0.
 \end{cases}}
```

Here exponentials use the natural base. The result follows directly for the discrete process. The formula smoothly connects the best coefficient $1/V$ with the smaller coefficients possible at a fixed positive $z$.

**Derivation.** Let deficit $x$ denote capacity minus remaining balance. A paid round has unreflected increment $Y=c-bX$, with $X$ Bernoulli of parameter $p_\epsilon$. Its first moment is $\epsilon$ and its second moment is $V+O(1/M)$. The true new deficit is $`(x+Y)_+`$. All increments before reflection are bounded.

Use the potential $G(x)=M^2 F_z(x/M)$. Since

$$
 F_z'(0)=0,\qquad zF_z'+(V/2)F_z''=1,\qquad
 F_z''(u)=(2/V)e^{-2zu/V},
$$

Taylor expansion at the current deficit gives an expected **unreflected** increment of $1+O(1/M)$. The third derivative of $G$ is uniformly $O(1/M)$ on the needed range $[-b,M]$. Reflection changes that increment by at most a constant times the spilled amount $`S=(-x-Y)_+`$, because $G'(0)=0$, the second derivative is bounded and $S\le b$.

The process starts at zero deficit. Summing its actual increments shows $\mathbb E\sum S=\mathbb E x_N-\epsilon\mathbb E N\le M$. Stopping and summing the potential increments is valid since a sufficiently long run of failures has positive probability in every block and exhausts the store, as in Pressure. At stopping $`M-c<x_N\le M`$. Hence

$$
 M^2 F_z(1)+O(M)=(1+O(M^{-1}))\mathbb E N+O(M),
$$

which proves the formula. For fixed $z>0$ the coefficient lies strictly between zero and $1/V$, as follows by integrating $F_z''$. Both devices still last of order $M^2$, and their perfect distinction takes time of order $\sqrt M$. This shows why the lifetime **order alone** in [Persistence](Persistence.md) cannot force agreement through every fixed multiple of $\sqrt M$.

## 5. What a controller with the best leading lifetime must do

Return to any admissible policy at $b=e$, including decisions based on the balance and record. For a statistic $U$ of the paid rounds use the same weighting as Persistence,

$$
 \langle U\rangle=\frac{\mathbb E\sum_{i=1}^{N}U_i}{\mathbb E N}.
$$

Let $x_i$ be deficit **before** round $i$, $\Delta_i=c_i-bp_i\ge0$ its conditional shortfall, and $Y_i=c_i-bX_i$. If

$$
 \mathbb E N=(1+o(1))M^2/V,
$$

then

$$
 \boxed{\langle\sqrt\Delta\rangle=o(M^{-1/2}).}
$$

The distinction between the square root of the average and the average of square roots matters here. One can waste a fixed amount on many visits to a full store while retaining the optimal leading lifetime.

**Away from the top.** Take $L=\sqrt M\ge b$ for large $M$. Uniformly over the eligible actions,

$$
 L\Delta_i+\mathbb E_i Y_i^2\ge V-o(1).
$$

Here $\mathbb E_i$ denotes conditional expectation before the outcome. Otherwise a violating sequence would have $\Delta_i\to0$ and, by the supporting slopes of $\Gamma$ at $e$, $`p_i\to p_*`$, $c_i\to c$ and $\mathbb E_iY_i^2\to V$, a contradiction. Indeed $\Gamma(e\pm u)\ge h-\Delta_i\pm u p_i$ and differentiability give the claimed slopes.

The potential $x^2+Lx$ increases under reflection of a negative value in $[-b,0]$ to zero. Its expected increment is therefore at least $2x_i\Delta_i+V-o(1)$. Dividing its full budget $M^2+LM$ by $\mathbb E N$ gives $\langle x\Delta\rangle=o(1)$.

**Near the top.** Fix $0<\beta<1$. Let a convex potential agree with $x^2+Lx$ through $a_M=\beta M+b+1$, and continue beyond it by the tangent line there. Its slope for $x\ge0$ is between $L$ and $2a_M+L$. On every paid round the conditional expected increment is at least $L\Delta_i$ by convexity and reflection. On rounds with $x_i\le\beta M$ this lower bound is already at least $V$ if $\Delta_i\ge V/L$. Otherwise $c_i\le b+V/L\le b+1$, so the entire step lies in the quadratic portion and the lower bound $V-o(1)$ applies again. The potential budget is at most $(2a_M+L)M$. Consequently

```math
 \limsup_{M\to\infty}\langle{\bf1}_{x\le\beta M}\rangle\le2\beta .
```

The reserve balance gives $\langle\Delta\rangle\le M/\mathbb E N=(V+o(1))/M$. Split the average of $\sqrt\Delta$ at $\beta M$ and use Cauchy–Schwarz on each part. This gives

```math
 \sqrt M\,\langle\sqrt\Delta\rangle
 \le\sqrt{(V+o(1))\langle{\bf1}_{x\le\beta M}\rangle}
       +\sqrt{\langle x\Delta\rangle/\beta}.
```

First take the upper limit at fixed $\beta$ and then let $\beta$ go to zero. This proves the boxed statement.

Combining with the single-apparatus theorem in [Persistence](Persistence.md), for every fixed constant $c_1$,

$$
 \langle d_{c_1\sqrt M}\rangle\longrightarrow0.
$$

Thus the best leading lifetime forces agreement on the entire scale $\sqrt M$ in the effort average. The statement concerns unconditional experiments on new instances of the selected designs, including the probability of failure.

**Sharp boundary.** Given any positive function $g_M\to\infty$, choose the pair in section 1 at $\epsilon=a_0/(M g_M^2)$ for a fixed sufficiently large $a_0>0$. Then $z=M\epsilon\to0$. Both policies have the best leading lifetime by section 4. By section 3 the perfectly discriminating experiment fits within $g_M\sqrt M$ for all sufficiently large $M$ when $a_0$ exceeds the square of its limiting duration constant. At least one policy then has distance at least $1/2$ from the efficient comparison for that test. The policy uses one device type throughout, so this discrepancy persists in its paid-attempt average. No uniformly diverging multiplier can be added to the guarantee.

## 6. What independent batches reveal

With the matched pair no number of independent runs of the stated service observations separates the two devices. Comparing either device to the **exact optimizer** is a different question. Suppose $z=M\epsilon$ is bounded and $B$ independent runs are observed from full reserves to shutdown. For the fixed policies above, the threshold for this latter discrimination is $B M^2\epsilon^2$.

* If $BM^2\epsilon^2\to0$, the total variation of the complete service logs tends to zero. The relative entropy from a near-optimal log law to the optimal law equals $`B\,\mathbb E_\epsilon N`$ times the one-round Bernoulli relative entropy. Both policies pay $c$ and stop by the same rule, so log likelihoods add until stopping. Conditional expectation gives the identity since the one-step log ratios are bounded. The one-round entropy is $O(\epsilon^2)$ by Taylor expansion at $`p_*`$. To see why this controls variation, group the log probabilities into any event and its complement. Convexity of $u\log u$ bounds their Bernoulli relative entropy by the original one. Its second derivative in the first probability is at least four, so it bounds twice the squared event probability difference from below.
* If $BM^2\epsilon^2\to\infty$, a success-rate test has both errors tending to zero. Bounded $z$ implies $B\to\infty$. The full-store expected lifetime is of order $M^2$ uniformly under either law by section 4. Starting with less reserve cannot increase the expected number of rounds for these fixed policies, by coupling the outcomes. Summing conditional remaining lifetimes, including the current step, gives $\mathbb E[N(N+1)/2]\le(\mathbb E N)^2$. Thus with probability tending to one the total number of paid rounds is at least a fixed positive multiple of $BM^2$. Subtract the true success probability times the total number of paid rounds from the total successes. This centered sum has second moment at most $`B\,\mathbb E N`$ because distinct conditional increments are orthogonal. Chebyshev's inequality shows that the observed success fraction falls on the correct side of the midpoint between $`p_*`$ and $p_\epsilon$ with probability tending to one, since the gap is $\epsilon/b$.

For example, with $\epsilon=a_0/(M g_M^2)$ the complete service histories of even $o(g_M^4)$ independent starts are asymptotically indistinguishable from those of the optimizer. An intervention of duration $O(g_M\sqrt M)$ distinguishes the matched alternatives perfectly on a single retained specimen. This is a distinction between experiments of different kinds, with no claim of equal apparatus costs.

## 7. Reproduction and scope

The [script](drift.py) checks 144 matched pairs by dense evolution. It compares the bills, all uninterrupted streak probabilities, a short transverse reading and the deterministic six-wait discrimination. In the example $r=1/2,D=3,m=2,h=1$ the critical price is about $6.44654631$. At return deficit $10^{-6}$ the first-revival transverse contrast is about $0.001632$ and the perfect test takes about $11016.7$ service intervals. Large durations demand correspondingly careful phase calibration.

For the bank control we choose the same scaled units as [Pressure, section 8](Pressure.md), $c=3$, $b=4$ and $`p_*=3/4`$. For each $p=3/4-z/(4M)$ the expected remaining durations solve

$$
 T_i=1+pT_{\min(M,i+1)}+(1-p)T_{i-3},\quad T_0=T_1=T_2=0 .
$$

The script solves and checks these rational equations directly. At $z=1$ the normalized mean at $M=384$ is $0.2689468$ versus the limiting $0.2701257$. The finite bank recurrence is an independent probability check. The existence argument for the physical matched designs applies for sufficiently small shortfalls. [Full transcript](drift.txt)

All clocks, direct controls, resets, prices and independent supplies here are assumptions. The discrimination proof needs ideal coherent phase control. The experiments compare finite quantum models and their accounting rules. They do not establish that a particular environment selects the critical rebate, or that conclusions about this maintenance task extend to all physical observers.
