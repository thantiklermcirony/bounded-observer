[All studies](../../ORDER.md) · [Original source](../../collection/Observer-Viability/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can survival alone make the two rulers agree?

**Local working note · 21 December 2026**  
[History.lean](../../collection/Observer-Viability/History.lean) · [Relay.lean](../../collection/Observer-Viability/Relay.lean) · [Circuit and series check](../../collection/Observer-Viability/relay.py) · [Results](../../collection/Observer-Viability/relay.txt)

The question is whether the continued existence of an observer that needs its records picks out the gravity equation of the [lawful web](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean). The formal geometry is first order. Four coordinates, a causal metric, movers, ball construction and the clock's interpretation are substantive inputs. Everything here is about what those hypotheses allow.

## 1 · [P] A freedom larger than a constant

The [published example](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/clock-control-2026-12-20/Pressure.lean) correctly excludes a change in coupling alone. Allowing a cosmological constant at the same time rescues its second setting. In its conventions the geometry is $G=\mathrm{diag}(12,0,0,0)$ and $g=\mathrm{diag}(-1,1,1,1)$. Then

$$G+3g=\tfrac32\mathrm{diag}(6,2,2,2).$$

History.lean proves more. On a single lawful geometry with enough movers, all the tables

$$T(x)=\mathrm{diag}(6,p_1(x_0),p_2(x_0),p_3(x_0))$$

are available and conserved under the library's discrete divergence. The time row is constant. Each spatial row is unchanged when stepping in its own direction. The zero history agrees at rate $\pi$. If any two spatial entries anywhere differ, even two values at different times of an isotropic pressure, no constants $\kappa\ne0,\Lambda$ give $G+\Lambda g=\kappa T$. Every spatial entry would have to satisfy $\Lambda=\kappa p_i(t)$. Even $p_i(t)=1+\sin(t)/2$ suffices with positive pressures below rest density.

The preparation can be chosen separately for each mover. With unit width its slope parameter is $s=-(9/4)(8\pi^2/15)T(u,u)/\log 2$, in the published normalization. This is precisely where the freedom lies. These are formal clock tables. No microscopic fluid dynamics or covariant cosmological history is inferred.

## 2 · [D] An observer with a necessary memory in either world

The three-level preparation in both families has probabilities proportional to $(1,e^{2s\epsilon},e^{2s\epsilon})$. Thus all three symbols have positive weight at every finite setting. Let the two large-rim symbols require opposite actions at a checkpoint. A transmitter sees the symbol $z$ and writes $b=1$ just for $z=2$. The receiver can access this bit only through the relay. It routes a carrier along one of two rails. A gate controlled by the original symbol swaps the rails exactly when $b=1$. Arriving on the other rail at the checkpoint is failure.

The 24-state permutation in relay.py writes the memory, copies it, routes the carrier, applies the gate, then uncomputes the copy and memory. The two equally likely large-rim symbols exchange places on each round. All clean states return after two rounds. The initial distribution is invariant at checkpoints. Forced blanking before the action makes symbol 2 fail. Even a receiver informed of the rim cannot do better without the bit, since the two large-rim alternatives are equiprobable. Reinstating the right bit restores success. Absolute safety requires at least two distinguishable messages. The program checks the permutation exhaustively.

This finite, cyclic example supplies no fresh independent entropy each round. Failure means leaving the designated safe subspace at a checkpoint. The lossless controller is an added resource. The permutation fits as a unitary on an extra finite matrix room by the existing rooms_are_lawful theorem. The sampling interface and restricted access are supplied. The intervention and the permutation are checked separately from the Lean web.

More generally any fixed adaptive finite transcript has positive probability in one of these full-support sources exactly when it has positive probability in the other, given identical controller rules and support at each reset. This follows by multiplying the conditional probabilities along each branch. A failure witnessed at some finite time is a countable union of such prefix events. Its probability is zero in both or positive in both. **Safety alone cannot select the weights.** Mean lifetimes, confidence thresholds and infinite empirical frequencies can differ.

## 3 · [P, D] A selection rule with a price

Now suppose a single round has independent chances to transmit the bit over disjoint portions of the measured boundary. If the miss probability $m(A)>0$ depends on area alone, $m(0)=1$ and $m(A+B)=m(A)m(B)$ for nonnegative areas, then $-\log m$ is additive and nonnegative, hence monotone. Rational interpolation gives $m(A)=e^{-rA}$. This assumes homogeneous independent coverage per measured area and a common calibration. It does not follow from counting links.

The best unconditional failure probability is $F=p e^{-rA}/2$, where $p=2e^{2s\epsilon}/(1+2e^{2s\epsilon})$ is the large-rim probability. The published edge quantity is $D=p\log2$. Consequently a **local minimum** of failure under two-sided perturbations gives

$$D'(0)=D(0)rA'(0),\qquad D(0)=\tfrac23\log2.$$

Relay.lean proves this calculus step and its consequence for every place and mover if the area derivative is the library's fixed-volume geometric variation. The agreement rate is $\eta=(2/3)r\log2$. With enough movers and $r>0$ the published result yields a unique clock table with $G=(2\pi/\eta)T$. Local optimality of this one specific transmission task for all movers is the new hypothesis. An observer's ability to keep living gives no reason for such optimality. A maximum would give the identical first-order equation.

## 4 · [F, D] Two tests of the extra assumption

**Independent duplicate.** Two independent identical relays change $r$ to $2r$. If both designs are optimal against the same perturbation at the same point, Relay.two_relays proves $A'(0)=0$ whenever $D(0)r\ne0$. The rule cannot apply universally to freely interchangeable apparatus on nontrivial backgrounds.

**Curvature.** The library leaves second order free. Consider one explicit smooth continuation with constant sectional curvature $K$ in the spatial slice, fixed proper volume $4\pi R^3/3$, $t=KR^2$, $A_0=4\pi R^2$ and $z=A/A_0$. Take the preparation exponent to be exactly $st$ in this parameter. In areal radius the volume element gives $1=3\int_0^{\sqrt z} y^2(1-ty^2)^{-1/2}dy$. Expanding about zero gives

$$z=1-t/5-3t^2/175-23t^3/7875+O(t^4).$$

Put $m=rA_0>0$. Stationarity of $\log F$ fixes $s=-3m/10$. Its quadratic coefficient is $3m/175-m^2/25$. The borderline $m=3/7$ has cubic coefficient $134/128625$, excluding a two-sided extremum. A strict local minimum occurs precisely for $`0<m<3/7`$. This requires baseline failure $e^{-m}/3>0.217146$. A highly reliable relay in this model has the opposite extremum. If $R=1$ and $\eta=\pi$ are used together, $m=6\pi^2/\log 2$ is about 85.43. That comparison illustrates a choice of scale, without identifying the full web with this smooth family.

The coefficients are checked with rational arithmetic. A different physical area path, a nonlinear preparation exponent, correlated failures or unequal costs can change the test. The candidate mechanism fails as a general explanation. The first-order implication and the pressure freedom remain.

## Replay

Use the parent archive's REPLAY.md instructions for the Lean environment. Run Python 3 with assertions enabled on relay.py. Compare the two Lean logs and relay.txt. The circuit, geometric extension and physical interpretation are analytic or numerical work outside the machine-checked statements.
