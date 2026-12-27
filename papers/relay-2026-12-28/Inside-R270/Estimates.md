# Two settings can certify the sign of a source interval

**R270 · Conditional estimates for a wide first-contact detector**

[Guide](README.md) · [Synthetic experiment](estimates.py)

Repeat two launches and keep one of three outcomes each time. The carriers first meet at gap zero, first meet at gap one, or fail to register. Discard all positions and arrival times. Two phase settings can give a confidence interval for the signed squared separation of the sources. The result extends to arbitrary mixtures of incoming rays, with different requirements for certifying the two signs.

## 1 · What the detector must do

Let $D$ bound each proper duration in calibrated common units. Use settings $(\pi/D,0)$ and $(0,\pi/D)$. A hit is called a flip if its gap sign differs from the known zero-control sign. This convention accommodates a known odd launch delay. If the reference sign is unknown, measure it separately and include its uncertainty. Assume it is common across the ensemble.

Write $M>0$ for the probability of a hit per launch and $A,B$ for the probabilities of a flip **among hits** at the two settings. Assume both settings sample the same hit population and obey the cosine law. With $x=a/D$, $y=b/D$, this means

$$
A=\mathbb E F(x^2),\qquad B=\mathbb E F(y^2),\qquad
F(s)=\sin^2(\pi\sqrt{s}/2),\qquad
J(p)=F^{-1}(p)=\left(\frac2\pi\arcsin\sqrt p\right)^2.
$$

Here and below $\mathbb E$ averages over hits. Each incoming pair has ordered velocities $u>v$ and contact probability

$$
K=\frac{2(u-v)}{(1+u)(1-v)},\qquad
G(K)=\frac1{\sqrt{1-K}}+\sqrt{1-K}-2.
$$

For straight rays with a common pair of source events, the proposed signed squared separation satisfies

$$
\sigma=\frac{S}{D^2}=(x-y)^2-xyG(K).
$$

Indeed $`G(K)=2\cosh(\mathrm{atanh}\,u-\mathrm{atanh}\,v)-2`$. One ray means a repeated preparation with a single velocity pair. With full exposure $K=M$ and $(x^2,y^2)=(J(A),J(B))$. Its interval is positive precisely when the smaller duration divided by the larger is below $\sqrt{1-M}$, by factoring $\sigma$.

For mixtures the hit weights equal the launch weights times $K$, with a possible further common selection factor in $[0,1]$. Its integral over launches before multiplication by $K$ is the **exposure** $e$. It includes the fraction directed to meet within the collection window. Consequently

$$
\mathbb E(1/K)=e/M\le 1/M .
$$

This describes independent thinning of genuine hits. False positives, uncalibrated clock gains, phase-dependent selection and coherent interference between putative mixture components require a separate model or error budget.

## 2 · A spacelike certificate for mixtures

Define $w=\max(0,A+B-1)$. Let $t_0$ solve $\tan t_0=3t_0$ between $\pi/3$ and $\pi/2$ and $w_0=\sin^2 t_0\approx0.94041$. Put

```math
H(w)=
\begin{cases}
J(w_0)(w/w_0)^3 & w\le w_0,\\
J(w)& w\ge w_0 .
\end{cases}
\qquad
\boxed{\displaystyle \sigma\le 1-w-H(w)G(M).}
```

A negative right side certifies spacelike separation. Only an upper bound on the proper durations is needed here. No estimate of the missing launch fraction enters. Randomizing equally between arms and discarding the choice retains $(A+B)/2$, sufficient for this test.

**Proof.** Set $z=\min(x,y)$ and $p=F(z^2)$. Then $\mathbb E p\ge w$ since the other flip probability is at most one. The inequality $(1-z)^2\le 1-p$ follows from concavity of sine on $[0,\pi/2]$. Hence

$$
\sigma\le 1-w-\mathbb E[z^2G(K)].
$$

Hölder's inequality gives

$$
(\mathbb E z^{2/3})^3\le \mathbb E[z^2G(K)]\left(\mathbb E G(K)^{-1/2}\right)^2.
$$

For $q=1/K>1$, the function $G(1/q)^{-1/2}$ equals

$$
q^{3/4}(q-1)^{1/4}+q^{1/4}(q-1)^{3/4}.
$$

Both terms are increasing and concave by weighted geometric mean concavity. Jensen's inequality and $\mathbb E q\le 1/M$ bound the expectation by $G(M)^{-1/2}$.

Finally $H^{1/3}$ is an increasing convex minorant of $J^{1/3}$. To verify it put $p=\sin^2 t$. The ratio $J(p)^{1/3}/p$ is proportional to $t^{2/3}/\sin^2 t$, minimized at $t_0$ since $\tan t/t$ increases from one to infinity. The line from zero there is tangent. Beyond that point the second derivative of $J(p)^{1/3}$ has the sign of $-1/3-2t\cot(2t)>0$. Thus $\mathbb E z^{2/3}\ge H(w)^{1/3}$, proving the claim. At $x=y=1$ with one fully exposed ray the upper bound is exact.

## 3 · A timelike certificate needs control of missing launches

Now additionally bound both **coordinate** flight times by $D$ in a common frame, and let the speed magnitudes be at most $c\le1$. The observer need only know those design limits. Assume a lower bound $e_0>0$ on exposure. Use

$$
j=J(|A-B|),\qquad Y=1+c,\qquad m=M/e_0 .
$$

Then

$$
\boxed{\displaystyle
j>Y^2m\quad\Longrightarrow\quad
\sigma>0,\qquad
\sigma\ge\frac{(1-c)j(j-Y^2m)}{4Y^2}.}
$$

With $c=1$ the sign implication remains strict. It is possible for the same small $M$ to mean gentle approach or many discarded launches. This test requires separating those cases.

**An exact exposure ambiguity.** Take $(x,y)=(0.4,0.1)$ and opposite velocities of magnitude $1/3$. Full exposure gives $K=M=0.75$ and $\sigma=0.070$. At the same durations with opposite speeds of magnitude $9/11$, $K=0.99$ and $\sigma=-0.234$. Retaining each genuine hit with probability $0.75/0.99$ gives the same $M$ and all the same conditional phase responses. Both pairs satisfy the coordinate deadline. Even a complete phase scan can miss this sign change.

**Proof.** Reverse the spatial axis and swap carriers if necessary so $A>B$. The derivative of $F$ is $\pi^2/4$ times $\sin(\pi\sqrt{s})/(\pi\sqrt{s})$, decreasing on the unit interval. Thus $`F(x^2)-F(y^2)\le F((x^2-y^2)_+)`$ by concavity and $F(0)=0$. In particular the essential supremum of $x^2-y^2$ is at least $j$.

Write $U_i,V_i$ for each displacement from source to meeting in coordinates $(t+\Delta X,t-\Delta X)/D$. Both are positive and bounded by $Y$. Then $x^2=U_1V_1$, $y^2=U_2V_2$. The differences $P=U_1-U_2$ and $Q=V_1-V_2$ are fixed across rays. Direct expansion gives

$$
\sigma=PQ,\qquad
x^2-y^2=PV_1+QU_2,\qquad
P=K U_1+(U_2/V_2)Q .
$$

If $\sigma\le0$, the incoming order forces $P>0,Q\le0$ or $P=0,Q<0$. Thus $j\le PY$ and every exposed ray has $K\ge P/Y$. Averaging over exposed **launches** gives $P/Y\le M/e\le m$, contradicting the premise.

For $\sigma>0$ the chosen ordering of $A,B$ requires $P,Q>0$. The velocity order gives $PV_1>QU_1$, so $j\le 2PY$. For $c<1$ set $R=(1+c)/(1-c)$. The last identity gives $P\le Ym+RQ$ on averaging over exposed launches. Since $j\le Y(P+Q)$, we have $Q\ge(j/Y-Ym)/(1+R)$. Multiplying by $P\ge j/(2Y)$ proves the bound.

## 4 · Turning counts into a confidence interval

Use fixed independent launch counts per setting. Form four binomial intervals, one hit fraction per setting and one flip fraction per setting conditional on its observed hit count. For any one count $k$ out of $n>0$ use

$$
\theta=\arcsin\sqrt{k/n},\qquad
\epsilon=\sqrt{\log(8/\alpha)/n}.
$$

Map the interval $\theta\pm\epsilon$, clipped to $[0,\pi/2]$, through $\sin^2$. With zero denominator take $[0,1]$. The four intervals cover simultaneously with probability at least $1-\alpha$. Indeed exponential Markov optimization for a binomial tail with threshold fraction $r$ gives $`\exp(-n\,D_{\rm KL}(r\Vert p))`$ in the relevant direction. Jensen applied to the log likelihood ratio gives

$$
D_{\rm KL}(r\Vert p)\ge -2\log(\sqrt{rp}+\sqrt{(1-r)(1-p)})
\ge(\arcsin\sqrt r-\arcsin\sqrt p)^2 .
$$

The second inequality uses $-2\log\cos t\ge t^2$. This works conditional on the random hit count for each flip fraction. Sum the eight tail bounds. Independence between those four estimates is unnecessary.

Add any validated absolute bias to each probability interval and clip again. Intersect the two hit intervals to obtain $[M_-,M_+]$. An empty intersection rejects the common-mass model at the stated level. For the upper bound use $A_-,B_-,M_-$. For the lower test use $M_+$ and the distance between the $A,B$ intervals in place of $|A-B|$. Without either certificate, both coordinate deadlines still give $-4\le\sigma\le1$. Disjoint intervals for ostensibly identical source pairs reject the joint model if the error budget covers all runs.

For a fully exposed single ray use the tighter direct inversion of §1. Map the flip intervals through $\sqrt J$ to give $[x_-,x_+]$, $[y_-,y_+]$. The squared distance between those intervals minus $x_+y_+G(M_+)$ is a lower bound. If $M_+=1$ that formula offers no finite lower bound. The maximum of $(x-y)^2-xyG(M_-)$ over their four corners is an upper bound by separate convexity.

### Synthetic benchmark

The [replay](estimates.py) uses $D=1$, full exposure, $\alpha=0.05$ and an additional absolute margin of $0.005$ on each probability. Samples come from the ideal law without added bias. All mixtures have equal launch weights. In the table $(\Delta t,\Delta X)$ is the second source relative to the first and $n$ counts launches **per setting**.

| Input | $(\Delta t,\Delta X)$ | Velocity pairs | $c$ | $n$ | True $\sigma$ | First simulated interval | Correct sign in 2,000 runs |
|---|---|---|---:|---:|---:|---|---:|
| Single ray | $(0,0.8)$ | $(0.4,-0.4)$ | 0.5 | 200 | −0.64000 | $[-1.2534,-0.1465]$ | 2,000 |
| Mixed | $(0,0.8)$ | $(0.4,-0.4),(0.45,-0.36)$ | 0.5 | 500 | −0.64000 | $[-4,-0.1140]$ | 1,999 |
| Mixed | $(0.65,0.0805)$ | $(0.11,0.08),(0.108,0.07)$ | 0.25 | 3,000 | +0.41602 | $[0.0059,1]$ | 2,000 |

The first flight time in the generator is $(\Delta X-v\Delta t)/(u-v)$. Each second flight lasts $\Delta t$ less. The estimator receives only counts and the stated design bounds. The success frequencies illustrate power on these specific alternatives. The coverage guarantee follows from the probability bounds above.

## 5 · Two obstacles that more repetitions may miss

**Near saturation.** Take simultaneous symmetric rays with both durations $\varepsilon$ and both coordinate flight times $t\le1$. Their speeds are opposite with magnitude $s=\sqrt{1-(\varepsilon/t)^2}$. Thus $\sigma=-4(t^2-\varepsilon^2)$ while $1-K=((1-s)/(1+s))^2$. For $\varepsilon=0.01$, the choices $t=0.25,0.75$ give intervals $-0.2496,-2.2496$. Both yield no misses in 4,000 trials with probability above $0.999$. Every setting has identical conditional gap statistics between these cases. Coupling the hit indicators and then the flips bounds the total variation of any $N$-trial transcript by $N|K_1-K_2|$, even for adaptive choices of phase. As $\varepsilon\to0$ this is $O(N\varepsilon^4)$ for fixed positive times. There is no uniform fixed trial budget for accurate interval magnitude in this class.

**Lost coherence.** If the gap sign is fully randomized, any two cases with $K=0.75$ have probabilities $(0.375,0.375,0.25)$ at every phase. With $u=1/3,v=-1/3$, the duration pairs $(0.1,0.1)$ and $(0.4,0.1)$ then hide opposite signs, $-0.005$ and $+0.070$. A measured reference contrast bounds this particular failure only under a model relating the reference to the settings used.

These are finite-sample guarantees for an assumed ray experiment. A finite walk at a given separation, a detector with leakage, or a phase control that changes the selected packets needs its own bound on deviations in hit and conditional flip probabilities. A large-distance limit alone supplies no such numerical margin. The test checks a proposed relation among contact, durations and source geometry. Its success in simulation supplies no independent evidence that a physical detector implements that relation.

The [population check](estimates.txt) also draws 2,500 spacelike and 2,500 timelike source pairs with two to five eligible velocity pairs and a shared retention fraction. It checks the exact-probability mixture interval before sampling.
