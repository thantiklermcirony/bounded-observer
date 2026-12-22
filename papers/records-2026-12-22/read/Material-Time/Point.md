[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Point.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the register sit on one worldline?

[Guide](README.md) · [Detector action](Pointer.md) · [Quantum limit](Quantization.md) · [Noise](Noise.md)

A spatial integral coupled to one qubit need not describe a local apparatus. There is a useful alternative for the **label-volume** action. Pick one material rod, $\mathbf R=0$, and keep the smooth time gate. In the reduced finite-dimensional theory the two branch additions are exactly

```math
 \sigma\eta\, k(s)
 \left[\frac{b(T(s,0)-s)}{D}-\frac12\right].
```

Use the same chart cutoff as before. This is a point evaluation of a finite Fourier polynomial followed by smooth saturation, hence a smooth canonical symbol. It is also the fixed-cutoff limit of the smooth label pulse concentrated around the origin. Before imposing the gauge the formal interaction integrates the scalar along that material trajectory in $ds=d(S/\sqrt2)$, using the rods to locate it. This is a clock-dependent time measure. No infinitely thin source is inserted into the proper-volume square root.

The [generator limit](Quantization.md) holds at fixed $H,N$ with point evaluation. The signal coefficient converges by the smooth derivative estimates of [Response](Response.md). At second signal order the continuum tail is evaluated strictly inside the propagation cone of the earlier source, including at this central point. Its leading time-weighted coefficient is unchanged. It remains to justify the incoming noise.

## 1. Time resolution does the smoothing

For the mode equation of [Noise](Noise.md), $u''=-\kappa^2 A^4 u$, let $\mathcal D f=(f/A^4)''$. For any positive integer $r$ and $\kappa>0$,

```math
 \int k u\,ds
 =\frac{(-1)^r}{\kappa^{2r}}\int \mathcal D^r k\, u\,ds .
```

There are no boundary terms since $k$ is smooth of compact support. The derivatives of $A$ on the finite interval are bounded uniformly as $H\to0$. The initial position and velocity solutions have magnitudes at most $1$ and $1/\kappa$ respectively, so $c_j,d_j$ decrease faster than any inverse power of frequency, uniformly for sufficiently small $H$. This applies also to point sampling where $h_j=e_j(0)$ is bounded but does not decay.

Consequently all sums for the displayed variances in [Noise](Noise.md) converge at a point for this **time-integrated** measurement. Multiplying the independent variance by $H^2$ first, dominated convergence gives the same positive limit with $h_j=e_j(0)$. For the $O(H)$ rate on that scaled variance one can differentiate the wave equation in $H$. The derivative solves a wave equation with source $-\kappa^2(\partial_H A^4)u$ and zero data. The energy estimate costs at most polynomial growth in $\kappa$. Differentiating the integration-by-parts identity then restores arbitrary frequency decay. The resulting bound is uniform over nonnegative unit-mass spatial weights concentrating at the origin.

## 2. What this does and does not localize

In the material chart the central line is timelike on the background and its regular classical neighborhood. There is only one register and one rod label. No decoding of separate spatial memories is required. The ordered limit of the **relative branch unitary statistics** exists. It agrees with shrinking a smooth label-volume receiver in the limiting formula. For the proper-volume version, taking that spatial limit only on the final coefficients gives the same numbers, without proving that the nonlinear square root exists with a delta function under it.

The finite Fourier projection still spreads any localized force. The experiment uses a supplied spin with no independent rest stress in the label-volume model. Even at the linear level an individual time-ordering phase can depend strongly on the cutoff. In [the overlap](Quantization.md) its opposite-arm comparison cancels the common phase before taking the limit. We make no assertion that a complete point-source spacetime or the unsmeared individual unitaries converge. Demonstrating microcausality for a full continuum of such apparatuses at nonzero quantum scale is a stronger problem. The present claim concerns one clock and its recorded bit.
