# A finite-error test for one hidden stop rate

**Daniel John Murray · Bounded Observer R421 · 30 December 2026 · Scan design**

[Model](../Draft-R420/Dependent.md) · [Control](angle.py) · [Output](angle.txt)

At a known drive $l>0$ and variable detuning $u$ the [pointer](../Draft-R420/Pointer.md) reports the two-vector

```math
 v(u)=(1-Z_*,-Y_*)=\mathbb E\frac{l(l,R)}{(D-u)^2+R^2+l^2}.
```

Assume a fixed joint law of signed difference $D$ and positive rate $R$, with the same conditional exponential wait and fixed controlled evolution as in R420. No bound on the number of points or their location is needed here.

**Refutation at two detunings.** One constant rate forces all these vectors to be parallel. For two observations $(a,b),(c,d)$, component errors of size at most $e$ can change the determinant by at most
$$
 e(|a|+|b|+|c|+|d|)+2e^2.
$$
Expand the two products. If this bound is below $|ad-bc|$, the common-rate explanation fails within the model. For two equally weighted energy levels 0 and 1 take $D=E_1+E_2-2E_3$ and $R=1/5$ on $D\le0$ and $5$ otherwise. At drive 1 and detunings $-1,2$ the exact determinant is $541143500/22579082253$. The entire box of radius 0.01 around the predicted readings excludes zero by more than 0.0161. A nonzero determinant can also arise from rates varying independently of the hidden energies. It refutes the constant-rate claim only.

**A bound on how much could be hidden.** Integrate over all detunings. By positivity and the integral of a Lorentzian,

```math
 m=\frac{1}{\pi l}\int_{\mathbb R}v(u)\,du
  =\mathbb E\frac{(l,R)}{\sqrt{l^2+R^2}} .
```

The entire dependence on $D$ disappears, even for correlated $D,R$. This vector has norm at most one. Equality holds exactly for one constant rate because the integrand on the right is a unit vector and its direction uniquely specifies $R$. In fact $`1-\|m\|^2`$ is the total variance of these unit vectors.

Choose any nonnegative unit vector $a=(\cos\theta,\sin\theta)$ and a finite scan interval $I$. Suppose $L$ is a simultaneous lower bound for the projection onto $a$ of the finite integral divided by $\pi l$. Since the omitted projection is nonnegative, $a\cdot m\ge L$. Then for $0<\delta\le\pi/2$,

```math
 \Pr\{|\arctan(R/l)-\theta|\ge\delta\}
 \le \min\{1,(1-L)/(1-\cos\delta)\}.
```

This follows by charging at least $1-\cos\delta$ to each outlying direction. The finite scan can bound an outlier fraction without excluding energies outside the window. A small projection alone proves nothing. An arbitrary fraction of the signal could sit beyond the chosen interval.

For fixed $a,I$, choose each detuning independently and uniformly from $I$. Measure the single Pauli axis $a_1 Z+a_2Y$, obtaining $B=\pm1$. Then $|I|(a_1-B)/(\pi l)$ is an unbiased single-shot estimator of the target finite integral projection. For $n$ independent preparations, subtract $2|I|\sqrt{\log(1/\eta)/(2n)}/(\pi l)$ from its sample mean for a one-sided Hoeffding lower bound at confidence $1-\eta$. Select the axis and window in advance or use fresh data for the bound. Include calibration error separately.

**Cost.** The numerical control uses an abstract three-point mixture with a remote two-percent component. Its finite-scan projection of 0.971184 would allow as much as 21.51 percent outside a 30-degree band before statistical error. A wide uniform scan is inefficient. Even a billion trials on this illustrative window still allow a 0.00611 statistical error at 99 percent confidence by this bound. This is an honest obstacle to an experiment. The practical first test is the determinant. [Test](Test.md) gives a two-drive alternative and a separate control for drift. [Tilt](Tilt.md) avoids the scan if the preparation can change.

The determinant example is exact rational arithmetic. The integral example uses numerical evaluations of elementary functions. Both are synthetic. No formal compiler check or laboratory test is claimed here.
