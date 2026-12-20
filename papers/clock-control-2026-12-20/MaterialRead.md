# Reading curvature from a room made of matter

[Nine-page guide](A-Room-That-Measures.pdf) · [One signed record](OneSign.md) · [The closed room](ClosedRoom.md) · [Rank checks](ClosedRoom.txt) · [Flat receiver calculation](MaterialRead.py) · [Output](MaterialRead.txt) · [Algebra](RoomRead.lean)

**21 December 2026.** Suppose the laboratory cannot read a spacetime metric directly. What can it learn from the matter it is made of? In the model below a clock, rods and a family of waves supply a coordinate system and an invertible test for the metric. The metric and electromagnetic potential follow from scalar wave propagation without using the Einstein equation as an inference rule. Einstein's equation is assumed in constructing the worlds that are compared.

We give three different levels of evidence. Sections 1–3 are a local reconstruction and a lower bound on the derivative order. Sections 4–6 give a proposed physical receiver and an asymptotic derivation for smooth solutions. The numerical replay is a flat calibration problem. None of these is an experimental measurement.

## 1. A clock and a wave calibration

Use the [compact solution family](ClosedRoom.md). Work near the north pole with four complex marker fields $\Phi^A$, one complex anchor $\eta$ and five complex pilot fields, all with the same unit charge and mass. Each observer reads the anchor modulus and, for every other field $\psi$, the complex scalar $\bar\eta\psi/|\eta|$. These 19 real quantities are gauge invariant. They are the field values in the gauge with anchor positive. Access to them is first assumed. The receiver below replaces nearby point samples by readings of two additional types of scalar field at a common event.

Use material coordinates

$$
 Y^0=(|\eta|^2-1)/(6/5),\qquad Y^i=\mathrm{Re}(\bar\eta\Phi^i),\quad i=1,2,3.
$$

Select the branch with $\mathrm{Re}(\bar\eta\Phi^4)$ near one. The initial slice has $Y^0=0$. At the reference pole $dY$ is the identity in normal coordinates with the spatial axes given by the first three components of the embedding. The clock gradient is timelike there. Both conditions needed for the chart, invertibility and time orientation, persist locally under small changes. Nothing requires the clock to go on ticking globally.

**[P] A calibration with ten fields.** At the event let the anchor have zero spatial gradient and real normal derivative $3/5$. Use the real reference data and vanishing central electromagnetic field of the background. Give four pilots zero values. Give the last a small, nonzero real value $c$ at the event. Use the same smooth cutoff as in the room construction to turn off the added data outside the ball. At the centre its cost changes the radial speed from $4/5$ to $\sqrt{16/25-c^2}$. Choose zero pilot first derivatives. Assign the four complex pilots eight independent, arbitrarily small, trace-free Hessians. Use one spatial or mixed second-derivative slot for each of the eight real components, reserving the spatial $12$ slot for the real part of the last pilot. Give that last component a nonzero, arbitrarily small $12$ entry and zero other spatial and mixed entries. Its value is nonzero, so its Hessian becomes trace-free only after row reduction. The remaining double-time component is fixed by the scalar equation. The tenth real pilot component can be blank at the event. These are genuine Cauchy prescriptions, using mixed components as spatial derivatives of the initial velocities. Each field has the same wave operator. Complex linear combinations of their equations therefore remain valid.

At a point in material coordinates, write $g^{ab}$ for the inverse metric. Let $A$ be the potential in the positive-anchor gauge. For each of the ten fields the equation before detection reads

$$
 g^{ab}\partial_{ab}\psi+B^a\partial_a\psi+C\psi=0,\quad
 B^a=\Box_gY^a+2i g^{ab}A_b,\quad
 C=1-g^{ab}A_aA_b+i\nabla_a A^a .
$$

The unknowns are ten real symmetric coefficients, four complex first-order coefficients and one complex scalar coefficient. These make twenty real unknowns for twenty homogeneous real rows. Off-diagonal Hessian entries receive a factor of two.

The rank at the calibration is **19**. To see this first work in the normal coordinates and temporal gauge of the preparation. The five real value-and-gradient rows of the anchor and four markers span those five columns. Their imaginary equations span the five imaginary columns. At the reference event these five fields have real second derivatives. Indeed the field values, first data and their relevant derivatives are real there, and the new pilot charge has zero value and gradient. One may set $A$ and its first derivatives to zero there. For the pilot with value $c$ write $r=\sqrt{16/25-c^2}$ and subtract $c(r\eta-(3/5)\Phi^4)/(r-3/5)$ from it. This cancels both the value and the time derivative. The spatial derivatives are already zero. Both subtracted fields have vanishing spatial $12$ Hessian on the reference slice, so the reserved entry survives. The other eight pilot rows can remove the other independent entries. The nine reduced rows thus impose independent trace-free Hessian conditions on the symmetric coefficients. Equivalently, remove the pilot contributions from the marker rows and use the single anchor row to fix the trace relative to the real potential coefficient. There is always one nonzero solution, the actual differential operator.

A common gauge change multiplies the complex equations by a nonzero phase and acts on their coefficients by an invertible triangular change, preserving a real principal part. A nonsingular coordinate change acts invertibly as well. Thus the rank holds in the material chart and anchor gauge. It persists on a neighbourhood. The [script](ClosedRoom.py) checks the reduced matrix, its normalized minor and the unreduced equations at three nonzero values of the last pilot. With fewer than ten complex equations this particular pointwise linear inversion cannot attain rank 19. That count is no bound on other measurement schemes.

**Recover the scale.** Normalize the homogeneous solution by setting the time-time coefficient to one. Denote the coefficients obtained by $G,\widehat B,\widehat C$. If $s=g^{00}>0$, then $G=g^{-1}/s$ in matrix notation. Compute

$$
 A=\tfrac12 G^{-1}\mathrm{Im}\widehat B,\qquad
 1/s=\mathrm{Re}\widehat C+G^{ab} A_a A_b,\qquad
 g^{ab}=sG^{ab}.
$$

This uses a known mass scale. A zero mass would remove the term fixing $1/s$. Constant metric rescalings of the massless test-field equations with the same potential already exhibit this ambiguity. The reconstruction assumes minimal coupling and the absence of unknown background potentials or extra kinetic terms on the measured fields.

## 2. Exactly how many derivatives are needed?

A jet of order $l$ is the list of values and all derivatives through order $l$ at an event. The normalized solve is smooth on the open set where the chosen minor is nonsingular and the above denominators stay nonzero. Differentiating the reconstructed inverse metric and potential gives the following sufficient orders of the 19 real field readings.

| Target in the material chart | Field order |
| --- | ---: |
| Metric, potential, material stress and charge current | 2 |
| Electromagnetic field, covariant derivative of stress | 3 |
| Riemann curvature and first covariant derivative of the electromagnetic field | 4 |
| First covariant derivative of Riemann curvature | 5 |

These are local tensor readings. To compare frames one may orthonormalize the material coframe using its recovered metric and the designated future direction. This is a convention after measurement. It uses no externally supplied Euclidean ruler.

**[F] The first four orders always determine the curvature gradient.** Fix analytic central data of the kind described above. Use the five directions and two transverse traceless polarizations of [the coupled patch](CoupledPatch.md). Compare two local solutions with the following differences at the event in normal Gaussian coordinates.

* Keep metric derivatives through order two identical. Change the third derivatives by $`s\,h_{ij} k_a k_b k_c`$ on spatial metric components with nonzero small $s$. Keep all fourth metric derivatives unchanged.
* Keep potential derivatives through order three and scalar derivatives through order four unchanged.

Here is the compatibility argument. Write the cubic metric variation as $s h(kx)^3/6$ plus terms of order five. Linearized Ricci on the cubic vanishes by nullness, tracelessness and transversality. There is no curvature change of order two in position, since background first metric derivatives vanish, the cubic has no quartic term and products with differentiated background coefficients start at degree three. The cosmological term, source and metric contractions cause no difference through degree two. Thus the Einstein equations and their first two derivatives agree.

Maxwell's equation and its first derivatives see metric derivatives through second order only. Fourth potential derivatives are free to change as required at the next order. In the scalar equation the principal coefficient first changes at degree three. The potential danger at degree two is the change in the contracted connection. It vanishes because the divergence and the trace of the cubic are zero. Potential terms through this order see only the unchanged potential derivatives through third order. Hence the scalar equations and their first two derivatives agree. No claim that the full Maxwell second derivative equation is unchanged is required.

For clarity about realization, use the analytic constraint solve in [CoupledPatch, section 2](CoupledPatch.md) on a smaller ball. Keep the full scalar Cauchy functions fixed. Prescribe the free coefficients for the metric through degree four and potential through three as above. The differentiated gravitational constraints through order two and Gauss constraint through order one fix precisely the remaining required coefficients. Higher electric coefficients can change. The second differentiated gravitational constraints never require those higher coefficients. The evolution equations fix the stated time derivatives. The real marker data and velocities can be chosen real throughout the initial analytic ball. To embed the solutions in a compact slice, cut off the free data on a larger ball and use the pointwise compensation of [the room](ClosedRoom.md). It returns the same velocities in the inner ball by uniqueness on the positive branch, since the four real velocities have zero imaginary part there. At the unperturbed centre the anchor and marker Hessians can be taken real. The construction is made near the round background with small prescribed pilot data. At zero perturbation the analytic free traces can be taken from that background. Continuity of the analytic construction on a smaller ball keeps the pasted data inside the compensation margin.

The matter fields agree through fourth order in these coordinates. So do the material coordinates and scalar readings in that chart by inversion and composition of their Taylor lists. Nevertheless the curvature derivative changes, for example in a component proportional to $s k_0^3 h_{ij}$. Thus fifth order is sufficient and fourth order can fail. This is a lower bound for **local scalar jets**. It is not a lower bound for every extended instrument, whose propagation can carry geometric information of its own.

## 3. What counts as a reading?

The remaining task is to replace the ideal list of derivatives by a finite record at a single event. We specify a classical apparatus. Its terminal operation is reading a finite list of real scalar amplitudes to a stated absolute accuracy. This is a measurement assumption. There is no model here of a human mind, of digital amplification or of quantum-limited noise.

The device is deliberately costly. Let $h$ be a small positive number in the common mass and clock units, and write $u=Y/h-(3,0,0,0)$. A material switch $W(u)$ is a fixed nonnegative smooth bump in $(-1,1)^4$, positive on a smaller open set and normalized to unit integral. Include a smooth gate selecting the north branch and keeping the anchor modulus away from zero. It equals one on the test box for small $h$. All denominators in detector functions are cut off away from that region. The receiver is at $Y=(7h,0,0,0)$. At the reference event the whole source box lies strictly within the past timelike cone of the receiver in the rescaled limit, since the minimum time separation is 3 and the spatial radius is at most $\sqrt3$. This persists in a sufficiently small neighbourhood of the reference data. The apparatus uses only scalar functions of the local matter. The numerical sizes, switching functions and scaled locations are part of its design.

Choose a real polynomial basis $P_\alpha$ of total degree at most five in four variables, orthonormal for $`W\,du`$. It has 126 elements. Each detector pair uses a function $L$ from this list of tasks.

* For the response of the apparatus itself, use the 1,001 monomials $u^\beta$ of total degree at most ten. These include every product of two basis polynomials by linear combination.
* For the material readings, use $P_\alpha(u)f$, where $f$ runs over the 19 real field components in the anchor gauge.

Thus the count is $1001+126\cdot19=3395$ pairs. No minimality is claimed for this count. First consider a single preparation with the whole bank present. For each task take two real neutral Klein–Gordon fields $b_1,b_2$ of masses 1 and 2, initially zero with zero normal velocities. Add the local potential

$$
 V_{\rm pair}=\tfrac12 b_1^2+2b_2^2-h^2(b_1+b_2)W(u)L.
$$

Use unit canonical kinetic normalization for each real pointer. Take bounded smooth saturations of the signal functions outside the intended field range. The coupling is gauge invariant. Vary **all** fields in this potential. The source for each pointer is $h^2 W L$. The rods and other fields receive the reciprocal force, and the full stress, including the interaction, enters the gravity equation. The source is zero near the initial slice, so the exact constraints of section 1 of [ClosedRoom](ClosedRoom.md) are unaltered. Completing squares bounds the negative part of the potential per pair by a constant times $h^4$ on its support. The marker and anchor mass terms are bounded below there by a fixed positive constant. For a fixed finite bank choose $h$ small enough that the full potential stays nonnegative.

## 4. Why the two pointer masses matter

**[D] Short-time readout.** We give the scaling argument and keep its analytic estimates open to checking. Fix a compact subfamily sufficiently close to the reference calibration, with a common smooth initial-data bound of sufficiently high order, positive clock and constraint margins, and an inverse matrix minor bounded away from zero. Take the limit $h\to0$ **through a family of instruments**. Get the two terminal amplitudes and form

```math
 {\cal L}_h[L]=\frac{b_1-b_2}{3 h^6}.
```

The normalization is part of the error budget. For a prescribed metric and actual material fields, use local wave coordinates $x$, rescale $x=hy$ about the initial event, and put $b_i=h^4 z_i$. For finite $h$, write $D_h$ for the rescaled scalar wave operator. Then exactly

$$
 (D_h+h^2) z_1=WL,\qquad (D_h+4h^2)z_2=WL,
 \qquad (D_h+h^2)\frac{z_1-z_2}{3h^2}=z_2 .
$$

Every equation has zero initial data. Thus the difference is a composition of two retarded inverses. Conditional on the **actual solution**, it is one common linear functional of each task for the simultaneous bank. No assumption of zero reaction of the source to its own reading is needed here.

The limiting operator is flat in coordinates normalized at the event. The retarded inverse of its square in four spacetime dimensions has kernel $1/(8\pi)$ in the future timelike cone and zero outside. One direct verification uses the flat wave kernel $\delta(t-r)/(4\pi r)$. Apply $\partial_t^2-\Delta$ to $\mathbf1_{t>r}/(8\pi)$ in distributions. The two delta derivatives cancel and the radial term gives that wave kernel. There is no extra term at the vertex since the radial surface shrinks as $r^2$. This also follows from the [Riesz distributions of Bär, Ginoux and Pfäffle, chapter 1](https://arxiv.org/pdf/0806.1036). A single massless wave from a compact source in the strict timelike interior would instead give zero at the reading event in flat four-dimensional spacetime.

The limiting material chart is an invertible linear map of $y$, so the limiting functional is a positive constant times integration against $`W(u)\,du`$. The constant contains the volume Jacobian. The unknown finite-$`h`$ response is measured by the calibration tasks. In particular the Gram matrix

```math
 M_{\alpha\delta}={\cal L}_h[P_\alpha P_\delta]
```

approaches a positive multiple of the identity. Its inverse is uniformly bounded for small $h$ in the stated compact family.

## 5. Reaction of the apparatus

These estimates specify what regularity the readout argument needs. Use fixed-size rescaled coordinate balls large enough for the source and backward cones of the readout, with a margin. Use smooth wave-coordinate and potential gauges for the coupled evolution. The metric and potential equations can be written with the same scalar wave principal part on each component, with terms involving at most first derivatives on the right. For Maxwell one can reduce with $g^{ab}\partial_a A_b=0$ in harmonic coordinates. Differentiating this gauge removes the cross second derivatives of $A$. Gauge invariance and stress conservation give the constraint propagation equations. Compare [the local hyperbolic theory for field matter](https://arxiv.org/pdf/gr-qc/0001008#page=8) and [energy estimates for symmetric hyperbolic systems](https://www.math.cmu.edu/~iantice/notes/quasilinear_hyperbolic_systems.pdf).

Subtract the central values of the metric, electromagnetic potential and charged matter components and divide their differences by $h$. Call the resulting ordinary variables $U$. The rescaled pointer variables are $z_i$. On fixed $y$ domains the initial data for $U$ are uniformly smooth and approach affine data, by Taylor expansion. The gauge at the original event can be chosen with the same normalized linear frame. Write $Y(\psi_0+hU)/h$ by integrating the differential of $Y$ on the segment from $\psi_0$, since $Y(\psi_0)=0$. It and its derivatives with respect to the scaled unknowns are smooth down to $h=0$. All smooth window derivatives are now uniformly bounded functions of those unknowns. The north gate removes contributions from the other pole.

* The ordinary wave equations for $U$ have a factor $h$ on bounded lower-order terms. Each physical first derivative of $b_i$ is $O(h^3)$. Pointer kinetic stress and the force potential are $O(h^6)$. Their direct entries in the scaled metric equation are $O(h^7)$.
* A derivative of $W L$ with respect to unscaled matter costs at most $O(1/h)$. The force on the charged matter is $O(h^2 h^4/h)=O(h^5)$ in physical coordinates, hence $O(h^6)$ in the $U$ equations. These bounds include the fixed total number of pointers.
* The scaled $z_i$ and normalized difference equations have bounded smooth forcing. At $h=0$ the ordinary variables evolve by free waves on the constant metric. Their affine solutions supply a prescribed smooth source for $z_i$, followed by the second retarded solve. This limiting triangular system remains regular on the whole fixed slab.

For the smooth families here one can take bounds through 24 initial spatial derivatives in the local gauges, and work with the first-order reductions in spatial Sobolev order 16. On a bounded smaller cone, high-order energy estimates and continuous dependence give a common interval covering the scaled slab by continuation around the limiting smooth solution. In detail, while one derivative less stays in a fixed neighbourhood of the limit, the top energy obeys a linear Gronwall bound with bounded coefficients from lower norms. The difference estimate one order down has source tending to zero and zero limiting initial difference. This closes the neighbourhood bound on the compact slab. One can extend the initial data on a larger ball for the local estimates, using finite propagation to avoid any dependence on the extension. Comparing just the ordinary variables with the no-receiver solution at the same $h$ now gives $O(h^6)$ difference in the scaled variables by the same lower-order estimate with equal initial data. Sobolev embedding leaves more than six continuous derivatives available. The position of the receiver in the $y$ chart consequently shifts by $O(h^6)$ and the unscaled material readings at fixed $Y$ by $O(h^7)$. No bound independent of the assumed initial regularity or of the detector design is claimed.

The response functional on smooth source functions on this slab is uniformly bounded, for example by two successive linear wave energy estimates and embedding. For the Taylor remainder used below, derivatives in $y$ up to any required fixed order within the available regularity retain the $O(h^6)$ bound by the chain rule. Only boundedness and convergence of the finite set of calibration responses are needed for matrix inversion. The apparatus fields have finite energy, and their incremental stress in the emitting region falls with the scale. Large derivatives of the *designed coupling function* and fine resolution of small pointer amplitudes remain costs. This does not implement fixed microscopic hardware at every resolution.

## 6. What the receiver can recover

**[P] Conditional error propagation.** Assume the uniform bounds of sections 4 and 5. For each material scalar $f$, form its degree-five Taylor polynomial at the initial event in $Y$, evaluated at $Y=h(u+3e_0)$. Write its coefficients in the fixed orthonormal polynomial basis as $c_\alpha$. Here $e_0$ is the time unit vector. The polynomial approximates the unperturbed signal across the source box to $O(h^6)$. Reaction of the apparatus contributes a further $O(h^7)$. It follows that for measured responses $`r_\alpha={\cal L}_h[P_\alpha f]`$,

$$
 r=Mc+O(h^6).
$$

Polynomial products in $M$ are computed from the 1,001 calibration responses. The identity uses the same retarded response in each task, including its finite-region curvature and the unknown effect of the coordinates. Using the limiting identity matrix at nonzero $h$ instead can create a systematic bias.

Let each raw amplitude have absolute error at most $\delta$. The normalized responses have additional error at most $2\delta/(3h^6)$. Allow a fixed linear-combination factor for calibration. If $\delta/h^6$ is sufficiently small, the perturbed matrix remains invertible. Multiplying through by its inverse gives coefficient error $O(h^6+\delta/h^6)$. One may also certify an inverse with a rational approximate inverse $Z$ by bounding $I-ZM$ in row-sum norm as in [WaveSources](WaveSources.md). [RoomRead.inverse_noise](RoomRead.lean) checks the finite estimate for residual at most one half.

Recovering an order-$`l`$ derivative at $Y=0$ costs a further factor $h^{-l}$ times a fixed basis-conversion constant. This includes extrapolation from the future box to the initial event. For the fifth-order targets the resulting worst-case upper estimate is

$$
 \mathrm{error}\ \le C\left(h+\frac{\delta}{h^{11}}\right).
$$

In particular $\delta\le h^{12}$ gives $O(h)$. The same order reaches the recovered geometric tensors on compact sets with a common rank and scale margin. For $h=2^{-n}$ the sufficient absolute resolution is $2^{-12n}$ in the chosen field units, twelve additional fractional bits per halving if the full-scale range is fixed. This is a sufficient tradeoff for this design. It is neither a quantum noise law nor a lower bound on other designs. The constant $C$ is not evaluated for the nonlinear family. Neither shrinking a box at fixed resolution nor the existence of an arbitrarily sharp physical receiver follows from the calculation.

## 7. A smaller apparatus with repeated preparations

**[D]** The simultaneous bank uses 6,790 neutral scalar fields. There is a version using just two such fields and 3,395 identically calibrated trials per setting. This exchanges physical channels for repeated state preparation and a nonlinear selector. It still requires a device encoding the entire list of functions.

Rotate the fifth complex pilot, including its initial derivative and the small nonzero central value $c$, by a constant phase. The pilot data vanish outside the prepared ball. Its energy and electric current are unchanged on the initial slice and the bare dynamics preserve this rotation. Use 3,395 distinct phases with disjoint smooth decoding windows in the relative phase of the pilot and anchor. Give each window a plateau containing its selected value. Smoothly turn off the coupling when the selector modulus is too small. On the chosen source box, for all sufficiently small $h$, the selector stays on the intended plateau by continuity and the positive margin at the centre. De-rotate the two components of that pilot in the recorded function using the known setting. This uses one fixed programmed potential at each $h$ across all the trials.

For different selectors the actual response operators are no longer identical. After undoing the phase, the no-receiver ordinary solution is common. Under the scaled estimates each trial changes the ordinary rescaled solution by $O(h^6)$, with the same bound on the change in scaled coordinates and in the normalized retarded response on the finitely many smooth tasks. The latter follows by subtracting the two successive forced wave equations of section 4, including the $O(h^6)$ shift of the reading event. Thus each trial's response may be replaced by the common no-receiver response at the expense of $O(h^6)$, already allowed in the error budget. A uniform minimum size of the plateaux and repeatability to the required accuracy are substantial assumptions.

## 8. A test with a known answer

The [flat replay](MaterialRead.py) uses a product window with factors proportional to $(1-u^2)^{20}$ on $[-1,1]$. It is smooth to finite order at the edge and serves only for the flat integral. The normalized retarded weight inside the cone, divided by its leading constant, is

$$
 K_h(s)=\sum_{j=0}^{\infty}
 \frac{(-1)^j(4^{j+1}-1)}{3 j!(j+1)!}
 (h^2 s/4)^j,\qquad
 s=(4-u^0)^2-\sum_{i=1}^3(u^i)^2 .
$$

To obtain the series, iterate the massless retarded inverse in the two mass terms. After the first two wave inverses the kernel is constant inside the cone. Each further inverse takes a power $s^j$ to $s^{j+1}/[4(j+1)(j+2)]$ there, as follows by applying the wave operator to a cone-supported power. Summing over the two masses gives $1+4+\cdots+4^j$. The factorials ensure convergence on a bounded box.

Here $6\le s\le25$. For $h\le 1/10$, alternating terms decrease in absolute value, so $27/32\le K_h\le1$. In the specified orthonormal basis these are also Gram eigenvalue bounds. The tail after term eight is below $10^{-17}$ before floating-point arithmetic. Fourteen Gauss–Jacobi nodes per axis integrate products of the truncated kernel and two degree-five polynomials exactly in exact arithmetic. The [transcript](MaterialRead.txt) reports the floating-point replay.

| Scale $h$ | Recovered fifth coefficient ignoring the matrix | Calibrated |
| ---: | ---: | ---: |
| 0.10 | 1.13975 | within 0.00001 of 1 |
| 0.08 | 1.09047 | within 0.00001 of 1 |
| 0.06 | 1.05134 | within 0.00001 of 1 |
| 0.04 | 1.02296 | within 0.00001 of 1 |

The signal is a known polynomial with coefficient one on $(Y^0)^2Y^1Y^2Y^3$. The numerical test exercises the retarded weighting, calibration matrix and inversion. It does not evolve an interacting universe or demonstrate a laboratory observation.

## 9. The physical gap

The apparatus has explicit stress and reciprocal forces in the model. The scalar law, mass calibration, repeated preparation or large channel count, smooth activation, and terminal resolution were supplied. Reading a list of amplitudes is still an operation. Deriving a durable, finite, autonomously distinguishable record subject to fluctuations and a fixed resource limit is a further problem. The receiver estimate also leaves open a single design across scales. A rival geometry coupled by an additional unnoticed potential could invalidate the wave inversion. The proposed sharp test concerns the stated equations and the stated measurements.

**Follow-up.** [One sign](OneSign.md) tests whether the two worlds of section 2 can leave a distinguishable record after the pulse with only one pair of pointer fields. This needs their common midpoint calibration. It does not reconstruct the full geometry.
