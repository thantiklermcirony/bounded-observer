# Which kind of clock makes a single unread wait sufficient?

**Daniel John Murray · The Bounded Observer · R462 · Written theorem for review**

[Guide](README.md) · [How to test the motion](Bell.md) · [Clock examples](clock.py) · [Output](clock.txt)

Suppose an observer knows which experiment was performed before a bell and which was performed afterwards. It has no record of the duration between them. Can the observer build an ordinary least-squares comparison of candidate frequencies from such records?

[The discrete theorem](Ticks.md) starts with integer counts. It reaches the same continuous response under consistent refinement.

## What simplicity costs

Give the wait $W\ge0$ any fixed probability law, independent of the process. Its response to a single oscillating mode of angular frequency $x$ is
$$
 h(x)=\mathbb E e^{ix W}=a(x)+i b(x).
$$
The time parameter is additive. Both phase quadratures are available as expectations. A score formed linearly from the results of one such waiting interval and known constants must lie in the real span of $1,a,b$. By one interval we mean one per sample, with the same law in every setting. Repetitions are needed to estimate expectations.

Ask for three properties of a scalar loss $s(x,y)$ for a proposed frequency $y$.

1. At each $y$ it is in that span as a function of unknown $x$.
2. For every $x$ it is a polynomial of degree at most two in $y$, with no range restriction on either frequency.
3. It is nonnegative and equals zero exactly at $x=y$.

These are design requirements for a comparison, **not** axioms of time. The second permits fitting by measuring finitely many coefficients once. The third makes agreement identifiable even for signed frequencies. Testing individual modes is meaningful within the exchange framework. On a sector where a swap has both signs, a matrix unit between its two eigenspaces has an arbitrary gap when the generator is any real multiple of that swap. In an irreducible sector the exchange algebra contains that matrix unit.

**Theorem.** These requirements are possible precisely for

```math
 W\sim p\,\delta_0+(1-p)\mathrm{Exp}(\lambda),\qquad
 0\le p<1,\quad\lambda>0 .
```

Up to an overall positive constant the only loss is
$$
 s(x,y)=\frac{(x-y)^2}{\lambda^2+x^2}.
$$
If a bell takes positive time almost surely, the only waiting law is exponential. The rate sets the time unit. No geometry or energy scale fixes its value here.

## Proof

For fixed $x$, a real quadratic with a unique zero at its minimum factors as $w(x)(x-y)^2$ with $w(x)>0$. A constant or linear function cannot qualify. Evaluate at $y=0,1,-1$ and take sums and differences. Each of $w,xw,x^2w$ lies in the span of $1,a,b$. These three functions are independent since a quadratic vanishing on the line is identically zero. Thus the two spans are equal. In particular
$$
 1/w(x)=A+Bx+Cx^2
$$
is a positive polynomial $D(x)$. It has degree two since $x^2w$ is bounded. The span is closed under reflection because $a$ is even and $b$ odd. Consequently $w(-x)=q(x)/D(x)$ for a polynomial $q$ of degree at most two. The identity $D(x)=q(x)D(-x)$ forces $q$ to be constant by degree, and evaluation at zero gives one. Hence $B=0$ and $A,C>0$.

With $\lambda=\sqrt{A/C}$, parity, boundedness and $h(0)=1$ give, for real $p,k$,
$$
 h(x)=p+(1-p)\frac{\lambda^2}{\lambda^2+x^2}
       +i k\frac{\lambda x}{\lambda^2+x^2}.
$$
This is the Fourier transform of a finite signed measure putting mass $p$ at zero, weight $(1-p+k)/2$ on a positive exponential of rate $\lambda$, and weight $(1-p-k)/2$ on its reflection. Uniqueness of the characteristic transform of finite measures forces that signed measure to be the waiting law. The negative half-line must have zero weight, so $k=1-p$. Positivity gives $0\le p\le1$. The value one would collapse the span. This proves necessity, including clocks with atoms and singular distributions.

For sufficiency, subtract the known idle part and divide by $1-p$ to get $h_0(x)=\lambda/(\lambda-ix)$. Then

```math
 1-\mathrm{Re}\{(1-iy/\lambda)^2 h_0(x)\}
   =\frac{(x-y)^2}{\lambda^2+x^2}.
```

The right side is $C$ times the original loss. This completes the proof. [Selected algebraic steps](Motion.lean) are formalized.

## Breaking the conclusion by relaxing one premise

A clock with gamma shape $1/2$ and rate one has $h(x)=(1-ix)^{-1/2}$. Write $\theta=\arctan x$, $\phi=\arctan y$. Then $`h(x)=\sqrt{\cos\theta}\,e^{i\theta/2}`$. A single-wait loss is

```math
 (\cos\phi)^{3/2}-\mathrm{Re}\!\left(e^{-3i\phi/2}h(x)\right).
```

This is nonnegative and vanishes only at $x=y$. Indeed the derivative of the projected response in $x$ has sign $-\sin(3(\theta-\phi)/2)$. Its only interior maximum occurs at $\theta=\phi$, where the value is positive. Additional extrema are minima, and both endpoints at infinity have value zero. The loss is bounded in $y$ and nonconstant, so it is not quadratic. Thus a successful unread clock need not be exponential.

A finite list of positive waiting times cannot give a uniform substitute at all frequencies, even if nonquadratic scores are allowed. Simultaneous recurrence brings all their phases arbitrarily close to one at arbitrarily large frequencies. For example, group successive integer multiples of the phase vector into small cubes on the torus. Two multiples in one cube give a near return by subtraction. Finer cubes give unbounded return times or a fixed exact return whose multiples work. Any score affine in the two quadratures at fixed $y=0$ is therefore arbitrarily close to zero again. This rules out a positive separation margin against all sufficiently high frequencies. For a fixed clock grid there are exact aliases.

## Even a small atom at positive time prevents universal affine scoring

For this claim drop the degree bound but keep properties 1 and 3 for every real frequency. Consider the compact convex hull $K$ of the closure of the complex response curve $h(\mathbb R)$. At each $y$, the affine score on the plane is nonnegative on $K$ and vanishes at $h(y)$ alone **among points of the curve**. Thus $h$ is injective and every image point is on the boundary of $K$. If the hull were a segment, only its two endpoints could be individual minimizers on the curve. Continuity and injectivity rule that out.

The boundary of a compact planar convex body with interior is a topological circle, as seen by radial projection from an interior point. The continuous injective path $h$ on the line therefore has limits at both ends. Indeed lift the radial angle continuously to the line. It is injective, hence strictly monotone, and its range has length at most $2\pi$ since a full repeat would identify two boundary points. In particular $h(x)$ has a limit as $x$ goes to positive infinity.

For fixed real $s$, Fubini and bounded convergence give

```math
 \Pr(W=s)=\lim_{T\to\infty}T^{-1}\int_0^T e^{-isx}h(x)\,dx .
```

Replace $h$ by its limiting value. The average error tends to zero and the remaining average vanishes when $s\ne0$. Hence even a single atom at a positive time rules out every such affine comparison over all real frequencies. An atom at zero is allowed and is exactly the limiting response. The argument does not prohibit multiple different waiting laws, additional readings, or a bounded frequency range.

**All gamma shapes.** For a gamma clock of shape $\nu>0$ at rate one, a universal affine comparison exists exactly for $0<\nu\le1$. In that range use $h=(1-ix)^{-\nu}$ and the loss
$$
 (\cos\phi)^{\nu+1}-\mathrm{Re}(e^{-i(\nu+1)\phi} h(x)).
$$
The projected response has derivative of sign $-\sin((\nu+1)(\theta-\phi))$. Since $(\nu+1)\pi\le2\pi$, its unique interior maximum is at $x=y$. Both endpoint limits are zero. For $\nu>1$ the limiting point zero would lie on the boundary of the convex hull by the preceding boundary argument. A supporting line there must place all phases in a single closed half-plane. But the continuously traced angle $\nu\arctan x$ ranges over an interval of length $\nu\pi>\pi$. This is impossible. Within this family the threshold corresponds to standard deviation equal to the mean. The classification says nothing about arbitrary clocks merely from their mean and variance.

## Where this leaves a finite observer

An exponential wait is a resource. The theorem does not derive it from finite memory, and no finite discrete schedule realizes its response uniformly. If an independently assessed frequency range $|x|\le X$ is available, truncate an exponential at $L$ and round down to a grid of step $\Delta$. Coupling both clocks to the same draw bounds the characteristic response error by
$$
 X\Delta+2e^{-\lambda L}.
$$
The first term uses $|e^{iu}-e^{iv}|\le|u-v|$, the second charges the entire tail. The score error at proposal $|y|\le Y$ is at most $(1+Y^2/\lambda^2)$ times that amount. Thus the ideal and finite clock cases make different promises.

For context, [Puri and Rubin](https://doi.org/10.1214/aoms/1177696709) studied waiting laws via equality in distribution with the absolute difference of independent copies. Our hypotheses refer to accessible functions of the unknown frequency and the degree of the comparison. The [source notes](Context.md) discuss related approaches. No priority claim is made.
