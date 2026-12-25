# What should balance when a laboratory comes back together?

**R174 · Daniel John Murray · Bounded Observer research programme**  
[Guide](README.md) · [Formal chain](Spectrum.lean) · [Replay](assembly.py) · [Results](assembly.txt) · [Experiment on screen](index.html)

A box contains two moving signals. Their momenta cancel. Could one still carry energy farther than the other? To rule that out, a familiar argument says the centre of energy of an isolated box stays still. That is already a significant physical law. We ask what a laboratory would have to **do** to justify using it.

We find a sufficient set of operations on finite preparations. Exchange equal stores, put a preparation alongside a version with reversed momenta, and demand that a closed cycle cannot move a restored marker at zero total momentum. In that setting the first spatial moment is fixed. Comparing three signals then transfers the response of one reference to other species. For Hamiltonian packets, a closed rectangle of comparisons fixes a symmetric spatial form and the quadratic energy law. For classical scalar fields the same argument fixes a local energy-current identity even for nonlinear kinetic terms. It is the identity also obtained in [the gravity calculation](Gravity.md).

**Scope.** The operations have real physical costs. Arbitrary accurate records alone guarantee none of them. We give an explicit case where the two momenta cancel and the energy does move. Failure can occur in the free motion, the conversion, the symmetry of the device or closure of its controls. This is a conditional reconstruction with tests for those points.

## 1. Count positions without assuming a distance function

On a translation patch let positions be affine over a real vector space $V$. Momentum lives in the dual. A choice of origin and auxiliary norms for limits supplies no measured map from momentum to velocity. Affine position, an equal-time comparison and time evolution are already assumptions. There is no global construction of a curved spacetime from an empty set of records here.

Fix a positive integer $n$. At total momentum zero, write $X\sim Y$ for an allowed reversible change between **complete** preparations, with absolute positions recorded against an isolated reference. Require composition, reversibility and the following tests.

1. A rack of $n$ identical stationary stores is specified by its unordered locations. Co-located stores pack into a standard marker at that location. A marker at $x$ cannot reach the identical restored marker at $y\ne x$ on this class of routes. This is the no-drift input.
2. Pick two stores at $x,y$. They can be combined into a standard double store at an initially unknown location $m(x,y)$. Others are undisturbed. The complete double output is the same whenever $m$ and the other stores agree. The pair device respects exchange and point reflection, so $m(x,y)=m(y,x)$ and $m(b-x,b-y)=b-m(x,y)$. Only the standard device needs this reflection property. A chiral or oriented device might fail it.

The ability to run the inverse on the *same* output is vital. If the output remembers which way it was made, that record must also be restored or shown interchangeable at the same position. Removing heat, sending away radiation, ignoring a pressure impulse or leaving behind a displaced rail invalidates the comparison. These are tests of full endpoints, with no claim of a universal eraser, arbitrary cloning or instantaneous fusion.

Choose $b=x+y$. Exchange gives $2m=x+y$. The two moves through a common double store now allow

$$
 (x,y)\ \sim\ (x+y-a,a)
$$

for any accessible $a$. For $a=(\sum x_i)/n$, use the first store as accumulator to put each of the others at $a$. After $n-1$ such moves the first also sits at $a$. Thus every permitted rack has a route to the marker at its arithmetic mean. If two racks can reach each other, no drift forces **equality of their position sums**. This needs no averaging law for unequal objects, no infinite subdivision and no continuity. The construction fixes the sum without assigning the location of a composite in advance.

[Reassembly.paired](Reassembly.lean) proves this finite statement. Its lab has total operation symbols. In a restricted patch only the finite lists, intermediate positions, spectators and mirrored checks actually used by the construction need be accessible. For a simple range bound, if each input lies within radius $r$ of the mean in an auxiliary norm, no accumulator needs to go farther than $(n-1)r$ for $n\ge2$. The paths between endpoints can require more space. For a line, taking the next deviation opposite the current partial sum keeps the accumulator inside the original interval about the mean of radius $r$.

## 2. The moving cell problem

Converting moving matter into stationary stores can export momentum. A very heavy catcher does not by itself solve this. A tiny displacement multiplied by a huge energy can survive in a moment. Here is a sufficient alternative.

* A complete zero-total-momentum preparation $z$ has an allowed return to a standard single marker at some unknown $x$. The reversed preparation $\Theta z$ has opposite local momenta and the same local energies. Reversing the history with $\Theta$ applied to its endpoints gives a history from that same, reversal-invariant marker to $\Theta z$. Reversibility therefore allows both preparations to return to **the same** $x$.
* Two independent copies can perform those returns together with no extra displacement. They end in the standard double marker at $x$.
* The same pair can instead pool locally, on a common registration of position, into the rack in §1. At each occupied location the two opposite momenta cancel. For the energy application, conversion of a cell of energy $E_i$ in one copy gives $2E_i/e$ identical stores there in the double preparation, each of measured energy $e>0$. Include every support, field and register with the same convention. This requires an accessible energy standard and a local conversion, including the treatment of charges that do **not** reverse. It would fail if a cell could pay out only a different conserved quantity.

The second route ends at the mean of the pooled stores. Double-marker no drift equates that mean to $x$. Thus, when all energies are commensurate,

$$
 x=\frac{\sum_i E_i x_i}{\sum_i E_i}.
$$

For a free hold $z\sim w$, single-marker no drift equates their return positions. With the same total and unit the energy dipole is conserved. The formal steps are [twins, calibrate, balance and viaTwin](Reassembly.lean). The base datum in [Holds.lean](Holds.lean) can also be obtained by any certified route directly between the racks. That bypasses separate resets. A backward route cannot silently be inferred from the ability to run a forward hold.

The twin at the later time is $\Theta w$, freshly specified. Running a reversed initial packet **forward** would generally give the wrong twin. This is an experiment on independently accessible preparations. For systems with quantum phases, Gauss constraints, angular momentum or remaining conserved charges, the required local pooling might be forbidden. Orthogonal microscopic inputs cannot all be mapped by the same unitary into one common pure output. State-specific reversible routes must count their different controls. The free spin chapter uses separate balance hypotheses and does not assume this conversion can be carried out on an unknown quantum state.

## 3. A finite test and its tolerance

For an exact before-and-after rack define the measured dipole displacement per copy as $e(\sum y_i-\sum x_i)/2$. In a continuum approximation, require that the data from finite comparisons converge to the target displacement. Constant sequences cover exact finite tests. In [Holds.rest](Holds.lean) the unit includes the factor $1/2$ and any common positive division by the hold duration. No theorem of density for physical preparations is assumed proved. For example, the ability to approximate an energy by rationals does not guarantee exact momentum cancellation at each approximation.

For a practical inequality let $D$ be the target change for total energy $E$ in one copy, $\epsilon_1,\epsilon_2$ bounds on the two errors in locating its normalized dipole by the rack means, and $\eta$ a bound on the complete marker discrepancy between routes, including fusion, any reversal error and drift. Then in the chosen readout norm

```math
 \|D\|\le E(\epsilon_1+\eta+\epsilon_2).
```

This is just the triangle inequality. Pooling at local sites within $\ell$ of the original positive weights costs at most $\ell$ per mean. If two normalized weight lists at sites within radius $r$ differ by total variation $\delta$, their means differ by at most $2r\delta$. Extra apparatus can dominate $E$. A large fixed error divided by a short time is useless for recovering a rate. For an instantaneous result require errors in $D$ to be $o(\Delta t)$ or use a justified derivative measurement.

**A falsification calculation.** Take two one-dimensional packets with zero total momentum, with momenta $+1,-1$ and speeds $1,2$ in opposite directions. Give a ray of speed $c$ the law $E=c|p|$. After one time unit $D=1-4=-3$ and $E=3$, so the energy readout shifts by $-1$. If a detector counts $E/c^2$ instead, the shift is exactly zero. The [interactive calculation](index.html) changes the speed, the detector weights and an anchored support energy. Changing the latter can hide the normalized shift below resolution with no change in $D$. An independently calibrated conversion of the fast packet to the slow standard would reveal the weighting. This is a calculated countermodel, with no physical data claimed.

## 4. Why the same linear map appears in all sectors

Write $d$ for a packet's energy dipole change per time during a free hold, or for a controlled limiting rate. For rigid translation it is $E v$. For spreading motion use the measured energy-centroid rate. Use only disjoint contributions that actually add during the comparison. Choose one reference response $F$ differentiable at **one** accessible momentum $a$, with derivative $`K:V^*\to V`$. It may be far from rest.

For any desired test momentum $p$, take preparations with response $G(s)$ at $s p$ and compensator response $H(t)$ at $-a-tp$. No smoothness is required of either. Use $s$ on a connected open interval containing $[0,1]$. Require the following rest comparisons and the stated matching of components across trials.

| Trial | Total response forced to vanish |
|---|---|
| Standalone, zero impulse | $G(0)$ |
| Along the path | $G(s)+F(a)+H(s)$ |
| Small transfer from one packet to another, $t$ near $s$ | $G(s)+F(a+(t-s)p)+H(t)$ |
| Test species in the last slot of the path | $d+F(a)+H(1)$ |

Subtract the second row at $t$ from the third at $s$. It gives
$$
 G(t)-G(s)=F(a+(t-s)p)-F(a).
$$
The right side has derivative $Kp$ at $t=s$. Thus $G$ is differentiable throughout the interval with constant derivative, $G(1)=Kp$, and substitution gives **$d=Kp$**. The reference is common to all tested branches. This removes any need to assume a linear dependence of reference response on momentum throughout a domain. See [Holds.transfer](Holds.lean).

This is where locality enters a second time. A compensator whose response changes when the other component is replaced invalidates the subtraction. A finite roster of measured responses is also weaker than an interval of available transfers. The formula provides a direct residual for each comparison without fitting a full dispersion first.

## 5. A closed rectangle determines the symmetry

For a Hamiltonian carrier take $E(p)$, velocity $v$ with directional derivative $dE_p(q)=q(v)$, and require that the measured dipole rate is $E(p)v$. The latter identification is an extra propagation test. Then $E(p)v=Kp$. Along any tested straight leg from $p$ to $p+q$,
$$
 E(p+q)^2-E(p)^2=2 q(Kp)+q(Kq).
$$
Indeed differentiate the squared energy along the leg and subtract the explicit quadratic primitive. Go round a momentum rectangle using steps $p,q$ in either order on **one reference branch**. Endpoint agreement gives $p(Kq)=q(Kp)$. For a leg of **any other tested species** the same $K$ now gives
$$
 \boxed{E(p+q)^2-(p+q)(K(p+q))=E(p)^2-p(Kp).}
$$
See [Spectrum.shell](Spectrum.lean). Chain legs on an accessible connected region to obtain $E^2=p(Kp)+\mu$. Each branch keeps its own constant. The reference rectangle can be shrunk in an open patch and the symmetry rescaled by bilinearity. Positivity needs a separate test, for example a strictly positive quadratic Hessian of $E^2/2$ near rest. The formula cannot fix the dimension, number of species or their gaps. A finite set of positive-energy packets does not settle all untested directions.

## 6. From a property of entire preparations to local fields

Use scalar fields on a translation patch, $k_i^A=+\partial_i\phi^A$, canonical momenta $q_A$ and a smooth first-order **physical energy** density $H(\phi,q,k)$ even under simultaneous reversal of the momenta. Subtract a constant vacuum, taking compact perturbations and a free patch without boundary losses. Hamilton's equations give
$$
 \dot H=\partial_i\sum_A H_{q_A}H_{k_i^A},\quad
 S^i=-\sum_A H_{q_A}H_{k_i^A},\quad j_i=-\sum_A q_A k_i^A.
$$
Thus the rate of the energy dipole is $\int S$. Under the comparisons of §4, $\int(S-Kj)=0$ for every tested compact datum. Require arbitrary small compact variations of $q$ at fixed $\phi$ in this class, extending on connected momentum fibers to zero. The fundamental lemma of variations gives $\partial_q(S-Kj)=0$ pointwise at reached values. At $q=0$ evenness gives $H_q=0$, hence the residual itself vanishes. We obtain

$$
 \boxed{\sum_A H_{q_A}H_{k_i^A}=\sum_{A,j} K^{ij}q_A k_j^A.}
$$

This argument needs no natural quadratic kinetic ansatz. Its price is that the actual energy density, including the convention for where it is stored, is being measured. A divergence can preserve total energy and change its dipole. Charged and transverse data do not have all these unconstrained variations. The [gauge](Gauge.md), [charge](Charge.md) and [spin](Spin.md) papers study separately stated classes, allowing an initially unknown balance in each.

For a regular Legendre transform let $v=H_q$, $\mathcal L=q_Av^A-H$. Then $\mathcal L_v=q$ and $\mathcal L_k=-H_k$. The displayed identity says that the infinitesimal changes
$$
 \delta k_i^A=b_i v^A,\qquad
 \delta v^A=\sum_{ij} b_i K^{ij} k_j^A
$$
annihilate $\mathcal L$ for every $b$. With symmetric positive $K$ these are the boost generators on derivatives. They preserve $(v^A)^2-k^A(K k^A)$ and exponentiate wherever the domain allows the orbit. This is invariance of the scalar action in this patch. It does not imply a common speed of small excitations about **all nonzero backgrounds**.

For local lapse functions, the canonical scalar bracket has coefficient $\sum H_q H_k$ against $`N\,dM-M\,dN`$. This proves the exact link to [gravity equation (4)](Gravity.md) if $K=h^{-1}$ and the same material Hamiltonian is read in the same lapse units. The direction of implication can be tested in reverse. For a scalar law satisfying (4), in a frozen homogeneous metric patch with no flux through the boundary, integration gives a stationary energy dipole at zero momentum. That alone cannot implement a microscopic reset.

## 7. Context and remaining experiment

The centre-of-energy law is familiar under Poincaré symmetry. See [Boyer](https://arxiv.org/abs/physics/0501134). Composition tests for centres and the effects of spin are discussed by [Aguilar and colleagues](https://arxiv.org/abs/1306.0504). For other routes to local Lorentz conditions and dispersion see [Hamiltonian duality and the Dirac–Schwinger test](https://arxiv.org/abs/hep-th/9712067) and [soft gravitons](https://arxiv.org/abs/1704.05071). We make no priority claim for the end equations.

The informative next comparison is a single autonomous model of the marker, split and return with a finite program and a localized standard. Include the same matter in a dynamical metric. Vary the rate using internally prepared clocks and compute the stress of each control. Determine whether three independent differences of rate gradients can occur at otherwise identical data, whether energy is converted locally, and whether an orientation record allows a restored marker to walk. An obstruction would locate a physical price of the argument. None of these operations follows from a finite memory bound.
