[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Crossing/History.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Two different pasts, exactly the same arrival state

[Material model](README.md) · [Clock bounds](Readout.md) · [How to retain the difference](Pointer.md) · [Arithmetic](../../../../papers/records-2026-12-25/Inside-R123/Crossing/history.py) · [Results](../../../../papers/records-2026-12-25/Inside-R123/Crossing/history.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean)

**Take a quantum message in transit.** Halfway through one expansion history the message has almost certainly reached its destination. At the same volume in another history it has almost certainly not arrived. Let both systems continue. At the end their complete clock and message states agree exactly, for every input packet. A coherent superposition of the two histories recovers its full interference. The receiver keeps the payload. It has no remaining evidence of *when*, in units of matter density, it got there.

This statement concerns specified degrees of freedom. A physical recording of the difference changes the problem. The [next calculation](Pointer.md) puts that recording inside the same constraint.

## 1. What the clock can reconstruct

Keep the comoving coordinates, six beams and gates of the [material model](README.md). Replace the pressureless term by $-\sqrt{-g_{\rm met}}\rho(\nu)$ with $\nu=\sqrt{-g(N,N)}/\sqrt{-g_{\rm met}}=a^{-3}$. The pressure is $\nu\rho'(\nu)-\rho(\nu)$. Homogeneous pressure has no spatial gradient. Energy conservation follows from this pressure and particle conservation. The same stress identity still gives the material equations. Allow $\lambda=0$. Put

```math
 \mu(a)=a^4[\lambda+\rho(a^{-3})],\qquad
 \Phi_\mu(P,A)=2\sqrt{3/\kappa}\int_1^A\sqrt{P+\mu(a)}\,da .
```

This follows by $u=3\log a$ in the reduced expanding root. The positive kinetic momentum $P$ is the radiation load. Hold $\kappa$ and the interval $[1,A]$ fixed and use nonnegative bounded measurable loads. The endpoint packet sees the pushforward of ordinary scale-factor length $da$ under $\mu$. Call this finite measure $H_\mu$. It counts how much of the interval each load range occupies.

**Identification theorem.** The following are equivalent.

1. $H_\mu=H_{\tilde\mu}$.
2. $\Phi_\mu(P,A)=\Phi_{\tilde\mu}(P,A)$ for every $P>0$.
3. The two group displacements $\partial_P\Phi$ agree on any one nonempty open interval of positive momenta.

In particular any equality of the two endpoint propagators up to a common phase on an open band suffices for the same conclusion.

**Proof.** Both the phase and its derivative integrate functions only of the load against $H_\mu$. Conversely the displacements are real analytic on $P>0$ by locally uniform expansion of the square root away from zero. Agreement extends along the positive axis. At $P$ larger than both load bounds, multiply the derivative by $\sqrt{\kappa P/3}$. The result is

```math
 \sum_{n=0}^{\infty}{-1/2\choose n}P^{-n}\int z^n\,dH_\mu(z).
```

Every coefficient multiplying a moment is nonzero. Analytic uniqueness gives all moments, and polynomial approximation on a common compact interval gives equality of the finite measures. Differentiating a constant relative unitary on the band gives item 3. This is an exact-data result. Analytic continuation need not be stable with noisy or finitely many samples.

The same multiplication $U(T)$ removes every material gate in both branches. Thus this degeneracy applies to **any number of material-time gates**, arbitrary inputs in the same dressed representation, and an inert reference. It even applies to a sequence of unitary copying operations driven solely by these material variables. An observer who adds a density trigger, gauges another stress, or stores a reading taken at an independently selected volume has added a resource.

A monotone load with known orientation is recovered almost everywhere by its quantiles. For bounded slopes there is also a simple way to break the ambiguity in a second controlled world. Add the same known dust density $m\nu$ to each candidate with $m$ larger than both Lipschitz bounds on $\mu$. The new curves $\mu(a)+ma$ increase strictly, and equality of their displacement curves now forces equality of the original loads. This argument requires control of that added source, with the rest of the matter law invariant. It does not propose altering the past cosmological matter content of our universe.

## 2. Put the alternatives into one quantum state

Use a homogeneous two-level internal degree of freedom on the comoving current. Its action has the additional term $N^\mu i z^\dagger\overleftrightarrow{\partial_\mu}z/2$ and density matrix of energies $\mathrm{diag}(\rho_+,\rho_-)$ contracted with the normalized internal column $z$. This uses the [one-occupation quantization](../Control/README.md) with the already conserved $N$. All matrices here are diagonal in the same branch index $j=\pm1$. The spin commutes with the kinetic clock and tag dressing. Take the root of the operator, separately on each branch. A classical metric sourced by the expectation value of the two densities would give a different answer.

For the example use $\kappa=3/P_0$, $\lambda=0$ and
$$
 \rho_j(\nu)=P_0\nu^{4/3}M_j(\nu^{-1/3}),\qquad
 M_j(a)=1+4j q(a),\quad q(a)=(a-1)^3(2-a)^3(2a-3)
$$
on $1\le a\le2$, with $q=0$ outside. The law is twice continuously differentiable. The identity $q(3-a)=-q(a)$ interchanges the branches. At both ends their stresses and first derivatives agree. Inside they differ. Since $\mu_j=P_0 M_j$, reflection gives exact equality of the phases **at and after** $A=2$. See the [formal reflection proof](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean).

The pressures are physically restricted in this model. For any $M=1+kq$ define $J=4M-aM'$, $B=J-aJ'$. Then
$$
 \rho=P_0a^{-4}M,\quad p=P_0a^{-4}(M-aM')/3,\quad
 \frac{dp}{d\rho}=\frac{B}{3J}.
$$
For all $|k|\le4.01$, positivity of $M,M-aM',3M-(M-aM'),J,B,3J-B$ follows from their Bernstein coefficients on 16 equal intervals. All six polynomials are affine in $k$, so the two endpoints suffice. The [exact rational check](../../../../papers/records-2026-12-25/Inside-R123/Crossing/history.txt) gives the lowest coefficient of each, rounded down in thousandths. Outside the interval the slope and pressure ratio are $1/3$. This checks positive energy, $`0<p<\rho`$ and a subluminal positive barotropic derivative on the eigenbranches. Stability of the whole quantized inhomogeneous system has not been analyzed.

## 3. Close to a full bit at the midpoint

Use the [cosine packet](Readout.md) with $P_0=2^{40}$, $\delta=2^{20}$, $T_0=0.04$. Use the same matched pair with $t=0.99$, now $\ell=0.0001$, $b=0.0002$, $L=0.2934$, $w_0=0.10$. The far gate spans material times 0.3934 to 0.3937. Narrowing the aperture requires a larger peak coupling, here $g_0=\mathrm{arcosh}(100)/\sqrt{2\ell b}$. This is a separate instance of the design.

At $A=1.5$ the reference centers are
$$
 t_j=0.04+\int_1^{1.5}\frac{da}{\sqrt{2+4j q(a)}} .
$$
They are 0.39424688331 and 0.39286578472 to the shown precision. The certificate uses a binomial series through order 12 and the remaining geometric tail with $|2q|\le1/32$. Across the momentum band the group displacements vary by at most $\delta/(2P_0)$ since $P/P_0+M_j>1$ throughout and the interval length is at most one. Thus the mean square in [Readout](Readout.md) is at most $v=(\pi/(2\delta))^2+(\delta/(2P_0))^2$. Both centered packets clear their respective gate boundaries by more than 0.0005. With $\eta=v/(0.0005)^2<0.00000989$ the two arrival probabilities obey
$$
 \bar p_+\ge0.9801(1-\eta),\qquad
 \bar p_-\le0.9801\eta .
$$
The difference exceeds 0.98007. Equal priors therefore give better than 99% single-shot discrimination by a receiver queried at this volume. A later query at $A=2$ sees equal probabilities. Both exceed 0.98009 because each center exceeds 0.70 and the same variance bound holds. Arrival only becomes more likely along each classical gate profile. Recoherence here requires no deletion of the received qubit.

## 4. What returns, and what a new record costs

Start the branch spin in $(|+\rangle+|-\rangle)/\sqrt2$. In the absence of additional probes the modulus of its off-diagonal entry times two is
$$
 \mathcal V(A)=\left|\int |f(P)|^2e^{-i(\Phi_+(P,A)-\Phi_-(P,A))}dP\right|.
$$
The common $U(T)$ cancels in this inner product. At the midpoint split the clock line midway between the centers. On either wrong side the packet norm is at most $\sqrt v/0.00068$ by the same tail bound. Cauchy–Schwarz on each half then gives $\mathcal V(1.5)<0.0047$. At $A=2$ the phases coincide exactly, so $\mathcal V=1$ and the spin factors from all clock and tag degrees of freedom. This is an exact revival, independent of any quadrature of rapidly oscillating phases.

These are predictions for different final queries. If the midpoint distinction is physically stored outside the common material gate family, equality of the final clock states alone will no longer prove recovery of the spin. The [observer calculation](Pointer.md) shows exactly how this happens and how much access to the remaining degrees of freedom could still recover the relative phase.
