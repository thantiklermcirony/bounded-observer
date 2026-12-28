# When can one bond detect a phase around a loop?

**Daniel John Murray · Bounded Observer · R352 · Research draft**

[Guide](README.md) · [R351 recognition test](../Load-R351/Recognize.md) · [Replay](loop.py) · [Output](loop.txt)

On a uniform ring of 64 bonds a phase can change the rank of the coupling matrix while remaining almost invisible locally. At waits up to 32, even an ideal return detector needs **more than $10^{24}$ launches** to distinguish the ordinary ring from a fixed twist with both errors below one percent. At a wait of 66.366, **1,000 launches suffice** for any twist with nonpositive cosine, including the detector and timing errors specified below.

These are bounds inside the model. The observer uses one named bond, a calibrated clock and a binary return counter. There is no phase reference or intervention in flight.

## 1. The experiment

Use the [R351 cycle](../Load-R351/Recognize.md) with $m\ge4$ known unit bonds. The rows of $D$ are $e_j-e_{j+1}$, with the last row $e_m-e^{i\phi}e_1$. The generator and reading are

```math
H=\begin{pmatrix}0&D\\D^\ast&0\end{pmatrix},
\qquad A_\phi(t)=\langle b|\exp(-itH)|b\rangle,\qquad p_\phi=A_\phi^2 .
```

Each fresh launch at the same bond $b$ gives a single yes or no at an assigned wait. Different waits can depend on earlier results. The phase is fixed. Only its cosine is identifiable. A test of the ordinary ring needs a promised resolution since nonzero phases can approach zero arbitrarily closely.

Distribute the phase equally by a diagonal change of coordinates. Fourier modes of $DD^\ast$ then have eigenvalues $4\sin^2((2\pi j+\phi)/(2m))$ and equal weight at each bond. Thus

$$
A_\phi(t)=\frac1m\sum_{j=0}^{m-1}\cos\left(2t\sin\frac{2\pi j+\phi}{2m}\right)
=J_0(2t)+2\sum_{k\ge1}J_{2km}(2t)\cos(k\phi).
$$

The second expression follows by averaging the [Jacobi–Anger expansion](https://dlmf.nist.gov/10.12.E2). Each retained index counts complete turns around the ring. This is the winding expansion for a hopping ring, as in [Zhu, Aharony, Entin-Wohlman and Stamp, equation 25](https://arxiv.org/pdf/0909.4098#page=5). Here the alternating bond and site coordinates give $2m$ hopping positions and the incidence signs shift the total phase by $m\pi$, cancelling the even-ring sign in that formula.

The dispersion in bond units is $2|\sin(q/2)|$, with maximum group speed one. A first circuit takes about $m$ time units. The order $2m$ in the R351 Taylor test is visible in the first winding term. This order alone does not determine a usable waiting time.

## 2. The cost of reading early

By taking the coefficient on the circle of radius $e^\alpha$ in the [Bessel generating function](https://dlmf.nist.gov/10.12.E1),

$$
|J_{2km}(2t)|\le \exp(2t\sinh\alpha-2km\alpha),\qquad \alpha>0.
$$

Use $|A|\le1$ and sum the geometric series. For all phases,

$$
|p_\phi-p_0|\le
\frac{8\exp(2t\sinh\alpha-2m\alpha)}{1-\exp(-2m\alpha)}.
$$

At $t\le\lambda m$, $0<\lambda<1$, choose $\cosh\alpha=1/\lambda$. The exponent is at most $-2m(\alpha-\tanh\alpha)$. Any fixed fractional shortening therefore costs exponentially many launches at fixed confidence. Small tails do exist before the circuit is complete.

For $m=64,t\le32$ even $\alpha=1.3$ gives less than $8\cdot10^{-25}$. Couple the two candidate experiments using the same uniform random number at every binary test while their records agree. The chance their records ever differ in $N$ launches is at most $8N\cdot10^{-25}$, including adaptive waits. Both errors below one percent require a difference above 0.98 in the probabilities of declaring ordinary.

## 3. A noisy test with a finite count

For $m=64$ discriminate ordinary from $\cos\phi\in[-1,0]$. Set $t=66.366$. With $X=J_0(2t)$ and $Y=2J_{128}(2t)$ the [rational check](loop.py) gives

```math
0.0692548<X<0.0692549,\qquad
0.2626295<Y<0.2626296,\qquad
|A_\phi-X-Y\cos\phi|<10^{-40}.
```

It brackets the power series by consecutive sums after the terms start decreasing, with the winding tail bounded by the contour estimate at $\alpha=1$.

Allow a Hermitian generator error of operator norm at most $10^{-4}$ and an absolute timing error at most 0.01. Integrating the difference of evolutions at the assigned time and then shifting the actual time bounds the amplitude error by $`t\,10^{-4}+0.01(2+10^{-4})<0.02664`$. The ideal norm is at most two. The ordinary amplitude begins at $X+Y$ up to the tail. The absolute alternative amplitude is bounded by $\max(X,Y-X)$ plus the tail.

Model the conditional click probability as $b_0+0.94p_{\rm actual}$ with $0.001\le b_0\le0.003$. The bounds must hold on every fresh trial given its history. The ordinary click probability exceeds 0.088 and every alternative is below 0.049.

**Declare ordinary for at least 67 clicks in 1,000 trials.** Comparison with binomials at 0.088 and 0.049 gives respective error bounds below 0.00652 and 0.00699. The comparison uses common uniform draws and remains valid under drift within the conditional bounds. The script evaluates both binomial tails by integer arithmetic. These tolerances are assumptions for a possible apparatus. There is no hardware validation here.

## 4. How many launches does a longer ring require?

Now assume perfect propagation and timing. Let the calibrated detector have click probability $b_0+g p$ with fixed $g>0$, $b_0\ge0$, $b_0+g\le1$. Bound each wait by $Cm$ for any fixed $C>1$. Count fresh, separate launches at fixed target error, say one percent. For large $m$ the best possible orders are

| Alternative to ordinary | No false clicks, $b_0=0$ | Fixed false clicks, $b_0>0$ |
|---|---:|---:|
| Fixed $-1<\cos\phi<1$ | $\Theta(m^{2/3})$ | $\Theta(m^{4/3})$ |
| $\cos\phi=-1$ | $\Theta(m)$ | $\Theta(m^{5/3})$ |
| Unknown $1-\cos\phi\ge\eta$, $0<\eta\le2$ | $\Theta(\max(m^{2/3}/\eta^2,m))$ | $\Theta(\max(m^{4/3}/\eta^2,m^{5/3}))$ |

The first row allows constants depending on the fixed phase. The last row permits a shrinking resolution $\eta$. In particular, near phase zero $1-\cos\phi$ is quadratic in the phase. A fixed absolute systematic error in probability can eventually hide every signal here.

**A schedule attaining the orders.** Choose the first $t\ge m$ of the form $\pi/8+j\pi$. It is less than $m+\pi$. The timing makes the ordinary, zero-winding contribution positive near its oscillation maximum. At this wait let $X=J_0(2t)$ and $Y=2J_{2m}(2t)$. Then

$$
X\sim(\pi m)^{-1/2},\qquad Y\sim2\mathrm{Ai}(0)m^{-1/3}.
$$

These follow from the [large argument expansion](https://dlmf.nist.gov/10.17.E3) and [turning point expansion](https://dlmf.nist.gov/10.19.E8), [uniform near the turn](https://dlmf.nist.gov/10.20.E4). More generally at $t=m+s m^{1/3}$ for bounded $s$, the leading term of $Y$ is $2m^{-1/3}\mathrm{Ai}(-2s)$ with additive error $O(m^{-1})$. Thus the transition has a width of order $m^{1/3}$.

Write $c=\cos\phi$ and $r=1-c$. Terms with $k\ge2$ are exponentially small at the assigned wait. In $A_0-A_\phi$ their sum is $O(r e^{-a m})$ for some $a>0$ by $1-\cos(k\phi)\le k^2r$. Since $A_0>0$,

```math
\sqrt{p_0}-\sqrt{p_\phi}
=\min(A_0-A_\phi,A_0+A_\phi)
=\min\big(rY+O(r e^{-am}),\,2X+(1+c)Y+O(e^{-am})\big).
```

For a sign reversal $c=-1$ the leading winding contribution flips sign. Squaring hides its size and only the smaller zero-winding reference reveals the change. This is why the largest phase reversal can be harder to detect than a quarter turn.

For the unknown alternative the smallest root gap has order $\min(\eta m^{-1/3},m^{-1/2})$. The probability gap is smaller by a factor of order $m^{-1/3}$ since the sum of the roots has that order. At a fixed phase with $`-1<c<1`$ the root gap has order $m^{-1/3}$.

**Turning gaps into sample counts.** For binary laws define $d^2=\sum_i(\sqrt{P_i}-\sqrt{Q_i})^2$. At these waits and zero background, $d$ has the order of the root gap. Positive fixed background makes it of the order of the probability gap. The affinity $\sum_i\sqrt{P_iQ_i}=1-d^2/2$ multiplies for independent launches. Compare ordinary with the largest alternative click probability. The likelihood test is a threshold on total clicks, so every smaller alternative is covered. The sum of the two errors is bounded by the product affinity since $\min(x,y)\le\sqrt{xy}$. Order $1/d^2$ launches suffices.

## 5. Why changing the waits cannot improve those powers

For $m/2\le t\le Cm$ the contour bound leaves only finitely many winding orders depending on $C$. Each contributes $O(m^{-1/3})$. All except at most one contribute $O(m^{-1/2})$.

To see this, use the Fourier integral with phase $2km\theta-2t\sin\theta$ on $[0,\pi]$. Remove intervals of length $m^{-1/3}$ at the endpoints. Elsewhere the second derivative is at least a constant times $m^{2/3}$. A second derivative lower bound $L>0$ gives an integral bound $O(L^{-1/2})$ by separating the region where the first derivative has size below $\sqrt L$ and integrating by parts on either side. When $|t-km|\ge m/3$ one can instead remove small **constant** endpoint intervals depending on $C$. There the monotone first derivative stays of size at least a constant times $m$, giving $O(m^{-1})$ by parts. The interior gives $O(m^{-1/2})$. Only one integer $k$ can violate this separation.

Consequently the root gap in absolute value is at most $O(r m^{-1/3})$ at all these waits. For the sign reversal split the amplitude into sums $E,O$ of even and odd windings. The two absolute amplitudes differ by $2\min(|E|,|O|)$, which is $O(m^{-1/2})$ since only one parity can have a turning term. The probability gaps gain a further $O(m^{-1/3})$ factor. These bounds on $d$ also hold for the early waits. Here are details near the probability endpoints.

* For $1\le t\le m/2$ the contour bound with the $k^2 r$ factor gives an exponentially small amplitude difference proportional to $r$. The absolute zero-winding term is uniformly below one by its integral representation, continuity and decay. Taking the square root of the no-click probability therefore costs a bounded factor.
* For $`0<t\le1`$ choose $\alpha=\log(m/t)$. The difference is $`O(r(\sqrt{\mathrm e}\,t/m)^{2m})`$. In the ordinary mode sum the mean squared frequency is two and the frequencies are at most two. Thus $1-A_0$ is bounded below by a positive constant times $t^2$ and $1+A_0\ge1+\cos 2>0$. The no-click square root costs at most order $1/t$. At zero time both laws agree.

For an adaptive schedule whose every conditional binary distance is at most $d_\ast$, summing over the final outcome and iterating gives transcript affinity at least $(1-d_\ast^2/2)^N$. By Cauchy–Schwarz total variation is at most the square root of one minus squared affinity, hence at most $\sqrt N d_\ast$. Constant discrimination advantage requires order at least $1/d_\ast^2$ trials. Apply this separately to $r=\eta$ and $c=-1$ for the composite row. This proves the table under the stated deadline.

## 6. Checks and limits

Run `python loop.py --matrix` with NumPy and SciPy to reproduce [the output](loop.txt). The script compares 3,570 complex return amplitudes from direct diagonalization with the mode and winding formulas. The finite inequalities and large-ring mode sums also run with the standard library alone. The asymptotic argument is a paper proof.

The bounds do not cover coherent queries across launches, extra detectors, or waits growing faster than $m$. They require survival of the coherent signal. For example, independent phase-blind erasure with fixed positive rate $\gamma$ leaves at most $e^{-\gamma m/2}$ of the launches at waits above $m/2$. Earlier waits already have exponentially small gaps. Even with flagged erasures, polynomially many launches then fail. A measured failure would have to be interpreted against these resource assumptions.
