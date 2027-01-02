# What one matched bit measures

**R573 · Main argument · Research draft**

An observer is given a repeated response experiment. On each trial it can keep a sign from a phase test and one bit from a size comparison. How much can it infer without knowing the detailed shape of the system? A particular ratio of three averages identifies a scaling exponent. With extra physical assumptions that exponent identifies a candidate dimension. There is also an exact way to fool the test.

## 1. The experiment and its inputs

Use a positive size $W$, a reference $W_0$ in the same units and a dimensionless log control $u$. A comparison returns bit $B=1$ with chance $p$, where

$$
 x=\tfrac12\log(W/W_0),\qquad
 p(x)=\frac{e^{2x}}{1+e^{2x}},\qquad S=1-2B.
$$

One realization is a competition for the first event between two independent exponential clocks of rates proportional to their sizes. Integrating the first clock's density times the other's survival gives $p$. More generally, suppose the odds against a fixed reference depend only on size and add when disjoint parts are pooled. Positive additivity on nonnegative sizes implies monotonicity. Rational subdivision and approximation then give linearity, and even odds for the reference fix the constant. Identifying this size with geometric volume requires a uniform sampling rule. A detector counting only a surface would have a different size law.

Write $`Y\in\{-1,1\}`$ for the response, with conditional mean

$$
 \mathbb E[Y\mid x,\xi,u]=f_\xi(u+kx).
$$

Here $\xi$ denotes all remaining features, such as shape, and each $f_\xi$ is a continuous function bounded by one, jointly measurable in the inputs. We need the following conditions.

1. The joint ensemble factors into a law for $\xi$ and the scale law
   $`w(x)\,dx/\pi`$ where $w(x)=2e^x/(1+e^{2x})$. Trials at different control settings sample the same law.
2. The two reads refer to the **same** scale on a trial, with $\mathbb E[SY\mid x,\xi,u]=(1-2p(x))f_\xi(u+kx)$. Independent conditional noises suffice. Disturbance can violate this.
3. The exponent $k$ is common. There is no promise of a monotone response. A nonzero response difference between endpoints is needed for identification.

These are model assumptions with operational alternatives. In a controlled experiment one can draw an angle uniformly on $(0,\pi)$, set the **volume ratio** to its squared half-angle tangent, and keep the shape fixed or independently randomized. This tests a manufactured ensemble. A passive observer needs evidence that the same distribution arises naturally before taking that interpretation. The scale law is motivated and challenged below.

A finite quantum implementation of the two bits conditional on a setting uses a control qubit in $\sqrt{1-p}|0\rangle+\sqrt{p}|1\rangle$ and an independent phase qubit. A phase $\phi$ between two equal paths gives signed interference mean $\cos\phi$ in a fixed basis. Both are ordinary finite Born probabilities. A realization of each setting does not supply a physical preparation of the entire scale ensemble. The earlier [closed-trip reconstruction and priority note](https://github.com/thantiklermcirony/bounded-observer/blob/main/docs/reconstruction-prior-work.md) and [R571 matching study](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/marks-2027-01-02) describe the distinction between an allowed operation and its source.

## 2. A probability law on recorded alternatives

Here is one explicit rule for counting distinguishable records. Assume a positive definite quadratic metric on the tangent space of every finite open probability simplex, continuous in the probabilities, invariant under relabelling and unchanged under an outcome split in fixed known proportions with a lossless merge. This split preserves all likelihood ratios. At the uniform law on $m$ outcomes permutation invariance gives $a_m\sum dp_i^2$ on the zero-sum space. Splitting every entry into $j$ equal parts gives $a_{mj}=j a_m$. Common multiples give $a_m=cm$ with one positive constant. For $p_i=r_i/m$ split entry $i$ into $r_i$ equal parts. The uniform-law expression pulls back to $c\sum_i dp_i^2/p_i$. Continuity finishes the argument. This is the finite Fisher metric invariance argument. See [Ay, Jost, Lê and Schwachhöfer](https://arxiv.org/abs/1207.6736).

Choose equal weight per unit of the resulting metric volume, the Jeffreys rule. **This second choice is essential.** A metric on probabilities does not require nature to sample its volume uniformly. Any positive weighting by an independently specified state property can change the sampling law.

For the binary comparison, $dp/dx=2p(1-p)$. Thus

```math
 \frac{dp^2}{p(1-p)}=w(x)^2 dx^2,\qquad
 w(x)=\frac1{\cosh x},\qquad
 \int_{\mathbb R} w(x)\,dx=\pi .
```

This is uniform in the angle $2\arctan e^x$. Equivalently $p$ has the beta law with parameters $(1/2,1/2)$. A fixed number of independent repeats multiplies the metric by a constant and cancels on normalization. For independent conditional comparison and shape instruments with separate parameters, the expected score cross term is zero, so their metric is block diagonal. Counting uses these preparation instruments only. Including the phase probe as a third source of metric information would in general change the law.

[Shapes](Shapes.md) proves finiteness for a fixed simplicial model connected through shared edge variables using independent angle readings and the one comparison. This avoids the infinite angular mass of a volume-only rule on some thin meshes. It changes the measure. The result alone does not normalize a sum over all complexities or choose a dynamics.

## 3. The matched-record identity

Define $F(u)=\mathbb E[Y\mid u]$ and $D(u)=\mathbb E[SY\mid u]$. For any $`a<b`$ let $U$ be uniform on $[a,b]$ independent of the preparations. Then

```math
\boxed{\displaystyle
 (b-a)\mathbb E_U[D(U)]=\int_a^b D(u)\,du=k\{F(a)-F(b)\}.}
\tag{1}
```

The first expectation means sampling the control from that design. It needs no scan of all exposure values. Record the two endpoint means and the average product in a third group with randomized control. If $F(a)=F(b)$, the identity is still true but supplies no estimate of $k$. Using independent fresh bits makes the expected product zero since $\mathbb E S=0$.

**Proof.** Average over $\xi$ to obtain a bounded continuous $f$ by dominated convergence. Put $`J(x)=\int_{a+kx}^{b+kx} f(v)\,dv`$. Then $|J|\le b-a$, $J'=k(f(b+kx)-f(a+kx))$ and $w'=(1-2p)w$. Fubini and integration by parts give

```math
 \int_a^b D(u)\,du
 =\frac1\pi\int_{\mathbb R} w'(x)J(x)\,dx
 =-\frac1\pi\int_{\mathbb R} w(x)J'(x)\,dx .
```

All terms are absolutely integrable, since $|w'|\le w$ and $J,J'$ are bounded. The boundary term vanishes. This proves (1) even for a rapidly oscillating phase whose unaveraged derivative is not integrable. For nonzero $k$, $D$ is continuous, so $D=-kF'$ follows from the interval identity. The interval form is preferable with finite data.

The [Lean proof](Odds.lean) checks the real-line integral, weight normalization, vanishing average score, Bernoulli metric and endpoint algebra. Its functions use natural logs. In particular `normalized_identity` applies to an arbitrary bounded continuous response after averaging. [Axiom report](Odds-log.txt). The statistical and physical identification of these functions is a separate argument.

## 4. When the exponent measures a dimension

For a $d$-dimensional Euclidean simplicial metric with $d>2$, dilate all lengths by $s$. Total volume scales as $s^d$. The pure Regge action $I=\sum_h |h|\epsilon_h$ scales as $s^{d-2}$ because angles are dimensionless and hinges have dimension $d-2$. For a phase proportional to $e^u I$ with a common conversion factor, these two homogeneities give

$$
 f_\xi(v)=\cos(A_\xi e^v),\qquad
 k=2(d-2)/d,\qquad d=4/(2-k).
$$

$A_\xi$ includes the action at reference volume and the conversion factor. No value for it is needed by (1). More generally a pure power $r$ read against a meter with degree $m$ gives $k=2r/m$. One can infer a **ratio of degrees** without knowing either one separately. A volume term in the action, several couplings with different degrees, a running conversion factor, a time-dependent response or a distorted meter can spoil the pure shift premise. A perfectly flat background has $I=0$ for every scale and gives no signal in this test. This limitation matters when connecting [the flat inverse problem](Metric.md) to this experiment.

## 5. Bounded trials and a rejected shortcut

Let $L=b-a$, $\Delta=F(a)-F(b)$ and $T=L\mathbb E_U[D(U)]$. For $n$ independent trials per setting, the probability that any of $m_0$ signed sample means misses by more than $\epsilon=\sqrt{2\log(2m_0/\alpha)/n}$ is at most $\alpha$, by the bounded-variable exponential inequality and a union bound. For completeness, the logarithmic moment generating function of a centered sign starts with zero value and slope. Its second derivative is the variance under exponential tilting, at most one. Exponential Markov and optimizing the tilt give each one-sided bound $\exp(-n\epsilon^2/2)$.

For $k\ge0$ and $\widehat\Delta>2\epsilon$, (1) gives the simultaneous band

$$
 \frac{\widehat T-L\epsilon}{\widehat\Delta+2\epsilon}\ \le k\le\
 \frac{\widehat T+L\epsilon}{\widehat\Delta-2\epsilon}.
$$

If the lower numerator is negative the lower bound is automatic. Reverse the endpoint contrast and the numerator together for a negative signal. Abstain when zero cannot be excluded. This is a fixed-sample statement under the stated independent-trial model. It gives no allowance for calibration drift or model errors. The randomized-control implementation idealizes real-valued controls. A finite grid may be used with a separate response-approximation bound as discussed in [Clock](Clock.md).

[paired.py](paired.py) builds the closed boundary of a $(d+1)$-simplex, both regular and stretched. It computes all simplex and hinge volumes and angles from coordinates. In each trial a shape is selected independently with equal probabilities. Only the three signed sample means enter the exponent estimate. This is a synthetic recovery test with the scale law supplied. The shape mixture deliberately differs from a full Fisher sample to test shape independence. Physical exposure runs from $1/128$ to $1/8$ in model units. There are 1,200,000 simulated trials per setting and twelve protected means across the four cases.

| Input | Estimate | Simultaneous 99% band for $k$ | Shuffled estimate |
|---|---:|---:|---:|
| 3D | 0.65923 | 0.64386 to 0.67483 | −0.00239 |
| 4D | 1.00184 | 0.97484 to 1.02947 | −0.00184 |
| 5D | 1.20537 | 1.16617 to 1.24580 | −0.00270 |
| 3D, powered meter | 0.99851 | 0.97589 to 1.02156 | 0.00160 |

[Full transcript](paired.txt). The shuffled controls are a diagnostic outside the twelve protected means. A random permutation within a sample can leave fixed points. Its expected mean product is the matched expectation divided by $n$, before taking the ratio. Interval endpoints are rounded for display. Coverage applies to the unrounded calculation. These bands describe the sampling design. No data from nature were used.

The last row is a deliberate failure. Give the detector odds $(W/W_0)^{2/3}$ in 3D and sample uniformly in its own information angle. Then $m=2$ and $r=1$, so $k=1$. A check against two equal disjoint volumes rejects the impostor. Genuine additive odds change from one to two, giving mean sign $-1/3$. The powered odds give $2^{2/3}$ and mean sign about $-0.227$. See [calibration checks](stress.txt). One check cannot verify additivity for every size. An adversarial nonlinear device can interpolate any finite calibration set.

## 6. A second counterfeit with the original detector

Even a correctly additive detector can be fooled by the preparation law. Keep $p(x)$, and instead sample $x$ with density proportional to $\cosh(x)^{-\gamma}$ for $\gamma>0$, independent of shape. The logarithmic derivative is now $\gamma(1-2p)$. The observed ratio in (1) is $\beta=k/\gamma$. Choosing $\gamma=2/3$ makes the pure 3D example mimic 4D while retaining linear odds.

Take two independent comparison bits at the **same** scale. Their signed product has mean $c=\mathbb E[\tanh^2 x]$. Integrate the derivative of $`\tanh x\,\cosh(x)^{-\gamma}`$ over the real line to get $1-(1+\gamma)c=0$. Thus within this family $k=\beta(1-c)/c$. The Fisher law predicts $c=1/2$ and the second impostor predicts $3/5$.

There is a converse at the level of ideal laws. Suppose one can vary the bounded continuous response freely at fixed shape, and the identity holds with the same positive $\beta$ for every such response and every interval, with fixed true $k>0$. For a smooth compactly supported response take an interval shrinking to zero about $u=0$. Its bounded derivative permits differentiation under the integral. Choosing $f(kx)=g(x)$ gives

```math
 \int(1-2p)g\,d\mu=-(\beta/k)\int g'\,d\mu.
```

By rescaling, every compactly supported smooth $g$ is allowed. Hence the distributional derivative of $`\cosh^{k/\beta}x\,\mu`$ vanishes. A distribution with zero derivative on the line is constant, since every compactly supported smooth test of zero integral is a derivative of another such test. Normalization gives exactly the family above. The additional two-bit test therefore separates the exponent from this entire family given universal response access. Agreement on a handful of exposures cannot establish that universal premise.

## 7. Which assumption carries the weight?

The underlying binary comparison, the volume-density interpretation, conditional independence, access to a probe of the action, the pure homogeneity and the choice to count equal information volumes are logically separate. In particular the metric on records does not provide the coupling between a phase probe and the Regge action. The strongest claim directly tested here is recovery of a prescribed scaling law from finite matched signs with no shape data in the estimator.

[Paired control extension](Sweep.md) removes the scale distribution premise by changing the experiment. It also gives the exact cost of drifting shape.
