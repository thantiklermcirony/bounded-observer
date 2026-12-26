# A detector that pays for its own click

**Daniel John Murray · Bounded Observer · R193 · Conditional local model**

[Transfer argument](Transfer.md) · [Reproducible calculation](apparatus.py)

Imagine firing a detector at a particle at rest. When the two interact, the detector spends some of its kinetic energy to write a bit into a more expensive internal state. The other particle takes away the remaining energy and momentum. Does the act of making this record require the two particles to have the same limiting speed?

**No.** A local field model below has two different speeds, a mediator, a stable click channel and exact translation balance in the laboratory. But four launch directions suffice to expose a conflict if each sector insists on using its own free boost law for the same moving observer. The conflict survives averaging over every scattering angle. We do not have to demand one exact final momentum, which would have zero probability in a continuum of directions.

There is an even simpler test in section 6. In one preparation the detector **cannot** click. After changing both incident beams according to the respective free boost rules, the very same detector **can** click. This tests a specific proposed identification of moving laboratories using just the outcome bit. The collision is computed in a supplied quantum field model. No experiment is reported.

## 1 · One supplied laboratory and two speeds

Use a homogeneous laboratory patch in three dimensions with a chosen time, spatial calibration, energy unit and $\hbar=1$. Take canonical complex scalar fields $A_0,A_1$ and $B_{0j},B_{1j}$, with a real mediator $\chi$. The index $j$ is a persistent preparation label on the detector, and $0,1$ is its memory bit. Use these free dispersions.

| Field | Squared energy at momentum $p$ |
|---|---|
| Target in either internal state | $4+p\cdot p$ |
| Blank detector | $9+4p\cdot p/3$ |
| Detector after a click | $13+4p\cdot p/3$ |
| Mediator | $9+p\cdot p$ |

For each complex field use kinetic density $|\partial_t S|^2-c_S^2|\nabla S|^2$ and the indicated mass term in the potential. Use half these kinetic and mass coefficients for the real field. The speeds of the target and detector are $1$ and $\sqrt{4/3}$. The spatial calibration is Euclidean for this example. The geometry of spacetime has not been derived by writing this model down.

At the same event define the real functions

$$
 D=A_1^\dagger A_0+A_0^\dagger A_1+
 \sum_j(B_{1j}^\dagger B_{0j}+B_{0j}^\dagger B_{1j}),
 \qquad N=\sum_{S\ {\rm complex}} |S|^2 .
$$

Add $g\chi D+g^2N^2$ to the potential in the chosen units, with small real $g\ne0$. The classical potential is bounded below since $|D|\le N$ and completing the square in $\chi$ costs at most $g^2N^2/18$. The stabilizing term preserves each internal label in a single elastic vertex. The cubic term can flip the target at one vertex and the detector at another, connected by a virtual mediator. No external driving field, timed switch or immovable momentum reservoir is used during the collision.

The two particle numbers minus antiparticle numbers are separately conserved. The sign reversal of $\chi,A_1,B_{1j}$ together is a symmetry, so a final detector flip without an outgoing mediator requires a target flip in the two-particle channel. We work perturbatively with the displayed external masses, assuming stable incoming and outgoing particle modes and no additional accessible bound states. Boundedness of the classical potential alone would not establish that spectral assumption.

## 2 · The common pairing and its cost

At each local vertex the factors for incoming and outgoing modes at $(t,x)$ multiply. With phases $\exp[i(p\cdot x-Et)]$, integration over the common translation of the event gives a delta function in the **sum** of the signed labels. For two vertices, Fourier expansion of the propagator puts opposite signs of its internal label at the two ends. Adding the vertex equations cancels this label. Equivalently, a translation-invariant scattering operator has a matrix element between two total translation characters only if those characters coincide. This argument uses the additive phases of a single translation action, without a common boost or mass shell.

If $A$ gains $q$ and $B$ loses $q$, the second-order amplitude for $A_0+B_{0j}\to A_1+B_{1j}$ is proportional, up to the overall conservation delta function and convention-dependent factors, to

$$
 \frac{g^2}{(q^0)^2-|\mathbf q|^2-9+i0}.
$$

For orientation, compare the [scalar exchange calculation in Tong's field theory lectures](https://www.damtp.cam.ac.uk/user/tong/qft/col1.pdf#page=149) and the [Particle Data Group account of scattering phase space](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-kinematics.pdf). Here the phase volume is computed directly in the laboratory. For a canonical mode, the two time derivatives give the external factor $1/(2E)$ in the squared transition weight from the residue of the positive pole, also for the detector's different speed. No common Lorentz-invariant measure is presumed.

**The physical price.** One local product of fields at a common event, a homogeneous coupling, the translation action on products and asymptotic particle states are inputs. Noether balance then has a common additive meaning. If the two sectors are described by separately calibrated internal coordinates, the phases must first be pulled back to the same event labels used at the vertex. Transfer balance alone does not determine these calibrations. A finite region receiving a pulse from an external controller would have a further Fourier label available to balance a mismatch. Locality in a preferred laboratory does not supply relativity of the full interacting law.

## 3 · A click is a nonzero transfer

Prepare target $A_0$ at rest and detector $B_{0j}$ with momentum $K n_j$, where $K=2\sqrt3$ and $n_j$ is a unit vector. The initial energies are 2 and 5. A real mediator in addition to the two particles would cost at least $2+3+3=8>7$. An additional particle-antiparticle pair costs even more. Restrict to the asymptotic modes specified above. A click leaves the following external labels.

| Particle | Incoming energy and momentum | Outgoing energy and momentum |
|---|---|---|
| Target | $(2,0)$ | $(2+u,\mathbf q)$ |
| Detector | $(5,K n_j)$ | $(5-u,K n_j-\mathbf q)$ |

The detector's rest energy has increased by $\sqrt{13}-3$. Its kinetic energy has decreased by $u+\sqrt{13}-3$. This includes both the cost of the bit and the target's gain. The outgoing detector recoils. Merely deducting the internal cost from the incoming energy would give the wrong answer.

The two external mass shells require

$$
 |\mathbf q|^2=u(u+4),\qquad
 n_j\cdot\mathbf q=L(u)=\frac{u^2+46u+12}{16\sqrt3}.
$$

Hence $0\le u\le5-\sqrt{13}$ and

$$
 P(u)=(u^2+46u+12)^2-768u(u+4)\le0.
$$

The polynomial is strictly convex on the nonnegative line. It is positive at $3/40$, negative at 1 and positive at $4/3<5-\sqrt{13}$. Denote the two positive roots by $a,b$. The support is exactly $[a,b]$, with $a=0.0773651\ldots$ and $b=1.2447787\ldots$. Every interior value permits a circle of outgoing directions. The mediator denominator there is $-9-4u$, finite and strictly negative. Thus the tree amplitude is nonzero throughout a region of nonzero phase volume. This is an inelastic event, not a relabeling of a zero-transfer spectator.

## 4 · Four inclusive records replace an exact-angle trigger

Take the four directions $(\pm1,\pm1,\pm1)/\sqrt3$ with an even number of minus signs. The detector retains the launch label $j$ and the flip itself. Sort by these two readings, with equal weight per launch in the summary. No recoil-angle cut is necessary. For a rotationally symmetric preparation around each axis and common acceptance carried along with the rotation, the conditional mean transfers are

$$
 \bar q_j=(U,W n_j),\qquad U=\langle u\rangle,\qquad W=\langle L(u)\rangle.
$$

Both coefficients are strictly positive, even if the differential weighting over $u$ is unknown. For the matrix $Q$ with these four columns,

$$
 QQ^\top=\mathrm{diag}(4U^2,4W^2/3,4W^2/3,4W^2/3).
$$

The means span all four dimensions. This suffices for [the linear comparison of frames](Transfer.md) provided that the same selected events are compared and that the changes of frame act linearly on their transfer labels. No composition of successive boosts is needed.

### Numerical size under the supplied dynamics

Write $r=|\mathbf q|$ and let $\theta$ be its angle to $n_j$. Apart from a common incoming flux and constants, the leading differential weight is

```math
 \frac{r^2\,dr\,d\cos\theta\,d\phi}{E_A E_B}
 \ \delta(7-E_A-E_B)\,\frac{g^4}{(9+4u)^2}.
```

The derivative of $E_B$ with respect to $\cos\theta$ has magnitude $4Kr/(3E_B)$. Also $`r\,dr=E_A\,du`$. Thus after angular integration the conditional weight is simply $du/(9+4u)^2$ on $[a,b]$. For $l=9+4a$, $h=9+4b$, $`D_*=1/l-1/h`$, $z=\log(h/l)$ the integrals give

```math
 U=\frac{z-9D_*}{4D_*},\qquad
 \langle u^2\rangle=\frac{h-l-18z+81D_*}{16D_*}.
```

The values are $U\simeq0.58240637$, $W\simeq1.41598728$, with smallest singular value $1.16481274$ in these units. The script checks the roots with rational brackets and the leading moments with 1,536 on-shell quadrature samples. These are calculations of the conditional distribution. The absolute success rate depends on coupling and incident flux. Higher orders can modify the weight. The span argument uses only support and rotational symmetry.

## 5 · A scalar obstruction for every detector boost

Let the target frame change $T$ be a boost in direction 1 with $T e_0=x=(5/4,3/4,0,0)$, where $e_0=(1,0,0,0)$. Try **any** future-preserving detector map $R$ that preserves its own free quadratic form

$$
 G_B=\mathrm{diag}(1,-4/3,-4/3,-4/3).
$$

Allow even a different rapidity and rotation. Form the linear reading $Z(y)=x^\top G_B y=5y^0/4-y^1$. Compare the detector loss with the target gain after the two proposed changes of frame. The averaged discrepancy is

$$
 S=\frac14\sum_j Z((R-T)\bar q_j)=U[Z(R e_0)-13/16].
$$

For every future unit $y$ of $G_B$, $Z(y)\ge\sqrt{13}/4$. Indeed $y^0=\sqrt{1+4|\mathbf y|^2/3}$, so at fixed spatial magnitude the minimum is along direction 1. Minimizing the resulting scalar function gives $y=x/\sqrt{13/16}$. The minimum is attainable by a detector boost. Consequently

$$
 S\ge U\left(\frac{\sqrt{13}}4-\frac{13}{16}\right).
$$

For the leading inclusive weight the minimum is **0.05176883** in model units. For every common rotationally matched acceptance with nonzero click probability the lower bound exceeds **0.00666**, since $U>3/40$. A common linear transformation of the two sectors gives **zero**. The script includes the minimizer and 300 other prospective detector changes.

The discrepancy is a prediction of the attempt to use two different free symmetries on the same interaction. The actual two-speed model conserves translations in the laboratory and can use one common coordinate change in which its equations acquire frame-dependent coefficients. No observer is predicted to measure a physical violation of conservation. What fails is treating both free boost groups as symmetries of the shared collision.

## 6 · An outcome bit without a final momentum measurement

Keep exactly the same fields. Change the incident detector momentum to $K=5/2$ along direction 1 with target still at rest. Put $C=4/3$ and $e=\sqrt{9+CK^2}=\sqrt{52/3}$. The blank detector approaches with energy $e$. Compare two **actively prepared** incident pairs in the same laboratory.

**First preparation.** For an outgoing mode of rest energy $m$ and squared speed $c^2$, every $`|v|<c`$ gives

$$
 E(p)\ge v p_1+m\sqrt{1-v^2/c^2}.
$$

This follows by minimizing $E(p)-vp_1$ over the momentum. Apply it at $v=1/2$ to both final particles and add. Every possible clicked state at total momentum $K$ needs energy at least

$$
 K/2+\sqrt3+13/4.
$$

This exceeds the available $2+e$ by more than **0.068**. No angle or sharing of recoil can produce the click.

**Second preparation.** Try identifying inertial changes by the velocity $\beta=17/20$ of the putative moving origin, in common laboratory units. On a free sector of squared speed $c^2$ use

```math
 E'=\gamma_c(E-\beta p_1),\qquad
 p'_1=\gamma_c(p_1-\beta E/c^2),\qquad
 \gamma_c=(1-\beta^2/c^2)^{-1/2}.
```

Each map preserves its own free shell. These are candidate active preparations, with the two beams arranged to intersect. Write $`a_*=\gamma_1`$ and $`b_*=\gamma_{\sqrt C}`$. The new total energy and signed longitudinal momentum are

```math
 E'=2a_*+b_*(e-\beta K),\qquad
 P'=-2a_*\beta+b_*(K-\beta e/C).
```

Numerically $E'\simeq6.80813$ and $P'\simeq-3.45485$. Give the outgoing target momentum $-3/2$ and the clicked detector the remaining $P'+3/2$. Their energy is

$$
 5/2+\sqrt{13+C(P'+3/2)^2}.
$$

This is **more than 0.054 below** the available energy. Add equal opposite transverse momenta to the outgoing particles. Total momentum stays fixed and energy rises strictly and continuously to infinity, so there are on-shell final states. The strict slack also allows a range of longitudinal divisions, with positive final phase volume. The target has equal incoming and outgoing rest energies. Its energy difference in magnitude cannot exceed the norm of its momentum change by the unit slope bound, so the mediator denominator remains at most $-9$. The tree amplitude on these outcomes is nonzero.

The script encloses the square roots in rational intervals and verifies both strict margins. They survive total incoming errors satisfying $`|\delta E|+\sqrt C\|\delta P\|<0.054`$ on both preparations. For the first pair use the linear lower bound above. For the second, allocate the entire momentum perturbation to the outgoing detector, whose energy slope is bounded by $\sqrt C$. This accounts for compact packet support in those ranges, provided incoming flux and overlap remain nonzero. Unbounded packet tails, a new participant or a change of effective masses require separate bounds.

Thus even the *possibility* of writing the bit is not invariant under the proposed simultaneous free transformations. The outcome distinguishes an open from a closed channel, without resolving either recoil afterwards. A single unsuccessful trial cannot demonstrate closure. An actual experiment would need an independently bounded rate and backgrounds. This construction refutes the specified velocity matching in this model. Section 5 addresses arbitrary assignments of the detector boost using richer measurements.

## 7 · What could actually be distinguished?

* **Resolution.** Suppose the averaged transformed loss-minus-gain has total vector error at most $\epsilon$ in the displayed calibration, including the frame and recoil errors. Then the error in $S$ is at most $\sqrt{41}\epsilon/4$ by Cauchy–Schwarz. Two predictions separated by $s$ have disjoint error intervals if $\epsilon<2s/\sqrt{41}$. This is about 0.01617 for the leading prediction and a sufficient 0.00208 using only the conservative support bound. These are tolerances, not performance claims. Incident packet width, angular imbalance, gain calibration and finite samples must be budgeted.
* **Matching.** The labels $j$ and the bit identify event classes. Comparisons must use the same cohort with matched weights. Sorting after the boost by a new energy threshold could spoil the temporal mean. The statistical means refer to normalized accepted asymptotic events, not to equal counts per unit coordinate time in different frames.
* **Readout.** The two internal labels are physical records. They certify the sign and a lower bound on the transfer under the assumptions. They do not encode a numerical four-vector. An independent empirical measurement of $S$ would require calibrated measurements of both recoils in the compared frames. A bit flip alone cannot be cited as evidence for the geometry. Exact plane-wave calculations describe the scattering limit. Localized packets, eventual amplification, resetting the detector and achieving a reproducible moving laboratory have not been constructed.
* **Hidden storage.** An omitted transfer $-(R-T)\bar q_j$ could algebraically cancel the discrepancy for each launch. A store with independently bounded mean vector change $r$ can hide at most $`\sqrt{41}\,r/4`$ of the score. The script illustrates unrestricted algebraic cancellation, without asserting that such a store is dynamically possible. The mediator here has no external line and the detector pays its own internal and recoil costs. Any third participant that overlaps the collision needs its own account.

The conclusion for the larger programme is sharp. Local translation balance with dynamical memory and recoil can coexist with different free cones. The additional requirement doing the work in the common-geometry argument is the right to **repeat the same interaction law in the moving laboratory**, including the comparison of its records. Deriving or testing that requirement remains open.
