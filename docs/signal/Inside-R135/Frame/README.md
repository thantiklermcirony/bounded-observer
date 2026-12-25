[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R135/Frame/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# An energy comparison among three observers

**Daniel John Murray · Bounded Observer R135 · Conditional mechanics**

[Overview](../README.md) · [Lean](../../../../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R135/Frame/Frame-log.txt) · [Reproduction](../../../../papers/signal-2026-12-25/Inside-R135/Frame/check.py) · [Numbers](../../../../papers/signal-2026-12-25/Inside-R135/Frame/check.txt) · [Several directions](../Ledger/README.md)

Two observers move oppositely relative to a middle observer. Use the same kind of body throughout. The middle observer assigns each moving body kinetic cost $K$. What cost $C$ does either moving observer assign to the other body?

If kinetic cost were proportional to **squared Euclidean distance between states**, the triangle inequality on the square roots would give $C\le4K$ in any number of dimensions. Opposite velocities with Newtonian kinetic energy give equality. A larger ratio rules out this interpretation of cost. This says nothing against using ordinary rulers on a lab bench.

## 1. The measurements

Take two directions of transfer. In the reference lab let $u,v$ be the **signed net amounts** supplied along those directions to take a free body from rest to a given state. Define $K=u+v$ and $P=u-v$. In a photon realization $P$ has units of $cp$, using a common beam speed and photon momentum equal to signed energy over that speed. The abstract calculation only uses the two numbers. Include recoil, escaping radiation and all supports. An exchange that changes an unrecorded reservoir cannot be used as though it closed.

Assume a local ledger for the sampled states. Going from state $i$ to $j$ requires net transfers given by subtraction of the two records. This can use separate exchanges through rest. The differences must be independent of the path and of the device used to transfer them. No trial has been performed here.

For each state $i$, use an observer moving with that body. Let $d_i,l_i$ be two positive ratios converting transfer increments from the reference lab to that observer's readings, the same across the required exchanges. Linearity is local to the tested increments. It can be calibrated by comparing equal copies and sums. Saturation, recoil, incompatible clocks or frequency dependence can break it. Put

$$
T_i=(l_i+d_i)/2,\qquad X_i=(l_i-d_i)/2.
$$

Let $D_{ij}$ be the energy cost that observer $i$ assigns to the change from their own state of rest to state $j$. By the accounting premise,

$$
D_{ij}=T_i(K_j-K_i)-X_i(P_j-P_i).
$$

In this section the coordinates $T,X$ name measured gains. They become time and displacement only under the additional calibration below. The reference $0$ has $K=P=X=0,T=1$.

**Energy reciprocity** asks whether $D_{ij}=D_{ji}$ when the observers trade roles. It is a physical symmetry condition. It is stronger than all accounts balancing inside each separate lab. Measure these costs independently if testing reciprocity. Computing them from a fitted dispersion would be circular.

## 2. Before choosing any spacetime geometry

Use one reference motion $a$ and its physically reflected partner $\bar a$ with $K,T$ unchanged and $P,X$ negated. Take $K_a>0$ and $P_a\ne0$. Require reciprocity to rest. For each further row $i$ compare it with rest and both partners. The partners must represent matched preparations. Assigning a mirror symbol alone cannot provide those observations.

Define $r_i=(T_i+1)K_i-X_iP_i$. Reciprocity to rest makes it zero. The cross difference after removing rest residuals is

$$
L_{ij}=D_{ij}-D_{ji}+r_i-r_j
=(T_i-1)K_j-X_iP_j-(T_j-1)K_i+X_jP_i.
$$

Adding and subtracting the two comparisons with $a$ and $\bar a$ gives

$$
T_i-1=\alpha K_i,\quad X_i=\beta P_i,\quad
2K_i+\alpha K_i^2=\beta P_i^2,\qquad
\alpha=(T_a-1)/K_a,\quad\beta=X_a/P_a.
$$

This is **Frame.general**. No derivative, boost group, continuum of masses or momentum reciprocity was used. The conic concerns the sampled rows. Symmetry alone leaves both coefficients unknown. The [calculation](../../../../papers/signal-2026-12-25/Inside-R135/Frame/check.txt) keeps a parabola, an ellipse on a small patch and a hyperbola. All achieve perfect reciprocal energy readings. Dropping one reflected comparison also leaves an explicit counterexample.

### The sign can be read from three energy entries

Since $C=D_{a\bar a}=2X_aP_a$, the exact implication is

$$
\boxed{\frac C{K_a}=2(T_a+1)=4+2\alpha K_a.}
$$

The sign of $C-4K_a$ selects the sign of $\alpha$ under the assumptions. If positive, the energy scale $M=1/\alpha=2K_a^2/(C-4K_a)$ is identifiable without absolute rest energy. If $C=4K_a$ the ratio gives no finite $M$. With $T_a>1$ and $X_a\ne0$ the momentum scale $N=P_a/X_a$ is positive by reciprocity to rest. Then $K_i=M(T_i-1)$, $P_i=NX_i$ and $M(T_i^2-1)=NX_i^2$. These are **Frame.opposite**, **triangle** and **calibrated**.

## 3. One gain product fixes the relative units

Require $d_a l_a=1$ at the anchor, with unequal positive gains. It follows that $T_a>1$ and $T_a^2-X_a^2=1$. This is genuine physical input. One route to it is to return the same calibrated directional signal scale from the reference to the moving lab and back. Invertible transfer fixes the reverse gain on that direction. If exchanging identically built labs reverses the orientation of the same response law, the reverse gain equals the original gain on the opposite channel. An asymmetric standard or a drift invalidates that identification.

Substitution into the rest check gives $P_a=M X_a$ and $N=M$. **Frame.solved** then yields one positive number for every additional row satisfying the three comparisons,

$$
\boxed{T_i^2-X_i^2=1,\quad K_i=M(T_i-1),\quad P_i=M X_i,\quad
(M+K_i)^2-P_i^2=M^2.}
$$

Every remaining pair now has the independently checkable prediction $D_{ij}=M(T_iT_j-X_iX_j-1)$. Conserved momentum for three identical bodies gives $\sum X_i=0$, including the earlier half split. The formula above recovers the usual massive relativistic energy relation for the shifting part of the energy with $M$ in energy units. It does not identify the absolute energy zero or force an interaction law.

**Clock meaning.** For a collinear optical realization let a comoving unit duration intercept calibrated wave cycles from the reference. If the two ratios for counting these cycles are also the gains for transferring energy, then $d=\Delta t-\Delta x/c$ and $l=\Delta t+\Delta x/c$ in the chosen clock units. This uses two nondispersive beams, stable frequencies, shared rest calibration and one affine laboratory time convention. Then $X$ is displacement divided by $c$ per own time, and $T$ is elapsed lab time per own time. This supplies the earlier three-clock interpretation without assuming the rate is an energy derivative. A general [finite-gap clock](../Ticks/README.md) can give a different result. Establishing equivalence for actual devices remains essential.

In a phase model, $(M+K)T-PX=M$ is the corresponding invariant pairing. It can describe a material phase when energy and momentum generate time and space translations in common action units. The algebra alone cannot show which phase is observable or that the observed field is quantum.

## 4. Interactions and the remaining offset

For any other pair, a change of frame transforms **differences** of the two channels with the same gains. If the same rule applies to all reaction participants and each massive entry has the calibrated form, its mechanical energy and momentum in frame $i$ are $`E_*'=T_i E_*-X_i P`$ and $`P'=T_iP-X_iE_*`$. To see the second equation, subtract the comoving state at $i$ before transforming the two directional transfers. Its transformed momentum is $T_i M X_i-X_i M T_i=0$. The transformed energy of that state is $M$. Include any emitted beams explicitly.

Let the physical energy of species $s$ be $`E_*+\mu_s`$ with $`E_*=M_s+K_s`$. For a reaction write $E,P,o$ for signed totals of mechanical energy, momentum and offsets, including the apparatus. Require energy and momentum balance in the first frame and momentum balance in one other frame,

$$
E+o=0,\qquad P=0,\qquad T P-X E=0,\quad X\ne0.
$$

Then $o=0$. Thus each allowed reaction imposes a row on the vector of offsets. It only fixes those combinations. An offset proportional to an exactly conserved charge survives. With residual budgets $r,s,t$ on the three equations, **Frame.reaction_bound** gives $|Xo|\le |X|r+|T|s+t$. A near-stationary second observer can be a poor witness. See the [quantum and gravity comparison](../Charge/README.md) and [actual frequency-ratio analysis](../Evidence/README.md).

## 5. Precision and a real optical input

For an exact calibrated anchor, if both corrected cross residuals have magnitude at most $\epsilon$, then **Frame.stability** gives

$$
|(T_a-1)[K_i-M(T_i-1)]|\le\epsilon,\qquad
|X_a(P_i-M X_i)|\le\epsilon .
$$

The small factor $T_a-1$ makes slowly moving anchors especially fragile. If each absolute reciprocity error including the rest checks is at most $s$, use $3s$ for $\epsilon$. Anchor errors, mirror mismatch and drift must be budgeted as well. If the two opposite costs from rest differ, the flat upper bound is $(\sqrt{K_+}+\sqrt{K_-})^2$, with upper limits on both legs compared against a lower limit on the third.

[Botermann et al., Table I and the assignment of the two transitions](https://arxiv.org/pdf/1409.7951#page=4) report lithium-ion resonance frequencies. The two rest values are 546455143.0 and 546474960.7 MHz, with widths 0.43 MHz each. The corresponding parallel and antiparallel lab values are 777210326.98 and 384225534.98 MHz, with widths 1.25 and 1.6 MHz. Taking rest divided by lab gives $d=0.70309814992$ and $l=1.42227653019$. The product differs from 1 by about −2.95 parts per billion. In the authors' convention our result is +1.47 parts per billion, compared with their +1.5 ± 2.3. This is a replay of their optical evidence.

**Prediction for a matched mirror measurement.** If the energy gains are these resonance ratios, reflection is valid and energy reciprocity to rest holds, the predicted cost ratio is $2+d+l=4.1253746801$. This step uses the measured sum and does not set the product to one. Varying each frequency within the listed width gives 4.1253746714 to 4.1253746888, a sensitivity box for the frequencies alone. A residual $r_a$ changes $C/K$ by $-2r_a/K$ at fixed gains. The original experiment did not measure these reciprocal kinetic costs. A test needs a separate inertial realization, matching between a circulating ion and an inertial observer, and a calibrated energy comparison with no substitution of the target formula.

With equal independent *fractional error bounds* $f$ around hypothetical central values for $C$ and both $K$ legs, the flat bound is exceeded throughout the boxes only if $f<(C/K-4)/(C/K+4)$, about **1.543%** here. This budget is illustrative. Correlated calibrations and mirror asymmetry require separate treatment. Standard special relativity predicts this same ratio. A success would test a consistency relation shared with that theory.

## Scope and prior work

Energy and momentum derivations using collisions and photons have a long history. Compare [a scattering derivation using relativistic kinematics](https://arxiv.org/abs/2308.02612), and [Judes and Visser on composition under nonlinear realizations](https://arxiv.org/abs/gr-qc/0205067). The result studied here is the finite implication from a particular ledger and comparisons. No priority claim is made. Bounded memory does not force additive beams, reflection or reciprocity. The calculations locate which additional observations would carry those conclusions.
