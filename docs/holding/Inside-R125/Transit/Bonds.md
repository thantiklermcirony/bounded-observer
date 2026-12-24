[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Transit/Bonds.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A mechanical cost with zero sign contrast

[Reader](README.md) · [Packet and motion](Speed.md) · [Calculations](../../../../papers/records-2026-12-25/Inside-R125/Transit/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R125/Transit/check.txt)

The hopping excitation is internal to material sites. We now allow the sites to move. Their displacement affects propagation, which in turn loads the bonds. For this construction the substrate can register that transport took place and remain exactly blind to the carried sign.

## 1. A closed material Hamiltonian

Use a one-dimensional array of $M$ distinguishable masses with canonical coordinates $Q_n,P_n^{\rm mat}$, mass $m$, rest spacing $a$ and extension $y_n=Q_{n+1}-Q_n-a$. With $\hbar=1$ take
$$
 H_{\rm mat}=\sum_n (P_n^{\rm mat})^2/(2m)+\frac{\kappa}{2}\sum_{n=1}^{M-1}y_n^2,\qquad
 J_n=J\left(1+\frac{2\eta}{\pi}\arctan(y_n/\ell)\right),
$$
where $m,\kappa,\ell,J>0$ and $0<\eta<1$. With the gates, edge operators $B_n$ and position projections $P_n$ defined in the [reader paper](README.md), put
$$
 H=H_{\rm mat}+J(P_1+P_M)+\sum_{n=1}^{M-1}J_n B_n .
$$
The constant particle and pair energies are omitted. The excitation lives on the site labels. Hopping depends on adjacent separation. We have assumed energy-degenerate internal states and gates insensitive to the extension. The array is connected by labeled springs, without excluded volume or dynamical rewiring.

The operator is nonnegative and self-adjoint on the usual harmonic-chain domain. The center of mass is free, the remaining normal modes are harmonic, and the interaction is a bounded symmetric perturbation. In particular the unweighted bond sum has norm at most four since its quadratic form is bounded by twice the sum of the neighboring squared amplitudes. The unitary $V$ removing the gates acts on no material coordinate or momentum. The same bound holds before or after that transformation. As a result,

```math
 \|H-(H_{\rm mat}+H_{\rm fixed})\|\le 4J\eta .
```

Here $H_{\rm fixed}$ is the gated kinetic term with all $J_n=J$. The inequality follows as a form bound on both signs of the difference, since $|J_n-J|\le J\eta$ and $B_n\ge0$. It holds even for large position fluctuations and does not freeze any mass.

## 2. What reacts

The material momentum equation is
$$
 \dot P_n^{\rm mat}=\mathcal F_n-\mathcal F_{n-1},\qquad
 \mathcal F_n=\kappa y_n+\frac{2J\eta}{\pi\ell}\frac{B_n}{1+(y_n/\ell)^2},
 \qquad \mathcal F_0=\mathcal F_M=0 .
$$
It follows by differentiation on a smooth core or for finite-moment expectation values. The total material momentum is conserved, as also follows by common translation symmetry. The second term is the **direct excitation contribution to bond tension**. The two ends of each bond feel opposite forces. There is no predicted net acceleration of the isolated array. The harmonic part can balance the added tension.

For a chain of local energy operators $H=\sum_n h_n$ with $h_n$ supported on sites $n,n+1$ including matter, the Heisenberg continuity equation is
$$
 \dot h_n=i[h_{n-1},h_n]-i[h_n,h_{n+1}].
$$
Assign each on-site term to its outgoing edge, with the final site treated as its own term. In a local particle representation assign each reporter to one incident gate and the source pair only to its own gate. Disjoint links commute. The identity holds as a quadratic-form identity on smooth test states. The local partition of energy is specified by this convention.

All these energy, current and reaction operators are insensitive to the sign in the following exact sense. After the block transformation $V^\dagger$, **each** hopping bond becomes a bare bond times the identity on the internal labels. All material and position observables are unchanged. The transformed Hamiltonian therefore acts only on position and substrate. If the launch lies before the source gate and the two messages have the same joint state on position and substrate, any sequence of measurements made solely on that transformed algebra has the same statistics for both messages. This includes all material-only measurements and measurements built from the physical bond energies. Arbitrary operator correlations of those observables are likewise identical on their common domains. A sign-dependent preparation of the material would void the conclusion.

This argument needs no weak-coupling approximation. The [small numerical check](../../../../papers/records-2026-12-25/Inside-R125/Transit/check.py) uses one dynamical two-level bond with a noncommuting transverse Hamiltonian. The bond departs measurably in the calculation from its free evolution and the conditional reduced states coincide. The oscillator-array bound below is independent of this check.

## 3. A lower bound on the direct impulse

Suppose the particle starts on sites $1,\ldots,w$ and at time $T$ reaches sites $d,\ldots,M$ with probability at least $1-\epsilon$, where $`w<d`$ and $0\le\epsilon<1$. Put
$$
 A=(d-w)(1-\epsilon),\qquad J_+=J(1+\eta),\qquad U=\langle H\rangle .
$$
For the sum of direct bond impulses on the intervening cuts we obtain

```math
 \boxed{\space
 \mathcal I=\frac{2J\eta}{\pi\ell}\sum_{n=w}^{d-1}\int_0^T
 \left\langle\frac{B_n}{1+(y_n/\ell)^2}\right\rangle dt
 \ \ge\ \frac{2J\eta}{\pi\ell}
 \frac{A^2}{4J_+^2 T\,\big(1+U/(\kappa\ell^2)\big)} .\ }
```

This sum counts each internal tension once. It is neither the net impulse of the body nor a lower bound on dissipated energy.

**Proof.** Purify if necessary. In the transformed frame write the state as components $\psi_n(t)$ in all other degrees of freedom. The derivative of the probability to the right of cut $n$ equals the physical excitation current
$$
 I_n=2\Im\langle\psi_n,J_n\psi_{n+1}\rangle
     =\Im\langle\psi_n-\psi_{n+1},J_n(\psi_n+\psi_{n+1})\rangle .
$$
We use inner products linear in the second argument. The material Hamiltonian commutes with the right projection and all hops except that across the cut cancel. Integrating the current transfers at least $1-\epsilon$ across each cut in the range. Thus the sum of integrated currents is at least $A$, even if there was reverse traffic.

Set $f_n=(1+(y_n/\ell)^2)^{-1}$. Insert $f_n^{1/2}$ in the first vector and $f_n^{-1/2}$ in the second. The latter has finite norm at finite energy. Cauchy–Schwarz over time, bonds and the remaining Hilbert space gives

```math
 A^2\le J_+^2
 \left(\sum_n\int\langle f_n B_n\rangle dt\right)
 \left(\sum_n\int\|f_n^{-1/2}(\psi_n+\psi_{n+1})\|^2 dt\right).
```

For the second factor the part without $y_n^2$ is at most $4T$ by normalization. The remainder at each instant is bounded by
$$
 \frac{2}{\ell^2}\sum_n\langle y_n^2\rangle
 \le \frac{4U}{\kappa\ell^2}.
$$
The first inequality uses the two position projections on the ends of each edge and their sum bounded by identity. The second uses positivity of the other energy terms. This proves the bound.

There is also a kinetic-energy bound **with** feedback. Put $\mathcal E=\sum_{n=w}^{d-1}\int_0^T\langle J_nB_n\rangle dt$. In the same current factorization put $J_n^{1/2}$ on each vector instead. The squared difference and squared sum add to twice the sum of the individual squared norms, so their $J_n$-weighted integrals add to at most $4J_+ T$. Thus
$$
 A^2\le\mathcal E(4J_+T-\mathcal E),\qquad
 U\ge\mathcal E/T\ge2J_+-\sqrt{4J_+^2-(A/T)^2}.
$$
The energy counted here is on the crossed bonds alone. It need not be constant during propagation.

The force scale depends explicitly on the chosen strain coupling. A medium with $\eta=0$ does not owe this impulse. The conclusion is conditional on the specified interaction, with no force law inferred from the ability to read bits alone.

## 4. A finite nonzero example

Use the [uniform chain example](Speed.md), $J=1$, $M=32767$, $w=2048$, $d=8192$. Choose $\eta=10^{-9}$, $\ell=\kappa=1$, $m=10^{12}$, $a=1000$. The units are arbitrary. Prepare independent minimum-uncertainty Gaussians with mean positions $na$, zero mean momenta and variance $\sigma^2=10^{-4}$ in each position. The extension distributions initially have zero mean and are symmetric, so the odd change in $J_n$ averages to zero in the independent launch. Counting the matter preparation and the kinetic wave gives
$$
 U=2+\frac{M}{8m\sigma^2}+\kappa(M-1)\sigma^2<5.28.
$$
At any one time, the probability of any neighboring distance below $a/2$ is bounded by $8U/(\kappa a^2)<4.3\times10^{-5}$ since such a configuration requires $\sum_n y_n^2\ge a^2/4$. The bound concerns a spatial check at one instant. It does not exclude every past crossing or model a relativistic light cone.

Duhamel bounds the change of the state vector by $4J\eta t$ relative to the fixed device with freely evolving substrate. The fixed missed-delivery amplitude is below 0.00058 throughout $4096\le t\le27648$. Adding the perturbation in amplitude gives a missed last gate probability below $4.8\times10^{-7}$. At $31744$ the residual gate probability is below $6.4\times10^{-7}$. The gates at each position remain exact, since the coupling depends on neither internal orientation nor digit. At the earliest read $T=4096$ the direct impulse summed over the 6144 intervening cuts is greater than $2.3\times10^{-7}$ in these units. The nonzero coupling here was chosen for a conservative finite-time certificate. This value is not a sensitivity estimate for any real probe.

## 5. Which momentum and which gravitational signal?

The excitation velocity counts displacement in **site labels**. This is distinct from the total translation generator of the material. Even the excitation current is misidentified if one removes the gates in the hopping operator while keeping the state fixed. For example, in the rigid model with diagonal digit and pointer preparations, let the transformed orbital amplitudes be $a_n$. Physical current on each cut is $2J\Im(\overline a_n a_{n+1})$. The same formula using a bare hopping observable on the physical state acquires a multiplier from the internal overlap on that cut. At a reporting gate the multiplier is the probability that the controlling digit is zero, $(1+jh)/2$, for ideal sign $j$. This follows since a flipped diagonal pointer has zero trace against $X$. At the source gate it is one for plus and zero for minus. Thus a bare coherence measurement can be sign-sensitive without any sign-dependent transport of energy. The [direct diagonalization](../../../../papers/records-2026-12-25/Inside-R125/Transit/check.py) compares both observables.

There is an exact conditional statement about additional fields. If a candidate interaction changes only on-site mechanical terms, position weights, or scalar multipliers of the **complete** gated bonds, and $V$ remains independent of the additional field, the same conjugation eliminates the gates from the enlarged dynamics. Any response of that field alone is then blind to the sign, even with feedback. For example a potential coupled to material mass density alone has this property. Within nonrelativistic Newtonian modeling the common density can source a common field. To distinguish signs one would need a coupling outside this algebra, such as an energy difference between pointer labels, an orientation-dependent stress or a readout that changes the loads.

This is a mechanical model of internal hopping with material inertia. It supplies neither a symmetric relativistic stress tensor nor a conserved center of energy in spacetime, and its material mass current does not automatically transport the excitation energy divided by $c^2$. The excitation cannot be identified with a free photon. Deriving a covariant medium, accounting for binding and readout stresses and establishing the appropriate gravitational coupling are separate requirements. A vanishing sign contrast in the specified energy algebra does not rule out all gravitational distinctions in real devices.
