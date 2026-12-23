# How much of a closed world can one clock see?

**R70 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Matter equations](../Wave/README.md) · [Local averages](../Window/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Clock.lean) · [Compiler](Lean-log.txt)

**One local comparison of clock rates controls the energy of every mode around a ring, including waves whose value is always zero at the station.** We give a quantitative theorem, two waves it fails to separate, and a stronger measurement which determines the whole classical state. These are conditional reconstruction results for the specific matter and geometry of [Wave](../Wave/README.md).

## What is measured

Take a material station at $x=0$ and a comoving ideal proper clock. Write $C=\log t$ for the material reading, $N=d\tau/dt=e^\sigma$ for the lapse and $T$ for a chosen **area time**. The interval $[a,b]=[T-\pi,T+\pi]$ lies in the available history, $a>1$. The station compares rates at its two ends, removing the known clock-only solution.

```math
Q=\frac{(d\tau/dC)_b}{(d\tau/dC)_a}(a/b)^{5/4},\qquad
D=\log Q=\sigma(b,0)-\sigma(a,0)-\tfrac14\log(b/a).
```

This is a ratio of local rates at two events, not a reading of elapsed proper time alone. Measuring a rate requires calibration and finite precision. The station need not synchronize clocks around the ring.

For the single signal define $E=t(\theta_t^2+\theta_x^2)/2$, $P=t\theta_t\theta_x$ and

```math
J=\int_{-\pi}^\pi E(T,x)\,dx,\qquad F=\int_a^b E(t,0)\,dt.
```

$J$ is the areal Hamiltonian of the reduced wave divided by $\mathcal A r^2$. It is time dependent and excludes the clock, gravitational field and any other species. The Einstein constraint gives $D=r^2 F$. Thus $Q\ge1$ and the bounded contrast $d=(Q-1)/(Q+1)=\tanh(D/2)$ composes over adjacent intervals as $(d_1+d_2)/(1+d_1d_2)$. The observer's bounded ratio and the matter integral describe the same comparison here. The composition law alone fixes neither the metric nor its source.

## A two-sided estimate

For every sufficiently regular periodic solution,

$$
\boxed{\quad c_- J\le \frac{\log Q}{r^2}\le c_+ J,\quad
c_-=\tfrac12(a/T+T/b),\quad c_+=\tfrac12(T/a+b/T).\quad}
$$

Consequently $Q=1$ iff the signal is constant. Even the least favorable nonzero wave cannot evade this test in exact arithmetic. At $T=60$ the fractional difference $|F/J-1|$ is at most 0.053807. At $T=400$ it is below 0.007886. Both bounds are independent of the number of modes. Higher accuracy at larger $T$ requires that the excess itself be measured accurately. If $D$ has absolute uncertainty $\epsilon$, use $[\max(0,D_{\rm obs}-\epsilon)/(r^2c_+),(D_{\rm obs}+\epsilon)/(r^2c_-)]$ for the allowed energy range, declared empty for a negative upper end.

**Proof.** The wave equation implies

$$
E_x=P_t,\quad E_t-P_x=S=(\theta_x^2-\theta_t^2)/2,\quad
|S|\le E/t,\quad E\pm P=t(\theta_t\pm\theta_x)^2/2.
$$

In the diamond $|t-T|+|x|\le\pi$, write $h=\pi-|t-T|$. On the lower time half set $\ell(t)=(E+P)(t,h)+(E-P)(t,-h)$. On the upper half set $u(t)=(E-P)(t,h)+(E+P)(t,-h)$. Let $L,U$ be their respective integrals. These fluxes are nonnegative. Differentiate $\int_{a+x}^{b-x}E(t,x)dt$ from $x=0$ to $\pi$ using $E_x=P_t$. It decreases from $F$ to zero, with loss $(E+P)$ on its lower edge and $(E-P)$ on its upper edge. Reflect $x$ to get the left side. Adding gives $2F=L+U$.

Now $H(t)=\int_{-h}^{h}E(t,x)dx$ equals $J$ at $T$ and vanishes at both tips. Its derivative is $`B+\int S\,dx`$ with $B=\ell$ on the lower half and $B=-u$ on the upper half. Thus $(H/t)'\le B/t$ and $(tH)'\ge tB$. Integrate separately on each half. On the lower half $J/T\le L/a$ and $TJ\ge aL$. On the upper half $J/T\ge U/b$ and $TJ\le bU$. The stated estimate follows. Zero energy implies zero first derivatives on that slice and then everywhere by uniqueness.

**The duration is sharp for detecting an arbitrary nonconstant signal.** In any shorter contiguous window put smooth, stationary initial data in a small interval near the antipode at its midpoint. Finite propagation both ways in time leaves the station undisturbed throughout. The spatial constraint is satisfied there and the metric normalization can be matched. This argument allows arbitrary compatible midpoint data. It is not a lower bound for a known message alphabet. All conclusions refer to the midpoint retrospectively.

## A sensor with a permanent blind spot

Split a real periodic lift into even and odd parts around the station. The odd field value vanishes at $x=0$ for every time. The even field has zero spatial derivative there. Thus the odd field alone has

```math
F_{\rm odd}=D/r^2-\tfrac12\int_a^b t\,\theta_t(t,0)^2dt .
```

Applying the estimate to this residual isolates the hidden energy. Other unmodelled sources can mimic it. In particular, interpreting this as a measurement of hidden matter in our universe would require additional evidence.

**Why one comparison is insufficient for exact energy.** At $T=6$ take $B_0(t)\sin x$ with $B=J$ or $Y$ the Bessel families. Both have zero station field and zero integrated momentum. For unit amplitude set $K_B(t)=t^2(B_0^2+B_1^2)/2$. The recurrence equations give $`K'_B=t B_0^2`$, $F_B=(K_B(b)-K_B(a))/2$ and $J_B=\pi K_B(T)/T$. Multiply the second wave by $\sqrt{F_J/F_Y}$. The two rate ratios are exactly equal by construction. The [interval calculation](results.txt) separates energies **0.935390 and 1.063749**. The excess ratio $Q-1$ is only about $5.91\times10^{-8}$ at the specified coupling. The intermediate rate histories can differ.

## An oriented measurement recovers the state

A comoving station has four-velocity $N^{-1}\partial_t$. Its signed proper acceleration along $N^{-1}\partial_x$ is $A_x=\sigma_x/N$. Measure $N$, $A_x$ and $v=\theta_t(t,0)$ over the whole interval using a common orientation. The momentum constraint gives

```math
N A_x=r^2 t\,v\,\theta_x(t,0).
```

Where $v\ne0$ this gives the signed spatial gradient. If the nonzero set is dense, continuity recovers it everywhere. With an extra initial phase reference the full field is then determined. Indeed, two solutions sharing both derivative traces have $F=0$ for their difference. The bound forces that difference to be constant. The traces also yield the two initial functions for the sideways wave equation with $x$ as evolution variable. In the diamond they propagate to the midpoint slice. The metric follows by quadrature from one measured lapse. All constraints and the orientation reference matter.

This can fail for a stationary node. To guarantee recovery in a bounded class, suppose $|t\theta_t(t,0)|\le M$ is known in advance. Prepare the same field with the additional homogeneous solution $k\log t$, $k>M$. The pilot is part of the initial conditions throughout space. It adds no integrated momentum because $\int\theta_x dx=0$. Its **local** gravity must be included. The measurable momentum and energy become

$$
P_{\rm tot}=(t\theta_t+k)\theta_x,\qquad
E_{\rm tot}=E+k\theta_t+k^2/(2t).
$$

The wave equation stays the same in area coordinates. Division now has denominator at least $r^2(k-M)$, so the acceleration determines the spatial gradient including its sign. Subtract $k/t$ from the temporal reading. Opposite odd standing waves give opposite accelerations. The calculation recovers 32 real expansion coefficients of a test signal using ideal sampled data on that finite basis.

For errors, write $z=t v_{\rm tot}$, $p=NA_x/r^2$ and $g=k-M$. If $|\Delta z|\le g/2$, the gradient error is at most $2(|\Delta p|+|\theta_x||\Delta z|)/g$. For any two candidate solutions the integrated squared mismatch in both derivative traces, weighted by $t/2$, controls their midpoint difference energy through $c_-$. This is a stability statement on consistent solutions. Real sampling, finite bandwidth, accelerating clocks, clock calibration and extra matter are experimental limitations. A finite memory cannot store arbitrary real-valued functions exactly.

[The two-spacetime test](../Twin/README.md) relaxes the transverse symmetry and checks whether any of these measurements can distinguish a different sharing of energy between matter and gravity.

## What would break the result

Test with an independently measured spatial energy and the local ratio, using the same calibrated matter coupling and time convention. A value outside the error-expanded interval violates this conjunction of assumptions. A measured pilot response of the wrong sign also fails the model. These are internal predictions of an Einstein scalar system. No astronomical or laboratory observations were used. The spatial symmetry, wave law, clock and metric are physical inputs.

The Lean file checks the differential algebra, signs, combination of flux bounds, pilot division, and ratio composition. The PDE integrals and reconstruction are the written proof. The numerical matrices cover independent sine and cosine subspaces through order 16. Arbitrary mixtures can violate the periodic gravitational momentum constraint, but the wave estimate holds on the larger space as well.
