[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R114/Alias/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Four exact matches and a fifth that separates the models

[R114](../README.md) · [General theorem](../Finite/README.md) · [Launch equations](../Replay/README.md) · [Split clocks](../History/README.md) · [Interval code](../../../../papers/observation-2026-12-24/Inside-R114/Alias/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R114/Alias/results.txt)

**Two one-frequency models with couplings near 1 and 7.18 agree exactly at four prescribed early thresholds.** At the fifth the cumulative readings differ by about $8.44524\cdot10^{-41}$ in model units. The nonzero difference is small enough that the readout matters as much as the identification theorem.

This is a computer-assisted existence proof for one pair of preparations. A numerical fit supplied a trial point. A separate interval calculation proves that a root of the full equations exists near it and bounds the fifth reading there. The calculation supplies no universal threshold scale for other models.

## 1. Which readings match?

Write $s=\log(V/6)$, $\theta=ds/dt$ and $W=23/200$. Use the first five density marks $w_i=i\cdot10^{-6}$. The complete material includes the remainder to $W$ and the other original clock. Our observations are restricted to the indicated early registers. Put $H(0)=0$ and

$$
 H(w)=\int_0^w (w-s)^2\frac{ds}{\theta(s)},\qquad
 Q_i=\frac{H(w_i)-H(w_{i-1})}{W^2}.
$$

Here $Q_i$ is an incremental phase in cycles. Each model has one nonzero wave number on the same torus. Its squared launch velocity is fixed by the constraint

$$
 K_0=3\left[\frac{247}{9000}+\frac43\left(\frac{607}{1920}+\frac1{12}\right)\xi-P_0^2\right].
$$

| Input | A, exact | B, rounded for display |
|---|---:|---:|
| Wave number $k$ | 21 | 20 |
| Initial expansion shift $\xi$ | 0 | $-4.72628073433\cdot10^{-25}$ |
| Active fraction $\lambda$ | $1/2$ | $0.49999999999963808$ |
| Scalar velocity $P_0$ | $3/20$ | $0.1500000024680988$ |
| Coupling $\eta$ | 1 | $7.17666349459010$ |

The exact B parameters lie in a cube of coordinate radius $10^{-49}$ around the rational centre in **check.py**. Rounding the table values would generally destroy the equalities. Both preparations have $K_0>0.013$, $k^2K_0>5$, $P_0>0.149$ and $\lambda>1/4$.

| Mark | Cumulative $H_A$, rounded | $H_B-H_A$ at the certified point |
|---|---:|---:|
| 1 | $6.903993\cdot10^{-19}$ | 0 |
| 2 | $5.523195\cdot10^{-18}$ | 0 |
| 3 | $1.864079\cdot10^{-17}$ | 0 |
| 4 | $4.418557\cdot10^{-17}$ | 0 |
| 5 | $8.629996\cdot10^{-17}$ | $(8.445238615489\ldots)\cdot10^{-41}$ |

The first four $Q_i$ also coincide, and the fifth phase gap $\Delta=Q_{5,B}-Q_{5,A}$ lies in

$$
 [6385813697912,6385813697913]\cdot10^{-51}.
$$

An instantaneous wave measurement or an independent measurement of the material composition would ask a different question.

## 2. From a numerical fit to a root certificate

Start with equal $\xi,\lambda,P_0$. Matching the fourth launch coefficient requires

$$
 (F_0+\eta_B P_0^2/4)20^2=(F_0+P_0^2/4)21^2,\qquad F_0=1/3 .
$$

This gives $\eta_B\approx7.176574074$. A high-precision Newton fit then varied all four B parameters using series through degree 24 in the density coordinate. Those iterations locate the trial centre only. All checks below use integers and rational arithmetic.

Define $L(w)=H(w)/w^3$ and let $f_i(x)=L_B(w_i;x)-L_A(w_i)$ for $x=(\xi,\lambda,P_0,\eta)$ and $1\le i\le4$. The symbol $L$ here lacks the factor of three used for interpolation in History. We need uniform error bounds on the residual and Jacobian of the true functions.

**Analytic domain.** Around each trial input take a complex parameter polydisk of radius $\rho=10^{-5}$ in each coordinate. Use the complex density disk $|s|\le R=10^{-3}$. Follow the [launch evolution](../History/README.md) with the following choices.

* Evolve $a^{-2},b^{-2},1/V,F,m=(1+D_{\rm w})P$ within radii $0.02$ of their launch values, the three expansion rates within $0.01$, and the normalized wave $(X,Y)=(k x_{\rm wave}/v,\dot x_{\rm wave}/v)$ within $0.30$ of $(0,1)$. Here $v$ is the launch velocity.
* Use $G=b^{-2}K_0 X^2$, $K=K_0Y^2$, $D_{\rm w}=\eta a^{-2}G$, $P=m/(1+D_{\rm w})$. All derivatives in proper time are divided by $\theta$ to give derivatives in $s$. The expansion forcing from the material is $\kappa(u+u_s)/(2V)$. The split leaves it equal to the two-quadratic expression throughout this real interval, so that polynomial supplies the analytic continuation.
* On these boxes $|\theta|>0.45$, $|F|>0.313$, $|D_{\rm w}|<0.002$, $|P|<0.18$, $|K_0|<0.016$. The function **analytic** checks that $R$ times the absolute bound on each right-hand side is strictly smaller than its corresponding radius. Picard iteration along radial segments stays inside the boxes. Bounded derivatives of the vector field give uniform convergence by the factorial bound on successive differences. The solutions are jointly analytic in density and parameters.

Therefore $|L(w)|\le1/(3\cdot0.45)<1$ by substituting $s=w y$ in the integral. If $1/\theta=\sum r_j s^j$, the coefficient of $w^j$ in $L$ is $2r_j/[(j+1)(j+2)(j+3)]$. The code propagates the series through degree 40 using outward-rounded intervals with common denominator $10^{139}$. The absolute discarded tail for each reading is at most $(w/R)^{41}/(1-w/R)$ by Cauchy's coefficient bound. Both the numerator and the powers of $w$ are retained in the final conversion to $H$.

**Jacobian.** At the rational B centre $c$ take centred differences of each coordinate with step $h=10^{-30}$. The A term cancels exactly. Cauchy's bound on the parameter disk gives error at most

$$
 \frac{(h/\rho)^2}{\rho(1-(h/\rho)^2)}
$$

per partial derivative in addition to the enclosed evaluation errors. Throughout the real cube of radius $r=10^{-49}$ about $c$, a polydisk of radius $\rho/2$ remains available. Each second partial has magnitude at most $8/\rho^2$. Inflate the Jacobian entries by an additional $32r/\rho^2$ for variation across four coordinates.

**Contraction.** Invert the midpoint of the first four interval rows by exact rational elimination, giving a fixed nonsingular matrix $C$. The transcript gives the following looser bounds in the vector sup norm and its induced matrix norm,

```math
 \sup_{\|x-c\|_\infty\le r}\|I-C Df(x)\|_\infty<7\cdot10^{-17},
 \qquad \|C f(c)\|_\infty<6\cdot10^{-79}.
```

Thus $x\mapsto x-Cf(x)$ is a contraction mapping the closed cube into itself. Its unique fixed point there has **exactly** $f=0$. For the fifth row the code bounds the change from the centre by $r$ times its enclosed derivative row norm. That gives the strictly positive gap above. This proof uses the actual early marks, independently of the unspecified small interval in the general theorem.

## 3. How large a clock can tell this pair apart?

Consider a **binary decision between these two calibrated histories**. Use one element, the first five registers only and identical preparations. Assume the [clock Hamiltonians](../../Inside-R113/Material/README.md) with level numbers $m=0,\ldots,D-1$. The only relative phase operation between the two output states acts on the fifth register, by $\exp(-2\pi i m\Delta)$.

**Lower bound.** If both decision errors were at most $p=10^{-8}$, the overlap of the two pure states would be at most $2\sqrt p$. This follows by splitting the inner product with the decision effect and its complement and applying Cauchy–Schwarz. Purification includes any fixed auxiliary state. Removing a common phase centres the ladder, so each relative multiplier lies within $\pi(D-1)\Delta$ of one by $|e^{ix}-1|\le |x|$. For $D\le2^{125}$ this distance is less than $0.854$. The overlap would exceed $0.146$, contradicting the required bound.

**Sufficiency at $D=2^{126}$.** Put total probability $a=0.880715480001$ equally on the two endpoint levels and distribute the remaining probability equally on the middle two. Take positive real initial amplitudes. This symmetric packet has the required mean $(D-1)/2$. Use symmetric packets on the other clocks and the material normalization corresponding to this $D$. Project the fifth register onto that same packet shifted by the fixed reference

```math
 Q_* =3184452937433823384007113698206481073502\cdot10^{-54}.
```

Assign a match to A. The interval code bounds the A error by $`[\pi(D-1)|Q_{5,A}-Q_*|]^2`$. For B put $`d=Q_{5,B}-Q_*`$. The error equals

$$
 \big[a\cos(\pi(D-1)d)+(1-a)\cos(\pi d)\big]^2.
$$

The rational trigonometric bounds in **two_hypotheses** put both errors below $10^{-20}$. The power of two for the full consecutive ladder is therefore sharp in this binary setting. Only four levels have nonzero amplitude. The conclusion concerns spectral span under the specified spacing, with no lower bound of 126 occupied qubits for an arbitrary sparse device.

The cost includes extreme energy gaps and an exceptionally fine phase reference. Under the [continuum scaling](../../Inside-R113/Material/Resources.md), $\chi=10^{60}$ allows a mean count above $10^{11}$ active elements in an initial ball of proper radius $0.10L_{\rm phys}$ for either preparation, where $L_{\rm phys}$ is the model length unit. This assumes the corresponding rescaling of the physical material and a ball that fits the torus. The decision calculation supplies no microscopic construction, preparation error budget, gravitational fluctuation bound or robust implementation of the projector. It does not solve general estimation of unknown parameters.

## Replay

Run **python -B check.py** with standard Python. The code treats the proposed centre and phase reference as explicit rationals, encloses the evolution, verifies the contraction and tests the decision inequalities. It needs no numerical search or external inputs. This is a mathematical interval certificate implemented in Python, open to independent checking.
