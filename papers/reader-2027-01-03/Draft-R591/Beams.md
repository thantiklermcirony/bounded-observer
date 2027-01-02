# One field can carry sixty records and supply all sixty stress contrasts

**R591 · Matter construction and a quantum resource bound**

[Reproduction](beams.py) · [Transcript](beams.txt) · [Why these contrasts matter](../Draft-R590/Reach.md) · [Curvature response](../Draft-R590/Source.md)

One free real scalar field on flat spacetime suffices for the stress side of the ten-direction test. Interfere two on-shell waves to make a spacelike stress harmonic. Its amplitude changes with the motion of the waves along the interference pattern. Six settings span the required six-dimensional space. They can coexist at different frequencies in one solution. A sign on each harmonic carries a record.

The field can even be massless. What matters is the precise stress tensor. The canonical massless scalar passes, while the conformal massless scalar has a rank defect in every direction. A second obstruction is physical. At fixed volume and fixed Planck constant, the small high-frequency signals of this particular scaling become indistinguishable as quantum records. A larger volume permits an explicit quantum construction, with a cost in energy and access.

## 1. One transverse stress test

Use signature $(+---)$, units $c=1$, and covector products using the inverse metric. Throughout, $pp$ means $p\otimes p$. First work in a flat chart with no other matter. For a real free field, fix the same inverse-length mass parameter $m\ge0$ in all trials. Use

```math
 (\Box+m^2)\phi=0,\qquad
 T_{ab}=\partial_a\phi\,\partial_b\phi
 -\tfrac12 g_{ab}\big((\partial\phi)^2-m^2\phi^2\big).
```

Its divergence is the wave equation times $\partial_b\phi$. A flat-space improvement $\xi(g_{ab}\Box-\partial_a\partial_b)\phi^2$ has zero divergence identically. This convention for coupling is consistent with [Fewster and Osterbrink](https://arxiv.org/abs/gr-qc/0606009). The construction uses $\xi=0$ unless specified. Improvement is kept because conservation alone does not choose a local stress.

Take any spacelike covector $d$, set $D^2=-d^2>0$, and let $h=g+dd/D^2$ be the metric transverse to $d$. For any unit future timelike $u$ with $u\cdot d=0$ choose
$$
 y=x/\epsilon,\quad \mu=m\epsilon,\quad
 \omega^2=\mu^2+D^2/4,\quad p=\omega u+d/2,\quad q=\omega u-d/2.
$$
These are future momenta, with $p^2=q^2=\mu^2$. For signs $\sigma=\pm1$ the field
$$
 \phi(x)=\epsilon^2\big(\cos(p\cdot y)+\sigma\cos(q\cdot y)\big)
$$
solves the exact physical wave equation. The phases pair a covector with a position. The coefficient of $\sigma\cos(d\cdot y)$ in $\epsilon^{-2}T$ is
$$
 B_\xi=\tfrac12(pq+qp)-\tfrac12 g(p\cdot q-\mu^2)+\xi(D^2g+dd)
 =\omega^2 uu + (\xi-\tfrac14) D^2 h .
$$
Indeed the derivative cross term uses twice the product of sines and the mass term twice the product of cosines. The improvement differentiates the difference-frequency cosine in $\phi^2$. Every $B_\xi$ annihilates $g^{-1}d$. Constant terms, higher harmonics and the sum frequency differ from this harmonic. Averaging against a cosine in the conventions of R590 divides this coefficient by two. There is no moving material faster than light.

### Exact criterion and failure case

In spacetime dimension $N$ the transverse space has dimension $r=N-1$. On its symmetric covariant tensors the map

```math
 X\longmapsto \omega^2 X+(\xi-\tfrac14)D^2 \mathrm{tr}_h(X)\,h
```

takes $uu$ to $B_\xi$. It multiplies transverse trace-free tensors by $\omega^2$ and the metric line by
$$
 \lambda=\mu^2+D^2\big[(N-1)\xi-(N-2)/4\big].
$$
Timelike unit dyads span all transverse symmetric tensors. In an orthonormal basis use the time axis $t$, the directions $t\pm a e_i$ and $t+a(e_i+e_j)$ for $`i<j`$ with $`0<a<1/\sqrt2`$, normalizing afterwards. Differences and sums isolate each symmetric basis component. This gives $r(r+1)/2$ independent columns. Taking the **spacetime** trace-free projection is injective on the transverse tensors since a multiple of $g$ annihilating $g^{-1}d$ must vanish.

Thus the rank is exactly $r(r+1)/2$ when $\lambda\ne0$, and one less otherwise. In four dimensions the canonical rank is six even at $\mu=0$. At a finite scale $m^2\epsilon^2=D^2/2$ it drops to five. The massless conformal value $\xi=1/6$ gives rank five at every scale. With fixed positive mass and this improvement the scalar eigenvalue tends to zero, so a finite nonzero determinant alone would be misleading. An ensemble of noninterfering null dust streams also has zero trace and cannot supply the sixth direction. The canonical field gains it from the cross term between distinct null waves. This is a selection criterion for this experiment. It does not determine which coupling nature uses.

## 2. Multiplexing in one solution

For the ten $d$ in [R590](../Draft-R590/Reach.md) the script constructs six integer future null pairs for each direction. The differences are positive multiples $v_j=\ell_j d$. Changing $\ell_j$ leaves the transverse space and the corresponding curvature symbol space unchanged. To generate candidates use a future integer null vector $r'$ with $r'\cdot d>0$, set $q=D^2 r'/b$ and $p=q+2(r'\cdot d)d/b$, dividing by $b=\gcd(D^2,2r'\cdot d)$. This gives $p^2=q^2=0$. Use independent directions and exclude zero energy contrast and simple temporal resonances.

Multiply both members of each pair by a further positive integer. This multiplies their canonical stress coefficient by its square and preserves rank. Choose the integer so that at the rest observer the selected temporal difference occurs **only** from that pair. Previously occupied harmonics, new sums and differences with old frequencies, self harmonics and old targets exclude finitely many choices. The code also checks the final complete list directly. In particular an unwanted stress term anywhere in the field cannot have the selected spacetime frequency since its time component alone fails. The six-column rank at each of ten directions is checked by exact rational elimination. Independent signs may change the columns without changing their span.

### A finite energy laboratory and an explicit clock

For these integer massless modes choose spatial period $2\pi$ and $\epsilon=1/M$ with $M$ a positive integer. For $j=1,\ldots,60$ let $B_j$ be the canonical coefficient for pair $p_j,q_j$ and choose real positive $P_j$ by $P_j^2=p_{j0}q_{j0}/B_{j,00}$. The constructed pairs all have $B_{j,00}>0$. Superpose
$$
 \phi(x)=\epsilon^2\sum_j P_j\left[
 \frac{\cos(p_j\cdot y)}{p_{j0}}+
 \sigma_j\frac{\cos(q_j\cdot y)}{q_{j0}}\right].
$$
All cross terms are included in the stress, including those with unrelated pairs. Conservation is exact. The time cosine amplitude of the normalized energy density at the spatial origin for target $j$ is exactly $\sigma_j$. The spatially averaged energy density is $\epsilon^2\sum_jP_j^2$, independent of the signs. Distinct time frequencies of positive-energy massless waves have spatial wavevectors of distinct lengths, so spatial averaging removes all their cross terms. Numerically the sum is 95.9661362.

At rest measure $F(\tau)=\epsilon^{-2}T_{00}(\epsilon\tau,0)$ at $J=65536$ equal steps over $0\le\tau<2\pi$. The field uses frequencies up to 10595, so the stress uses at most 21190. As $J>4\cdot10595$, discrete cosine projections

```math
 \frac2J\sum_{l=0}^{J-1} F(2\pi l/J)
 \cos\left((p_{j0}-q_{j0})\,2\pi l/J\right)
```

return all sixty signs for **every** input by finite Fourier orthogonality. Bounded sample errors smaller than $1/2$ in these normalized units cannot flip a sign. A conservative clock error allowance follows from $|F'|\le 2(10595)(2\sum_j P_j)^2$, using $F$ as half the ordinary squared norm of four normalized derivatives. The integer upper bound in the script is 1,240,971,160. Thus the absolute energy and timing tolerances shrink with $\epsilon^2$ and $\epsilon$, respectively. The exact result assumes a known clock origin and ideal nondisturbing energy readings. A single measured component on one line alone would not reconstruct an unknown tensor. The wave design supplies that calibration.

For any fixed $m>0$, use the corresponding exact two-wave formulas at each $v_j$ while keeping its central unit vector $u_j$ fixed. All waves still solve one field equation. In the rescaled coordinates each momentum tends to its massless value with error $O(\epsilon^2)$. The normalized stress converges uniformly on compact sets to the full bounded trigonometric polynomial just analyzed, which suffices in the ordered limits of R590. Exact periodicity at finite $\epsilon$ is unnecessary. For finite energy on unbounded space, cut off the initial field and velocity smoothly outside a ball of fixed physical radius, leaving its interior unchanged. Finite speed gives the plane-wave solution on every fixed bounded set of $y$ for all sufficiently small $\epsilon$. The exact discrete harmonic recovery above applies to the integer massless example.

### Stability on a given smooth metric

There is a local extension before coupling. Take the zero field as background for this species. In a local spacelike Cauchy chart, assume the trial metric components evaluated at $\epsilon y$ converge to the flat metric in $C^6$ on every fixed compact set, with a common timelike coordinate and uniformly controlled local cones. Specify the same initial data on expanding rescaled balls. Then $\psi_\epsilon(y)=\epsilon^{-2}\phi_\epsilon(\epsilon y)$ solves the wave equation of the rescaled metric components with mass $\mu$. Subtract the limiting plane-wave solution. On any fixed target cylinder the difference has vanishing initial data on a sufficiently large ball, and forcing tending to zero in spatial $H^3$ on the relevant compact domain. This follows by applying the difference of the two wave operators to the smooth limiting polynomial in trigonometric functions. The local energy estimate for the difference and its spatial derivatives through order three, followed by Gronwall, makes the first derivatives tend to zero in $H^3$ uniformly over the finite time interval. The estimate has uniform constants by the metric bounds. It can be obtained by writing the wave equation as the first-order symmetric hyperbolic system for the field and its first derivatives, commuting spatial derivatives and bounding the resulting coefficient products. See [Bär, section 5](https://arxiv.org/abs/1310.0738) for the underlying estimates and finite propagation. Sobolev embedding gives the canonical stress limit. This is conditional stability for given metrics. It provides no control of a coupled metric response.

## 3. Quantizing the record changes the cost

Here the scalar is a free field on a flat spatial torus of physical volume $V$. Use vacuum-subtracted energy in nonzero modes. The zero mode and any unused systems are fixed independently of the encoded signs. There are no side copies or information in correlations with low-frequency modes. For the involved sector the least occupied-mode frequency available is $\nu/\epsilon$ with fixed $\nu>0$. With mean excitation density at most $C\epsilon^2$ for each input, its probability of being outside the vacuum obeys
$$
 \Pr(\text{nonvacuum})\le\langle N_{\rm occ}\rangle
 \le C V\epsilon^3/(\hbar\nu).
$$
The half trace-norm distance from the vacuum is at most the square root of this probability, as follows by purifying and projecting onto the vacuum. For two equiprobable signs even the best global decoder has success at most $1/2+\sqrt{C V\epsilon^3/(\hbar\nu)}$ by the triangle inequality and binary discrimination. In particular error at most $\delta<1/2$ requires
$$
 V\ \ge\ \frac{(1-2\delta)^2\hbar\nu}{4C\epsilon^3}.
$$
This bound concerns a positive-energy sector whose entire energy obeys the stated budget. A small modulation on a large independently powered carrier lies outside the bound. It also does not bound the precision of an experiment repeated with extra resources.

### The volume exponent is attainable for a collective readout

For each selected pair $p,q$ rotate both spatial covectors by $\pi$ around the spatial part of $v=p-q$. This gives $r,s$ with
$$
 r-s=p-q,\qquad r_0=p_0,\qquad s_0=q_0 .
$$
The rotation sends a spatial component $z$ to $2v_{\rm sp}(z\cdot v_{\rm sp})/|v_{\rm sp}|^2-z$ in the chosen spatial frame. Its entries are rational. All 240 modes are distinct, checked exactly, and their common denominator is 45045. Take $\epsilon=1/M$ for $M$ divisible by 45045 and torus side $2\pi M$. Then each physical spatial wavevector $k_{\rm sp}/\epsilon$ belongs to the reciprocal lattice. Thus $V=(2\pi)^3\epsilon^{-3}$.

Denote a normalized $n$-quantum occupation of a unit mode $b$ by $|n:b\rangle=(b^\dagger)^n|0\rangle/\sqrt{n!}$. Per bit populate one signal superposition and one reference superposition of the same free field, using disjoint modes.
$$
 |n:(p+\sigma q)/\sqrt2\rangle\ \otimes\
 |n:(r+i s)/\sqrt2\rangle .
$$
Here the mode labels denote orthogonal one-particle vectors, and the complex coefficients are those in the creation operator. Take the product of these states for all sixty signs. In nonzero modes the mean excitation energy is $`259003\,n\hbar/\epsilon`$ for every message. Dividing by $V$ gives precisely the required order in density. This construction uses energy that grows without bound along the sequence.

With positive-frequency convention $e^{-ik\cdot y}$ and mode normalization $\sqrt{\hbar\epsilon/(2Vk_0)}$, the canonical normally ordered mean stress per bit is

```math
 \frac{n\hbar}{2V\epsilon}
 \sum_{k\in\{p,q,r,s\}}\frac{kk}{k_0}
 +\frac{n\hbar}{V\epsilon\sqrt{p_0q_0}}
 \big[\sigma B(p,q)\cos(v\cdot y)-B(r,s)\sin(v\cdot y)\big].
```

Here $B=B_0$ for the massless field. To check the coefficient, the diagonal occupation of each plane wave is $n/2$, and $\langle a_p^\dagger a_q\rangle=\sigma n/2$, $\langle a_r^\dagger a_s\rangle=i n/2$. The other intermode coherences and all two-annihilator expectations vanish. Insert these into the normal-ordered quadratic expression in section 1. In particular, the reference contributes only a sine and a constant. The cosine columns in the prepared coordinates retain all six independent outputs. Excitations in different pairs give no unwanted cross terms in this expectation. A fixed zero-mode contribution can be subtracted as a common background. The expression is conserved and contains a constant plus precisely the sixty frequencies and their negatives.

This derivation is about expectations of the matter stress. It does not replace the stress operator by a deterministic source or estimate its fluctuations. A mixture obtained by averaging over all unknown translations would remove the harmonics in its mean. That mixed state cannot be substituted for the prepared phase-dependent mean in the gravity argument.

### A receiver which does not need the launch time

The two signs can be distinguished by measuring only the signal superposition if its phases are known externally. Instead keep the reference and use a joint measurement that commutes with time and space translations of the free field.

For each bit project onto the total number $h$ of quanta in $p$ and $r$. For $i$ in the range $\max(0,h-n)$ to $\min(h,n)$ the four mode occupations are
$$
 (i,\ n-i,\ h-i,\ n-h+i).
$$
They all have the same total four momentum $\hbar[n(q+s)+hv]/\epsilon$. Hence a measurement restricted to this subspace need not resolve the absolute phase of the launch event. This is a statement about the algebra of the measurement. It still assumes knowledge of the chosen modes, orientation and relative preparation phases, and joint access to the global field.

The probability of $h$ is $\binom{2n}{h}/4^n$ for either sign. The two normalized conditional pure states have absolute overlap

```math
 c_h=\frac{\big|[z^h]\,(1-z)^n(1+z)^n\big|}{\binom{2n}{h}} .
```

This follows by expanding the creation powers. The relative sign for the $`i`$th term is $(-1)^{n-i}$, and its weight is proportional to $\binom ni\binom n{h-i}$. In the span of the two states use the projector orthogonal to the opposite state divided by $1+c_h$ as the effect declaring each sign. The two projectors sum to an operator of norm $1+c_h$ when the span has dimension two. Put the remainder in an inconclusive outcome. For identical rays always return inconclusive. Neither sign is ever mistaken, and the inconclusive probability conditional on $h$ is $c_h$. This is the elementary unambiguous two-state measurement, related to [Chefles and Barnett](https://arxiv.org/abs/quant-ph/9808018).

The average failure probability is exactly

```math
 4^{-n}\sum_{h=0}^{2n}|[z^h]\,(1-z^2)^n|=2^{-n}.
```

At $n=16$, **1,920 quanta** in total suffice for a simultaneous unambiguous sixty-sign reading with success $(1-2^{-16})^{60}=0.9990848846$ in this ideal model. The quanta are distributed over a growing box. Translation invariance of the effects does not make them local, costless or automatically implementable by an internal apparatus. The clock reconstruction of section 2 is classical and is not a physical implementation of this quantum receiver.

### What information is present in the stress itself?

One can locate these invariant effects in the algebra of **compressed** stress observables. Restrict to the occupied modes, with $n$ quanta in each signal pair and $n$ in each reference pair. Compress the Fourier components of the normally ordered stress to this subspace before taking products. The code takes values there. This is a mathematical restriction on available matrix elements and would need physical justification for a receiver.

For each $v$ the positive-frequency-exponent component beside $e^{iv\cdot y}$ is, apart from a common nonzero real factor,
$
 B(p,q)J+B(r,s)K,\qquad J=a_p^\dagger a_q,\quad K=a_r^\dagger a_s .
$
The conjugate component gives the adjoints. Compression removes terms changing the total occupation of any pair. The other pairs have distinct selected spacetime frequencies. Energy and transverse flux separate $J$ and $K$. In fact $B_{00}$ agrees and is positive, while the part of $B_{0i}$ perpendicular to the spatial difference changes sign under the rotation. Its magnitude is $(p_0+q_0)|p_{\perp}|/2>0$ as the two spatial vectors differ only along that axis and cannot be collinear for the chosen pairs. The exact calculation checks independence in every block.

Under translations $J$ and $K$ acquire the same phase. Their number differences $[J,J^\dagger]$ and $[K,K^\dagger]$ are invariant and have simple joint spectrum on the two occupation indices. Polynomials in these differences supply the joint diagonal projectors by finite interpolation. The invariant product $JK^\dagger$ steps from $i$ to $i+1$ at fixed $h$ with a nonzero coefficient whenever that next state exists. Sandwiching the step between projectors gives adjacent matrix units up to scale. Multiplying those units and their adjoints spans every matrix in the fixed-$`h`$ block, including the effects above. For example the expectation of the invariant $\mathrm{Im}(JK^\dagger)$ already has opposite signs for the two inputs and magnitude $n^2/4$.

This identifies relative information even if the single Fourier amplitudes are inaccessible without a common origin. Products of compressed stresses differ in general from compressions of full stress products. Coupling to unoccupied modes, the implementation of the projections and the cost of learning the mode basis remain open.

[An entangled alternative](Signs.md) keeps nonzero mean contrast with three quanta per block. It changes both the preparation and the readout.

## 4. What this gives the gravitational test

A single field family now supplies the sixty independent contrasts of [the ten-direction calculation](../Draft-R590/Reach.md), in either a classical stress or a quantum mean stress. In the latter case it is essential to say which quantity a model couples to gravity. Replacing $d$ by its nonzero multiple does not change the curvature symbol space. Thus the harmonic tests may all use the same limiting background and the same derivative of the proposed response law.

The outstanding requirement concerns actual solutions. The family must coexist with the instruments and other matter, their contribution to total stress must preserve the measured independence, and the gravitational response must admit the required limiting analysis. A free scalar, a prepared state and a Lorentzian background are substantive inputs. No assertion here selects the scalar, the coupling, a physical stress measurement protocol or a gravitational equation from boundedness alone.

[Source](beams.py) · [Run log](beams.txt). The script checks exact mode relations, rational ranks, all potential target collisions, denominator and overlap identities. The discrete energy reconstructions, 360 independent gradient versus Fourier evaluations of the quantum mean stress and two-state positivity checks use floating arithmetic. The continuum limits, volume obstruction and collective readout are paper proofs. No physical data were used.
