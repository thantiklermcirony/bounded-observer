# A binary record of the phase hidden by the exchange rate

Daniel John Murray · R86 · 24 December 2026 · Working research

[Overview](../README.md) · [Lean](Arc.lean) · [Proof log](Lean-log.txt) · [Rational bounds and spin calculation](check.py) · [Results](results.txt) · [A reference made from the tested law](../Rails/README.md)

**Question.** Can a bounded observer detect the failure exposed by the [R85 clock](../../R85/Flight/README.md) without ever reading an arrival time?

**Answer within this model.** Prepare two alternative spin labels, let them acquire a relative phase and copy a new pairing of those spins into two archives. One bit records whether the archives agree. The [R84 scattering writer](../../R84/Pair/README.md) both prepares the alternatives and copies the final labels. The probability of agreement has a strict gap between two specified hypotheses.

| Apparatus assumption | Probability of agreement |
|---|---:|
| Analytic contractive test amplitude against a protected unit phase | Below 0.725 |
| Specified bare relativistic singlet against that same reference | Above 0.820 |
| Numerical integration of the second case | 0.83579 |
| Passive contacts in **both** channels, deliberately mismatched reference | 0.99867 in the example below |

The last row explains why an independent reason for the reference is indispensable. These are ideal predicted probabilities. This is a new test observable. It does not estimate the old mean delay. The analytic estimate uses only a finite momentum band and two archived labels.

## 1 · What the apparatus does

Use eight spin halves. Write $S_{ij},T_{ij}$ for orthogonal singlet and triplet projectors and $s,t_+$ for the singlet and the aligned up-up state. Start with 13 in $t_+$ and 24, 56, 78 each in a fresh $s$. In its own radial coordinate the R84 writer on ordered sites $i,j,m,n$ has angular operator

$$
M=2(T_{ij}+2T_{im}+2T_{jm}+T_{mn}).
$$

1. Use that writer on 13 with blank 24. It transfers the triplet label to both pairs while preserving total spin one and magnetic number one. There is only one such vector among the two triplets. In the one-down basis $e_i$ of the first four spins its normalized form is $(e_2+e_4-e_1-e_3)/2$ up to common phase. **Re-pair the labels** as 12 and 34. This very state is $(a+b)/\sqrt2$ with $a=s_{12}t_{+,34}$ and $b=t_{+,12}s_{34}$. The change of notation applies no gate.
2. Give each new pair two independent radial interactions conditional on its singlet versus triplet sector. The first is the isolated R84 unit with relative reflection $B(t)=(t-i)/(t+i)$, in units of its contact scale. The second is the test interaction with singlet amplitude $s(k)$ and triplet reference **one**. These two projectors commute on each pair. Each pair now carries a relative phase $d=B(t)s(k)$ on its singlet. The state becomes $(d_1 a+d_2 b)/\sqrt2$ at fixed momenta. Assume elastic, unit-modulus amplitudes on the measured band. The two devices have independent, identically prepared motions, with correlation allowed inside each device as specified below.
3. Return to the original pairing and use separate R84 writers from 13 to 56 and from 24 to 78. The same labels are then on the archives. On the one-down space a singlet on both original pairs is impossible. The sum of the two singlet projectors is $(I-P_{13}P_{24})/2$, where $P$ denotes swap. The double swap exchanges $a,b$. Thus agreement has conditional probability $|d_1+d_2|^2/4$, and independence gives

$$
P_{\rm agree}=\frac{1+|A|^2}{2},\qquad A=\mathbb E[B(t)s(k)].
$$

With absorption and losses counted as failures, the surviving triplet-triplet contribution is $(\mathbb E|d|^2+|A|^2)/2$ if the only change is a subunit amplitude. Postselecting survivors can invalidate the ceiling.

The [replay](check.py) applies all three writer matrices to 256 amplitudes and checks the archived event directly. This measurement commutes with common spin rotations. No chosen transverse detector axis is needed. A common constant phase of the test does not affect $|A|$. Momentum-dependent phases matter.

**Implementation boundary.** There are seven radial coordinates for the three writers and four intermediate interactions. With elementary R84 interactions the three groups have the [stationary realization](../Reference/README.md) with separated incoming packet centres. A finite contact in the singlet sector may be coupled through the zero mode, leaving the triplet phase fixed by the weight-two term. The comparison assumes that the target amplitude too is available relative to the protected branch. The published relativistic two-body matrix alone gives no such branch. [Rails](../Rails/README.md) removes this assumption in a different scattering experiment. The explicit [finite-spacing estimate](../Spacing/README.md) is for the Reference device's packets. It does not give a uniform completion time for unknown contacts in this experiment.

## 2 · The two momenta

Draw $t$ with density $1/[D(1+t^2)]$ for $1/64\le t\le64$, $D=\arctan64-\arctan(1/64)$. Independently draw $\eta$ uniformly on $[-1/8,1/8]$ and use

$$
k=4\mu t e^\eta .
$$

The two measured momenta have an ordinary two-dimensional distribution with nonzero width. This avoids perfectly correlated plane waves. The pure-state version uses the square root of the joint density with the appropriate change of variables. The required spectral distribution is a source assumption. A fixed finite grid may not stand in for it against arbitrary hidden resonances. Changing the joint distribution in total variation by $\delta$ changes the mean of a unit phase by at most $2\delta$.

## 3 · Passive upper bound with a finite contour

For each fixed $\eta$ write $G(z)=s(4\mu e^\eta z)$. The assumed amplitude has a complex differentiable extension of modulus at most one on the square $`0\le\mathrm{Re}\, z,\mathrm{Im}\, z\le R`$ with $R=32768$. All finite nonnegative point contacts of [R85](../../R85/Rival/README.md) meet this condition after removable values are filled in. This includes contacts with narrow poles in their Robin coefficients. The proof needs no bound on their number. Put

$$
K(z)=\frac{G(z)}{(z+i)^2}.
$$

The identity $B(t)/(1+t^2)=1/(t+i)^2$ turns the measured mean before normalization into the bottom-edge integral, trimmed at both ends. On the left edge $|K(iy)|\le(1+y)^{-2}$ so the integral has magnitude at most one. The right and upper edges each cost at most $1/R$. Cauchy's integral theorem gives a bound $1+2/R$ on the entire bottom edge. The two omitted pieces cost at most $2\arctan(1/64)$. Hence

$$
|A|\le\frac{1+2/R+2\arctan(1/64)}{\pi/2-2\arctan(1/64)}<0.67.
$$

The [Lean proof](Arc.lean) applies the complex rectangle theorem, integrates the boundary bounds, trims the interval and propagates the estimate through the average over $\eta$. The number $R$ is a contour size in a proof. It is independent of the physical launch spacing. Holomorphy and contraction of the supplied functions are explicit hypotheses.

## 4 · Target lower bound, including momentum spread

Take the singlet of the specific [Nakayashiki–Takeyama matrix, section 2.1](https://arxiv.org/pdf/math-ph/0105040#page=2). Use $y=\mathrm{arsinh}(k/\mu)/\pi$ and $z=-iy$. In the rapidity-line convention,

```math
s_*(k)=\frac{\Gamma(3/2+z)\Gamma(1-z)}
{\Gamma(3/2-z)\Gamma(1+z)}=e^{i\theta(y)}.
```

The [digamma series](https://dlmf.nist.gov/5.7.E6) integrated from zero gives the continuous lift

$$
\theta(y)=2\sum_{n=1}^\infty
\left(\arctan\frac y{n+1/2}-\arctan\frac y n\right).
$$

Let $A_0$ denote the mean with $\eta=0$. Fix $c=(3-4i)/5$. The [rational replay](check.py) bounds $-\mathrm{Re}(c A_0)$ between **0.813960205783 and 0.824777002735**. Here is how to check the enclosure.

* Partition the twelve dyadic intervals in $[1/64,64]$ into 256 cells each. At each midpoint enclose $y$ within $10^{-6}$ of an integer multiple of $10^{-6}$. Only the choice of that candidate integer uses floating point. The check of both sides uses rational hyperbolic sine series and a Machin bound on $\pi$. For $0\le z<7$, twice the first omitted term after degree 43 bounds the remainder by a geometric series.
* Write $g_y(r)=y/(r^2+y^2)$. The negative phase tail after $N=32$ terms has magnitude $`2\sum_{n>N}\int_n^{n+1/2}g_y(r)\,dr`$, between $\arctan(y/(N+1))$ and $\arctan(y/(N+1/2))$ by monotonicity. Replace its magnitude by $2\arctan(y/(2N+2))$. Using $0\le x-\arctan x\le x^3/3$ and $y<2$ at the midpoints gives an error at most $1/N^2+8/(3N^3)$. Products of rational complex half-angle factors now give the midpoint values without numerical trigonometry.
* The derivative of $\theta$ has absolute value at most two. Indeed $|d[r/(r^2+y^2)]/dr|\le1/r^2$ and the integration intervals $[n,n+1/2]$ are disjoint. Thus rounding $y$ costs at most $2\cdot10^{-6}$. Variation inside a cell costs at most $(1+2/\pi)/(2\cdot256)$, since the two factors have log-momentum derivatives bounded by $1$ and $2/\pi$. Bound the decreasing weight at the two endpoints of every cell. The script rounds products outward before summation.

**Spread.** For arbitrary $y\ge0$, $|\theta''(y)|\le8$ by bounding the second derivative of each $\arctan(y/n)$ by $1/n^2$ and summing. Both derivatives of $y$ with respect to $\log k$ are bounded by $1/\pi$ in magnitude. Thus the second derivative of $e^{i\theta}$ with respect to $\log k$ has norm at most $12/\pi^2+2/\pi<2$. Symmetric $\eta$ cancels the linear term. The average quadratic remainder is at most $\mathbb E\eta^2=1/192$. Consequently $|A|>0.8$ and the archive prediction follows. The replay separately uses the original gamma formula and numerical quadrature. [Arc.compare](Arc.lean) takes the rational projection and spread bounds as hypotheses.

## 5 · Statistical and physical limits

For 1,700 independent, identically prepared launches use the fraction of archive agreements with a threshold of $0.7725$. With total absolute probability bias at most $0.01$, either one-sided error is at most $\exp[-2(1700)(0.0375)^2]<0.009$ by [Hoeffding's bound](https://doi.org/10.1080/01621459.1963.10500830). The stated bias allowance must cover incomplete collection, late signals, preparation, joint spectral correlations outside the design, finite separation and readout. The theorem supplies no universal deadline for achieving it. A shared random variable between the two tag motions can turn $|\mathbb E d|^2$ into $\mathbb E|d|^2=1$. Independence is a testable resource.

**A reference that defeats the inference.** Let the test singlet be one and let the test triplet be the passive Robin factor $B(k/(4\mu))$. In the tag interference $s$ is then replaced by $1/B(k/(4\mu))$. With no spread the product is exactly one. With the stated spread its real part after averaging is at least $1-1/384$, since $|dB/d\log t|\le1$ and $1-\mathrm{Re}(u\bar v)=|u-v|^2/2$ for unit phases. The agreement is above 0.997. This entirely passive alternative violates the **protected reference hypothesis**, which is why its reading can exceed the bare prediction.

In fact two untrusted contact phases have enough freedom to approximate any continuous unit phase on a compact band of positive momenta. For $a>0$ the ratios $[B_{a+c/n}(k)/B_a(k)]^n$, $B_a(k)=(k-ia)/(k+ia)$, tend uniformly to $\exp[-2ic k/(k^2+a^2)]$ for each real $c$. The real linear span of $1/(x+t)$ for $t>0$ is dense on a compact positive interval in $x=k^2$. Its closure contains constants by taking $t/(x+t)$ to one. Partial fractions give products at distinct parameters, and limits give repeated parameters. It separates points, so the real Stone–Weierstrass theorem applies. Divide a continuous phase lift by $k$ to obtain the desired approximation. Each numerator and denominator product is realized by the [two-contact construction](../../R85/Rival/README.md). This is an obstruction to a spin-only inference without a protected arm. The [two-rail experiment](../Rails/README.md) tests an alternative way to supply one.
