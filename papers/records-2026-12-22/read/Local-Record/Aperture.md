[All studies](../../ORDER.md) · [Original source](../../collection/Local-Record/Aperture.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What remains visible to a laboratory of fixed physical size?

[Guide](README.md) · [Two copied records](Relay.md) · [Uniform translations](Drift.md) · [Calculation](../../collection/Local-Record/aperture.py) · [Output](../../collection/Local-Record/aperture.txt)

We can determine the best late decision over **all local measurements**, including nonlinear ones. In a shrinking region of the specified free field theory the surviving information consists of the probability distribution of a finite list of conserved momenta. Even if the full states are quantum, their late local discrimination in this limit is a classical comparison of distributions. A different answer results if the receiver can see only derivatives.

The theorem is about a final free stage of the reduced experiment on a fixed Neumann interval. Its application to proper size uses a classical expanding metric to set apertures. No operator-valued proper-time prescription is assumed.

## 1. A limit for all local measurements

Take finitely many free massless real receiving fields on $0\le x\le\pi$ after the final interaction at $T$. Use the representation of [Relay](Relay.md), with $u_0=1/\sqrt\pi$, $u_n=\sqrt{2/\pi}\cos(nx)$. The uniform modes are free particles with commuting momenta $P=(P_{j0})$. Their coordinates at $T+h$ are $Q_{j0}+hP_{j0}$. Other modes have frequencies $n$. Take **any two fixed normal states** $\omega_\pm$ at $T$, possibly reduced from larger systems. Denote their laws of $P$ by $\mu_\pm$. They need not be Gaussian.

At delay $h$ allow measurement of fields and momenta in an interval at $T+h$, or spacetime smearings inside a small slab around this slice. Assume the following.

* The causal footprint at the central time lies in an interval of length $\rho_h\to0$. This includes all data on the slice influencing the tests by free propagation forward **or backward**, including reflection.
* For the matching lower bound the algebra contains field averages at that time on a subinterval of width $w_h>0$ with $\log(1/w_h)=o(h^2)$. An open slab containing that interval suffices by approximation in time.

For the available measurement effects $0\le F\le I$ put $d_h=\sup_F|\omega_+(F)-\omega_-(F)|$. Then

```math
 \boxed{\displaystyle\lim_{h\to\infty}d_h
       =\|\mu_+-\mu_-\|_{\rm TV}.} \tag{1}
```

Total variation here means the supremum over events, in $[0,1]$. For equal priors the optimal success probability is $(1+d_h)/2$. The upper bound needs only the first assumption. It covers independently prepared ancillas and adaptive protocols whose effects lie in the local algebra. It excludes early records brought to the laboratory, joint access to the input and interventions affecting the fields outside the stated region.

## 2. Why no hidden local statistic does better

Consider a Weyl displacement at $T$ of finitely many modes with **zero change in each uniform momentum**. At the central slice its classical shift is $(u(x),v(x))$ in one field. The functions and their first derivatives are uniformly bounded in $h$. We construct an almost identical initial displacement that commutes exactly with every allowed late effect.

Let $`x_*`$ lie in the footprint and $`d=u(x_*)`$. Take a smooth cutoff $\zeta$ equal to one on the footprint, zero beyond distance $3\rho_h$ from $`x_*`$ and $|\zeta'|\le C/\rho_h$. Use even reflection at the ends. Choose a smooth function $b$ of integral one supported outside the enlarged interval with bounded norm, from two separated fixed bumps. **Subtract** the following Cauchy data at the central time,

```math
 U=d+\zeta(u-d),\qquad
 V=\zeta v+\left(\frac{\pi d}{h}-\int\zeta v\,dx\right)b .
```

The remaining data vanish on the footprint. By causality their Weyl operator commutes with the late tests. The subtracted uniform coordinates propagated back to $T$ are
$$
 (\int U-h\int V)/\sqrt\pi=O(\rho_h^2),\qquad
 (\int V)/\sqrt\pi=O(1/h).
$$
The squared norm of the nonconstant displacement parameter is

```math
 \tfrac12\sum_{n\ge1}(n U_n^2+V_n^2/n)
 \le\tfrac12(\|\partial_x U\|_2^2+\|V\|_2^2)=O(\rho_h+1/h^2).
```

The bound uses $|u-d|=O(\rho_h)$ on the cutoff support. This norm is preserved under free backward evolution. Thus the commuting Weyl operators converge strongly, with their adjoints, to the original one at $T$. The construction works component by component and for centres that move.

For a sequence approaching the $\limsup$ choose nearly optimal effects. The unit ball is sequentially compact in the weak operator topology here by separability and a diagonal subsequence on a countable dense set. Take a weak limit $F$. For every fixed displacement above, its approximating operators commute with the corresponding effects. Passing to matrix elements gives exact commutation of $F$ with the fixed displacement. The nonzero modes generate the entire oscillator operator algebra. For example an operator commuting with all of their Weyl translations commutes with creation and annihilation on their generator domains, preserves the common vacuum sector and acts identically on the oscillator factor by applying finite products of creators. The zero-position shifts act in joint momentum representation by all phases $e^{ia\cdot P}$. Their commutant on the remaining $L^2$ space is multiplication by bounded functions of $P$, by the spectral theorem with multiplicity one. Therefore $F=f(P)$ for some measurable $0\le f\le1$.

Normal states are continuous on this bounded sequence of weak limits by finite-rank approximation in trace norm. The contrast can have no limit point above the total variation in (1). This argument does not assume that an observer first estimates a drift or that a particular linear test is optimal.

## 3. A matching local reading

Choose a smooth nonnegative unit-integral bump $f_h$ scaled to width $w_h$ in the allowed interval. For each field measure
$$
 B_{jh}=\frac{\sqrt\pi}{h}\phi_j(T+h,f_h)
       =P_{j0}+Q_{j0}/h+\text{nonconstant part}.
$$
These different field readings commute. The squared one-particle norm of the nonconstant test is bounded by

```math
 \frac{\pi}{2 h^2}\sum_{n\ge1}\frac{|(f_h)_n|^2}{n}
 \le C\,\frac{1+\log(1/w_h)}{h^2}.
```

Indeed each coefficient is uniformly bounded and integration by parts gives a tail bound $C/(nw_h)$. The Weyl exponentials of every linear combination therefore converge strongly to the corresponding phase of $P$. The joint outcome laws converge weakly to $\mu_\pm$ by characteristic functions. Finite-dimensional probability measures are regular, so bounded continuous tests taking values in $[0,1]$ achieve contrasts arbitrarily close to total variation. This proves the lower bound. Absolute position access to the receiving fields is an assumption. A fixed bounded additive calibration offset would disappear after division by $h$.

**Derivative-only apparatus.** If only derivatives of the free fields are available, the limiting contrast is zero for *all* pairs of normal states, without the second aperture assumption. In §2 take any finite initial displacement, including a nonzero uniform momentum. Its central value $d$ may now grow. Replace $U$ by $\zeta(u-d)$ and $V$ by $\zeta v-(\int\zeta v)b$. The remainder is a constant displacement of position with zero velocity across the footprint. It commutes with all derivative tests. The estimates tend to zero since there is no uniform momentum in the subtracted data. The limit commutes with every Weyl displacement and is a scalar. Restricting a laboratory to shift-invariant couplings is an experimentally important change.

## 4. Consequences for the two records

In [Relay](Relay.md), every uniform canonical momentum is conserved because the interactions depend only on derivatives and the ends are Neumann. In particular all the $Y,Z$ uniform momenta retain exactly their initial joint law for both messages. Hence in shrinking regions their joint optimal success tends to **one half**. This statement includes every late comparison of the two receivers within one such region and any independent ancillas. It excludes access to $X$. The source carries the distinguishing momentum from the beginning, and it is important not to count it as a new recording.

This obstruction holds far beyond our particular resonant schedule. With the same initial receiver momentum law, any spatially homogeneous positive matrix multiplying the derivative pairing, followed by full return to a free identity matrix, has the same failure on this interval. Different time functions, additional derivative pairs, and arbitrary finite input energy cannot help at arbitrarily late times for a fixed preparation. Even a constant final positive matrix with a block for the receiver alone changes only the local normalization. A coupling that remains on and mixes the input into the terminal reading changes the accessible degrees of freedom.

For the classical calibration, put $`E_*=\int E\,dx`$ for the constant late total energy and take $`E_*>0`$. The spatial mean and variation of the log lapse satisfy

```math
 \bar\sigma(t)=\bar\sigma(T)+\frac{E_*}{2K\pi}(t-T)-\tfrac14\log(t/T),\qquad
 \sup_x|\sigma(t,x)-\bar\sigma(t)|\le E_*/(2K).
```

The first identity follows by averaging the constraint, the second by $|J|\le E$. Thus a unit longitudinal proper length on an area slice, or unit proper duration around a fixed comoving position, corresponds up to fixed factors to $`w_h=t^{1/4}\exp[-E_*h/(2K\pi)]`$. For duration, the scale changes by a bounded factor over a coordinate time of one, within which the proper duration diverges. The corresponding small slab satisfies both assumptions in §1. This is a longitudinal test. In the symmetry reduction the apparatus still wraps the two transverse directions. Even giving that large access does not restore the bit.

The apparent conflict with [the finite errors](Reading.md) therefore has a concrete resolution. A unit interval of *area time* or *coordinate length* becomes an ever more expensive resource. The full calculation uses classical calibration of window size and quantum discrimination on the reduced field algebra. It does not equate an expectation of an exponential metric operator to a classical metric, assume a detector can follow a prescribed path in a fluctuating quantum metric, or cover measurements over arbitrarily many earlier windows.

## 5. A sharper boundary

There is an exact extension when the logarithm of the inverse width is comparable to $h^2$. The uniform momentum is then seen with additive Gaussian noise of calculable size. For even faster shrinkage no information survives. [The sharper theorem](Resolution.md) also covers the late free four-dimensional scalar weight of [Lift](Lift.md). In particular it distinguishes storing an offset from changing the final momentum. That is why making the clock drive a new output in the four-dimensional example is useful.
