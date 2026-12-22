[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Selection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A force the first test cannot see, and a control that can see it

[Guide](README.md) · [Original detector](Visibility.md) · [Scaling proof](Quantization.md) · [Earlier selection example](../Quantum-Trace/Selection.md)

The positive result raises a question of uniqueness. Does compatibility among the gravitating apparatus, quantum signal and physical record select their dynamics? Here is a family where every leading response, noise and visibility test in this chapter stays unchanged. The family can still be separated by changing the experiment. This is a mathematical test between stipulated laws for a scalar apparatus. There is no evidence here for the proposed additional force in nature.

## 1. Leave the leading experiment unchanged

Let $p\ge2$ be an integer, $\mu\ge0$, and $w(T,\mathbf R)$ a fixed smooth nonnegative compact gate with unit integral in the flat clock and rod labels, strictly inside the early window and central ball. Compare the original scalar potential with
$$
 V_\mu=V+\frac{\mu}{2p} w(T,\mathbf R)\psi^{2p}.
$$
Use identical kinetic terms, gravity, launches, slope adjustment, quantization prescription and register pulse in both laws. The added energy is nonnegative and vanishes with all its derivatives at launch because the gate is off. It gives the actual signal force $-\mu w\psi^{2p-1}$ and the reciprocal controller and stress terms. With all these terms kept, the covariant matter stress is conserved on solutions.

At the vanishing-signal background the new potential and its derivatives through order three in the fields are zero. The two reduced generators therefore have identical Taylor coefficients through order three on the entire background orbit. In particular their vector fields agree through order two. The spatial projections preserve this agreement. Thus the limiting register, fluctuations, visibility cost and optimized area at the original scaling are identical for every fixed $\mu$ and $p$. This includes a continuum of different forces, without merely hiding extra particles in a disconnected system.

More generally an analytic interaction of sufficiently high degree escapes any predetermined finite list of derivatives at the zero field. A smooth term flat at zero, for example $w e^{-1/\psi^2}$ continued by zero, can escape all finite orders at once. Smoothness alone does not establish identification from Taylor coefficients.

## 2. Turn off the ordinary signal-to-probe switch

For this test set $\mathbf g=0$ in both laws. Leave $w$ in the candidate law independent of that setting. The calibrated hypotheses must predict how this control acts. If the new interaction would also switch off, this test cannot distinguish it.

Launch the same constant signal $a$ with zero velocity. For $\mu=0$ the constant solution produces no classical record at any amplitude. For $\mu>0$ the leading field changes are
$$
 \psi=a+O(a^{2p-1}),\qquad
 Y=T-S/\sqrt2=a^{2p}Y_{2p}+o(a^{2p}),
$$

```math
 D_{g_*}Y_{2p}=-\frac{\mu}{2p}\,\partial_T w(s,y),
 \qquad Y_{2p}(0)=\dot Y_{2p}(0)=0 .
```

Indeed the initial derivatives of the constant signal vanish, the probe remains zero, and the first interaction appears at degree $2p$ in stress and clock force. The metric change at that order acts on the identically zero background difference and so drops out of the clock equation. In the spatial projection the signal gradient remains zero through lower orders, and the homogeneous metric and controller block has a smooth projected force at order $2p$. The polynomial propagation estimate in [Response](Response.md) again suffices to pass this coefficient to the continuum.

For the late normalized pulse the massless direct cone misses the gate. Use the same interior kernel and integrate by parts in the **flat leading coefficient**.

```math
 -\int(7+s)\,\partial_s w(s,y)\,ds\,d^3y=\int w\,ds\,d^3y=1 .
```

Consequently, at fixed small $H$ after removing the projection in the coefficient,

```math
 \int k h Y\,ds\,d^3y
 =\frac{\mu\,H^3}{16\pi p}\,[1+O(H)]\,a^{2p}+o_H(a^{2p}) .
 \tag{1}
```

The unit normalization belongs to $w$. The coupling $\mu$ remains an input.

## 3. Can a physical register distinguish the two laws in this model?

Use a new signed-gain scale $D_p=x^{2p}H^3/(16\pi p)$ and remove the detector's blank subtraction. Set $\sqrt\eta=\rho D_p$. In [Quantization](Quantization.md) use the same coordinates (1). At fixed $H,N$ the transported detector numerator vanishes to order $2p-1$ along the pure constant position direction. This statement follows already in the Galerkin theory by the degree count in section 2. There are no lower signal powers that would be divided by $D_p$.

Taylor expand in that one direction through degree $2p$, and in the other directions through degree one. After division by $D_p$, pure-position remainders are $O(x)$ times a fixed polynomial weight in the rescaled variables. Each mixed term containing an ordinary displacement and a signal position is $O(x\sqrt\eta/D_p)=O(x)$, with the same convention on polynomial weights. The conjugate displacement divided by $D_p$ is $O(x^{2p-1})$. The remainder of the square root and Egorov estimate work as before. The highest multiplication phase is now proportional to $Q^{2p}$. Its exponential preserves Schwartz space at fixed degree, so the time-evolution comparison still goes through. At the final limits the real statistic for the characteristic function is
$$
 \mu Q^{2p}+\rho L
$$
in the sense that its finite-$`H,N`$ coefficient tends to $\mu$ and the incoming characteristic factor is taken to its prescribed limit. There is no requirement that the linear field $L$ itself converge when its noise diverges.

Choose the incoming Gaussian data such that the visibility at area $\pi$ tends to $v>0.8$, for instance with $\rho=\rho_0 H$ and $\rho_0$ sufficiently small in the independent family. Use register phase zero. Compare two fixed smooth normalized signal wavefunctions, one supported where $|Q|^{2p}<1/3$, the other where $`2/3<Q^{2p}<4/3`$. Such compactly supported wavefunctions have finite occupation for fixed $p$. Use the same detector and the same complement.

* Under $\mu=0$ the two limiting click rates agree.
* Under $\mu=1$ the cosine of the phase is at least $1/2$ on the low preparation and at most $-1/2$ on the high preparation. The limiting click gap is at least $v/2>0.4$.

No input label is required in the detector. For $p=2$ the test needs $\sqrt\eta$ of order $x^4H^4$ to retain visibility with the independent widths. The leading experiment only needed order $x^2H^4$ at the corresponding fixed visibility. Thus higher resolution has a price even before further issues of experimental realization.

With 120 independent observations per group, a predeclared rule rejecting the zero-gap law for a sample gap above 0.2 has each error at most $e^{-120(0.2)^2}<0.009$ **in these limiting hypotheses**. For finite settings one must bound residual baseline differences, model and detector errors before adopting any such count. For example upper null gap 0.02 and lower alternative gap 0.38 instead give a sufficient count of 150 per group at threshold 0.2 and error below 1%. Neither bound is evidence that these preparations have been built.

## 4. Limits on inference

The device uses a clock-controlled matter interaction, a positive kinetic metric on the rods, scalar fields, a chosen branch of Einstein gravity and a specified quantum measurement law. The new test discriminates known changes within that class. Showing that the apparatus can function does not select those inputs. The strongest claim established here is a hierarchy of identifiable orders and their resolution costs, with an explicit family surviving all the original leading tests.

## 5. Checks and a sign that should differ

The [calculation](../../collection/Material-Time/control.py) first replaces the homogeneous energy in [Sector](Sector.md) by $\mu f(T)u^{2p}/(2p)$, with that chapter's unnormalized smooth gate. In this spatially uniform system the direct contribution is present. The coefficient of $a^{2p}$ at time three follows by integrating $W''=-e^{6l}f'(s)/(2p)$ with zero data. The coefficient is negative for these settings. In the three-dimensional late inspection above, the direct cone misses the compact gate, leaving a positive tail. Confusing these geometries would give the wrong sign. The [log](../../collection/Material-Time/control.txt) compares the order of the response, not a common numerical coefficient. The quartic case needed another halving to reach absolute error below $0.001$ in the scaled change. At $a=1/16$ it still missed by $0.00207$.

The same calculation separately integrates the limiting three-dimensional phase law against smooth compact preparation densities. At $p=2$ and visibility $0.90$ the illustrative gap is about $0.871$ for the chosen packets under $\mu=1$ and zero under $\mu=0$. These are calculated consequences of the specified force and phase response. They are not evidence for a new interaction.
