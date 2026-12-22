[All studies](../../ORDER.md) · [Original source](../../collection/Autonomous-Reader/Echo.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a comparison before and after remove the noise?

[Guide](README.md) · [Direct cost](Capacity.md) · [Clock loss](Price.md) · [Computation](../../collection/Autonomous-Reader/echo.py) · [Results](../../collection/Autonomous-Reader/echo.txt)

The direct one-time price invites a different strategy. Compare the final momentum with exactly what the initial field would have produced if left free. The two large quantum fluctuations might cancel. **They do cancel for a prescribed linear force.** In the following meter, the leading energy cost reappears as a temporary disturbance and can in principle be recovered.

## 1. A pair of opposite pulses

In canonical coordinates let $X$ collect the field positions and momenta, $J$ be the canonical symplectic matrix and $D$ the positive quadratic Hamiltonian matrix. Work first in any finite free mode truncation. Write $R$ for the free propagator from start to finish. With a prescribed classical force independent of the field, the evolution is $X\mapsto RX+v$. The vector $v$ is an ordinary displacement. The final tested momentum is $p^\top X=P(w)$, with the notation of [Capacity](Capacity.md). Pull this test back freely to $l=R^\top p$.

Take a pointer with $[q,P_d]=i$, initially independent, with zero mean momentum. Assume its free motion is absent or exactly removed. Apply an impulsive integrated Hamiltonian $-\kappa P_d l^\top X$ at the start and $+\kappa P_d p^\top X$ at the finish. The initial pulse changes $q$ by $-\kappa l^\top X$ and the field by $-\kappa P_d Jl$. The last pulse makes the opposite translation with $p$. Since $RJR^\top=J$ and $p^\top Jp=0$,
$$
 X_{\rm out}=RX+v,\qquad q_{\rm out}=q+\kappa p^\top v.
$$
These are operator identities for the driven linear system, without simultaneous sharp measurements of two noncommuting field coordinates. Free noise is absent from the difference. For finite-form-energy profiles assume an implementable finite-energy drive displacement, as with smooth compact spacetime forcing in the flat three-dimensional example. Smeared canonical translations then extend the calculation. This assumes collective coupling to the freely pulled-back observable as well as to the final one. [The chain example](../../collection/Autonomous-Reader/echo.txt) checks the identities in a static nonuniform medium with sixteen modes.

## 2. The pulse still costs energy at the start

The mean field energy increase immediately after the first pulse is
$$
 E_{\rm kick}=\frac{\kappa^2\langle P_d^2\rangle}{2}
 (Jl)^\top D(Jl)
 =\frac{\kappa^2\langle P_d^2\rangle}{2}C[w].
$$
The cross term vanishes by independence and centring. The last equality uses $R^\top DR=D$, so the freely pulled-back disturbance costs the same as a final position displacement by $w$. With pointer noise referred to the input $\sigma=\Delta q/|\kappa|$, canonical uncertainty gives

```math
 \boxed{E_{\rm kick}\,\sigma^2\ge C[w]/8\ge\mathrm{Cap}/8.}
```

An ordinary minimum-uncertainty pointer and the capacity profile attain this intermediate bound. The identity for $X_{\rm out}$ allows the field energy borrowed by this pulse to be recovered in the ideal linear protocol. This is a bound on an intermediate increase. The source itself may do additional work. This estimate does not count the pulse hardware, time references or the energy of the pointer.

## 3. Why an autonomous clock is a harder test

Let the measured field be the flat massless clock. The pulled-back kick changes its freely propagated value at intermediate time $t$ by

```math
 -\kappa P_d\cos((3-t)\sqrt{-\Delta})\,w .
```

With $w=1$ inside radius 4.10, this is exactly $-\kappa P_d$ throughout the nominal interaction region $0\le t\le1.51$, $r\le1.01$, since $r+3-t\le4.01$. Finite propagation transfers the constant. The root mean square offset of the free material time is at least $1/(2\sigma t_s)$. For the [illustrative single-reading target](Capacity.md) this is about **5.27 million** in units where the entire nominal evolution takes three. The initial pulse would have to place at least $9.61\times10^{19}$ excitation units in the field.

There is no contradiction with cancellation at the final pulse. The clock supplies the switching argument **during** the experiment. Moving the argument changes the forces. A prescribed force permits the linear identity because $v$ is independent of the meter. With the actual material interaction this independence is lost. The computed offset refers to the free kick. A nonlinear trajectory requires the full equations. Even an initially constant offset can reschedule the whole pulse relative to the inspection deadline. The result excludes treating this particular high-precision comparison as a negligible perturbation.

Different resources, initial correlations, more repetitions, a lower precision target or a different observable can change these conclusions. This is an explicit test of one possible escape from the direct cost, without a general prohibition on indirect measurement.
