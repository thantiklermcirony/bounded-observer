[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R105/Counter/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# How much memory prevents a false turn?

[R105](../README.md) · [Cycle bound](../Source/README.md) · [Dust oscillator](../Fields/README.md) · [Check](../../../../papers/observation-2026-12-24/Inside-R105/Counter/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R105/Counter/results.txt)

A finite counter that wraps around can make a steadily advancing clock appear to slow down. Here is a way to choose its size from the energy that runs the clock. This argument concerns the continuously running standards in Source. The controlled phase tests use a different apparatus.

## 1. Two interior windows

Use the five scalar marks $-0.78,-0.38,0.02,0.42,0.82$ in the example in Source. Write $x$ for the **scalar** reading in this section. Save the counts in just the middle two intervals, each of width $h=0.4$. The history is assumed to extend over all five marks. Use $D=10^6$, $N=1$, $\gamma=1$. For the block of two adjacent intervals, the flanking marks guarantee at least $h$ more scalar time in either direction at every point.

The increasing rest phase in cycles has derivative $mV/(4\pi\sqrt{\gamma D})$. Put $a=mN/D$. On the expanding Einstein branch, $d\log V/dx\ge\sqrt{a V}$ from the rest energy alone. Integrating toward larger volume gives $h\le 2/\sqrt{a V}$ at any point in the block. Time reversal gives the same result on a contracting branch. The turning model obeys the weaker bound $h\le\pi/\sqrt{a V}$ in [Source](../Source/README.md). Therefore the count per interval is bounded by
$$
n_E\le\frac{\sqrt D}{\pi N\sqrt\gamma h}<796,\qquad
n_B\le\frac{\pi\sqrt D}{4N\sqrt\gamma h}<1964 .
$$
The ceiling uses the observation interval and the source assumptions. Without control of $D,N,\gamma$ the numerical size would not be justified. The worst supported integer count is below 2048, so **11 bits per interval** suffice. These are logical states. No claim of the least possible memory is intended.

With an unknown starting phase, counting full crossings of a fixed angular mark yields either the floor or ceiling of the number of cycles. The B integrals in the simulation are $16.506085$ and $16.717128$. Each output is 16 or 17. Any interpretation consistent with both observed counts and absolute error at most one has both true counts in $[15,18]$. Neither orientation of E fits. Its larger count would have to be at least $e^{0.4}$ times the smaller, whereas $`18/15<1.4<e^{0.4}`$. This test needs no estimate of the optical wavelength.

## 2. An explicit reversible classical register

Use the internal vector and conserved comoving current of [Material](../Material/README.md), with **unmodulated** oscillator and radiation. Write $\vartheta=\theta/(2\pi)$ for rest phase in cycles. For each register choose a Hermitian $G$ with $e^{-iG}$ the cyclic shift on $d=2048$ sites. It is diagonal in the discrete Fourier basis with eigenvalues $2\pi j/d$ for a suitable choice of Fourier sign. Subtract its mean eigenvalue. This changes only an overall phase per complete shift. Start both registers at site zero. The expectation of either traceless generator is zero because all Fourier weights are equal.

Let $g(\vartheta)$ be a smooth nonnegative periodic contact of integral one per cycle and support in an arc of width $0.0005$ cycles. Let $f_i(x)$ be smooth windows equal to one inside their intervals and zero outside, except for transitions within $10^{-8}$ scalar units of each boundary. Add to the current action

```math
-\int d^4x_{\rm spacetime}\ J^\mu
 \sum_i z^\dagger G_i z \, f_i(x)\,g(\vartheta)\,\partial_\mu\vartheta .
```

The symbol $x$ inside $f_i$ denotes the scalar reading on that event. The angular differential is well defined on the nonzero oscillator orbit. The two generators commute. The internal vector evolves by these generators, both expectations remain zero and the added contribution to the other classical equations vanishes on the prepared sector. This coupling has no prescribed external time dependence.

A complete contact inside one window advances that register one site. If no contact overlaps a transition, both readings are exact integer crossing counts. Access later is possible while both couplings remain off. For the transition regions replace $h$ in the pointwise volume bound by $h-10^{-8}$. This bounds either cycle speed there by 4910 per scalar unit. With a uniform initial phase independent of the trajectory the chance of a contact touching any of the three transition regions is at most
$$
3(0.0005+2\cdot10^{-8}\cdot4910)<0.0018 .
$$
There is no independence assumption between boundaries. Uniform initial phase is a preparation assumption. An adversarial initial phase could land in a transition. The chance bound pertains only to this mechanism.

The discrete output comes from a continuous classical internal vector restricted to a prepared orbit. The switching gradients are very large. The argument pays the rest and radiation energy and assumes degenerate reversible storage. A quantum state with zero mean generator has nonzero fluctuations. This proof does **not** bound the resulting quantum disturbance. The [finite quantum calculation](../Clock/README.md) treats a different, binary comparison. Combining exact counts, finite switch resources and full quantum backreaction remains open.
