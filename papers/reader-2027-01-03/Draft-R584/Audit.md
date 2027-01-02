# Testing a forecast without assuming that a rare event is impossible

**Daniel John Murray · Bounded Observer R584 · Prospective experiment and conditional bounds**  
[Main implication](Persistence.md) · [Why the fee works](Clipping.md) · [Supporting Lean inequalities](Audit.lean) · [Axiom log](Audit-log.txt) · [Calculation](audit.py) · [Output](audit.txt)

A machine attempts a transfer. We know what the first attempt costs and whether the switch emptied. We can retain a test specimen, reload it and see what happens next. The question is whether **the lifetime of the whole operation can predict a held-out experiment**, even when a controller has chosen the equipment using a strategy we do not know.

## 1. The change in the experiment

Retain the stationary product at the qubit, fixed dynamics, common odds and pooled-port work assumption from [Pressure](Pressure.md). Drop the requirement that $D$ successes cannot occur. Give the supplier a fixed price for handling each assembly and its audit. At the start of each round it provides a fresh interior. Pay $c=h+C$ covering its quoted overhead and the first mean loading increment. Write $X_1$ for first success. Pay a rebate $b X_1$. After each success privately reload until the first failure or $D$ successes. Charge $H_{\rm fee} X_D$ where $X_D$ records the latter event. Thus $X_D\le X_1$.

There is no free supply of energy in this model. The fixed overhead must cover the test, resets, renewal, timing, record processing and any other fixed charges. The supplier absorbs variable implementation costs and work fluctuations. The external source of the rebate and the recipient of the fee are distinct from the finite reserve. Account for elapsed time in attempts, each of which can reserve the full duration $DT$. Require $R\ge c+H_{\rm fee}$ before a round, so even the largest debit is funded. Set

$$
 R'=\min(M,R-c+bX_1-H_{\rm fee}X_D).
$$

Start at $R=M$. The policy can choose any affordable design given its past. It can stop. The assumptions do not imply that the contract can be implemented for the stated laboratory prices. In particular, costs that rise with interior size or vary with design need another derivation.

## 2. From survival to a new experiment

Let $e$ be the hard-cutoff break-even rebate solving $\Gamma(e)=h$. Use a fee with a strict margin as in [Clipping](Clipping.md). For design $i$ the conditional mean deficit at this rebate is

$$
 \epsilon_i=c_i-e p_i+H_{\rm fee}s_{D,i}\ge0 .
$$

The efficient tilted ladder pays zero penalty and attains equality. The only exact optimizers have its accessible dynamics up to the freedoms in [Pressure](Pressure.md). Each round now earns no more than its bill at break-even, including its expected fee. This conclusion has no eligibility cutoff.

For $n$ paid rounds or stopping, whichever comes first, expected total deficit is at most $`M+(b-e)_+\mathbb E\min(n,N)`$, where $N$ is actual lifetime. This follows by summing the reserve balance and dropping spill. At $b=e$ the expectation of $N$ is finite for each $M$. To see this, use the start-of-round deficit $x=M-R$ and the function $x^2+Lx$ of [Pressure, section 5](Pressure.md), with $L\ge e$. The draw $Y=c-e X_1+H_{\rm fee}X_D$ is at least $-e$. Reflection at zero only increases this function on a step which would cross zero. Its conditional drift is at least $L\epsilon+\mathbb E[Y^2]$. This is bounded away from zero uniformly over designs. Any sequence with $\epsilon\to0$ has $s_D\to0$, $`p\to p_*`$ by the response estimate at one wait, and $`c\to ep_*`$. Hence $`\mathbb E[Y^2]\to e^2p_*(1-p_*)>0`$. The bounded potential controls all truncated expected lifetimes, and taking $L=\sqrt M$ for large $M$ recovers the upper leading constant. The efficient fixed choice reaches the same leading coefficient as before. Its escrow requirement changes the stopping deficit by only a constant.

Consequently at critical reimbursement the greatest expected number of attempts is asymptotic to $`M^2/[e^2p_*(1-p_*)]`$. **Any** policy with $\mathbb E N$ growing faster than $M$ has vanishing mean deficit across paid attempts. The comparison of [Persistence](Persistence.md) carries over by the strong-pair proof in Clipping. The effort-averaged discrepancy in any later experiment of fixed duration goes to zero. For lifetimes of order $M^2$ the guarantee extends to times $o(\sqrt M)$.

This includes later coherent experiments on a fresh instance of a design. They need not have been considered in choosing that design. An individual rare decision can behave quite differently. A list restricted to the machines that happened to survive until a chosen date can give a different result.

## 3. A certificate from one actual run

For a paid round write $Z_i=bX_{1,i}-H_{\rm fee}X_{D,i}$. Its conditional range has length at most $L_0=\max(b,H_{\rm fee})$ since $X_D\le X_1$. Let $\alpha\in(0,1)$. With probability at least $1-\alpha$, for **every completed prefix of length $n$**,

```math
 \boxed{\overline\epsilon_n\le
 \frac{M}{n}+(b-e)_+ +
 L_0\sqrt{\frac{\log(n(n+1)/\alpha)}{2n}}.}
```

The pathwise reserve balance bounds summed deficits by $`M+n(b-e)_+`$ plus the sum of $Z_i-\mathbb E[Z_i\mid\mathrm{past,design}]$. Set these centered differences to zero after stopping. For completeness, the conditional log moment generating function of a centered random variable in an interval of length $L_0$ has second derivative at most $L_0^2/4$. It is the variance of an exponentially reweighted variable in the same interval, bounded by its squared distance about the midpoint. Integrating twice yields the conditional exponential bound $\exp(\theta^2 L_0^2/8)$. Multiplying conditionally and minimizing the exponential tail bound gives $\exp(-2n t^2/L_0^2)$ for a positive mean deviation $t$. Allocate error $\alpha/[n(n+1)]$ to each prefix. These allocations sum to $\alpha$.

This is a simultaneous statement before seeing the outcome. It does **not** assert the same confidence conditional on a rare survival event. If $n$ is fixed before collection and there is only one analysis, replace the logarithm by $\log(1/\alpha)$. The measured reserve change and known spill can tighten the bound when available.

## 4. A numerical prediction with an explicit error allowance

Take $r=1/2,D=3,m=2,h=1,H_{\rm fee}=4,b=e$. The two-dimensional optimization in Pressure gives

| Parameter | Approximate value |
|---|---:|
| Critical rebate $e$ | 6.44654631 |
| First success $`p_*`$ | 0.75968012 |
| Two consecutive successes $`s_{2,*}`$ | 0.44886636 |
| Three consecutive successes $`s_{3,*}`$ | 0 |

These are probabilities of uninterrupted runs on a single specimen. The second is different from the square of the first because the interior has changed. The test of the second probability can be reserved for independent replicas. The bank need log only the first success and the charge for the third. For an actual blinded comparison the supplier must not leak the held-out intermediate results or change the choice policy in response to them.

Here is an explicit bound on the second probability. In this paragraph write $K=6/7$, $`t=p_*/K`$, and use $X,k,\delta$ of the clipping proof. For $`0<\xi<e-\lambda_0`$ define

```math
 H_\xi=\max_{\pm}[\Gamma(e\pm\xi)-\Gamma(e)\mp \xi p_*],\qquad
 Z_0=28\epsilon+\frac{\epsilon+H_\xi}{K\xi}.
```

Then any such instrument has

```math
 |s_2-s_{2,*}|\le
 232\,t^2\epsilon + (7 Z_0+3.45\epsilon)/t .
```

To verify the constants, use [Clipping, sections 3–5](Clipping.md). At widths above 1.8 the fee margin exceeds 0.29, $\widehat\phi\ge3.26$, $\delta>0.50$ and $e>3.6$ by the analytic onset formula ($\sin^2(y/2)\le y/2$). Thus $s_3\le3.45\epsilon$, $p_{\rm weak}\le28\epsilon$ and $|k-K|\le58\epsilon$ by the identity for $L$ in that proof. In particular the upward error is at most $3.45\epsilon/(7\cdot0.5^3)$ and the downward one at most $56\epsilon+\epsilon/3.26$.

For each strong singular pair use the two price perturbations of [Pressure, section 6](Pressure.md). They give
$\xi|z_i-t|\le (1+Au)/K-e z_i+X_i+rY_i+H_\xi/K$.
Summing, the excess apart from $k H_\xi/K$ is at most $\epsilon/K$. Indeed it consists of $E_1+k(\widehat\phi-\phi)+(k/K)(1+Au-K\widehat\phi)$, with each unscaled term in the nonnegative loss identity. The weak contribution gives $`\mathrm{tr}\,\sigma|B^\dagger B-tX|\le Z_0`$. The lower recurrence $s_{j+1}\ge t s_j-t^{j+1}r^{-j}(1-k)-A_{j+1}Z_0$ proved in Pressure uses only this trace estimate and the projection. Apply it twice from $s_0=1$ for a lower bound on $s_2$, and once at $j=2$ for an upper bound from $s_3$. Use $1-3(1-K)=4(1-K)=4/7$. At widths at most 1.8 the deficit itself exceeds 0.076, making the claimed error bound trivial.

The expression is affine in $\epsilon$ at fixed $\xi$, so the same allowance holds for mean predictions from a prefix or the effort distribution using the corresponding **mean** deficit. At a mean deficit of $10^{-4}$ and $\xi=0.1$, the numerical bound is about 0.0647. At $10^{-6}$ and $\xi=0.01$ it is about 0.00279. This uses an extremely small deficit. The [worked examples](audit.txt) include the number of trials needed for the conservative single-run guarantee. These limits and the sampling cost of subsequent validation both matter. Choosing a mathematical bound after the fact does not grant permission to choose a new test on the same outcomes without accounting for selection.

## 5. What could fail

The setup still requires justified independence at renewal, a trusted price model, stationarity, arbitrary pooled control in defining the work condition, and valid readout of the events. The [first-failure test](Waiting.md) can reject some violations of those conditions. The [rare correlated example](Limits.md) shows why small unmeasured errors can be consequential. None of these arguments certify the assumptions by observing a long run alone.
