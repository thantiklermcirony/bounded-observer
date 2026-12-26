# A clock read from the record itself

**Daniel John Murray · The Bounded Observer · R219 · Analytical draft for review**

[Guide](README.md) · [Mechanical recorder](Apparatus.md) · [Calculated experiment](Experiment.md)

A wave travels along a short string each time the recorder moves. At the final snapshot the displacement at a given position is a copy of what the recorder did earlier. The distance travelled since release marks elapsed time in the instrument's own units. Can one infer that scale without being told the string speed, duration, force, coupling strength or launch profile? Here we do it without locating a sharp edge by eye.

## 1 · What is supplied

Use the apparatus, candidate class and bounds of [Apparatus §§1–2](Apparatus.md), including the positive lower spectral bound, two coupled candidate waves, an unknown finite number of actual waves and one visible wave port. Use a common but uncalibrated material coordinate $s$ along every memory string, with known attachment at zero and end at $d$. The linear string law is now $z_{tt}=c^2 z_{ss}$ with unknown $c>0$. Choose tension $\gamma c$ and line density $\gamma/c$, so the outgoing force at the attachment is still $-\gamma q_t$. Before the front reaches the end the string energy is still $`\gamma\int |q_t|^2\,dt\,dx`$ by changing variables to elapsed time. Assume a simultaneous snapshot, uniform recording, spatial coordinates in a fixed affine chart and a known class of sufficiently short trials. There is no supplied time stamp within this snapshot.

Write $T$ for the unknown actual duration. The written length $\ell=cT$ is less than $d$. Assume all allowed durations and speeds are comparable in the following sense. For the proof fix a short reference scale $h$, with $a_0\le T/h\le a_1$ and $c_0\le c\le c_1$ for finite positive constants. The readout list below does not use $h,T$ or $c$. These bounds select the trials for which the conclusion holds. They cannot be silently inferred from the data.

**Theorem.** For all sufficiently small fixed $h$, take the integrals of the single final displacement record $b z(T,x,s)$ against

```math
 \boxed{\qquad \frac{x^\alpha}{\alpha!}\,s^j,\qquad |\alpha|\le4,\quad j=0,\ldots,13 .\qquad}
```

There are $35\cdot14=490$ real scalar integrals over the device region and $0\le s\le d$. If they agree with those of any permitted candidate, the written length agrees, the bare medium reduces to the candidate plane as in [Apparatus §6](Apparatus.md) in **elapsed-duration units**, and the dimensionless instrument parameters and launch moments agree. The quantities determined in the supplied spatial chart include

$$
 \ell,\quad T\alpha_i,\quad T^2G_i,\quad T^2M_{\rm plane},\quad
 T^2\nu,\quad T^2 k,\quad T\gamma,\quad T\beta,\qquad\beta=ab .
$$

For small discrepancies these quantities and the visible future response over fixed bounded frequency and time ranges in the same units are controlled linearly in the discrepancies. Constants can deteriorate severely as the allowed duration decreases. We use redundant measurements to make the argument transparent. No minimality for 490 is asserted.

## 2 · Isolate the unknown length

Use $\tau=t h/T$ separately in each trial, so its duration is $h$ in the proof. With $\theta=T/h$, the rescaled drifts are $\theta\alpha_i$, spatial forms and full mass matrix multiply by $\theta^2$, damping by $\theta$, and the velocity-gain product becomes $\theta\beta$. All continue to obey bounds on a fixed enlarged class. Denote the spatial moment histories of the observed oscillator in these units by $Y(\tau)$, and their candidate versions by $`Y_*(\tau)`$. They start at zero. In particular for the spatial integral without weight

$$
 Y_0(\tau)=(\theta\beta)\tau+O(\tau^2)
$$

with strictly positive leading coefficient bounded away from zero. The corresponding record is $Y(h(1-s/\ell))$ up to $\ell$ and zero beyond. The first two string moments of this unweighted spatial integral satisfy

```math
 \frac{3\int s\,b z\,dx\,ds}{\int b z\,dx\,ds}
   =\ell(1+O(h)).
```

This ratio localizes the front even with no pointwise measurement. In particular for small enough $h$ and then sufficiently small discrepancies of the reports, $`\rho=\ell/\ell_*`$ lies in any chosen fixed neighbourhood of one. Dependence on the fixed $h$ is allowed in converting raw error to relative error.

For $0\le r\le13$ take the dual polynomials $P_r$ of [Apparatus §7](Apparatus.md) with $`\int_0^1P_r(y)y^j/j!\,dy=\mathbf1_{j=r}`$ for $0\le j\le13$. Combine the observed moments using the **candidate** length. For one spatial weight the resulting number is

```math
 A_r(\rho,Y)=\rho\int_0^1 P_r(1-\rho(1-y))\,Y(hy)\,dy .
```

This is the integral of the recorded profile against $`\ell_*^{-1}P_r(1-s/\ell_*)`$ on the **whole** string. Choosing these weights after acquiring the 490 numbers is permissible since they are just polynomial combinations. Let $\eta$ bound all discrepancies $`|A_r(\rho,Y)-A_r(1,Y_*)|`$ on the 35 spatial weights. It is at most a constant depending on $h$ times the largest raw discrepancy, uniformly for the permitted candidates. The directional combinations in the apparatus proof cost only a bounded factor.

The unused constant-order weight is the timing test. At $\rho=1$ its derivative in $\rho$, for the leading profile $Y_0(hy)=(\theta\beta)hy$, is

```math
 (\theta\beta)h\int_0^1 [P_0(y)y-P_0'(y)y(1-y)]\,dy
 =(\theta\beta)h\int_0^1 P_0(y)(1-y)\,dy=(\theta\beta)h .
```

We used integration by parts and the two lowest dual moments. By continuity and the uniform $O(h^2)$ remainder, the derivative stays above $c_2 h>0$ in a fixed neighbourhood of one for sufficiently small $h$. Each of the other derivatives is bounded by $C h$, by the polynomial formula and zero initial displacement.

## 3 · Why a small timing error cannot fake exact agreement

Let $E_{14}$ bound the absolute differences of the fourteenth derivatives of the rescaled histories through order four in space on $[0,h]$. Taylor expansion and the fact that $`Y_0(0)=Y_{*,0}(0)=0`$ give

```math
 |A_0(1,Y_0)-A_0(1,Y_{*,0})|\le C h^{14}E_{14}.
```

Apply the derivative lower bound and the mean value theorem to obtain

$$
 h|\rho-1|\le C(\eta+h^{14}E_{14}).
$$

Applying the upper derivative bound to the other moments, returning to $\rho=1$, and dividing by $h^r$ gives

```math
 |Y^{(r)}(0)-Y_*^{(r)}(0)|\le
 C(h^{-r}\eta+h^{14-r}E_{14}),\qquad 1\le r\le13 . \tag{1}
```

First $E_{14}$ is uniformly bounded by the moment equations. Thus sufficiently short $h$ and sufficiently small $\eta$ place the competitor in the neighbourhood needed in [Apparatus §5](Apparatus.md), including a strictly positive effective coupling. Form $\Delta$ there for the **rescaled** coefficients, launch moments and squared leakages. The stronger derivative difference estimate (5) of that paper gives $E_{14}\le C\Delta$. Apply the three separate checks of that paper to (1). They give

$$
 \Delta\le C_1 h^{-13}\eta+C_2 h\Delta .
$$

Take $C_2 h<1/2$ once for the allowed parameter bounds. This proves the theorem, with the same bounded-band response consequence as in the apparatus proof. In particular exact matching forces $\rho=1$ and $\Delta=0$. Multiplication by the common powers of $h$ now yields the quantities in §1. Use of the full 490 measurements is deliberately simple. The 14 dual weights are a device for proof and postprocessing, not additional time samples.

## 4 · A remaining freedom, and a test that survives it

Replace $T$ by $\sigma T$ for $\sigma>0$, the string speed by $c/\sigma$, the launch velocity by $a/\sigma$, drifts and damping by their values divided by $\sigma$, and all spatial forms and entries of the augmented mass matrix by their values divided by $\sigma^2$. The entire stored displacement field is identical after this change. This follows by composing the trajectories with $t/\sigma$ and retaining the same spatial coordinates. The energy scale can change, but no record of an independently calibrated energy is assumed. Thus the snapshot cannot determine an absolute duration or string speed. It can determine how the dynamics compare **within** the elapsed interval.

The trial need not supply a Euclidean distance in the room. A common invertible affine relabelling has linear part $H$. The displacement vectors $T\alpha_i$ transform by $H$, and $D_i=T^2G_i$ by $H D_i H^T$. The joint list

$$
 D_1^{-1/2} D_2 D_1^{-1/2},\qquad
 D_1^{-1/2} T\alpha_1,\qquad D_1^{-1/2}T\alpha_2
$$

then changes only by a common orthogonal action. Indeed $(H D_1 H^T)^{-1/2}H D_1^{1/2}$ is orthogonal by multiplication. A simple invariant test for a shared cone is that the displayed matrix equals the identity and the two vectors coincide. No tick in seconds or length in metres is needed for that comparison. The choice of the first field as reference is a convention.

The construction still needs a linear material coordinate common to the strings, a rest frame for the array, a common launch and readout slice, a known architecture and access to the final integrals. It has not generated those operations from wave dynamics. A nonlinear unknown reparametrization along the strings or a clock rate varying independently by location could break the argument. The cost of resolving the smallest moments remains substantial.
