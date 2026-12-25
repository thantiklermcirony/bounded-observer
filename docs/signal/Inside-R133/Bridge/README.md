[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Bridge/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Reconstruct the shape of a kinetic law from two clocks

**Daniel John Murray · Bounded Observer R133 · Conditional inverse result**

[Clock dynamics](../Clock/README.md) · [Record comparison](../Swap/README.md) · [Hidden periodic correction](Alias.md) · [Lean](../../../../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge-log.txt) · [Computation](../../../../papers/signal-2026-12-25/Inside-R133/Bridge/check.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R133/Bridge/check.txt)

The observer can change a radiation control but need not know the spacing of the settings. The amount transferred between the two source types can also be unknown. The proposal is to use two derivatives of one clock against another as the coordinates of a graph. That graph determines a kinetic law up to the origin and unit of each axis, with no power family assumed.

## What has to be physically true

Use the [two-fluid model](../Clock/README.md) at a reproducible scale $a=s$. There is an expanding regular branch, a twice continuously differentiable kinetic function $K(a,p)$ and a fixed background independent of the radiation setting $q$. At each setting there are two preparations differing by one fixed nonzero transfer $\lambda=f-g$ between a radiation-like target and a dust-like supply. Their contributions coincide in sum at the crossing, with **different slopes** in scale. Assume the same units for both clock readings across runs. The readings are radiation time $R$ and rescaled dust time $Y$. Primes on $Y$ denote differentiation with respect to $R$.

At the crossing put $w=-sp$ and $k(w)=K(s,-w/s)$. Let $C$ be the common background plus matched contribution. Define the two observables

```math
v=Y'',\qquad J=-\big(Y'''_f-Y'''_g\big).
```

The Hamilton equations in the companion paper give

$$
q+C=k(w),\qquad v=k'(w),\qquad J=\lambda k''(w).
$$

The first derivative $Y'=1$ fixes the landmark in the stipulated units. The second derivative is common to the two runs. The third is the first one to distinguish the split. The minus sign in $J$ fixes its orientation.

## Inverse theorem

On any connected interval with $v>0$ and $J\ne0$, the inverse function theorem makes $v$ a valid parameter. The observer needs the curve $J(v)$, with no calibrated $q$ or momentum labels. For any reference $v_0$,

```math
\boxed{
\frac{w(v)-w(v_0)}{\lambda}=\int_{v_0}^v\frac{du}{J(u)},
\qquad
\frac{q(v)-q(v_0)}{\lambda}=\int_{v_0}^v\frac{u\,du}{J(u)}.}
```

Indeed $dv/dw=k''=J/\lambda$ and $dq/dw=v$. The resulting parametric curve traces $k$ in the recovered coordinates. Conversely choose either origin and the transfer scale. Differentiate the integrals. The reconstructed graph has slope $v$ and second derivative $J/\lambda$. Every compatible law on the sampled branch must agree up to these freedoms. There is no unmeasured function left in the reconstruction on that interval under the stated hypotheses.

If $R$ is rescaled by $a>0$ and $Y$ by $b>0$, with any fixed offsets, the plotted $v$ and $J$ scale by $b/a^2$ and $b/a^3$. Thus the two integrals scale by $a$ and $b/a$ respectively. Ratios of momentum spans and ratios of charge spans are invariant. A reversal of transfer swaps both signs. The argument gives no absolute mass, time unit or zero of charge. It is local in scale, assumes the canonical clock couplings and does not derive spacetime or those couplings.

A constant nonzero $J$ gives a quadratic up to linear and constant terms. If $J$ is proportional to $v$ the reconstruction gives an exponential kinetic law and hence a logarithmic inverse. One can test other shapes directly. A zero of $J$ can destroy invertibility. If both sources gravitate identically then $J=0$ for every possible kinetic law.

## A comparison with the cost of making a record

Suppose the physical mark has independently been shown to translate this same $w$ by a fixed step $h$, and the target charge is this same $k$ up to an affine calibration. In kinetic units the first symmetric charge change predicted by the clocks is

```math
G_h(w)=\frac{k(w+h)+k(w-h)}2-k(w)
=\frac1{2\lambda}\int_{-h}^h(h-|t|)J(v(w+t))\,dt.
```

Twice integrate the second derivative on the two sides of the launch. A direct [comparison in two boxes](../Swap/README.md) can check equality or ordering of these predicted costs. Calibration of the shift relative to the horizontal axis is required. Charge spread in a packet requires averaging over its launch distribution. This is a bridge to test. The free Hamiltonian alone does not guarantee this operation. The [controlled construction and its converse](../Writer/README.md) show one way of implementing and testing it.

For example, a constant measured contrast over an interval predicts that every equal-sized translated mark inside it costs the same. A reproducible change in the cost would falsify this joint description, even if the clocks and the recording device each passed their own tests. The [periodic example](Alias.md) shows why the reverse inference needs care.

## How much can five measured points tell us?

In a synthetic example take indicated $v$ values $1,1.5,2,2.5,3$ and indicated responses either $J=1$ or $J=v$. Each point uses two trajectories. Assume absolute errors at most $0.001$ in the displayed speed and $0.01$ in the contrast. Require the true contrast to be monotone within each sampled subinterval, or independently known to stay within its uncertain endpoint range. This additional shape restriction matters.

Compare the recovered span from the first to middle point with the span from the middle to the last. These are rigorous outer intervals from the displayed inputs and the stated error model.

| Indicated response | Momentum span ratio | Charge span ratio |
|---|---:|---:|
| Constant | 0.97628–1.02430 | 0.58577–0.61458 |
| Proportional to speed | 1.27698–2.31166 | 0.75654–1.35254 |

To reproduce, bound $1/J$ on each panel by reciprocals of the largest and smallest allowed responses. Multiply by the panel's change in $v$ or in $v^2/2$. Before taking the extreme values of the node positions, collect the coefficients of each shared node. An interior position contributes the weight on the left minus the weight on the right. Counting it twice inflates the uncertainty. Coordinate powers are increasing here. Choose the appropriate endpoints by coefficient sign and divide the positive span intervals using opposite bounds.

The three-node intervals overlap in this calculation. The five-node intervals separate. This is a demonstration of a reconstruction budget, not a minimum sample claim. Without an interpolation bound a narrow dip in $J$ can produce an arbitrarily large integral with no change at the nodes.

## What remains indistinguishable

If the actual partition contrast can vary with setting, the shape can be lost entirely. Take $v\in[1,3]$. For $k=w^2/2$ use $\lambda=1/2$. For $k=e^w$ use $\lambda(v)=1/(2v)$. Both give $J(v)=1/2$, with transfers in the allowed range. With the same $C$ their required $q$ values are $v^2/2-C$ and $v-C$. An uncalibrated control can supply either table. The pair of observables alone cannot separate these models. Equality of other higher derivatives or full trajectories is not asserted. Choose the background and offset convention so that both charge ranges are accessible.

A useful internal check is to repeat a sweep with a second independently reproducible split. The ratio of the two signed contrasts must be constant wherever both are nonzero. Different drifts can be caught. A shared multiplicative drift survives. Independent assurance of the split or an additional calibrated control is still needed.

**Scope of verification.** Lean verifies the inverse derivative under its hypotheses, energy derivative, ratio uniqueness on an interval, a derivative stability bound and scalar identities. The Hamiltonian interpretation, integral reconstruction, interval quadrature argument and periodic examples require the written proofs. The exact arithmetic script checks synthetic uncertainty bounds and the variable-transfer example. No physical clock has been run.
