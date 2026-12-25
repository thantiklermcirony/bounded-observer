# What could a count tell us about the law of time?

[Guide](README.md) · [Material law](Main.md) · [Limiting distribution](Limit.md) · [Locality](Paths.md)

The law of timing in Main was specified in advance. Here we ask what could be learned by running a family of such comparisons. The difference between a mean rule and a spectral rule matters. This argument concerns the spectral class.

## 1. Detecting curvature without the overall phase

At a variable background energy per constituent $e$, postulate a common generator $N h(e+u S_Z/N)$ in a calibrated independent variable. Suppose $h$ is twice continuously differentiable and the two matched free windows use $u=\pm s b(t)$ with identical integration weights. Both shifted intervals stay in the domain. On fluctuations $S_Z=\sqrt N y$ the net phase after removing the common term tends locally uniformly to
$$
 -s^2 B_2 h''(e)y^2 .
$$
This follows by the second difference with continuous second derivative. The argument of [Limit §1](Limit.md) then applies with quadratic strength $K=-s^2 B_2 h''(e)$. Any affine addition to $h$ cancels. A physical clock calibration of the slope is separate. A preparation-dependent common rate can violate the premise of a single spectral function.

For ideal preparation and inverse rotation the blank probability is $p_0=(1+4K^2)^{-1/2}$. Counts determine $|K|$ but lose the sign. With equally calibrated control shears $\chi$ on both sides the matrix calculation instead gives
$$
 \nu=[2K(1+16\chi^2)-4\chi]^2 .
$$
Thus the control must be included in the inversion. The same strength can arise from ordinary interactions. These counts alone cannot identify a gravitational mechanism.

## 2. How to recover a sign

A known reference shear $K_0$ about the same axis, if available, shifts $K$ to $K+K_0$. With ideal control, writing $R(p)=(p^{-2}-1)/4$, one obtains
$$
 K=\frac{R(p_{0,\rm ref})-R(p_0)-K_0^2}{2K_0}.
$$
This requires a separately calibrated nonzero reference. A second option uses the signed covariance of the collective quadratures before copying. For ideal control the limiting state is $e^{iK Q^2}|0\rangle$, for which $\langle(QP+PQ)/2\rangle=4K$ by the shear identity. Different axes would have to be read on separate preparations. These are additional operations, outside the certified five-window count.

## 3. A criterion for the square root

Suppose weak independent gaps give $h'(e)>0$ with a fixed energy origin and signed comparisons determine $h''(e)$ on a connected positive interval. Define
$$
 R(e)=-2e h''(e)/h'(e).
$$
Then $R=1$ throughout the interval **if and only if** $h(e)=C\sqrt e+D$ with $C>0$. Indeed $`(\sqrt e\,h'(e))'=0`$. More generally the ratio of $`\sqrt e\,h'(e)`$ at two energies obeys

```math
 \left|\log\frac{\sqrt{e_2}\,h'(e_2)}{\sqrt{e_1}\,h'(e_1)}\right|
 \le\frac{\varepsilon}{2}|\log(e_2/e_1)|
```

if $|R-1|\le\varepsilon$ between them. Integrate the logarithmic derivative. This isolates an observable consistency requirement. Finite calibration points by themselves cannot enforce it on a continuum.

There is an important catch. Calibrating every slope according to the original common Friedmann relation already determines a universal spectral function up to a constant by integration. The new information in the fluctuation comparison is whether the evolution is consistent with **using that very function on superposed energies**. An independent law for fluctuations could use the same background slopes with a different shear. Also, neither the sign nor the required continuum of comparisons has been supplied by a measured data set here.

## 4. Where a universal interpretation fails

A mixed phase comes from sharing the scale. [Cells](Cells.md) shows that a fixed probe can lose that phase as the volume that supplies one scale increases. [Paths](Paths.md) shows that imposing independent advances of two clocks with exact simultaneous gap calibration counts the mixed term twice. A physical model must specify which regions share a dynamical reading, how the clock records are compared and how interactions propagate between them. The single density law explains how to schedule gates **within** one uniform mode. Extending it to an unconditional interaction between distant systems is unsupported.
