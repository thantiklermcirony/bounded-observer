# Recording the earlier turn without assuming a passive observer

[Timing and curvature](README.md) · [Single-station proof](../Cone/Quantum.md) · [Calculated bounds](results.txt)

The earlier station lies exactly on the path of the signal reaching the later station. Its sensing interaction can influence the later reading. This section includes that disturbance. The result concerns the 64-site experiment with scheduled controls, a known flight path, and $0\le\kappa\le5$. The amplitude and speed range over the full intervals in [the comparison](README.md).

## Preparing and comparing two records

Adopt the [same oscillator packets and circuit](../Cone/Quantum.md), including the extension of the target metric, $M=2^{520}$ and $1\le z\le1+2^{-136}$. At the two radial drifts replace the coefficients of $p^2$ inside the clipping function by $\beta h/[2(t+h/2)]$ and $(1-\beta)h/[2(t+h/2)]$ respectively. Angular, link and clock actions are unchanged. Thus the free step is $rv$, $r=zh/(t+h/2)$, and the two impulse terms in the first-arrival recursion use $m=z^2 c_nt/(t+h/2)$. This is the finite experiment. The limiting equations and exact ambiguity example elsewhere use $z=1$.

Prepare just two angular registers of the kind defined in the single-station proof. Use period 16384 in millionths and $2^{26}$ words per register. At tick 8 sense the angle at site 8. At tick 16 sense the angle at site zero. The launch edge is at site 16. Each central reading is $z$ times the corresponding turn. The common factor cancels in the ratio. The code encloses both readings between $10^{-4}$ and $0.008$, inside the centered register period with room for $2\cdot10^{-8}$ error each. The finite ranges in the table include the full $z$ band.

Freeze each register after its phase kick. After tick 16, use two local Fourier transfers, each writing a neutral result and a copy and resetting its charged word. Send the earlier copy eight edges by eight successive SWAPs. At site zero, compare the bins by a reversible table lookup retaining both inputs, and write two copies of the inferred label. Use an invalid symbol for zero denominator or unmatched ratio. The operation count is two preparations, two transfers, eight SWAPs and one comparison. The comparison comes after message delivery. It has no privileged access to the launch settings or shared gravity variable. Assume isolated memories and the same ideal positive local generators as before.

## Joint error bound

Through tick 16 the past of the earlier measurement fits inside that of the later one. The link layers therefore restrict to the same shrinking region as for the one-station proof with first arrival at tick 16. Retain the earlier interaction in this product. The reference evolution replaces each phase by its central value and each field action by its quadratic Taylor polynomial. At each radial substep the tangent bounds are now $b_w=X_0+\beta r b_p$ and $b_u=b_w+(1-\beta)r b_j$. All other formulas from [the proof](../Cone/Quantum.md) are unchanged.

The [finite calculation](check.py) checks the chart, differences, momenta and all reference spreads over 32 speed cells and four timing cells, propagating the full amplitude interval in each cell. The bound on standard deviations is $\sigma=10^{15}/\sqrt{M}$. Both radial fractions are below 0.58, so the radial actions stay below one on the same Taylor neighbourhood. The global cubic bound from the single-station proof holds unchanged. Telescoping field, sensing and control unitaries, the joint norm error is at most

```math
E=4160\cdot 2M\,10^{20}\sqrt{60}\,\sigma^3
 +4G\sigma+13\cdot2\pi\,2^{-136}<3.5\cdot10^{-9},
\qquad G=\pi10^6(2^{26}-1)/16384.
```

In particular the first meter contributes to the second term even though it has already finished taking data. Its backreaction is covered by the joint comparison. This estimate avoids any need to assert independence of the two readings. The two Fourier tail norms add to the error norm before squaring. The probability of a wrong label, an invalid reading, a failed delivery of the correct bin copy or a failed reset is bounded by

$$
[2T(16384,0.02)+E]^2 < 4\cdot10^{-16}.
$$

Here $T$ is the [tail bound](../Cone/Quantum.md) with argument in millionths. The numerical replay evaluates the displayed expression for $E$ before rounding. This is a sufficient resource bound, with no optimization of mass or circuit complexity. The average expansion accounting applies as in [Gravity](../Cone/Gravity.md). The proof has no local gravitational constraint solution, autonomous scheduling, or fixed-precision quantum continuum limit.
