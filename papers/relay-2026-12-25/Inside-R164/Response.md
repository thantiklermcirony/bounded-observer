# Can two pooled readings recover a response law?

**R164 · A finite comparison of means, with an explicit resolution bound**

[Three pulses](README.md) · [A fourth direction with errors](Residual.md) · [Replay](Checks.md)

A control changes how another control is seen over time. Here is a test using two averages at a time. It requires access to a specific correlation and a calibrated trace on the whole active space.

## 1. The observations

Work with a finite real linear space $S$ of traceless Hermitian controls with at least one noncommuting pair. Let $d=\dim S$ and $h(X,Y)=\tau(XY)$ using the normalized matrix trace. Inner products of the physical control matrices, or their zero-time correlations, must be available. The positive adjoint structure of the matrices is an input. We impose no prior distance table on the labels.

Choose any $h$-orthonormal basis $E_i$. Test each axis $X=E_i$ and each normalized sum $(E_i+E_j)/\sqrt2$ for $`i<j`$. For every such $X$ take an orthonormal basis of its perpendicular subspace in $S$ as the probes $Y$. This gives $N=(d-1)d(d+1)/2$ pairs. Pool with equal positive weights. Write

$$
C_{XY}(t)=\tau(Y e^{itX}Y e^{-itX}),\qquad c(t)=N^{-1}\sum_{X,Y} C_{XY}(t),
$$

$$
V(t)=\frac{1+c(2t)}{2}-c(t)^2 .
$$

One realization prepares $(I\pm aY)/D$ in dimension $D$ with $`0<a\le1/\|Y\|_{\rm op}`$. Half the difference of the evolved means of $Y$, divided by $a$, is the required correlation. Repeating with a uniformly selected pair implements the pooled mean. The number of settings, their calibration and repeated preparations still matter.

**The key observation.** In the eigenbasis of each $X$, assign weight $|Y_{jk}|^2/(DN)$ to the gap $\omega=|x_j-x_k|$. These weights sum to one across the entire experiment. They include all matrix components even when a direction leaves the proposed control space. Then $c(t)=\mathbb E\cos(t\omega)$ and $V(t)=\mathrm{Var}(\cos(t\omega))$. Degeneracies and zero gaps are included.

## 2. Exact equivalence

With a supplied gap ceiling $L>0$, take any $`0<t\le\pi/L`$. Then $V(t)=0$ is equivalent to the following law on the whole control space for some $k>0$.

$$
[X,[X,Y]]=k\big(h(X,X)Y-h(X,Y)X\big). \tag{1}
$$

**Proof.** Cosine is one-to-one on the allowed interval, so all visible gaps on all the tested pairs have the same magnitude $\sqrt k$. If all are zero the basis commutes, excluded by hypothesis. Entry by entry, each double commutator on a tested pair is $kY$. For a tested axis extend by linearity in $Y$, since its parallel component has zero double commutator. The residual of (1) is homogeneous quadratic in $X$. Its coefficients vanish on the basis and on normalized pair sums, so polarization gives (1) everywhere. Conversely (1) restricts the entries of each perpendicular probe to that gap, so $V(t)=0$ at all times.

**Without an upper bound.** Use three positive times with pairwise irrational ratios and check the variance at each. Two gaps giving identical cosines at a time must have their difference or their sum an integer multiple of $2\pi/t$. Some sign recurs at two times, so the corresponding difference or sum vanishes. Nonnegative gaps then coincide. Exact probability and timing equalities are idealizations.

**Two times can be fooled.** For any positive distinct $t,u$, take the two positive gaps $\pi/t+\pi/u$ and $|\pi/t-\pi/u|$. Their cosines agree at both times. To realize them use two Pauli triples on diagonal blocks, multiplied respectively by half the two gaps. Normalize all three axes by the same factor to make them trace-unit, and multiply both time labels by the original trace norm. This gives a common rescaling of the counterexample. To keep the prescribed times and trace normalization simultaneously, the two squared half-gaps must straddle one or a different construction is needed. In particular one may take $t=\pi/\sqrt{3}$ and $u=\pi$, for which the average squared half-gap is exactly one. All perpendicular pairs in this example see both gaps and fail (1), yet both pooled variance tests vanish. This shows why two irrationally related times alone are no general guarantee.

## 3. A finite error bound

Assume $tL\le\pi/2$ with $t>0$. Choose a proposed $k\in[0,L^2]$ and put $a=\cos(t\sqrt k)$. The observable nonnegative score is

$$
B=\tfrac12(1+c(2t))-2a c(t)+a^2=V(t)+(c(t)-a)^2 .
$$

Use $D_XY=[X,[X,Y]]$ and normalized Hilbert–Schmidt norm. Then

```math
\frac1N\sum_{\rm tested}\|D_XY-kY\|_2^2 \le \frac{\pi^2}{t^4} B .
```

Indeed the absolute derivative of $z\mapsto\cos(t\sqrt z)$ for $0\le z\le L^2$ is at least $t^2/\pi$, since $\sin v/v\ge2/\pi$ on this interval of angles. Compare each squared gap with $k$, square and sum its weighted error. If the two means have certified errors $\epsilon_1,\epsilon_2$, add $2|a|\epsilon_1+\epsilon_2/2$ to the calculated score for an upper bound. This is deterministic on the event that both interval bounds hold and remains valid for a data-dependent choice of $a$ on that event. It does not set a shot budget.

**Off the measured axes.** Set $r=\pi\sqrt{NB}/t^2$ using any valid upper bound on $B$. For a tested axis the residual operator on the probe span has norm at most $r$ by Cauchy over that axis's orthonormal basis. The parallel part is zero. For a general trace-unit $X=\sum x_i E_i$ the diagonal coefficients of the quadratic residual have norm at most $r$. Each mixed coefficient is twice a normalized pair-sum value minus the two diagonal values and has norm at most $4r$. Since $`\sum_{i<j}|x_i x_j|\le(d-1)/2`$, the residual on any unit pair is at most $(2d-1)r$. This bound depends on the number of control labels and the supplied gap ceiling, with no additional factor for matrix dimension. [Residual](Residual.md) gives a separate quantitative test for an oriented trace signal in the presence of a fourth direction.

## 4. What the law gives

Let $G=kh/4$. The coefficient of $Y$ independent of $X$ fixes $G(X,X)$ uniquely, hence fixes $G$ by polarization. For the measured calibration the scale is $k=(\arccos c(t)/t)^2$ when the true gaps all agree and $tL\le\pi$. Polarizing (1) gives

$$
[[X,Y],Z]=4(G(Y,Z)X-G(X,Z)Y).
$$

Subtract the right side. The residual is antisymmetric in the first two slots and vanishes when the first and third coincide. Polarization makes it alternating. Its cyclic sum vanishes by Jacobi, so it vanishes. For $G$-orthonormal $X,Y$ the skew-Hermitian $[X,Y]/4$ generates a rotation of their plane fixing its perpendicular space. All proper rotations are products of these. These conjugations need only exist in the mathematics to imply the trace symmetry. The pulse experiment testing an attempted reversal requires additional physical access.

**Two distinct levels along one axis** suffice to recover the two-level algebra. Every unit axis is unitarily conjugate to its negative for $d\ge2$ and all unit axes are conjugate. Hence they share two eigenvalues $\pm s$, so $X^2=s^2 I$ on unit axes. Polarization gives $XY+YX=2s^2G(X,Y)I$. Evaluating (1) on a perpendicular unit pair gives $4s^2Y=4Y$, fixing $s=1$. Without this extra premise the collective sum of two Pauli systems obeys the response law in common units and has three levels along an axis.

This is a converse measurement theorem within finite Hermitian dynamics. It does not derive unitary time evolution, availability of the trace or the control space from bounded observation. Finite errors bound the stated algebraic residuals. No reconstruction of a nearby exact representation follows here.
