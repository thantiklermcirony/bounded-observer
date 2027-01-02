# When persistence predicts the interaction

**Daniel John Murray · Bounded Observer R584 · Main theorem on paper**  
[Physical and accounting assumptions](Pressure.md) · [How to compare adaptive experiments](Forecast.md) · [Lower bound](Drift.md) · [Checks](forecast.py) · [Results](forecast.txt)

One local action is rewarded in service. We ask about a *different* experiment that the controller has never attempted, possibly involving arbitrary coherent probes and feedback. Under a specified physical resource model there is an implication from the lifetime of the controller to the response of its equipment. Nobody is assumed to know how to optimize it.

## 1. Statement

Keep exactly the [service model](Pressure.md). We summarize its inputs so that the strength of the selection is clear.

* Each design has a finite hidden system with a fixed quantum generator, a faithful stationary state independent across a qubit contact, common port odds $`0<r<1`$ and no extractable work through $m\ge2$ pooled ports. A successful transfer at delay $T$ cannot repeat $D\ge2$ times on the same interior. This is an exact eligibility condition.
* The controller can select any eligible design after each history. It pays a quoted overhead $h>0$ plus the mean cost $C=\mu T$ in units $\hbar/T$ on each fresh independent attempt, then receives $b$ on success. The supplier handles fluctuations and renewal. Initial and maximum storage are $M$. Attempts stop when unaffordable or when the policy stops.
* The experiment we predict starts with another specimen of the chosen design, with its resting interior and independent laboratory. The common laboratory schedule, including any feedback, has duration at most $tT$ as in [Forecast](Forecast.md).

Let $\Gamma(\lambda)=\max(\lambda p-C)$ and let $e$ solve $\Gamma(e)=h$. These are computable from $r,D,m,h$. The comparison process is the **unique efficient tilted ladder** of [Pressure, sections 3–5](Pressure.md), with parameters $`y_*,a_*`$ at $\lambda=e$. Its hidden levels have probabilities proportional to $r^j$. In time units $T$, the endpoints have energies $`0,(mD-1)y_*`$. On each pair $|1,j-1\rangle,|0,j\rangle$ take

```math
 H_{*,j}=y_*\left[(mj-1)I+
 \begin{pmatrix}
 a_*&\sqrt{a_*(1-a_*)}\\
 \sqrt{a_*(1-a_*)}&1-a_*
 \end{pmatrix}\right].
```

Write $d_t(i)$ for the supremum of trace distances of retained outputs of the comparison process and design $i$, over the stated tests. Classical record laws are included. Suppose $N$ is the number of paid attempts and $\mathbb E N>0$. The effort average below weights every paid attempt equally across independent restarts. It is a ratio of expectations.

```math
 \boxed{
 \frac{\mathbb E\sum_{j=1}^{N}d_t(i_j)}{\mathbb E N}
 \ \le\ \min\{1,\ L(1+t)
 \sqrt{M/\mathbb E N+K(b-e)_+}\},\qquad
 K=\frac{1-r^{D-1}}{1-r^D}.}
```

The finite constant $L$ depends only on $r,D,m,h$. In particular it is independent of the hidden dimensions, feedback policy, laboratory memory and number of interventions. This is an order bound. We have not optimized or calibrated $L$ for experimental use. The simpler repeated-load statistic has an explicit finite bound in Pressure.

**At break-even**, superlinear expected lifetime in storage forces convergence of the average response at every fixed duration. For lifetimes of order $M^2$, this holds uniformly for $t=o(\sqrt M)$. The upper estimate comes from the next sections. [Drift](Drift.md) tests the duration dependence. This conclusion concerns the chosen designs, averaged over paid attempts. An individual startup choice can be wrong every time. A small collection of unusually long-lived runs can dominate a ratio of expectations.

## 2. First reduce lifetime to a single apparatus

For an arbitrary fixed $\lambda$ strictly above onset, put $\epsilon=\Gamma(\lambda)-(\lambda p-C)$. We prove

$$
 d_t\le L_\lambda(1+t)\sqrt\epsilon
$$

relative to the tilted ladder at that price. At $\lambda=e$ the loss is $h+C-ep$. The bank cannot fund a total expected net expenditure above $M$, even allowing storage spill. Conditional success has probability $p\le K$. Thus

```math
 \mathbb E\sum_{j\le N}\epsilon_j\le M+K(b-e)_+\mathbb E N.
```

Cauchy–Schwarz under the measure counting paid attempts proves section 1 from the single-apparatus statement. Finiteness of the mean stopping time follows from a uniform chance of exhausting the bank in a long enough streak of failures. Nothing here requires that a policy maximize its own expected lifetime.

## 3. The exposing functional controls an entire spectrum

Use the visible blocks, total probability labels, lower and upper energies $l_t,h_t$, and weighted trace $\tau$ of [Energy](Energy.md). Set $T=1$ in the generator. In this proof $u$ denotes the greatest **width** $h_t-l_t$, as in Pressure. Put $d=1+r$, $A=m-1$ and $f(y)=\sin^2(y/2)$. Let $B=\langle0|e^{-iH}|1\rangle$. Take all nonzero singular input and output pairs, with squared singular values $z_i$ and weights $\alpha_i$ equal to the occupied input weights in $\tau$. Write $X,Y$ for their support projections. By nilpotence and the [weighted rank argument](Pressure.md), $k=\tau(X)=\tau(Y)\le K$.

For a spectral distribution $P$ on $[0,u]$, set

```math
 M_P=\int e^{-ix}dP,\qquad
 F(P)=\lambda(1-|M_P|^2)-d\int x\,dP,\quad
 \phi(u)=\max_{P}F(P).
```

By the scalar argument in Pressure, $\phi(u)$ is the largest $4\lambda a(1-a)f(y)-dya$ for $0\le y\le\min(u,\pi)$, $0\le a\le1/2$. The function $K\phi(u)-Au$ has its unique maximum $\Gamma(\lambda)>0$ at $`u=y_*\in(0,\pi)`$. Near it the inner maximum uses $y=u$. To check this, the two-point objective maximized over $a$ has derivative $A/K>0$ at $`y_*`$. Its value there strictly exceeds any earlier value, since the latter would have required paying a smaller width cost. Compactness away from that neighborhood gives the claim. Its tilted probability parameter there is

$$
 a(u)=\frac12\left(1-\frac{du}{4\lambda f(u)}\right).
$$

The maximum after the width cost has strictly negative second derivative at $`y_*`$. Indeed in [Pressure, section 4](Pressure.md) its first derivative is a strictly positive smooth factor times the difference between a strictly decreasing function $y\cot(y/2)$ with negative derivative and an increasing smooth function. The maximum is isolated on the full half-line since $\phi$ is bounded. It follows that $`|u-y_*|=O(\sqrt\epsilon)`$ because $\Gamma(\lambda)-[K\phi(u)-Au]\le\epsilon$. We work for sufficiently small $\epsilon$ below. The conclusion for larger losses follows by increasing the constant, using $d_t\le1$.

Define $P_u=(1-a(u))\delta_0+a(u)\delta_u$, $M_u=M_{P_u}$ and

```math
 G_u(x)=d x+2\lambda\,\mathrm{Re}(\overline{M_u} e^{-ix}).
```

First variation and the quadratic identity give

```math
 \phi(u)-F(P)=\lambda|M_P-M_u|^2+
 \int [G_u(x)-G_u(0)]dP,\quad
 G_u(x)-G_u(0)\ge c\,\min(x,u-x).
```

Here $c>0$ is uniform near $`y_*`$. Both endpoints are minima. The derivative at $u$ is strictly negative since moving the upper atom has envelope derivative $`-a(u)G'_u(u)`$, equal to $A/K$ at $`y_*`$. The derivative at zero is $d+2\lambda a(u)\sin u>0$. The derivative is a constant plus a sinusoid, with only one change from positive to negative in the interval and no return to positive there. Thus the open interval has strict inequality. Compactness and the endpoint derivatives give the uniform linear lower bound.

For each active pair take the input spectral distribution of $H-l_t$ and the output spectral distribution of $h_t-H$ at their common total label. For either distribution, $1-|M_P|^2-z_i\ge0$ by the squared norm of the part of the appropriate return vector orthogonal to the original vector in the same port sector. The reverse experiment for the output uses the adjoint evolution. The total loss splits into nonnegative terms:

* the scalar maximum deficit just bounded and $(K-k)\phi(u)$,
* the average excess of the intervening gaps over $Au$ and the inactive distances to the appropriate endpoints, with empty weights multiplied by $r$,
* for each pair, the two quantities $\phi(u)-F(P)+\lambda(1-|M_P|^2-z_i)$ with weights $\alpha_i/d$ and $r\alpha_i/d$.

This is an identity by expansion of the loading cost as in Pressure. In particular $K-k=O(\epsilon)$, and the weighted mean squared error of the active same-port return vectors from $M_u$ times their respective basis vectors is $O(\epsilon)$ after removal of the appropriate endpoint phase. Also, for $`z_*=4a_*(1-a_*) f(y_*)>0`$,

```math
 \sum_i\alpha_i(\sqrt{z_i}-\sqrt{z_*})^2=O(\epsilon).
```

Indeed $z_i$ differs from $1-|M_u|^2$ by at most $2|M_P-M_u|+1-|M_P|^2-z_i$. The last summand is in $[0,1]$. Smoothness in $u$ and division by $`\sqrt{z_*}`$ give the displayed estimate.

## 4. Recover the moving pairs, including their phases

On each total label write $w_t=h_t-l_t\le u$ and $A_t=H-l_t$. The scalar estimate gives

```math
 \tau(\min(A_t,w_t-A_t))=O(\epsilon),\qquad
 \tau(X|w_t-y_*|)=O(\sqrt\epsilon).
```

For the first assertion, on the active occupied sector use the distance to the nearer endpoint of $[0,u]$, which is at least that for $[0,w_t]$ on the spectrum. Use the reflected variable on the active empty sector, and use the inactive mean distances elsewhere. For the second, the weighted mass with $`z_i<z_*/2`$ is $O(\epsilon)$ by the squared error above. On the rest, the input mean is at least $`z_*/4`$ since $`z_i\le2(1-\mathrm{Re}\,M_P)\le2\int x\,dP`$. Also $\min(x,u-x)\ge x(u-w_t)/u$ for $x\in[0,w_t]$. This controls the active weighted sum of $u-w_t$ by $O(\epsilon)$. Finally $`|u-y_*|=O(\sqrt\epsilon)`$. Similarly the weighted absolute gap errors relative to $`Ay_*`$ are $O(\sqrt\epsilon)$.

Let $z(w)=w/(1-e^{-iw})$ continued at zero as in [Energy](Energy.md). Define the hidden partial isometry $V$ by taking the polar part of

```math
 -\frac{z(y_*)}{|z(y_*)|}\,e^{il_t} B
```

on each singular block. Thus $V^\dagger V=X$ and $V V^\dagger=Y$ in the hidden identifications. Put $`\beta=y_*\sqrt{a_*(1-a_*)}=|z(y_*)|\sqrt{z_*}`$. Define a comparison generator $H_0$ with occupied diagonal $`l_t+y_* a_*X`$, empty diagonal $`h_t-y_* a_*Y`$ and block from occupied to empty $\beta V$. Then

```math
 \|(H-H_0)(I_2\otimes\sigma)\|_1=O(\sqrt\epsilon).
```

To verify it, apply the chord identity from Energy to $A_t$ and its reflection. The aggregate trace-norm residual is $O(\epsilon)$. On active occupied columns the return operator of $e^{-iA_t}$ compressed to the occupied sector differs from $M_u X$ on those columns by $O(\sqrt\epsilon)$ in weighted trace norm. This is Cauchy–Schwarz applied to the weighted sum of squared column errors in section 3. Replace $z(w_t)$ by $`z(y_*)`$ using smoothness on $[0,\pi]$ and the active width estimate. Then $`z(y_*)(1-M_{y_*})=y_*a_*`$. Use adjunction for the active row and positivity on the remaining inactive square. The reflected argument treats the empty diagonal. In the off-diagonal block the weighted singular error gives exactly $\beta V$ up to $O(\sqrt\epsilon)$. The constants use only fixed prices and model parameters. As in Energy the weighted norm dominates the one displayed here.

## 5. Why no assumption about the hidden dimension is needed

Taking polar parts need not preserve nilpotence. We must still show that $V$ behaves like a truncated shift on the state that is actually supplied.

Let $S$ be the phased operator in section 4 before taking its polar part, divided by $`\sqrt{z_*}`$. It satisfies $S^D=0$ since the label phases along any length-$`D`$ path are fixed by its initial label. We have $`\|S\|\le1/\sqrt{z_*}`$ and $`\|(V-S)\sqrt\sigma\|_2=O(\sqrt\epsilon)`$ in Hilbert–Schmidt norm. The latter is the singular error of section 3 divided by $`\sqrt{z_*}`$. Also $\sigma S=rS\sigma$, and the same relation holds for $V$. Telescoping $V^D-S^D$ gives

```math
 \|V^D\sqrt\sigma\|_2
 \le \|(V-S)\sqrt\sigma\|_2
 \sum_{i=0}^{D-1}(r^{-1/2}/\sqrt{z_*})^i
 = O(\sqrt\epsilon).
```

Here $S^i\sqrt\sigma=r^{-i/2}\sqrt\sigma S^i$. Thus the **auxiliary contraction** $V$ has tail $e_V=O(\epsilon)$ and cap deficit $K-k=O(\epsilon)$. This is the point at which a rank statement becomes a prediction for coherent experiments.

Apply [Forecast, sections 1–3](Forecast.md) with contraction $V$ in place of $C$, loss $I-X$, and $J_j=(V^\dagger)^j$. The argument there from the deficits through the endpoint estimates uses only contractivity and the weight-shift relation. Its quantity $\eta_V$ is $O(\epsilon)$ by the preceding paragraph. In the energy comparison replace the gap target by $`Ay_*`$, the width by $`y_*`$, the active diagonal increment by $`y_*a_*`$, the coupling by $\beta$, and the energy offset by $`l_{z+1}-(mD-1)y_*`$. All widths remain bounded because $`u\to y_*`$. Section 4 supplies the three required weighted trace-norm and scalar bounds of order $\sqrt\epsilon$. Consequently each weighted comparison column has error $O(\sqrt\epsilon)$, while embedding and final normalization cost $O(\epsilon)$. The same evolution comparison, commuting the laboratory past the embedding, gives the stronger local estimate

$$
 d_t\le C_\lambda(\epsilon+t\sqrt\epsilon)
$$

for small losses. This proves section 2. At zero loss all local future experiments agree even though arbitrary silent degrees of freedom remain possible.

## 6. Physical interpretation

The implication has two distinct sources. A budget constraint limits how often the controller can afford an inefficient choice. Within the eligible quantum class, near efficiency constrains how the chosen equipment would respond to other interventions. Both are needed. The lifetime argument by itself does not select a Hamiltonian.

The theorem starts with a particularly informative environment. It grants independent renewal and pays for a precisely defined transfer. It also assumes a strict cutoff, calibrated time, quantum dynamics, and a particular absence of work. At finite price the selected interaction differs from the maximum-probability one. Changing the resource accounting can change the selection. There is no derivation here of those prices, the origin of life, experience, a preferred matter sector or a universal spacetime law. The [correlation witness](Waiting.md) and [instability example](Limits.md) identify one way the laboratory assumptions could fail.
