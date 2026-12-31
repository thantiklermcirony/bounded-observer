# Can a finite observer see the distinction without a phase reference?

**R464 · Proposed test · Synthetic examples**

[Momentum tests](Finite.md) · [Local comparisons](Erasure.md) · [Simulation](return_test.py) · [Output](return_test.txt)

In the specified family, two preparations separate a common long-wave geometry from exact agreement of all seven couplings across components. They use a single binary event. No comparison against a stationary reference or estimate of an elapsed duration is required. A direction shared by different components can be tested here because the component label itself can be prepared and compared.

## The event

Use the [same vertex and edge system](Finite.md) with $d\ge2$ real internal components. Assume all momenta lie in the known one-tick band $0\le\sqrt{\lambda(M)}\le\Omega<\pi$. Launch a product of a spatial vertex profile and a real unit label $u$. After an independent unread number $j$ of ticks, score one **only** for the joint event

* the wave is on a vertex, anywhere in the room, and
* the internal component lies perpendicular to the prepared label.

Keep all trials. In particular, an edge outcome scores zero. This is an unconditional probability. The detector requires access to the vertex sector and component alignment across the room. No position resolution at detection is needed.

Choose a uniform basis label with probability $2/(d+2)$. Otherwise choose independent signs on every label divided by $\sqrt d$. The fourth moments are

```math
 \mathbb E\,u_i u_j u_k u_l=
 \frac{\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}}{d(d+2)} .
```

Odd multiplicities vanish, distinct pairs give $1/[d(d+2)]$ and fourth powers give three times that value. For $F=\cos(j\sqrt{M(k)})$ the mean event probability at fixed $k,j$ is therefore

```math
 \mathbb E\big[\|Fu\|^2-(u^\mathsf T Fu)^2\big]
 =c_d\|F^\circ\|_{\rm av}^2,\qquad c_d=\frac d{d+2}.
```

Here $F^\circ$ removes the scalar part and $`\|\cdot\|_{\rm av}`$ is the Frobenius norm divided by $\sqrt d$. Momentum sectors contribute with weights given by the squared Fourier coefficients of the profile, because the event projector sums over positions.

Use any independent distribution on positive counts with mass at least $\alpha>0$ on the first tick. The R463 finite controller with capped geometric law qualifies with $\alpha=1-r$. Even one deterministic tick qualifies. These are mixtures of powers on the measured system, so no cross terms between different counts are assumed. A general clock with coherent residual histories need not qualify.

A scalar $M(k)$ gives zero at every count. Conversely a nonscalar $M(k)$ gives a strictly positive probability already at count one by strict monotonicity of $\cos\sqrt x$ on the specified band. For a quantitative version let $\kappa=\sin(\Omega)/(2\Omega)$ with value $1/2$ at zero. The derivative magnitude of $\cos\sqrt x$ is at least $\kappa$. Applying this to pairs of eigenvalues shows that the event probability conditional on momentum is at least $`\alpha c_d\kappa^2\|M(k)^\circ\|_{\rm av}^2`$. The conclusion has **no truncation bias** even with a very short clock.

## A line and a point

Use a **line** with a uniformly random choice of axis. Prepare the normalized constant profile on the line through the origin parallel to that axis, zero elsewhere. It samples the complementary momentum plane uniformly. Use a **point** at the origin for the second experiment. It samples all momenta uniformly. Either profile can be made zero-sum by subtracting its uniform component and normalizing. This removes only the zero momentum, which has zero event probability, and increases the nonzero weights. This variant stays in the standard permutation sector if there is an unknown collective exchange shift. The formulas below use the unmodified profiles with the specified $D$.

Let $P_{\rm line},P_{\rm point}$ denote the two event probabilities. The following are population identities in a finite room.

* $P_{\rm line}=0$ exactly when all components share the same acoustic form.
* $P_{\rm point}=0$ exactly when every $A_s$ is scalar.
* $`P_{\rm line}=0<P_{\rm point}`$ identifies the single possible hidden matrix pattern of [Erasure](Erasure.md) with $H\ne0$.

Indeed, on a plane with one momentum coordinate zero, the remaining Fourier coefficients are the three projected column sums. At a nonzero positive projected step $v$, the Fourier coefficient of the traceless symbol is minus the traceless part of the corresponding column matrix. Periods at least four keep all the positive and negative frequencies distinct. Thus zero event probability on all three planes is equivalent to all nine projected comparisons passing. On the full grid the corresponding coefficients are $-A_s^\circ$. This proves the assertions. One profile can sample many momenta together. This is why there is no contradiction with the six-setting minimum for testing separate momenta.

## Error and falsification

Write $Z$ for the sum of the nine squared traceless column norms, using the normalized Frobenius norm. By Parseval, each plane contributes twice the sum for its three columns, plus a nonnegative constant term. Similarly for the point. Therefore

```math
 P_{\rm line}\ge\frac{2\alpha c_d\kappa^2}3 Z,\qquad
 P_{\rm point}\ge2\alpha c_d\kappa^2\sum_s\|A_s^\circ\|_{\rm av}^2.
```

For a retained pair $i,j$ write $a=H_i=\sum_{s\ni i}A_s^\circ$, $b=H_j$ and $`c=H_{ij}=\sum_{s\supseteq\{i,j\}}A_s^\circ`$. The three column parts are $a-c,b-c,c$. Keep the constant Fourier coefficient $2(a+b-c)$ as well. In the normalized Frobenius norm the plane mean of $`\|M^\circ\|^2`$ is

```math
 2R=2\big(\|a-c\|^2+\|b-c\|^2+\|c\|^2+2\|a+b-c\|^2\big).
```

The following sum of squares sharpens the estimate

```math
 2R-\tfrac12(\|a\|^2+\|b\|^2)-2\|c\|^2
 =8\|c-\tfrac34(a+b)\|^2+\tfrac14\|a+b\|^2+\tfrac34\|a-b\|^2.
```

Summing over the three planes gives

```math
 \sum_i\|H_i\|_{\rm av}^2+2\sum_{i<j}\|H_{ij}\|_{\rm av}^2
 \le\frac{3P_{\rm line}}{\alpha c_d\kappa^2}.
```

Cauchy–Schwarz on the quadratic form now gives for all real $p$

```math
 \|Q(p)^\circ\|_{\rm av}
 \le \|p\|_2^2\sqrt{\frac{3 P_{\rm line}}{\alpha c_d\kappa^2}}.
```

The coordinate norm expresses an error in the chosen labels. The physical acoustic matrix need not be proportional to the identity in those labels.

With independent launches, zero detections in $n$ trials gives the one-sided exact binomial upper limit $1-\beta^{1/n}$ at confidence $1-\beta$. Any detection conflicts with an exact zero prediction in a noiseless calibrated model. Imperfect preparation and detector errors would require their own measured bounds. Finite silence alone cannot certify an exact cone. The [simulation](return_test.txt) gives sample sizes for three positive cases, without using hardware data.

The time distribution and full bandwidth matter. For example, at count two the values $\omega=\pi/6,5\pi/6$ have identical cosines of twice their phases. Testing only that count can miss a split. If the band is removed, $\omega$ and $2\pi-\omega$ can be indistinguishable at every integer count. Unknown longer-range links can alter the acoustic limit as described in [Finite](Finite.md).
