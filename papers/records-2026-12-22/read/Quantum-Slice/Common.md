[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Common.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One material choice for the gravity, quantum and sky calculations

**Bounded Observer · A common candidate and its remaining gap · 21 December 2026**  
[Guide](README.md) · [Gravity](../Record-Law/Selection.md) · [Quantum symbols](Tilt.md) · [Cosmic readout](Resolution.md) · [Root algebra](../../collection/Quantum-Slice/Branch.lean) · [Checks](../../collection/Quantum-Slice/split.txt)

The dust clock is convenient because the solved equal-time energy is quadratic in momentum. The four fields used to estimate a cosmic reading are all free scalars. Can those very same fields play both roles? **Yes at the level of a common classical candidate and formal quantum brackets.** The remaining difficulty is constructing a physical state and measurement with both descriptions.

## 1. Use four free fields throughout

Choose the gravitational term in the [earlier classification](../Joint-Geometry/Curvature.md) in the unshifted momenta with positive coupling, conventional normalization and any cosmological constant. Choose the canonical material $h=q^2/2+W$ for all four independent reference fields. This choice satisfies the classical matter flux rule, [the directional wave test](../Joint-Geometry/Direction.md) and [the conditional scalar test](Scalar.md). Those routes have overlapping assumptions. The last one is explicitly regulator dependent.

The model admits the orthogonal change to $T,R_i$ in [the readout paper](Resolution.md). Use the three rods as coordinates on a regular patch $R_i=y^i$. Put $v=\sqrt{\det h}$, $\tau_i=\partial_i T$, and let $D_i,C_{\rm other}$ be the spatial and scalar constraint densities of gravity and any remaining sectors. The free reference constraints read
$$
D_i+P_0\tau_i+P_i=0,\qquad
C_{\rm other}+\frac{P_0^2+\sum P_i^2}{2v}
+\frac v2\left(h^{ij}\tau_i\tau_j+\sum_i h^{ii}\right)=0 .
$$
Solve $P_0=-H,\ P_i=-D_i+H\tau_i$. Abbreviate
$$
l=1+|\tau|^2,\quad d=D\cdot\tau,\qquad
U=C_{\rm other}+\frac{|D|^2}{2v}
+\frac v2\left(h^{ij}\tau_i\tau_j+\sum_i h^{ii}\right).
$$
Unmarked norms use the fixed rod species basis in this chart. The constraint is $l H^2-2dH+2vU=0$. The future clock rate at unit lapse with rods kept fixed selects
$$
\boxed{H=\frac{d-\sqrt{d^2-2vlU}}{l},\qquad
r=\frac{P_0-\tau_i P_i}{v}=\frac{\sqrt{d^2-2vlU}}{v}>0 .}
$$
The opposite root has negative rate. The distinction matters at nonzero slope. The reduced generator for the advance $f$ is $\int f H$. [Lean inequalities](../../collection/Quantum-Slice/Branch.lean) verify the root and sign selection, with separate scale identities. [The numerical replay](../../collection/Quantum-Slice/split.py) substitutes both roots directly into the original constraints on 120 metric and load settings.

## 2. Follow the same solution into an expanding patch

Take $R_i=b x_i$ in homogeneous comoving coordinates with $b>0$, $t>0$ the present clock slope, and scale factor $A$. In rod coordinates the metric becomes $(A/b)^2 I$, $v=(A/b)^3$. A homogeneous clock has $\tau=0$. The other sectors are taken to have zero total spatial momentum. The remaining scalar constraint on the background reads
$$
C_{\rm other}/v=-\tfrac12(t^2/A^6+3b^2/A^2).
$$
Thus $U=-v t^2/(2A^6)<0$ and the same future root yields
$$
P_0=t/b^3,\qquad P_i=0,\qquad r=t/A^3 .
$$
The density $P_0$ is constant and the physical rate is precisely the one used in the [clock noise calculation](Resolution.md). This works on any finite interval of that solution. The rate tends to zero for unlimited expansion. No uniform regularity bound through the infinite future has been supplied.

## 3. What passes to the quantum calculation

Before solving, the four-field canonical model with gravity and configuration potentials satisfies the [finite Weyl bracket identity](Mesh.md). After solving, even the constant-clock $H$ is generally a square root. Thus neither the [six-radius termination](RodLimit.md) nor the simpler one-sided truncation in [Tilt, section 3](Tilt.md) applies directly.

The argument in **sections 4–5 of [Tilt](Tilt.md)** does apply. It uses only the regularity, spatial derivative content, the classical bracket identity and the sampling scheme. Here $U,d,l$ involve at most second spatial derivatives of the metric and first spatial derivatives of the remaining momenta. The discriminant is bounded away from zero near a regular finite background on a compact patch. The underlying constraints close classically. The solved bracket therefore has zero classical clock curvature. It follows that the sampled quantum curvature symbols have zero limit at every fixed formal order on the smooth data. This extension is valid with gravity alone in the other sector, and with additional finitely many canonical fields if their combined constraints close and meet the same local derivative and support conditions, with the momentum filter applied to all remaining pairs. An arbitrary background stress history in the sky analysis does not automatically have such a realization.

## 4. What would actually connect the measurements?

In the reduced calculation the rods are the coordinates and $T$ is a control profile. Their independent field amplitudes are no longer operators on the remaining metric variables. The noise calculation instead uses field operators in an external cosmological chart with geometry and sampling times supplied. A coordinate artefact or a fluctuation of the detector shared with the reference can change the apparent noise. Treating both descriptions as already equivalent would assume a crucial step.

A concrete comparison would specify two material systems. The four fields define the coordinate labels. A distinct finite detector supplies a worldline and a rule for accumulating signal. Its relative displacement from a constant-label surface must include motions of both detector and field. For instance a time relabelling shifting a perturbation by $`-\dot T\,\xi^0`$ also shifts the detector's coordinate time by $+\xi^0$. The first-order reading $`\delta T+\dot T\,\delta t_{\rm det}`$ is unchanged. Its variance includes a cross term. Proving that the [two-time or many-time bound](Resolution.md) survives for that observable requires computing its commutator, controlling detector disturbance and supplying a physical energy budget. [Relative](Relative.md) performs this calculation for a second free material frame through linear order. [Compact](Compact.md) gives finite spatial and temporal support. The fully coupled device remains open.
